"""G1 · Recognise the equivalence of a half and two quarters (site title; lesson text says "recognize").
Sources: WRM Y2 Summer Block 1 (Fractions) Step 12 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn for SPED/ELL: two bars of the SAME length (one in halves, one in quarters)
lined up with dashed lines, circles and squares in 2 or 4 equal parts, and counters in 2 or 4 equal groups."""
import math
import svg
from lessons import BOX, SBOX, choices, _gd, coins_svg
from defs.g4_recognise_equivalent_fractions import _frac, _fw, F

INK = "#222"
SH = "#7fb6e6"      # shaded part
RING = "#E08A1E"    # ring around a group
RED, YEL = "#e0453a", "#f2c300"


def _wr(s):
    return s.replace('<svg ', '<svg data-write="1" ', 1)


def _bar(x, y, d, k, w, h):
    cw = w / d
    return "".join(f'<rect x="{x + i*cw:.1f}" y="{y}" width="{cw:.1f}" height="{h}" fill="{SH if i < k else "white"}" '
                   f'stroke="{INK}" stroke-width="2.5"/>' for i in range(d))


def bar(d, k=0, w=300, h=60, write=False):
    """one bar in d equal parts, the first k shaded."""
    s = svg._svg(w + 8, h + 8, _bar(4, 4, d, k, w, h))
    return _wr(s) if write else s


def two_bars(top, bot, w=300, h=56, fs=30, labels=True, line=True, write=False):
    """two bars of the same length, one under the other (top = (d, k), bot = (d, k)), a stacked fraction on the left of
    each (None = no label) and a dashed line down from the end of the shaded part of the top bar."""
    lw = (_fw(1, 4, fs) + 16) if labels else 0
    x0, gap = 6 + lw, 26
    body = ""
    for r, (d, k, lab) in enumerate((top, bot)):
        y = 6 + r * (h + gap)
        body += _bar(x0, y, d, k, w, h)
        if labels and lab:
            body += _frac(6 + lw / 2 - 4, y + h / 2, lab[0], lab[1], fs)
    if line:
        xe = x0 + w * top[1] / top[0]
        body += f'<line x1="{xe:.1f}" y1="2" x2="{xe:.1f}" y2="{6 + 2*h + gap + 4}" stroke="{RED}" stroke-width="2.5" stroke-dasharray="6 4"/>'
    s = svg._svg(round(x0 + w + 8), 12 + 2 * h + gap, body)
    return _wr(s) if write else s


def _pie(cx, cy, r, d, k, rot=0):
    out = ""
    for i in range(d):
        a0 = -math.pi / 2 + rot + 2 * math.pi * i / d
        a1 = a0 + 2 * math.pi / d
        if i < k:
            x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
            x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
            big = 1 if (a1 - a0) > math.pi else 0
            out += f'<path d="M {cx} {cy} L {x0:.1f} {y0:.1f} A {r} {r} 0 {big} 1 {x1:.1f} {y1:.1f} Z" fill="{SH}"/>'
    for i in range(d):
        a = -math.pi / 2 + rot + 2 * math.pi * i / d
        out += f'<line x1="{cx}" y1="{cy}" x2="{cx + r*math.cos(a):.1f}" y2="{cy + r*math.sin(a):.1f}" stroke="{INK}" stroke-width="2.5"/>'
    out += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="3"/>'
    return out


def pie(d, k=0, r=60, write=False):
    s = svg._svg(2 * r + 12, 2 * r + 12, _pie(r + 6, r + 6, r, d, k))
    return _wr(s) if write else s


def two_pies(a, b, r=58, gap=60, fs=30, write=False):
    """two circles side by side: a = (d, k, label), b = (d, k, label); label (n, d) under each or None."""
    lab_h = fs * 2.6
    body = ""
    for i, (d, k, lab) in enumerate((a, b)):
        cx = 6 + r + i * (2 * r + gap)
        body += _pie(cx, r + 6, r, d, k)
        if lab:
            body += _frac(cx, 2 * r + 12 + fs * 1.15, lab[0], lab[1], fs)
    s = svg._svg(12 + 4 * r + gap, round(2 * r + 12 + (lab_h if (a[2] or b[2]) else 0)), body)
    return _wr(s) if write else s


def diag_square(k=2, s=150, write=False):
    """a square cut by both diagonals into 4 equal triangles; k of them shaded (top, then right ...)."""
    o, c = 6, 6 + s / 2
    P = [(o, o), (o + s, o), (o + s, o + s), (o, o + s)]
    body = ""
    for i in range(4):
        (x1, y1), (x2, y2) = P[i], P[(i + 1) % 4]
        fill = SH if i in ((0, 2) if k == 2 else range(k)) else "white"
        body += f'<polygon points="{x1},{y1} {x2},{y2} {c},{c}" fill="{fill}" stroke="{INK}" stroke-width="2.5"/>'
    out = svg._svg(s + 12, s + 12, body)
    return _wr(out) if write else out


def letter_row(pics, gap=36, fs=30):
    """pictures in a row, each with a big letter A, B, C ... under it (students circle the right ones)."""
    import re
    dims = []
    for p in pics:
        m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', p)
        dims.append((float(m.group(1)), float(m.group(2))))
    H = max(h for _, h in dims)
    x, body = 4, ""
    for i, (p, (w, h)) in enumerate(zip(pics, dims)):
        inner = re.sub(r'^<svg[^>]*>', '', p)[:-6]
        body += f'<g transform="translate({x:.1f} {(H - h) / 2:.1f})">{inner}</g>'
        body += f'<text x="{x + w/2:.1f}" y="{H + fs + 8:.1f}" font-family="{F}" font-size="{fs}" font-weight="700" text-anchor="middle">{"ABCD"[i]}</text>'
        x += w + gap
    return _wr(svg._svg(round(x - gap + 4), round(H + fs + 16), body))


def groups(g, each, ring=0, r=13, per_row=None, color=RED, pad=10, gap=18, gcols=None, empty=False):
    """g equal groups of counters, each group in its own box; the first `ring` groups get an orange ring.
    empty=True: the boxes only (room for `each` counters), to share counters into."""
    per_row = per_row or min(each, 3 if each in (3, 6, 9) else (2 if each in (2, 4) else 5))
    rows = math.ceil(each / per_row)
    sp = 2 * r + 8
    bw, bh = per_row * sp + 2 * pad - 8, rows * sp + 2 * pad - 8
    body = ""
    gcols = gcols or g
    grows = math.ceil(g / gcols)
    for gi in range(g):
        x = 6 + (gi % gcols) * (bw + gap)
        y = 6 + (gi // gcols) * (bh + gap)
        body += f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="12" fill="#f6f6f6" stroke="#999" stroke-width="2"/>'
        if gi < ring:
            body += f'<rect x="{x-4}" y="{y-4}" width="{bw+8}" height="{bh+8}" rx="15" fill="none" stroke="{RING}" stroke-width="4"/>'
        for j in range(0 if empty else each):
            cx = x + pad + r + (j % per_row) * sp
            cy = y + pad + r + (j // per_row) * sp
            body += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" stroke="{INK}" stroke-width="1.6"/>'
    return svg._svg(12 + gcols * bw + (gcols - 1) * gap, 12 + grows * bh + (grows - 1) * gap, body)


def to_share(g, each, r=13, per_row=None, gcols=None, color=RED):
    """g * each loose counters on top, then g empty boxes to share them into (the picture does not give the answer)."""
    n = g * each
    return stack(svg.dots(n, per_row=min(n, 10), r=r, gap=2 * r + 8), groups(g, each, r=r, per_row=per_row, gcols=gcols, color=color, empty=True))


def stack(*pics, gap=14):
    """svgs one under another, centered (one flat svg)."""
    import re
    dims = []
    for p in pics:
        m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', p)
        dims.append((float(m.group(1)), float(m.group(2))))
    W = max(w for w, _ in dims)
    y, body = 0, ""
    for p, (w, h) in zip(pics, dims):
        inner = re.sub(r'^<svg[^>]*>', '', p)[:-6]
        body += f'<g transform="translate({(W - w)/2:.1f} {y:.1f})">{inner}</g>'
        y += h + gap
    out = svg._svg(round(W), round(y - gap), body)
    return _wr(out) if any('data-write' in p[:80] for p in pics) else out


def label(pic, text, fs=22):
    """a picture with a short caption under it."""
    import re
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', pic)
    w, h = float(m.group(1)), float(m.group(2))
    inner = re.sub(r'^<svg[^>]*>', '', pic)[:-6]
    body = inner + f'<text x="{w/2:.1f}" y="{h + fs + 4:.1f}" font-family="{F}" font-size="{fs}" font-weight="700" text-anchor="middle">{text}</text>'
    return svg._svg(round(w), round(h + fs + 10), body)


def eq(text):
    """one sentence line; short lines keep together (no wrap inside "1/2 of 12 =")."""
    if len(text) < 30: text = text.replace(" ", "&nbsp;")
    return f'<p class="frame">{text.replace("{B}", BOX).replace("{S}", SBOX)}</p>'


def vis(s):
    return f'<div class="vis">{s}</div>'


FB = lambda den, shaded, bars=1: {"k": "fractionbar", "den": den, "shaded": shaded, "bars": bars}
FL = lambda marks=(): {"k": "fractionlines", "dens": [2, 4], "marks": list(marks)}
EG = lambda g, e, **k: dict({"k": "equalgroups", "groups": g, "each": e}, **k)
SAME = "1/2 is equivalent to 2/4. They are the same amount."

L = dict(
    id="G1_Recognise_the_equivalence_of_a_half_and_two_quarters", warm_h=30, check_h=48,
    tools=["fractionbar", "fractionlines", "equalgroups", "counters"],
    grade="Grade 1",
    title="Recognize the equivalence of a half and two quarters",
    slug="g1-recognise-the-equivalence-of-a-half-and-two-quarters",  # site title "Recognise ..."; US spelling on the page
    ican="I can show that 1 half and 2 quarters are the same amount.",
    ccss="1.G.A.3, 3.NF.A.3.B",
    wrm="WRM Year 2 · Summer Block 1 · Step 12",
    prereq=[
        dict(q=f'Circle the shaded fraction.<div class="vis">{pie(2, 1, r=34)}</div>{choices(["1/2", "1/4"])}', a="1/2", slide="Circle the shaded fraction: 1/2 or 1/4."),
        dict(q=f'Circle the shaded fraction.<div class="vis">{bar(4, 1, w=200, h=40)}</div>{choices(["1/2", "1/4"])}', a="1/4", slide="Circle the shaded fraction: 1/2 or 1/4."),
        dict(q=f'Count the parts.<div class="vis">{bar(4, 2, w=200, h=40)}</div><p class="frame">{SBOX} parts</p><p class="frame">{SBOX} shaded</p>', a="4 equal parts, 2 parts shaded",
             slide="How many equal parts? How many parts are shaded?"),
    ],
    intro=dict(
        vocab=[("half", "1 of 2 equal parts"), ("quarter", "1 of 4 equal parts"), ("equivalent", "the same amount")],
        svg=two_bars((2, 1, (1, 2)), (4, 2, (2, 4)), w=340, h=58),
        rule="Same whole. Cut it into 2 equal parts or 4 equal parts. 1 half and 2 quarters cover the same amount.",
        stem="1/2 is equivalent to 2/4. They are the same amount.",
    ),
    ido=[
        dict(prompt="Compare the 2 bars. The bars are the same length.",
             svg=two_bars((2, 1, (1, 2)), (4, 2, (2, 4)), w=300, h=50),
             work=eq("1 half = {B} quarters"), a="2 quarters cover the same amount as 1 half. 1/2 = 2/4.",
             notes="DO: Run a finger along the red line. SAY: 'Same bar. 1 half is shaded. 2 quarters are shaded. They stop at the same place.'"),
        dict(prompt="Color 2/4 of the circle.", svg=two_pies((2, 1, (1, 2)), (4, 0, (2, 4)), r=62, write=True),
             work=choices(["same amount", "not the same"]), a="Color 2 of the 4 parts. Same amount as 1/2.",
             notes="THINK ALOUD: '4 equal parts. 2 quarters: I color 2 parts.' Put the circles side by side: 'Same amount as the half.'"),
        dict(prompt="Find 1/2 of 8. Find 2/4 of 8.",
             svg=stack(label(groups(2, 4, ring=1, r=14), "8 in 2 equal groups"), label(groups(4, 2, ring=2, r=14), "8 in 4 equal groups")),
             work=eq("1/2 of 8 = {B}&nbsp;&nbsp;&nbsp; 2/4 of 8 = {B}"), a="1/2 of 8 = 4 and 2/4 of 8 = 4. Same answer.",
             notes="DO: Share 8 counters into 2 groups: take 1 group, 4. Share 8 into 4 groups: take 2 groups, 2 and 2 is 4. SAY: 'Same answer.'"),
    ],
    wedo=[
        dict(prompt="Compare the 2 circles. Is the same amount shaded? Circle.", svg=two_pies((2, 1, None), (4, 2, None), r=62),
             work=choices(["Yes", "No"]), a="Yes. 1/2 and 2/4 cover the same amount.",
             notes="Partners: A points to the half, B points to the 2 quarters. ASK: 'Same amount? How do you know?'"),
        dict(prompt="2/4 of the square is shaded. Circle the fraction that is the same amount.", svg=diag_square(2, s=150),
             work=choices(["1/4", "1/2"]), a="1/2",
             notes="ASK: 'How many equal parts? How many shaded?' (4, 2). 'Which fraction is the same amount as 2/4?'"),
        dict(prompt="Find 2/4 of 16.", svg=to_share(4, 4, r=14, color=YEL),
             work=eq("2/4 of 16 = {B}"), a="8",
             notes="SAY: '16 in 4 equal groups. 2 quarters: take 2 groups.' Count: 4, 8. ASK: 'What is 1/2 of 16?' (8, the same)."),
        dict(prompt="Dana says: “2/4 is more than 1/2. It has more parts.” Is Dana right? Circle.",
             svg=two_bars((2, 1, (1, 2)), (4, 2, (2, 4)), w=300, h=50), work=choices(["Yes", "No"]),
             a="No. The parts are smaller. 2/4 and 1/2 cover the same amount.",
             notes="ASK: 'Are the quarter parts big or small?' Follow the red line: same amount."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the shapes that show 1/2 shaded.", wide=True,
             svg=letter_row([bar(2, 1, w=130, h=60), pie(4, 2, r=48), bar(4, 1, w=130, h=60), diag_square(2, s=100)]),
             a="A, B and D (B and D show 2/4, the same amount as 1/2)"),
        dict(stars=1, prompt="Color 2/4 of the bar.", svg=bar(4, 0, w=300, h=64, write=True), a="Color any 2 of the 4 parts."),
        dict(stars=1, prompt="1. Color 1/2 of the first circle. 2. Color 2/4 of the second circle.",
             svg=two_pies((2, 0, None), (4, 0, None), r=60, gap=40, write=True),
             work=choices(["same amount", "not the same"]), a="1 part and 2 parts colored: the same amount."),
        dict(stars=2, prompt="Find 1/2 of 12.", svg=to_share(2, 6, r=13), work=eq("{B}"), a="6"),
        dict(stars=2, prompt="Find 2/4 of 12.", svg=to_share(4, 3, r=15, per_row=3, gcols=2), work=eq("{B}"), a="6 (the same as 1/2 of 12)"),
        dict(stars=2, prompt="Complete. Use the bars.", svg=two_bars((2, 1, (1, 2)), (4, 2, None), w=300, h=52),
             work=eq('1/2 = <span class="sfrac fbox"><span class="fn">{B}</span><span class="fd">4</span></span>'), a="2"),
        dict(stars=3, prompt="Color 2/4 of the bar. This bar has 2 equal parts.", svg=bar(2, 0, w=220, h=100, write=True),
             a="Color 1 part (1 half). 2 quarters is the same amount as 1 half."),
        dict(stars=3, prompt="Find 2/4 of 8 dirhams.", svg=coins_svg([1, 1, 1, 1, 1, 1, 1, 1], grade="Grade 1"),
             work=eq("{B} dirhams"), a="4 dirhams"),
    ],
    exit=[
        dict(wide=True, prompt="1. Color 1/2 of the top bar. 2. Color 2/4 of the bottom bar.",
             svg=two_bars((2, 0, (1, 2)), (4, 0, (2, 4)), w=380, h=58, line=False, write=True),
             work=choices(["same amount", "not the same"]), a="Same amount: 1/2 is equivalent to 2/4."),
        dict(wide=True, prompt="Find 1/2 of 20. Find 2/4 of 20.", svg=to_share(4, 5, r=13, per_row=3, color=YEL),
             work=eq("1/2 of 20 = {B}&nbsp;&nbsp;&nbsp; 2/4 of 20 = {B}"), a="10 and 10: the same."),
    ],
)

# ---------- Guide D (Y2 Sum B1 Step 12), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 1 · Step 12 · Recognize the equivalence of a half and two-quarters"
L["guide_url"] = "https://drive.google.com/file/d/1ugv5ZINaEGLFgGqBp8_tz-4_orMlNFa0/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Cut the same whole into 2 or into 4 equal parts: 1 half and 2 quarters cover the same amount: “1/2 is equivalent to 2/4. They are the same amount.”</p>
<div class="dnm"><b>Do not miss:</b> the wholes must be the SAME size. 2/4 means 2 of the 4 equal parts, not “a quarter”. More parts does not mean more shaded: the quarter parts are smaller.</div>
<h4>Key model</h4><p>Two bars of the same length, one in halves and one in quarters, lined up with a red line; 2 paper strips folded and laid over each other.</p>
<h4>Avoid</h4><p>A “cancel” rule or the word “simplify”. Comparing shapes of different sizes.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add facts, tens and ones, money, subtract.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name 1/2 of a shape.</li><li>Name 1/4 of a shape.</li><li>Read 2/4 as 2 of 4 equal parts.</li></ul>
<div class="dnm"><b>Gate:</b> if 2/4 is read as “a quarter”, re-teach: “How many parts? How many shaded?” with folded paper first. Equivalence needs it.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>half</b> = 1 of 2 equal parts</li><li><b>quarter</b> = 1 of 4 equal parts</li><li><b>equivalent</b> = the same amount</li></ul>
<h4>Teacher words</h4><ul><li>“Is it the same whole? Same length?”</li><li>“How much is shaded here? And here? What do you notice?”</li><li>“1/2 of 8 is 4. 2/4 of 8 is 4. What do you notice?”</li></ul>
<h4>Routine</h4><p>Fold it, shade it, lay it over, say “the same”. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Two bars of the same length: shade 1/2 and 2/4, follow the red line.</li><li>Color 2/4 of a circle beside a half circle.</li><li>Amounts: 1/2 of 8 and 2/4 of 8 are both 4.</li></ol>
<h4>Watch for</h4><ul><li><b>“2/4 is bigger, it has more parts”:</b> “Lay the half over the 2 quarters. Do they match?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to the shaded half, B points to the 2 shaded quarters; both say “the same amount”.</p>
<h4>Watch for</h4><ul><li><b>2/4 of 16: takes 1 group only:</b> “2 quarters: take TWO of the 4 groups.”</li><li><b>Square in 4 triangles:</b> “Are the parts equal? Yes. 2 of 4 shaded.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips and counters on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: two equal bars or circles: 1/2 and 2/4 shade the same; say the stem. Leave the ★★★ problems (2/4 of a bar in halves, 2/4 of 8 dirhams) until shapes are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Color 1/2 and 2/4 of two equal bars: same amount. Shows: sees and says shape equivalence.</li><li>1/2 of 20 = 10 and 2/4 of 20 = 10. Shows: equivalence of amounts.</li></ul>
<h4>Show call</h4><p>Show a circle in 4 parts with 2 opposite parts shaded. “What fraction is shaded? What is it the same amount as?” (2/4; the same as 1/2.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“1/2 is equivalent to 2/4. They are the same amount.” “1/2 of ___ = ___. 2/4 of ___ = ___.”</p><h4>Support</h4><p>2 paper strips of the same length (fold one in 2, one in 4), counters and plates.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow cubes, base ten, play dirham coins and a number track.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: half, quarter, equivalent.",
    point="Same whole: 1 half and 2 quarters cover the same amount, because 2 quarters fill the space of 1 half.",
    ell="Pre-teach 3 words: half, quarter, equivalent. Gesture “the same” with two flat hands level.",
    student="“1/2 is equivalent to 2/4. They are the same amount.” Rehearse: choral, partner, on your own.",
    tier2="Fold 2 paper strips of the same length: one in 2, one in 4. Lay the half over the 2 quarters before any words.",
    watch="Students who count parts, not space. Response: “Look at how much is shaded, not how many parts.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we name the shaded part of a circle.",
        steps=["Count the equal parts: 2.", "Count the shaded parts: 1.", "Circle 1/2."],
        tools=[{"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1}],
        point="Name 1 half.", say="“Is 1/2 shaded? How do you know?”", ell="Frame: “2 equal parts. 1 is shaded. It is 1/2.”",
        tier2="Fold a paper circle in 2. Shade 1 part.", watch="Circling 1/4. Response: “How many equal parts? 2. So halves.”",
        stuck="Gate: fold paper in 2 and in 4 before the lesson."),
    _gd(intro="In this problem we name the shaded part of a bar.",
        steps=["Count the equal parts: 4.", "Count the shaded parts: 1.", "Circle 1/4."],
        tools=[FB(4, 1)],
        point="Name 1 quarter.", say="“4 equal parts. 1 is shaded.”", ell="Frame: “4 equal parts. 1 is shaded. It is 1/4.”",
        tier2="Fold a paper strip in 4.", watch="Circling 1/2. Response: “Count the parts: 4. That is quarters.”"),
    _gd(intro="In this problem we count the equal parts and the shaded parts.",
        steps=["Count all the equal parts: 4.", "Count the shaded parts: 2.", "Write 4 and 2."],
        tools=[FB(4, 2)],
        point="2/4 means 2 of the 4 equal parts.", say="“How many parts? How many shaded?”", ell="Frame: “___ equal parts. ___ parts shaded.”",
        tier2="Touch each part as you count.", watch="Writing 2 parts and 2 shaded. Response: “Count all the parts, then only the shaded ones.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we compare 1/2 and 2/4 of the same bar.",
        steps=["Check: the bars are the same length.", "Top: 1 of 2 parts is shaded.", "Bottom: 2 of 4 parts are shaded.", "Follow the red line: same place."],
        tools=[FB(2, 1), FB(4, 2), FL(["1/2", "2/4"])],
        point="Same whole: 2 quarters cover the same amount as 1 half, because 2 quarters fill the half.",
        say="“How much is shaded here? And here? What do you notice?”", student="“1/2 is equivalent to 2/4. They are the same amount.”",
        ell="Point to “half”, then to “2 quarters”. Gesture “the same” with flat hands.",
        tier2="Lay a folded half strip over the 2 shaded quarters: they match.",
        watch="“2/4 is more, it has more parts.” Response: “The quarter parts are smaller. Follow the red line.”"),
    _gd(intro="In this problem we color 2/4 of a circle.",
        steps=["Count the equal parts: 4.", "2/4: color 2 parts.", "Compare with the half circle.", "Circle “same amount”."],
        tools=[FB(4, 2), FB(2, 1)],
        point="2/4 is 2 of the 4 equal parts; it fills the same space as 1/2.", say="“2 quarters: color 2 parts.”",
        student="“I colored 2 quarters. It is the same amount as 1 half.”",
        ell="Frame: “I colored ___ parts.” Read the choices aloud.", tier2="Fold a paper circle in 4 and color 2 parts next to each other.",
        watch="Coloring 1 part. Response: “2/4: the 2 tells how many to color.”"),
    _gd(intro="In this problem we find 1/2 of 8 and 2/4 of 8.",
        steps=["Share 8 into 2 equal groups: 4 each.", "1/2 of 8: take 1 group, 4.", "Share 8 into 4 equal groups: 2 each.", "2/4 of 8: take 2 groups, 2 and 2 is 4."],
        tools=[EG(2, 4), EG(4, 2), {"k": "counters", "n": 8}],
        point="1/2 of 8 = 4 and 2/4 of 8 = 4: the same amount, because 2 quarter groups make 1 half group.",
        say="“1/2 of 8 is 4. 2/4 of 8 is 4. What do you notice?”", student="“1/2 of 8 and 2/4 of 8 are both 4. They are the same.”",
        ell="Teach “share” with a sharing gesture. Frame: “1/2 of 8 = ___.”", tier2="Share 8 real counters onto 2 plates, then onto 4 plates.",
        watch="2/4 of 8: takes 1 group (2). Response: “2 quarters: take TWO of the 4 groups.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we check if the 2 circles have the same amount shaded.",
        steps=["Same circles: same size.", "Left: 1 of 2 parts shaded.", "Right: 2 of 4 parts shaded.", "Circle “Yes”."],
        tools=[FB(2, 1), FB(4, 2)],
        point="1/2 and 2/4 of the same circle cover the same amount.", say="“Same amount? How do you know?”",
        student="“Yes. 1/2 is equivalent to 2/4.”", ell="Frame: “It is the same amount.”",
        tier2="Cut out a paper half and lay it on the 2 quarters.", watch="Circling No. Response: “Put your hand over the half. Does it cover the 2 quarters?”"),
    _gd(intro="In this problem we find the fraction that is the same as 2/4.",
        steps=["Count the equal parts: 4 triangles.", "Count the shaded parts: 2.", "2/4 is the same amount as 1/2.", "Circle 1/2."],
        tools=[FB(4, 2), FL(["2/4"])],
        point="A square cut on both diagonals has 4 equal parts; 2 shaded is 2/4, the same as 1/2.",
        say="“How many equal parts? What is 2/4 the same as?”", student="“2/4 is the same amount as 1/2.”",
        ell="Point to each triangle as you count.", tier2="Cut a paper square on both diagonals; put 2 triangles together to make half.",
        watch="Circling 1/4 (counting 1 shaded part). Response: “2 parts are shaded: 2 quarters.”"),
    _gd(intro="In this problem we find 2/4 of 16.",
        steps=["16 is in 4 equal groups.", "Each group has 4.", "2/4: take 2 groups.", "Count: 4, 8."],
        tools=[EG(4, 4), {"k": "counters", "n": 16}],
        point="2/4 of 16 is 2 of 4 equal groups: 8, the same as 1/2 of 16.", say="“How many groups do we take for 2/4?”",
        student="“2/4 of 16 = 8.”", ell="Frame: “2/4 of 16 = ___.”", tier2="Share 16 counters onto 4 plates; push 2 plates together.",
        watch="Writing 4 (one group). Response: “2 quarters: TWO groups.”", stuck="Ask: “What is 1/2 of 16?” Then compare."),
    _gd(intro="In this problem we decide if Dana is right.",
        steps=["Look at the 2 bars: same length.", "2/4 has more parts.", "The parts are smaller.", "Same amount: circle “No”."],
        tools=[FB(2, 1), FB(4, 2), FL(["1/2", "2/4"])],
        point="More parts does not mean more: quarter parts are smaller, so 2/4 = 1/2.", say="“Is Dana right? How do you know?”",
        student="“No. 2/4 and 1/2 are the same amount.”", ell="Frame: “Dana is wrong. They are the same amount.”",
        tier2="Lay the half strip over 2 quarters.", watch="Agreeing with Dana. Response: “Follow the red line. Is one longer?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the shapes that show 1/2.",
        steps=["Look at each shape.", "Count the equal parts and the shaded parts.", "1 of 2 or 2 of 4: circle it.", "1 of 4 is not 1/2."],
        tools=[FB(2, 1), FB(4, 2), FB(4, 1)],
        point="1/2 can look like 1 of 2 parts or 2 of 4 parts.", ell="Frame: “It shows 1/2. It is 2 quarters.”",
        tier2="Give paper copies to fold and check.", tell="“Look at how much is shaded. 2 quarters is a half too.”",
        watch="Circling only A. Response: “Does B have half shaded? Count: 2 of 4.”"),
    _gd(intro="In this problem we color 2/4 of a bar.",
        steps=["Count the equal parts: 4.", "The 2 tells how many to color.", "Color 2 parts."],
        tools=[FB(4, 2)],
        point="2/4 = 2 of the 4 equal parts.", ell="Frame: “I colored 2 parts.”", tier2="Touch and count 1, 2, then color.",
        tell="“Color 2 parts, not 4.”", watch="Coloring 4 parts. Response: “The top number tells how many to color.”"),
    _gd(intro="In this problem we color 1/2 and 2/4 of 2 circles.",
        steps=["First circle: 2 parts. Color 1.", "Second circle: 4 parts. Color 2.", "Compare the colored amount.", "Circle “same amount”."],
        tools=[FB(2, 1), FB(4, 2)],
        point="1/2 and 2/4 of circles the same size cover the same amount.", ell="Frame: “It is the same amount.”",
        tier2="Color 2 quarters next to each other so they make a half.", tell="“Do step 1, then step 2.”",
        watch="Coloring 1 quarter for 2/4. Response: “2/4: color 2 parts.”"),
    _gd(intro="In this problem we find 1/2 of 12.",
        steps=["12 is in 2 equal groups.", "1/2: take 1 group.", "Count it: 6."],
        tools=[EG(2, 6), {"k": "counters", "n": 12}],
        point="★★ 1/2 of 12 is 1 of 2 equal groups, so share 12 into 2 groups: 6 in each.", ell="Frame: “1/2 of 12 = ___.”", tier2="Share 12 counters onto 2 plates.",
        tell="“Count only 1 group.”", watch="Writing 12 or 2. Response: “How many in 1 group?”"),
    _gd(intro="In this problem we find 2/4 of 12.",
        steps=["12 is in 4 equal groups of 3.", "2/4: take 2 groups.", "Count: 3, 6.", "Check: same as 1/2 of 12."],
        tools=[EG(4, 3), {"k": "counters", "n": 12}],
        point="★★ 2/4 of 12 = 6, the same as 1/2 of 12, because 2 quarter groups make 1 half.", ell="Frame: “2/4 of 12 = ___.”",
        tier2="Share 12 counters onto 4 plates.", tell="“2/4: take 2 groups. Is it the same as 1/2 of 12?”",
        watch="Writing 3 (one group). Response: “2 quarters: TWO groups.”"),
    _gd(intro="In this problem we write how many quarters make 1 half.",
        steps=["Top bar: 1/2 shaded.", "Bottom bar: count the shaded quarters.", "Write 2."],
        tools=[FB(2, 1), FB(4, 2), FL(["1/2", "2/4"])],
        point="★★ 1/2 = 2/4: 2 quarters fill 1 half.", ell="Read “=” as “is the same as”.", tier2="Lay a half strip over the quarter strip.",
        tell="“Count the shaded quarters.”", watch="Writing 1. Response: “Count the shaded parts on the bottom bar.”"),
    _gd(intro="In this problem we color 2/4 of a bar that has only 2 parts.",
        steps=["The bar has 2 equal parts: halves.", "2/4 is the same amount as 1/2.", "Color 1 part."],
        tools=[FB(2, 1), FB(4, 2)],
        point="★★★ 2/4 = 1/2, so color 1 half. Or split each half into 2 to see 4 quarters.", ell="Frame: “2/4 is the same as 1/2.”",
        tier2="Draw a line in each half to make 4 parts, then color 2.", tell="“Can you make 4 parts? Draw a line in each half.”",
        watch="Coloring the whole bar (2 parts). Response: “2/4 is half. How much is half?”", reveals="Uses equivalence, not only counting. Skip if overloaded."),
    _gd(intro="In this problem we find 2/4 of 8 dirhams.",
        steps=["8 dirhams in 4 equal groups of 2.", "2/4: take 2 groups.", "2 + 2 = 4.", "Write 4 dirhams."],
        tools=[EG(4, 2), {"k": "coins", "coins": [1, 1, 1, 1, 1, 1, 1, 1]}],
        point="★★★ 2/4 of 8 = 4, the same as 1/2 of 8.", ell="Frame: “2/4 of 8 dirhams = ___ dirhams.”",
        tier2="Use 8 play 1 dh coins on 4 plates.", tell="“Take 2 groups.”",
        watch="Writing 2 dirhams. Response: “2 quarters: two groups.”", reveals="Finds 2/4 of an amount. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we color 1/2 and 2/4 of 2 bars.",
        steps=["Top bar: color 1 of 2 parts.", "Bottom bar: color 2 of 4 parts.", "Compare: circle “same amount”."],
        tools=[FB(2, 1), FB(4, 2)],
        point="The same whole cut into 2 or 4 equal parts: 1 half covers the same amount as 2 quarters, so 1/2 = 2/4.", reveals="Same amount colored. Students who color 1 quarter need the strips again.",
        ell="Read aloud.", tier2="Read aloud; allow paper strips.", watch="Coloring 1 part of the bottom bar. Note it for tomorrow."),
    _gd(intro="In this problem we find 1/2 of 20 and 2/4 of 20.",
        steps=["20 in 4 equal groups of 5.", "1/2 of 20: 2 groups, 10.", "2/4 of 20: 2 groups, 10.", "Same answer."],
        tools=[EG(4, 5), {"k": "counters", "n": 20}],
        point="1/2 of 20 is 10 and 2/4 of 20 is 10, so 1/2 and 2/4 of the same amount are equal.", reveals="10 and 10. Students who write 5 for 2/4 took only 1 group.",
        ell="Read aloud.", tier2="Allow counters.", watch="Writing 5 for 2/4 of 20. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 boxes, boxes 1-2 easier, 3-4 harder. Never today's skill.
L["warm4"] = [
    dict(q='<p class="big">8 + 7 =</p>', a="15", slide="8 + 7 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'Count the tens and ones. Write the number.<div class="vis">{svg.base10(3, 7)}</div><p class="frame">{BOX}</p>', a="37 (3 tens 7 ones)",
         slide="Count the tens and ones. Write the number. ___", strand="Place value", when="last month", calc=False),
    dict(q=f'Count the money.<div class="vis">{coins_svg([10, 10, 5, 1], grade="Grade 1")}</div><p class="frame">{BOX} dirhams</p>', a="26 dirhams",
         slide="Count the money: 10 dh, 10 dh, 5 dh, 1 dh. ___ dirhams", strand="Money", when="last term", calc=False),
    dict(q='<p class="big">15 − 8 =</p>', a="7", slide="15 − 8 = ___", strand="Subtract", when="last week", calc=True),
]
L["warm"] = [dict(low=w, high=w) for w in L["warm4"]]
L["warm_domains"] = [w["strand"] for w in L["warm4"]]
L["student_intro"] = "In this lesson we will see that 1 half and 2 quarters are the same amount."


# ---- 27 Nov (content gaps): Visual / concrete support on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, PV, EQG, CNT, FB, COINS  # noqa: E402
_FL = {"k": "fractionlines", "dens": [2, 4], "marks": ["1/2", "2/4"]}
_SAME = S(["Fold one paper strip in half. Color 1 part.", "Fold a same-size strip into 4. Color 2 parts.", "Lay them side by side: the same length is colored."],
          ["Draw 2 bars the same length: halves and quarters.", "Shade 1 half and 2 quarters. Draw a line down: they end at the same place."],
          "“1 half and 2 quarters are the same amount.”", [FB(2, 1, 1), FB(4, 2, 1), _FL])


def _of(n, say=None):
    return S([f"Count out {n} counters.", f"Share them onto 2 plates: {n // 2} each. That is 1 half.", f"Share {n} into 4 cups: {n // 4} each. 2 cups: {n // 2}."],
             [f"Draw 2 bars of {n}: one in halves, one in quarters.", f"1 half: {n // 2}. 2 quarters: {n // 4} + {n // 4} = {n // 2}."],
             say or f"“1 half of {n} and 2 quarters of {n} are both {n // 2}.”", [EQG(2, n // 2, total=n), EQG(4, n // 4, total=n)])


add_support(L, {
    "prereq": [
        S(["Fold a paper strip in half. Color 1 part.", "2 equal parts, 1 colored: 1 half."], ["Count the equal parts: 2."], "“2 equal parts: halves.”", [FB(2, 1, 1)]),
        S(["Fold a paper strip into 4. Color 1 part.", "4 equal parts, 1 colored: 1 quarter."], ["Count the equal parts: 4."], "“4 equal parts: quarters.”", [FB(4, 1, 1)]),
        S(["Fold a strip into 4. Color 2 parts.", "Count: 4 parts, 2 colored."], ["Number the parts 1 to 4.", "Count the shaded ones."], "“4 equal parts. 2 are shaded.”", [FB(4, 2, 1)]),
    ],
    "ido": [
        _SAME,
        S(["Cut a paper circle into 4 equal parts.", "Color 2 parts.", "Lay a half circle on top: it covers the same."], ["Draw a circle in 4 parts.", "Shade 2 next to each other: half the circle."],
          "“2 quarters cover 1 half.”", [{"k": "fractioncircles", "den": 4, "shaded": 2}, FB(4, 2, 1), FB(2, 1, 1)]),
        _of(8),
    ],
    "wedo": [
        S(["Cut 2 same-size paper circles: one in halves, one in quarters.", "Color 1 half and 2 quarters.", "Lay them on top of each other: the same."], ["Draw both circles.", "Shade 1 half and 2 quarters."],
          "“Same amount shaded: yes.”", [{"k": "fractioncircles", "den": 2, "shaded": 1}, {"k": "fractioncircles", "den": 4, "shaded": 2}, _FL]),
        S(["Fold a paper square into 4. Color 2 parts.", "Fold another square in half. Color 1 part.", "They match."], ["Draw the square in quarters.", "2 quarters is the same as 1 half."],
          "“2 quarters is the same amount as 1 half.”", [FB(4, 2, 1), FB(2, 1, 1), _FL]),
        S(["Count out 16 counters.", "Share them into 4 cups: 4 each.", "Pour 2 cups together: 8."], ["Draw a bar of 16 in 4 parts.", "Write 4 in each. Shade 2: 8."],
          "“1 quarter of 16 is 4. 2 quarters is 8.”", [EQG(4, 4, total=16), CNT(16)]),
        _SAME,
    ],
    "youdo": [
        S(["Cut out paper copies of the shapes.", "Fold each one in half. Is half of it colored?"], ["Look at each shape.", "1 half or 2 quarters shaded? Circle it."],
          "“1 half and 2 quarters are the same amount.”", [FB(2, 1, 1), FB(4, 2, 1)]),
        S(["Fold a paper strip into 4.", "Color 2 parts."], ["Shade any 2 of the 4 parts."], "“2 of 4 equal parts: 2 quarters.”", [FB(4, 2, 1)]),
        S(["Cut 2 same-size paper circles: halves and quarters.", "Color 1 half. Color 2 quarters.", "Lay them on top: the same."], ["Shade 1 half and 2 quarters.", "Compare: the same amount."],
          "“Same amount.”", [{"k": "fractioncircles", "den": 2, "shaded": 1}, {"k": "fractioncircles", "den": 4, "shaded": 2}]),
        S(["Count out 12 counters.", "Share them onto 2 plates: 6 each."], ["Draw 2 circles.", "Deal 12 dots: 6 each."], "“1 half of 12 is 6.”", [EQG(2, 6, total=12), CNT(12)]),
        S(["Count out 12 counters.", "Share them into 4 cups: 3 each.", "Pour 2 cups together: 6."], ["Draw a bar of 12 in 4 parts.", "Write 3 in each. Shade 2: 6."],
          "“2 quarters of 12 is 6. The same as 1 half.”", [EQG(4, 3, total=12), CNT(12)]),
        _SAME,
        S(["Fold a strip in half: 2 equal parts.", "Fold it again: now 4 parts.", "2 quarters is 1 of the halves: color 1 half."], ["Draw the bar in 2 parts.", "Draw a dashed line in each half: quarters."],
          "“2 quarters fill 1 half.”", [FB(2, 1, 1), FB(4, 2, 1)]),
        S(["Put out 8 coins of 1 dh.", "Share them into 4 cups: 2 each.", "Pour 2 cups together: 4 dirhams."], ["Draw a bar of 8 in 4 parts.", "Write 2 in each. Shade 2: 4."],
          "“2 quarters of 8 is 4.”", [EQG(4, 2, total=8), COINS([1] * 8)]),
    ],
    "exit": [
        _SAME,
        _of(20),
    ],
})

warm_guides(L, [
    W("In this box we add 8 and 7.", ["Show 8 on a ten frame.", "Move 2 from the 7 to fill it.", "10 and 5 is 15."], "Make 10 first: 7 is 2 and 5.",
      "Frame: “8 + 7 = ___.”", "Use two ten frames.", "Writing 14 or 16. Response: “Fill the frame. How many are left?”", [TF(8, 7)],
      S(["Put 8 and 7 counters on two ten frames.", "Move 2 to fill the first frame.", "10 and 5 is 15."], ["Draw a number line 0 to 20.", "Jump 2 to 10, then 5 more."],
        "“Make 10. 10 and 5 is 15.”", [TF(8, 7), NL(0, 20, [8, 10, "+2"], [10, 15, "+5"])])),
    W("In this box we count tens and ones.", ["Count the rods in 10s: 10, 20, 30.", "Count on the cubes: 31 to 37.", "Write 37."], "3 tens and 7 ones is 37.",
      "Frame: “3 tens and 7 ones is ___.”", "Build it with rods and cubes.", "Writing 73 or 10. Response: “Count the rods in 10s.”", [BUN(37), PV(37)],
      S(["Build 3 rods and 7 cubes.", "Count in 10s, then on: 37."], ["Write 3 under T and 7 under O."], "“3 tens and 7 ones is 37.”", [BUN(37), PV(37)])),
    W("In this box we count money.", ["Start with the biggest coin: 10.", "Count on: 20, 25.", "Then 26."], "Start with the biggest coin. Count on.",
      "Frame: “It is ___ dirhams.”", "Use play coins.", "Writing 4 (counting coins). Response: “Count the value on each coin.”", [COINS([10, 10, 5, 1]), NL(0, 30, [10, 20, "+10"], [20, 25, "+5"], [25, 26, "+1"])],
      S(["Put out play coins: 10, 10, 5, 1.", "Count on: 10, 20, 25, 26."], ["Draw the coins with their values.", "Count on from 10."], "“Biggest coin first. Count on.”", [COINS([10, 10, 5, 1])])),
    W("In this box we take 8 from 15.", ["Show 15: a full ten frame and 5.", "Take away 5 to get to 10.", "Take away 3 more: 7."], "15 − 8: take 5 to get to 10, then 3 more.",
      "Frame: “15 − 8 = ___.”", "Use two ten frames.", "Writing 23 (added). Response: “Take away means fewer.”", [TF(10, 5), NL(0, 20, [15, 10, "−5"], [10, 7, "−3"])],
      S(["Put 15 counters on two ten frames.", "Take 5 off the small frame, then 3 off the full one.", "Count: 7."], ["Draw a number line 0 to 20.", "Jump back 5 to 10, then 3 to 7."],
        "“8 is 5 and 3. Back to 10, then 3 more.”", [TF(10, 5), NL(0, 20, [15, 10, "−5"], [10, 7, "−3"])])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Equivalent fractions (1 half = 2 quarters) are Grade 3 (3.NF.A.3b)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 7 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 8, 'frames': 2, 'count2': 7}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[36, 37, 38], answer=37, correct_when='Shows 37 (the number cards): 37 (3 tens 7 ones)', tool={'k': 'bundles', 'tens': 3, 'ones': 7}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['25 dh', '26 dh', '27 dh'], answer='26 dh', correct_when='Points to or taps 26 dh: 26 dirhams', tool={'k': 'coins', 'coins': [10, 10, 5, 1]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 15 − 8 on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 5}),
    ],
    "prereq": [
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 half', '1 third', '1 quarter'], answer='1 half', correct_when='Points to or taps 1 half: a half', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1, 'bars': 1}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='1 quarter', correct_when='Points to or taps 1 quarter: a quarter', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1, 'bars': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 equal parts, 2 parts shaded', tool={'k': 'fractionbar', 'den': 4, 'shaded': 2, 'bars': 1}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 quarters cover the same amount as 1 half. a half = two quarters.', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1, 'bars': 1}),
        dict(mode='build', prompt='Use fraction strips to show two quarters of the circle.', correct_when='Builds it: Color 2 of the 4 parts. Same amount as a half.', tool={'k': 'fractionbar', 'den': 4, 'shaded': 2, 'bars': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'a half of 8 = ___ two quarters of 8 = ...', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': 'a half of 8 = 4 two quarters of 8 = ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says a half of 8 = 4 and two quarters of 8 = 4. Same answer. (or holds up the cards): a half of 8 = 4 and two quarters of 8 = 4. Same ...', tool={'k': 'equalgroups', 'groups': 2, 'each': 4}),
    ],
    "wedo": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is the same amount shaded?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. a half and two quarters cover the same amount.', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1, 'bars': 1}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 half', '1 third', '1 quarter'], answer='1 half', correct_when='Points to or taps 1 half: a half', tool={'k': 'fractionbar', 'den': 4, 'shaded': 2, 'bars': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'equalgroups', 'groups': 4, 'each': 4}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Dana right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. The parts are smaller. two quarters and a half cover the same amount.', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1, 'bars': 1}),
    ],
    "youdo": [
        dict(mode='tap', card='word', prompt='Point to the shapes that show a half shaded.', choices=['A', 'B', 'C', 'D'], answers=['A', 'B', 'D'], correct_when='Points to A, B and D (B and D show two quarters, the same amount as a half)', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1, 'bars': 1}),
        dict(mode='build', prompt='Use fraction strips to show two quarters of the bar.', correct_when='Builds it: Color any 2 of the 4 parts.', tool={'k': 'fractionbar', 'den': 4, 'shaded': 2, 'bars': 1}),
        dict(mode='build', prompt='Follow the steps with fraction strips.', correct_when='Builds it: 1 part and 2 parts colored: the same amount.', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1, 'bars': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'equalgroups', 'groups': 2, 'each': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 (the same as a half of 12)', tool={'k': 'equalgroups', 'groups': 4, 'each': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1, 'bars': 1}),
        dict(mode='build', prompt='Use fraction strips to show two quarters of the bar.', correct_when='Builds it: Color 1 part (1 half). 2 quarters is the same amount as 1 half.', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1, 'bars': 1}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['3 dh', '4 dh', '5 dh'], answer='4 dh', correct_when='Points to or taps 4 dh: 4 dirhams', tool={'k': 'equalgroups', 'groups': 4, 'each': 2}),
    ],
    "exit": [
        dict(mode='build', prompt='Follow the steps with fraction strips.', correct_when='Builds it: Same amount: a half is equivalent to two quarters.', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1, 'bars': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'a half of 20 = ___ two quarters of 20 = ...', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': 'a half of 20 = 10 two quarters of 20 = ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 10 and 10 (or holds up the cards): 10 and 10: the same.', tool={'k': 'equalgroups', 'groups': 4, 'each': 5}),
    ],
})
