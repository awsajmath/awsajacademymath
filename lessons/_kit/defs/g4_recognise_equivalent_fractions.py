"""G4 · Recognize equivalent fractions.
Sources: WRM Y5 Autumn Block 4 (Fractions A) Step 3 teaching slides, worksheet, TA pre-teach and TA worksheet,
true or false, answers, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn as svg:
fraction bars, fraction wall rows, stacked fractions and the ×/÷ arrow pairs, large and uncluttered for SPED/ELL."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd

F = "Andika, sans-serif"
BLUE = "#9ecbe8"
ORANGE = "#E08A1E"


# ---------------------------------------------------------------- fraction svg helpers
def _box(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="white" stroke="#222" stroke-width="2" rx="3"/>'


def _frac(cx, cy, n, d, fs=30):
    """Stacked fraction centered at (cx, cy) = the fraction line. n or d None = an empty box to write in."""
    out = ""
    w = max(len(str(n if n is not None else "00")), len(str(d if d is not None else "00"))) * fs * 0.6 + 10
    out += f'<line x1="{cx - w/2}" y1="{cy}" x2="{cx + w/2}" y2="{cy}" stroke="#222" stroke-width="2.5"/>'
    bh, bw = fs * 1.05, fs * 1.25
    if n is None:
        out += _box(cx - bw/2, cy - bh - 5, bw, bh)
    else:
        out += f'<text x="{cx}" y="{cy - fs*0.25}" font-family="{F}" font-size="{fs}" font-weight="700" text-anchor="middle">{n}</text>'
    if d is None:
        out += _box(cx - bw/2, cy + 5, bw, bh)
    else:
        out += f'<text x="{cx}" y="{cy + fs*0.98}" font-family="{F}" font-size="{fs}" font-weight="700" text-anchor="middle">{d}</text>'
    return out


def _fw(n, d, fs=30):
    """width taken by a stacked fraction."""
    return max(len(str(n if n is not None else "00")), len(str(d if d is not None else "00"))) * fs * 0.6 + 10


def eq(items, fs=34, write=False):
    """A row of tokens: (n, d) tuples are stacked fractions (None = box), strings are symbols such as '='."""
    x, body, gap = 8, "", 16
    cy = fs * 1.3 + 4
    for it in items:
        if isinstance(it, tuple):
            w = max(_fw(*it, fs=fs), fs * 1.25 + 4)
            body += _frac(x + w/2, cy, it[0], it[1], fs)
            x += w + gap
        else:
            w = len(it) * fs * 0.55 + 6
            body += f'<text x="{x + w/2}" y="{cy + fs*0.35}" font-family="{F}" font-size="{fs}" font-weight="700" text-anchor="middle">{it}</text>'
            x += w + gap
    s = svg._svg(round(x - gap + 8), round(cy + fs * 1.3 + 6), body)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


def bar(d, k, w=300, h=46, label=None, shade=BLUE, fs=30):
    """A bar split into d equal parts with the first k shaded. label = (n, d) or 'box' drawn to the right."""
    body = ""
    cw = w / d
    for i in range(d):
        body += f'<rect x="{4 + i*cw:.1f}" y="4" width="{cw:.1f}" height="{h}" fill="{shade if i < k else "white"}" stroke="#222" stroke-width="2"/>'
    W = w + 8
    H = h + 8
    if label:
        n_, d_ = (None, None) if label == "box" else label
        lw = max(_fw(n_, d_, fs), fs * 1.25 + 4)
        body += _frac(w + 22 + lw/2, 4 + h/2, n_, d_, fs)
        W = w + 30 + lw
        pad = max(0, fs * 1.25 - h/2)
        body = f'<g transform="translate(0 {pad:.0f})">{body}</g>'
        H = pad + h/2 + 4 + fs * 1.4 + 6
    s = svg._svg(round(W), round(H), body)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if label == "box" or (label and None in label) else s


def bars(rows, w=180, h=30, gap=8):
    """Several bars of the same length in ONE flat svg: rows = list of (d, k)."""
    body = ""
    for r, (d, k) in enumerate(rows):
        y, cw = 4 + r * (h + gap), w / d
        for i in range(d):
            body += f'<rect x="{4 + i*cw:.1f}" y="{y}" width="{cw:.1f}" height="{h}" fill="{BLUE if i < k else "white"}" stroke="#222" stroke-width="2"/>'
    return svg._svg(w + 8, len(rows) * (h + gap) - gap + 8, body)


def wall(rows, w=420, h=44, whole=True, labels=True, fs=15):
    """Fraction wall: rows = list of (d, k): d equal parts, the first k shaded. Unit fraction labels in each part."""
    body, y = "", 4
    if whole:
        body += f'<rect x="4" y="{y}" width="{w}" height="{h}" fill="#eef3f8" stroke="#222" stroke-width="2"/>'
        body += f'<text x="{4 + w/2}" y="{y + h/2 + 6}" font-family="{F}" font-size="18" font-weight="700" text-anchor="middle">1 whole</text>'
        y += h
    for d, k in rows:
        cw = w / d
        for i in range(d):
            x = 4 + i * cw
            body += f'<rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{h}" fill="{BLUE if i < k else "white"}" stroke="#222" stroke-width="2"/>'
            if labels:
                cx, cy = x + cw/2, y + h/2
                body += (f'<text x="{cx:.1f}" y="{cy - 3:.1f}" font-family="{F}" font-size="{fs}" text-anchor="middle">1</text>'
                         f'<line x1="{cx - 7:.1f}" y1="{cy + 1:.1f}" x2="{cx + 7:.1f}" y2="{cy + 1:.1f}" stroke="#222" stroke-width="1.3"/>'
                         f'<text x="{cx:.1f}" y="{cy + fs:.1f}" font-family="{F}" font-size="{fs}" text-anchor="middle">{d}</text>')
        y += h
    return svg._svg(w + 8, y + 4, body)


def _op(cx, cy, op, fs=30):
    """Operation label such as '×4' on a white patch over the arc. op = ('×', 4) or ('×', None) for a box."""
    sym, v = op
    if v is None:
        return (f'<rect x="{cx - 44}" y="{cy - 24}" width="88" height="48" fill="white"/>'
                f'<text x="{cx - 22}" y="{cy + 10}" font-family="{F}" font-size="{fs}" font-weight="700" text-anchor="middle" fill="{ORANGE}">{sym}</text>'
                + _box(cx - 6, cy - 21, 46, 42))
    return (f'<rect x="{cx - 34}" y="{cy - 20}" width="68" height="40" fill="white"/>'
            f'<text x="{cx}" y="{cy + 10}" font-family="{F}" font-size="{fs}" font-weight="700" text-anchor="middle" fill="{ORANGE}">{sym}{v}</text>')


def arrows(a, b, top, bot, mark=None, fs=44, ask=True):
    """Two fractions a = (n, d), b = (n, d) with '=' between, an arrow over the numerators labeled top and an arrow
    under the denominators labeled bot. top / bot = ('×', 4), ('÷', None) ... mark = 'yes' / 'no' adds a tick or cross."""
    x1, x2, cy = 80, 250, 118
    body = ""
    ty, by = cy - fs - 12, cy + fs + 16
    m = (x1 + x2) / 2
    body += f'<path d="M {x1} {ty} Q {m} {ty - 70} {x2 - 4} {ty}" fill="none" stroke="{ORANGE}" stroke-width="3.5"/>'
    body += f'<polygon points="{x2-2},{ty+2} {x2-20},{ty-6} {x2-8},{ty-18}" fill="{ORANGE}"/>'
    body += f'<path d="M {x1} {by} Q {m} {by + 70} {x2 - 4} {by}" fill="none" stroke="{ORANGE}" stroke-width="3.5"/>'
    body += f'<polygon points="{x2-2},{by-2} {x2-20},{by+6} {x2-8},{by+18}" fill="{ORANGE}"/>'
    body += _op(m, ty - 35, top) + _op(m, by + 35, bot)
    body += _frac(x1, cy, *a, fs=fs) + _frac(x2, cy, *b, fs=fs)
    body += f'<text x="{m}" y="{cy + 15}" font-family="{F}" font-size="{fs}" font-weight="700" text-anchor="middle">=</text>'
    W = 330
    if mark == "yes":
        body += f'<path d="M 320 {cy} l 12 14 l 24 -30" fill="none" stroke="#2E7D32" stroke-width="6" stroke-linecap="round"/>'
        W = 370
    elif mark == "no":
        body += f'<path d="M 318 {cy-16} l 30 30 M 348 {cy-16} l -30 30" stroke="#C0392B" stroke-width="6" stroke-linecap="round"/>'
        W = 370
    if ask:                                   # circle Yes or No: "Are they equivalent?"
        for i, t in enumerate(("Yes", "No")):
            y = cy - 58 + i * 66
            body += (f'<rect x="{W + 6}" y="{y}" width="86" height="50" rx="10" fill="white" stroke="#7a8794" stroke-width="2"/>'
                     f'<text x="{W + 49}" y="{y + 34}" font-family="{F}" font-size="28" font-weight="700" text-anchor="middle">{t}</text>')
        W += 100
    s = svg._svg(W, 2 * cy + 2, body)
    blank = None in a or None in b or top[1] is None or bot[1] is None
    return s.replace('<svg ', '<svg data-write="1" ', 1) if blank else s


def cards(fracs, fs=30, cw=92, ch=104, gap=18):
    """A row of fraction cards to circle."""
    body = ""
    for i, (n, d) in enumerate(fracs):
        x = 4 + i * (cw + gap)
        body += f'<rect x="{x}" y="4" width="{cw}" height="{ch}" rx="10" fill="#f4f8fc" stroke="#7a8794" stroke-width="2"/>'
        body += _frac(x + cw/2, 4 + ch/2, n, d, fs)
    return svg._svg(4 + len(fracs) * (cw + gap) - gap + 4, ch + 8, body).replace('<svg ', '<svg data-write="1" ', 1)


def tiny(words, w=330):
    """Eman's speech bubble with stacked fractions: words = list of tokens, (n, d) = fraction, str = text."""
    body = f'<rect x="3" y="3" width="{w}" height="150" rx="14" fill="white" stroke="#222" stroke-width="2"/>'
    body += f'<text x="16" y="30" font-family="{F}" font-weight="700" font-size="18">Eman:</text>'
    x = 16
    for t in words[0]:
        if isinstance(t, tuple):
            body += _frac(x + 22, 66, t[0], t[1], 22); x += 50
        else:
            body += f'<text x="{x}" y="74" font-family="{F}" font-size="19">{t}</text>'; x += len(t) * 9.5 + 6
    body += f'<text x="16" y="128" font-family="{F}" font-size="19">{words[1]}</text>'
    return svg._svg(w + 6, 156, body)


def row(*svgs, gap=24):
    """Pictures side by side, centered vertically. Keeps data-write if any part has it."""
    import re
    dims = [(float(re.search(r'width="([\d.]+)"', x).group(1)), float(re.search(r'height="([\d.]+)"', x).group(1))) for x in svgs]
    H = max(h for _, h in dims)
    parts, x0 = "", 0
    for sv, (w, h) in zip(svgs, dims):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', sv)
        vb = re.search(r'viewBox="([^"]+)"', sv).group(1)
        parts += f'<svg x="{x0}" y="{(H - h) / 2}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'
        x0 += w + gap
    out = svg._svg(round(x0 - gap), round(H), parts)
    return out.replace('<svg ', '<svg data-write="1" ', 1) if any('data-write' in x for x in svgs) else out


FR = lambda s: f'<span style="white-space:nowrap;font-weight:700">{s}</span>'
REASON = f'<p class="frame">They are {SBOX} equivalent because {SBOX}</p>'

L = dict(
    id="G4_Recognise_equivalent_fractions", warm_h=30, check_h=50,
    tools=["grid", "numberline", "multchart", "counters"],
    grade="Grade 4",
    title="Recognize equivalent fractions",
    slug="g4-recognise-equivalent-fractions",  # keep live URL after US spelling title change
    ican="I can tell if two fractions are equivalent.",
    ccss="4.NF.A.1",
    wrm="WRM Year 5 · Autumn Block 4 · Step 3",
    warm_domains=["Time", "Measure", "Shapes", "Money"],
    warm=[
        dict(low=dict(q=f'It is 8:40. What time will it be in 20 minutes?<p class="big">{SBOX}</p>', a="9:00", slide="It is 8:40. What time will it be in 20 minutes? ___"),
             high=dict(q=f'It is 8:47. What time will it be in 25 minutes?<p class="big">{SBOX}</p>', a="9:12", slide="It is 8:47. What time will it be in 25 minutes? ___")),
        dict(low=dict(q=f'A rectangle is 8 cm by 3 cm. Perimeter =<p class="big">{SBOX} cm</p>', a="22 cm", slide="A rectangle is 8 cm by 3 cm. Perimeter = ___ cm"),
             high=dict(q=f'A square has sides of 11 m. Perimeter =<p class="big">{SBOX} m</p>', a="44 m", slide="A square has sides of 11 m. Perimeter = ___ m")),
        dict(low=dict(q=f'How many faces does a cube have?<p class="big">{SBOX}</p>', a="6", slide="How many faces does a cube have? ___"),
             high=dict(q=f'How many faces does a square pyramid have?<p class="big">{SBOX}</p>', a="5", slide="How many faces does a square pyramid have? ___")),
        dict(low=dict(q=f'Ali has QR 3. Sara has QR 2.50. Who has more money?{choices(["Ali", "Sara"])}', a="Ali (QR 3 is more than QR 2.50)", slide="Ali has QR 3. Sara has QR 2.50. Who has more money?"),
             high=dict(q=f'Ali has QR 6. Sara has QR 5.25 and QR 0.50. Who has more money?{choices(["Ali", "Sara"])}', a="Ali (QR 6 is more than QR 5.75)", slide="Ali has QR 6. Sara has QR 5.25 and QR 0.50. Who has more money?")),
    ],
    prereq=[
        dict(q=f'Complete. {eq([(1, 2), "=", (None, 6)], fs=30, write=True)}', a="3", slide="1/2 = ___/6"),
        dict(q=f'Write the common factors of 20 and 24.<p class="frame"><span class="box" style="min-width:40mm;min-height:14mm"></span></p>', a="1, 2, 4",
             slide="Write the common factors of 20 and 24."),
        dict(q=f'Are the shaded parts the same size? Circle Yes or No.{bars([(2, 1), (4, 2)])}{choices(["Yes", "No"])}',
             a="Yes. 1/2 = 2/4", slide="1/2 and 2/4: are the shaded parts the same size?"),
    ],
    intro=dict(
        vocab=[("equivalent", "the same value, different numbers"), ("numerator / denominator", "how many parts / the parts in 1 whole"),
               ("common factor", "a number that divides both")],
        svg=svg.stack(wall([(4, 3), (8, 6)], w=440), eq([(3, 4), "=", (6, 8)], fs=34), gap=8),
        rule="Multiply (or divide) the numerator AND the denominator by the SAME number. Then the fractions are equivalent.",
        stem="___ is equivalent to ___ because both are × ___ (or ÷ ___).",
    ),
    ido=[
        dict(wide=True, prompt="Look at the fraction wall. Find a fraction equivalent to 3/4.",
             svg=row(wall([(4, 3), (8, 6)], w=380), eq([(3, 4), "=", (None, 8)], fs=44, write=True), gap=24),
             work="", a="6/8. 3/4 = 6/8",
             notes="DO: Run your finger along the 3 shaded quarters, then along the shaded eighths. SAY: 'They take up the same amount. 3 quarters is the same as 6 eighths.' Write 3/4 = 6/8. Then show 3 × 2 = 6 and 4 × 2 = 8: 'Both are × 2.'"),
        dict(prompt="Is 3/5 equivalent to 12/20? Circle Yes or No.", svg=arrows((3, 5), (12, 20), ("×", None), ("×", None)),
             a="Yes. Both are × 4.",
             notes="THINK ALOUD: 'What is 3 multiplied by to get 12? × 4. What is 5 multiplied by to get 20? × 4. Both are × 4, the same number. So they are equivalent.' Trace the top arrow, then the bottom arrow."),
        dict(prompt="Is 2/3 equivalent to 8/15? Circle Yes or No.", svg=arrows((2, 3), (8, 15), ("×", None), ("×", None)),
             a="No. The top is × 4 but the bottom is × 5.",
             notes="SAY: 'Check BOTH arrows.' 2 × 4 = 8, so the top is × 4. 3 × 5 = 15, so the bottom is × 5. 'They are not the same number, so the fractions are NOT equivalent.' Write the ✗."),
    ],
    wedo=[
        dict(prompt="Use the fraction wall. Complete the equivalent fractions.",
             svg=svg.stack(wall([(3, 2), (6, 4), (12, 8)], w=380, h=40, whole=False), row(eq([(2, 3), "=", (None, 6), "=", (None, 12)], fs=40, write=True)), gap=6).replace("<svg ", '<svg data-write="1" ', 1),
             work="", a="2/3 = 4/6 = 8/12",
             notes="ASK: 'Line up the rows. How many sixths take up the same space as 2 thirds? How many twelfths?' Partners point along each row, then say the stem."),
        dict(prompt="Write the missing numbers. Circle Yes or No.", svg=arrows((1, 3), (4, 12), ("×", None), ("×", None)),
             a="× 4 and × 4. Yes, equivalent.",
             notes="ASK: 'What is 1 multiplied by to get 4? What is 3 multiplied by to get 12?' Both × 4. Partners say: 'They are equivalent because both are × 4.'"),
        dict(prompt="Divide to check. Is 8/12 equivalent to 2/3? Circle Yes or No.", svg=arrows((8, 12), (2, 3), ("÷", None), ("÷", None)),
             a="÷ 4 and ÷ 4. Yes, 8/12 = 2/3.",
             notes="ASK: 'What can we divide 8 and 12 by?' (4 is a common factor). 8 ÷ 4 = 2, 12 ÷ 4 = 3. 'Both ÷ 4, so they are equivalent.'"),
        dict(prompt="Is 2/5 equivalent to 12/25? Circle Yes or No.", svg=arrows((2, 5), (12, 25), ("×", None), ("×", None)),
             a="No. The top is × 6, the bottom is × 5.",
             notes="Cold call: 'What is the top × by? The bottom?' × 6 and × 5. 'Not the same, so not equivalent.' Students show yes / no on fingers first."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the equivalent fractions.",
             svg=svg.stack(wall([(2, 1), (4, 2), (8, 4)], w=360, h=40, whole=False), eq([(1, 2), "=", (None, 4), "=", (None, 8)], fs=40, write=True), gap=6).replace("<svg ", '<svg data-write="1" ', 1),
             a="1/2 = 2/4 = 4/8"),
        dict(stars=1, prompt="Are the shaded parts the same size? Circle Yes or No. Complete.",
             svg=svg.stack(bar(3, 1, w=240, h=40, label=(1, 3), fs=34), bar(6, 2, w=240, h=40, label=(None, 6), fs=34), gap=12), work=yes_no(), a="Yes. 1/3 = 2/6"),
        dict(stars=1, prompt="Write the missing numbers. Circle Yes or No.", svg=arrows((1, 5), (5, 25), ("×", None), ("×", None)),
             a="× 5 and × 5. Yes."),
        dict(stars=2, prompt="Write the missing numbers. Circle Yes or No.", svg=arrows((4, 7), (8, 21), ("×", None), ("×", None)),
             a="× 2 and × 3. No."),
        dict(stars=2, prompt="Divide. Write the missing numbers. Circle Yes or No.", svg=arrows((3, 21), (1, 7), ("÷", None), ("÷", None)),
             a="÷ 3 and ÷ 3. Yes."),
        dict(stars=2, prompt="Circle the fractions equivalent to 1/8.", svg=cards([(4, 32), (3, 10), (100, 800), (10, 18), (5, 40)]),
             a="4/32, 100/800, 5/40"),
        dict(stars=3, prompt="Eman is wrong. Explain why.",
             svg=tiny([["", (16, 20), "and", (20, 25), "are not equivalent"], "because 16 does not go into 20."]),
             work=lines(2), a="Both are equivalent to 4/5: 16/20 = 4/5 (÷ 4 top and bottom) and 20/25 = 4/5 (÷ 5 top and bottom). So they are equivalent."),
        dict(stars=3, prompt="Circle the fractions equivalent to 9/12.", svg=cards([(18, 24), (12, 15), (81, 108), (3, 4), (36, 60)]),
             a="18/24, 81/108, 3/4"),
    ],
    exit=[
        dict(wide=True, prompt="Write the missing numbers. Is 3/4 equivalent to 12/16? Circle Yes or No.", svg=arrows((3, 4), (12, 16), ("×", None), ("×", None)),
             work="", a="Yes. Both are × 4."),
        dict(wide=True, prompt="Circle the fractions equivalent to 5/7.", svg=cards([(10, 14), (6, 8), (50, 70)]),
             work="", a="10/14 and 50/70"),
    ],
)

# ---------- Guide D (Y5 Aut B4 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 3 · Recognize equivalent fractions"
L["guide_url"] = "https://drive.google.com/file/d/1Ft1K7wvokHHQWWjGl-vNPemBPtDcF8n1/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Two fractions are equivalent when the numerator AND the denominator are multiplied (or divided) by the same number: “They are equivalent because both are × ___.”</p>
<div class="dnm"><b>Do not miss:</b> check BOTH parts. 2/5 and 10/30: the top is × 5 but the bottom is × 6, so they are NOT equivalent.</div>
<h4>Key model</h4><p>The fraction wall: line up the rows to see the same amount. Then the × / ÷ arrows.</p>
<h4>Avoid</h4><p>Do not ask for simplest form. This step is recognize, not simplify.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: time, measure, shapes, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Find an equivalent fraction by ×: 1/2 = 3/6.</li><li>Common factors of 20 and 24: 1, 2, 4.</li><li>Read bars or a fraction wall: 1/2 and 2/4 are the same size.</li></ul>
<div class="dnm"><b>Gate:</b> if common factors are shaky, students cannot recognize equivalence by dividing. Recap first: factors of 12, common factors of 20 and 24. If 1/2 = ?/6 fails, run the instructional assistant pre-teach: draw 1/3 and 2/6 bars of the same length.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>equivalent</b> = the same value, different numbers</li><li><b>numerator / denominator</b> = top / bottom number</li><li><b>common factor</b> = a number that divides both</li></ul>
<h4>Teacher words</h4><ul><li>“Line up the rows. Do they take up the same amount?”</li><li>“What is the numerator × by? Is the denominator × by the same?”</li><li>“Are they equivalent? How do you know?”</li><li>“What common factor can you divide both by?”</li></ul>
<h4>Routine</h4><p>Read it, line up the wall, say the structure (“both × 4”), decide yes or no, justify. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Line up rows on the fraction wall: 3/4 = 6/8.</li><li>Name the relationship: “both × the same number.”</li><li>A × pair where both arrows match: 3/5 = 12/20.</li><li>A non-example where they do not: 2/3 and 8/15.</li></ol>
<h4>Watch for</h4><ul><li><b>Checks only the top:</b> “Check BOTH arrows. Do they match?”</li><li><b>Adds: “3/4 = 4/5, both + 1”:</b> “What do you × 3 by to get 4? We use × or ÷, never +.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A finds the top arrow, partner B finds the bottom arrow. Together: “Same number? Equivalent!”</p>
<h4>Watch for</h4><ul><li><b>Only knows the × direction:</b> “What common factor divides both?” 8/12 = 2/3 (÷ 4 top and bottom).</li><li><b>“Common factor” unclear:</b> list the factors of both numbers, ring the shared ones, chorus.</li></ul>
<h4>If stuck</h4><p>Forced choice: “Are both × by the SAME number, yes or no?” Then explain.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a fraction wall and a times table square on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read the wall, judge with matched × / ÷ arrows. Leave the ★★★ problems until recognizing is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3/4 and 12/16: yes, both × 4. Shows: checks both multipliers match.</li><li>Circle the fractions equal to 5/7: 10/14 and 50/70. Shows: recognizes equivalents and rejects 6/8.</li></ul>
<h4>Show call</h4><p>Show 2/5 = 10/30 with × 5 on top and × 6 below: “Equivalent? How do you know?” (No, the multipliers are different.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is equivalent to ___ because both are × ___.”</p><h4>Support</h4><p>Fraction wall, fraction strips and a times table square on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Have a clock and a cube ready.")
for p, g in zip(L["prereq"], [
    _gd(point="Find an equivalent fraction by multiplying both parts.", say="“2 × 3 = 6. So 1 × 3 = ?”",
        ell="Point up for numerator, down for denominator. Frame: “1/2 is equivalent to 3/6.”",
        tier2="Draw a bar in halves and a bar in sixths of the same length.",
        watch="Writing 5 (adding 4, like 2 + 4 = 6). “What did we times 2 by?”",
        stuck="Gate: if this fails, run the instructional assistant pre-teach (1/3 and 2/6 bars) before the main lesson."),
    _gd(point="A common factor divides both numbers.", say="“Factors of 20? Factors of 24? Which are in both lists?”",
        ell="Ring the shared factors in both lists; say “common means in both”. Frame: “The common factors are 1, 2 and 4.”",
        tier2="Give the two factor lists written out; students only ring the numbers in both.",
        watch="Listing 1, 2, 3, 4, 5, 6 (all factors of either). “It must divide both numbers.”",
        stuck="Gate: if common factors are shaky, recap factors of 12 together before the We Do division problems."),
    _gd(point="Equal shaded length means equal value.", say="“Line them up. Do they take up the same amount?”",
        ell="Point along each shaded part: “same size”. Frame: “Yes, 1/2 and 2/4 are the same size.”",
        tier2="Lay two paper strips on top of each other.",
        watch="Saying 2/4 is bigger because it has more pieces. “Look at the length, not the number of pieces.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Equivalent fractions have the same value. Both parts are × or ÷ by the same number.",
                       ell="Pre-teach 3 words only: equivalent, numerator / denominator, common factor. Say each word, students repeat, point to the wall.",
                       student="“___ is equivalent to ___ because both are × ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: line up two wall rows so the same length spans different pieces (3/4 = 6/8) before any arrows. Keep the wall visible.")
for p, g in zip(L["ido"], [
    _gd(point="Read equivalent fractions off a fraction wall.", say="“Line up the rows. Do they take up the same amount?”", student="“3/4 is equivalent to 6/8.”",
        ell="Point along the shaded row, then say the stem; students echo.",
        tier2="Hold a ruler down from the end of the shaded quarters to the eighths row.",
        watch="Counting the unshaded parts. “Count only the shaded parts.”"),
    _gd(point="Equivalent: both parts × the same number.", say="“What is the numerator × by? Is the denominator × by the same?”", student="“They are equivalent. Both are × 4.”",
        ell="Trace each arrow and say “top” and “bottom”. Students echo the stem.",
        tier2="Reduce load: give the top arrow, ask only for the bottom one first.", watch="Checking only the top arrow. “Check BOTH arrows.”"),
    _gd(point="Non-example: the arrows do not match, so not equivalent.", say="“Check BOTH arrows. Do they match?”", student="“Not equivalent. The top is × 4 but the bottom is × 5.”",
        ell="Teach “not equivalent” with a head shake and the ✗. Students echo the stem.",
        tier2="Times table square: find 8 in the 2 column and 15 in the 3 column.",
        watch="Accepting it because the top works (× 4). “Check BOTH arrows. Is 3 × 4 equal to 15?”", reveals="Whether students check both parts."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="A family of equivalent fractions: 2/3 = 4/6 = 8/12.", say="“How many sixths fit under 2 thirds? How many twelfths?”",
        ell="Teach “family” = a group that belongs together. Partners point along each row, then say the stem.",
        tier2="Lay real fraction strips on the picture.",
        watch="Reading the whole row instead of the shaded part. “Run your finger to the end of the blue only.”"),
    _gd(point="Find the missing multiplier, top and bottom.", say="“1 × what = 4? 3 × what = 12?”",
        ell="Partner A says the top, partner B the bottom, then both say the stem.",
        tier2="Times table square: find 12 in the 3 column.",
        watch="Adding: 1 + 3 = 4 and 3 + 9 = 12. “We × or ÷, never +.”"),
    _gd(point="Recognize by dividing by a common factor.", say="“What common factor divides 8 and 12?” (4)", student="“I divided the top and bottom by 4.”",
        ell="Chopping gesture for “divide”. Frame: “8 ÷ 4 = 2 and 12 ÷ 4 = 3.”",
        tier2="Give a list of factors of 8 and 12 to ring.",
        watch="Only knows the × direction. “What common factor divides 8 and 12?”", stuck="List the factors of 8 and 12, ring the shared ones."),
    _gd(point="Check both arrows: × 6 and × 5 do not match.", say="“Are both × by the SAME number, yes or no?”",
        ell="Forced choice first, then the reason. Frame: “Not equivalent because the top is × 6 and the bottom is × 5.”",
        tier2="Fill in the bottom arrow first (5 × 5 = 25), then test the top: 2 × 5 = 10, not 12.",
        watch="Saying yes because 12 and 25 are both bigger. “Bigger is not enough. Is 2 × 5 equal to 12?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Read the wall: 1/2 = 2/4 = 4/8.",
        steps="1. Find the end of the shaded half. 2. Go straight down to the quarters row: 2. 3. Go down to the eighths row: 4. 4. Write 2/4 and 4/8.",
        tell="“Look for the same length on each row.”",
        ell="Frame: “1/2 is equivalent to 2/4 and 4/8.”",
        tier2="Run a finger down from the end of the shaded half.", watch="Counting the whole row (4/4). “Only the shaded length.”"),
    _gd(point="Bars of the same length: 1/3 and 2/6 are the same size.",
        steps="1. Look at both shaded lengths. 2. Same size? Circle Yes. 3. Count the shaded sixths: 2. 4. Write 2/6.",
        tell="“Look at the length of the shading, not the number of pieces.”",
        ell="Frame: “Yes, they are the same size. 1/3 = 2/6.”",
        tier2="Lay one bar on the other with fraction strips.", watch="Writing 1/6 (counting the parts wrongly). “Count the shaded sixths only: 1, 2.”"),
    _gd(point="Missing multipliers: both × 5, so yes.",
        steps="1. Top: 1 × ? = 5. It is 5. 2. Bottom: 5 × ? = 25. It is 5. 3. Same number, so circle Yes.",
        tell="“Find both arrows. If they match, they are equivalent.”",
        ell="Frame: “They are equivalent because both are × 5.”",
        tier2="Times table square: find 25 in the 5 column.",
        watch="Writing + 4 and + 20. “Times, not add.”"),
    _gd(point="★★ Missing multipliers that do not match: × 2 and × 3.",
        steps="1. Top: 4 × ? = 8. It is 2. 2. Bottom: 7 × ? = 21. It is 3. 3. They do not match, so circle No.",
        tell="“Look out: check the bottom arrow too, even if the top works.”",
        ell="Frame: “Not equivalent because the top is × 2 and the bottom is × 3.”",
        tier2="Do the bottom arrow first with the times table square.",
        watch="Answering yes after checking only the top. “Now check the bottom: 7 × 2 = 14, not 21.”", reveals="Checks both parts."),
    _gd(point="★★ Divide by a common factor: ÷ 3 and ÷ 3.",
        steps="1. Top: 3 ÷ ? = 1. It is 3. 2. Bottom: 21 ÷ ? = 7. It is 3. 3. Same number, so circle Yes.",
        tell="“This one gets smaller. Divide, do not multiply.”",
        ell="Chopping gesture for “divide”. Frame: “They are equivalent because both are ÷ 3.”",
        tier2="Count in 3s to 21 on fingers.",
        watch="Trying to multiply 3/21 to get 1/7. “The numbers get smaller. Divide.”", stuck="“What divides 3 and 21?”"),
    _gd(point="★★ Test each card against 1/8: is the bottom 8 times the top?",
        steps="1. For each card, times the top by 8. 2. Does it make the bottom? 3. Circle 4/32, 100/800, 5/40.",
        tell="“For 1/8 the bottom is 8 times the top. Check each card.”",
        ell="Frame: “4 × 8 = 32, so 4/32 is equivalent.”",
        tier2="Test one card at a time; cover the others.", watch="Circling 10/18 because 18 ends in 8. “10 × 8 = 80, not 18. Check with ×.”"),
    _gd(point="★★★ Eman looks at 16 and 20 across the fractions, not at a shared factor.", student="“Eman is wrong. Both are equivalent to 4/5.”",
        steps="1. Simplify 16/20: ÷ 4 is 4/5. 2. Simplify 20/25: ÷ 5 is 4/5. 3. Both are 4/5, so they are equivalent. 4. Write why Eman is wrong.",
        tell="“Make both fractions simpler. Do they meet at the same fraction?”",
        ell="Frame: “Eman is wrong because both are equivalent to ___.”",
        tier2="Give the hint: “Both are equal to 4/5. Check one.”",
        watch="Agreeing with Eman because 16 does not go into 20. “Divide each fraction. What do you get?”",
        reveals="Recognizes equivalence through a common fraction. Skip if overloaded."),
    _gd(point="★★★ Equivalent by × (18/24, 81/108) and by ÷ (3/4).",
        steps="1. Simplify 9/12: ÷ 3 is 3/4. 2. Test each card with × or ÷. 3. Check top and bottom use the same number. 4. Circle 18/24, 81/108, 3/4.",
        tell="“Some cards are bigger and some are smaller. Look out for cards that just add.”",
        ell="Frame: “18/24 is equivalent because both are × 2.”",
        tier2="Give three cards only (18/24, 12/15, 3/4).",
        watch="Circling 12/15 (both + 3). “Both + 3 is adding. Adding does not keep the value. Check with × or ÷.”", reveals="Both directions. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="3/4 and 12/16: both × 4, so equivalent.", reveals="Checks both multipliers match.",
        ell="Read the question aloud. Point to “show how” = write the arrows.",
        tier2="Times table square allowed. No other help: this is the check.",
        watch="Writing × 4 on top only, or + 8. Note it for tomorrow; no help during the exit."),
    _gd(point="10/14 (× 2) and 50/70 (× 10) are equal to 5/7. 6/8 is not (+ 1).", reveals="Recognizes equivalents. Students who circle 6/8 add instead of multiply: re-teach tomorrow.",
        ell="Read the question aloud. Point to “equal to” = equivalent.",
        tier2="Read each card aloud. Times table square allowed.",
        watch="Circling 6/8 (both + 1). Note it: re-teach with the arrows."),
]): p["guide"] = g

# ---------- Upgrade (year batch yb05, 24 Nov rules): 4 spaced warm-up boxes, student lines, fitted landscape boxes.
from lessons import BOX
from defs._yb05 import intros, fit_boxes, warm_guide
L["warm4"] = [
    dict(q='<p class="big">9 × 7 =</p>', a="63", slide="9 × 7 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q=f'Circle the greater fraction.{bars([(3, 1), (5, 1)], w=260, h=36)}{choices(["1/3", "1/5"])}', a="1/3",
         slide="Circle the greater fraction: 1/3 or 1/5.", strand="Fractions", when="last week", calc=False),
    dict(q=f'Round 6,750 to the nearest 1,000.<p class="frame">{BOX}</p>', a="7,000", slide="Round 6,750 to the nearest 1,000.",
         strand="Rounding", when="last term", calc=False),
    dict(q='<p class="big">56 ÷ 7 =</p>', a="8", slide="56 ÷ 7 = ___", strand="Divide", when="last month", calc=True),
]
L["student_intro"] = "In this lesson we will decide if two fractions are equivalent. We will check the numerator and the denominator."
warm_guide(L, ["multiply", "fractions", "rounding", "divide"], "Read each box aloud. Allow a times table square and a fraction wall.")
intros(L,
    learn="In this part we learn 3 words: equivalent, numerator and denominator, and common factor.",
    prereq=["In this problem we find a fraction equal to 1/2.", "In this problem we find the common factors of 20 and 24.",
            "In this problem we compare two shaded bars."],
    ido=["In this problem we use the fraction wall to find a fraction equal to 3/4.", "In this problem we check if 3/5 and 12/20 are equivalent.",
         "In this problem we check if 2/3 and 8/15 are equivalent."],
    wedo=["In this problem we use the fraction wall to complete equivalent fractions.", "In this problem we check if 1/3 and 4/12 are equivalent.",
          "In this problem we divide to check if 8/12 and 2/3 are equivalent.", "In this problem we check if 2/5 and 12/25 are equivalent."],
    youdo=["In this problem we use the fraction wall to complete equivalent fractions.", "In this problem we compare two shaded bars.",
           "In this problem we check if 1/5 and 5/25 are equivalent.", "In this problem we check if 4/7 and 8/21 are equivalent.",
           "In this problem we divide to check if 3/21 and 1/7 are equivalent.", "In this problem we find fractions equal to 1/8.",
           "In this problem we explain why Eman is wrong.", "In this problem we find fractions equal to 9/12."],
    exit=["In this problem we check if 3/4 and 12/16 are equivalent.", "In this problem we find fractions equal to 5/7."])
fit_boxes(L)


# ---------- QA qw5 b06 (27 Nov): tools pre-loaded with each problem's numbers, Visual / concrete support cards,
# warm-up teacher notes (Tim's requests 1, 2, 3, 9). Steps written "1. .. 2. .." become a numbered list.
import re as _re
from lessons import _gd as _g26


def _steps_ol(h):
    def fix(m):
        t = m.group(1)
        if not t.startswith("1. "): return m.group(0)
        parts, pos, i = [], 3, 1
        while True:
            j = t.find(f" {i + 1}. ", pos)
            if j < 0: parts.append(t[pos:].strip()); break
            parts.append(t[pos:j].strip()); pos = j + len(f" {i + 1}. "); i += 1
        if len(parts) < 2: return m.group(0)
        return "<h4>How to do it</h4><ol>" + "".join(f"<li>{x}</li>" for x in parts) + "</ol>"
    return _re.sub(r"<h4>How to do it</h4><p>(.*?)</p>", fix, h, flags=_re.S)


def _sup(p, tools, concrete, visual, say, ideas=None):
    """Set this problem's tools (pre-loaded with its numbers; replaces a generic Tools row) and add its Visual /
    concrete support card."""
    g = _re.sub(r'<div class="gtools" data-tools="[^"]*"></div>', "", _steps_ol(p.get("guide", "")))
    ol = lambda v: [_re.sub(r"^\d+\.\s+", "", x) for x in v] if isinstance(v, list) else v    # the card numbers its lists
    p["guide"] = g + _g26(tools=tools, support=dict(concrete=ol(concrete), visual=ol(visual), say=say, ideas=ideas, tools=tools))


def _warm(L, guides):
    """Teacher notes for the 4 warm-up boxes (the sheet view reads each box's own guide)."""
    L["warm4_guides"] = guides
    guides = [_re.sub(r"<li>\d+\.\s+", "<li>", g) for g in guides]          # the lists number themselves
    L["warm4_guides"] = guides
    for w, g in zip(L["warm4"], guides): w["guide"] = g


def FB(n, d): return {"k": "fractionbar", "den": d, "shaded": n, "bars": 1, "label": f"Fraction bar: {n}/{d}"}
def FL(dens, marks): return {"k": "fractionlines", "dens": dens, "marks": marks}


def ARROW(p, a, b, k, op, yes):
    """support for an arrows problem a = (n, d), b = (n, d): k = the multiplier on top (and bottom if yes)."""
    (an, ad), (bn, bd) = a, b
    big_, small = (b, a) if op == "×" else (a, b)
    tools = [FB(an, ad), FB(bn, bd), {"k": "multchart", "col": min(ad, bd), "row": max(ad, bd) // min(ad, bd) if max(ad, bd) % min(ad, bd) == 0 else 1}]
    if yes:
        c = [f"1. Make {an}/{ad} with fraction strips.", f"2. Lay strips for {bn}/{bd} under it.", "3. Same length: equivalent."]
        v = [f"1. Draw 2 bars of the same length: one in {ad} parts, one in {bd} parts.", f"2. Shade {an} and {bn}.",
             f"3. Each 1/{min(ad, bd) if op == '×' else ad} part is split into {k} equal parts, so both numbers are {op} {k}."]
        say = f"“Splitting every part into {k} makes {k} times as many parts and {k} times as many shaded. The amount stays the same.”"
    else:
        c = [f"1. Make {an}/{ad} with fraction strips.", f"2. Make {bn}/{bd} under it.", "3. The shaded lengths are not the same: not equivalent."]
        v = [f"1. Draw 2 bars of the same length: {ad} parts and {bd} parts.", f"2. Shade {an} and {bn}. Compare the lengths."]
        say = "“The top and the bottom must change by the same number. If not, the amount changes.”"
    _sup(p, tools, c, v, say)


_sup(L["prereq"][0], [FB(1, 2), FB(3, 6), FL([2, 6], ["1/2"])],
     ["1. Lay 1 half strip on the table.", "2. Lay sixth strips under it until they are the same length: 3."],
     ["1. Draw a bar in halves and a bar in sixths, the same length.", "2. Shade 1 half. Shade sixths to the same point: 3."],
     "“Each half splits into 3 sixths, so 1 half is 3 sixths.”")
_sup(L["prereq"][1], [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "multchart", "col": 4}],
     ["1. Make 20 counters into equal rows: 1, 2, 4, 5, 10, 20 rows work.", "2. Do the same with 24: 1, 2, 3, 4, 6, 8, 12, 24.", "3. Circle the numbers in both lists."],
     ["1. Write the 2 factor lists.", "2. Ring the shared ones: 1, 2, 4."], "“A common factor divides both numbers with no remainder.”")
_sup(L["prereq"][2], [FB(1, 2), FB(2, 4)], ["1. Lay a half strip on 2 quarter strips.", "2. They are the same length: yes."],
     ["1. Draw the 2 bars the same length.", "2. Draw a line down from the end of the shading."], "“Same shaded length means the same amount.”")
_sup(L["ido"][0], [FB(3, 4), FB(6, 8), FL([4, 8], ["3/4"])],
     ["1. Lay 3 quarter strips in a row.", "2. Lay eighth strips under them until the lengths match: 6."],
     ["1. On the fraction wall, put a ruler down from the end of 3 quarters.", "2. Count the eighths before the ruler: 6."],
     "“Each quarter is 2 eighths, so 3 quarters is 6 eighths.”")
ARROW(L["ido"][1], (3, 5), (12, 20), 4, "×", True)
ARROW(L["ido"][2], (2, 3), (8, 15), 4, "×", False)
_sup(L["wedo"][0], [FB(2, 3), FB(4, 6), FB(8, 12), FL([3, 6, 12], ["2/3"])],
     ["1. Lay 2 third strips.", "2. Under them, lay sixths to the same length: 4.", "3. Under them, lay twelfths: 8."],
     ["1. Put a ruler down from the end of 2 thirds on the wall.", "2. Count the sixths and the twelfths before it."],
     "“Each third is 2 sixths and 4 twelfths, so 2 thirds = 4 sixths = 8 twelfths.”")
ARROW(L["wedo"][1], (1, 3), (4, 12), 4, "×", True)
ARROW(L["wedo"][2], (8, 12), (2, 3), 4, "÷", True)
ARROW(L["wedo"][3], (2, 5), (12, 25), 5, "×", False)
_sup(L["youdo"][0], [FB(1, 2), FB(2, 4), FB(4, 8), FL([2, 4, 8], ["1/2"])],
     ["1. Lay 1 half strip.", "2. Lay quarters under it to the same length: 2. Then eighths: 4."],
     ["1. Put a ruler down from the end of the half on the wall.", "2. Count the quarters and eighths before it."],
     "“1 half is 2 quarters and 4 eighths: the same length.”")
_sup(L["youdo"][1], [FB(1, 3), FB(2, 6)], ["1. Lay a third strip on 2 sixth strips.", "2. Same length: Yes. Write 2 sixths."],
     ["1. Draw a line down from the end of the shaded third.", "2. Count the shaded sixths: 2."], "“Each third splits into 2 sixths.”")
ARROW(L["youdo"][2], (1, 5), (5, 25), 5, "×", True)
ARROW(L["youdo"][3], (4, 7), (8, 21), 2, "×", False)
ARROW(L["youdo"][4], (3, 21), (1, 7), 3, "÷", True)
_sup(L["youdo"][5], [FB(1, 8), FB(4, 32), {"k": "multchart", "col": 8}],
     ["1. Lay 1 eighth strip.", "2. For each card, ask: is the denominator 8 times the numerator?", "3. 4 × 8 = 32, 100 × 8 = 800, 5 × 8 = 40: circle those."],
     ["1. Read down the 8 column of the multiplication chart: 8, 16, 24, 32, 40.", "2. 1/8 = 2/16 = 3/24 = 4/32 = 5/40."],
     "“In every fraction equal to 1 eighth, the denominator is 8 times the numerator.”")
_sup(L["youdo"][6], [FB(16, 20), FB(20, 25), FB(4, 5)],
     ["1. Make 16/20 and 4/5 with fraction strips: same length.", "2. Make 20/25 and 4/5: same length.", "3. So 16/20 and 20/25 are the same amount."],
     ["1. Divide: 16/20 ÷ 4 is 4/5. 20/25 ÷ 5 is 4/5.", "2. Both are 4/5, so they are equivalent."],
     "“Two fractions equal to the same fraction are equal to each other.”")
_sup(L["youdo"][7], [FB(9, 12), FB(3, 4), {"k": "multchart", "col": 3}],
     ["1. Make 9/12 and 3/4 with fraction strips: the same length.", "2. Test each card with × or ÷ on top and bottom."],
     ["1. 3/4 = 18/24 (× 6 top and bottom); 3/4 = 81/108 (× 27 top and bottom).", "2. 12/15 is + 3 (not equivalent); 36/60 is 3/5 (not)."],
     "“We find the number for the top and check the bottom uses the same number.”")
ARROW(L["exit"][0], (3, 4), (12, 16), 4, "×", True)
_sup(L["exit"][1], [FB(5, 7), FB(10, 14), {"k": "multchart", "col": 7}],
     ["1. Make 5/7 and 10/14 with strips: the same length.", "2. 6/8 is not: + 1 is adding."],
     ["1. 5 × 2 = 10 and 7 × 2 = 14. 5 × 10 = 50 and 7 × 10 = 70.", "2. 5 + 1 = 6 and 7 + 1 = 8: adding changes the amount."],
     "“Multiply top and bottom by the same number. Adding does not keep the amount.”")

_warm(L, [
    _gd(intro="In this box we multiply 9 × 7.", point="9 × 7 is 10 groups of 7 take away 1 group: 70 − 7 = 63.",
        steps=["10 × 7 = 70.", "Take away 1 seven: 63."], ell="Frame: “9 times 7 is ___.”", tier2="Multiplication chart: column 9, down to row 7.",
        watch="Writing 72 or 56. Response: “10 sevens, then take 1 seven away.”", tools=[{"k": "multchart", "col": 9, "row": 7}],
        support=dict(concrete=["Make 10 rows of 7 counters.", "Take 1 row away. Count: 63."], visual=["Draw a 10 by 7 array. Cross out 1 row."],
                     say="“9 sevens is 1 seven less than 10 sevens.”", tools=[{"k": "array", "rows": 9, "cols": 7, "showTotal": True}])),
    _gd(intro="In this box we compare 1 third and 1 fifth.", point="The same whole split into 3 parts gives bigger parts than split into 5, so 1 third is greater.",
        steps=["Look at the 2 bars.", "Thirds are bigger parts.", "Circle 1/3."], ell="Frame: “1/3 is greater because ___.”", tier2="Fraction strips: lay 1 third on 1 fifth.",
        watch="Circling 1/5 because 5 is bigger. Response: “More parts means smaller parts.”", tools=[{"k": "fractionbar", "den": 3, "shaded": 1}, {"k": "fractionbar", "den": 5, "shaded": 1}],
        support=dict(concrete=["Cut 2 same paper strips into 3 and 5 equal parts.", "Compare 1 part of each."], visual=["Draw 2 bars the same length: thirds and fifths.", "Shade 1 part of each."],
                     say="“The more parts we cut, the smaller each part.”", tools=[{"k": "fractionlines", "dens": [3, 5], "marks": ["1/3", "1/5"]}])),
    _gd(intro="In this box we round 6,750 to the nearest 1,000.", point="6,750 is between 6,000 and 7,000. It is past 6,500, halfway, so it rounds to 7,000.",
        steps=["Find the 2 thousands: 6,000 and 7,000.", "Halfway is 6,500.", "6,750 is past it: 7,000."], ell="Frame: “6,750 is closer to ___.”",
        tier2="A number line from 6,000 to 7,000.", watch="Writing 6,000. Response: “Is 6,750 before or after 6,500?”",
        tools=[{"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": [6000, 6500, 7000], "marks": [6750]}],
        support=dict(concrete=["Put a counter at 6,750 on a 6,000 to 7,000 number line.", "Which end is closer?"], visual=["Draw the number line with 6,500 in the middle.", "Mark 6,750."],
                     say="“Past halfway rounds up.”", tools=[{"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": [6000, 6500, 7000], "marks": [6750]}])),
    _gd(intro="In this box we divide 56 by 7.", point="56 ÷ 7 asks how many 7s make 56. 7 × 8 = 56, so the answer is 8.",
        steps=["Think: 7 times what is 56?", "7 × 8 = 56.", "Write 8."], ell="Frame: “56 divided by 7 is ___.”", tier2="Multiplication chart: column 7, find 56.",
        watch="Writing 7 or 9. Response: “Check: 7 × 8.”", tools=[{"k": "multchart", "col": 7, "row": 8}],
        support=dict(concrete=["Share 56 counters into 7 equal groups.", "Count one group: 8."], visual=["Draw 7 groups. Put 8 dots in each. Count to 56."],
                     say="“Division undoes multiplication: 7 × 8 = 56, so 56 ÷ 7 = 8.”", tools=[{"k": "equalgroups", "groups": 7, "each": 8, "total": 56}])),
])


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "row": 7}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 9}],
        [{"k": "fractionbar", "den": 3, "shaded": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 3, "labels": "ends", "marks": [{"at": "1/3"}]}, {"k": "fractionstrips", "dens": [1, 3, 5], "shade": {"3": 1}}],
        [{"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": [6000, 6500, 7000], "marks": [6750]}, {"k": "pvchart", "digits": 6750}],
        [{"k": "multchart", "col": 7, "row": 8}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}, {"k": "equalgroups", "groups": 7, "each": 8, "total": 56}],
    ],
    "prereq": [
        [{"k": "fractionstrips", "dens": [1, 2, 6], "shade": {"2": 1}}, {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1, "label": "Fraction bar: 1/2"}, {"k": "fractionlines", "dens": [2, 6], "marks": ["1/2"]}],
        [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 4}, {"k": "grid", "cols": 5, "rows": 4}],
        [{"k": "fractionstrips", "dens": [1, 2, 4], "shade": {"2": 1}}, {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1, "label": "Fraction bar: 1/2"}, {"k": "numberline", "from": 0, "to": 1, "den": 2, "labels": "ends", "marks": [{"at": "1/2"}]}],
    ],
    "ido": [
        [{"k": "fractionstrips", "dens": [1, 4, 8], "shade": {"4": 3}}, {"k": "fractionbar", "den": 4, "shaded": 3, "bars": 1, "label": "Fraction bar: 3/4"}, {"k": "fractionlines", "dens": [4, 8], "marks": ["3/4"]}],
        [{"k": "fractionstrips", "dens": [1, 5, 20], "shade": {"5": 3}}, {"k": "fractionbar", "den": 5, "shaded": 3, "bars": 1, "label": "Fraction bar: 3/5"}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "3/5"}]}],
        [{"k": "fractionstrips", "dens": [1, 3, 15], "shade": {"3": 2}}, {"k": "fractionbar", "den": 3, "shaded": 2, "bars": 1, "label": "Fraction bar: 2/3"}, {"k": "numberline", "from": 0, "to": 1, "den": 3, "labels": "ends", "marks": [{"at": "2/3"}]}],
    ],
    "wedo": [
        [{"k": "fractionstrips", "dens": [1, 3, 6, 12], "shade": {"3": 2}}, {"k": "fractionbar", "den": 3, "shaded": 2, "bars": 1, "label": "Fraction bar: 2/3"}, {"k": "fractionlines", "dens": [3, 6, 12], "marks": ["2/3"]}],
        [{"k": "fractionstrips", "dens": [1, 3, 12], "shade": {"3": 1}}, {"k": "fractionbar", "den": 3, "shaded": 1, "bars": 1, "label": "Fraction bar: 1/3"}, {"k": "numberline", "from": 0, "to": 1, "den": 3, "labels": "ends", "marks": [{"at": "1/3"}]}],
        [{"k": "fractionstrips", "dens": [1, 3, 12], "shade": {"12": 8}}, {"k": "fractionbar", "den": 12, "shaded": 8, "bars": 1, "label": "Fraction bar: 8/12"}, {"k": "numberline", "from": 0, "to": 1, "den": 12, "labels": "ends", "marks": [{"at": "8/12"}]}],
        [{"k": "fractionstrips", "dens": [1, 5, 25], "shade": {"5": 2}}, {"k": "fractionbar", "den": 5, "shaded": 2, "bars": 1, "label": "Fraction bar: 2/5"}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "2/5"}]}],
    ],
    "youdo": [
        [{"k": "fractionstrips", "dens": [1, 2, 4, 8], "shade": {"2": 1}}, {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1, "label": "Fraction bar: 1/2"}, {"k": "fractionlines", "dens": [2, 4, 8], "marks": ["1/2"]}],
        [{"k": "fractionstrips", "dens": [1, 3, 6], "shade": {"3": 1}}, {"k": "fractionbar", "den": 3, "shaded": 1, "bars": 1, "label": "Fraction bar: 1/3"}, {"k": "numberline", "from": 0, "to": 1, "den": 3, "labels": "ends", "marks": [{"at": "1/3"}]}],
        [{"k": "fractionstrips", "dens": [1, 5, 25], "shade": {"5": 1}}, {"k": "fractionbar", "den": 5, "shaded": 1, "bars": 1, "label": "Fraction bar: 1/5"}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "1/5"}]}],
        [{"k": "fractionstrips", "dens": [1, 7, 21], "shade": {"7": 4}}, {"k": "fractionbar", "den": 7, "shaded": 4, "bars": 1, "label": "Fraction bar: 4/7"}, {"k": "numberline", "from": 0, "to": 1, "den": 7, "labels": "ends", "marks": [{"at": "4/7"}]}],
        [{"k": "fractionstrips", "dens": [1, 7, 21], "shade": {"21": 3}}, {"k": "fractionbar", "den": 21, "shaded": 3, "bars": 1, "label": "Fraction bar: 3/21"}, {"k": "numberline", "from": 0, "to": 1, "den": 21, "labels": "ends", "marks": [{"at": "3/21"}]}],
        [{"k": "fractionstrips", "dens": [1, 8, 32], "shade": {"8": 1}}, {"k": "fractionbar", "den": 8, "shaded": 1, "bars": 1, "label": "Fraction bar: 1/8"}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "1/8"}]}],
        [{"k": "fractionstrips", "dens": [1, 5, 20, 25], "shade": {"20": 16}}, {"k": "fractionbar", "den": 20, "shaded": 16, "bars": 1, "label": "Fraction bar: 16/20"}, {"k": "numberline", "from": 0, "to": 1, "den": 20, "labels": "ends", "marks": [{"at": "16/20"}]}],
        [{"k": "fractionstrips", "dens": [1, 4, 12], "shade": {"12": 9}}, {"k": "fractionbar", "den": 12, "shaded": 9, "bars": 1, "label": "Fraction bar: 9/12"}, {"k": "numberline", "from": 0, "to": 1, "den": 12, "labels": "ends", "marks": [{"at": "9/12"}]}],
    ],
    "exit": [
        [{"k": "fractionstrips", "dens": [1, 4, 16], "shade": {"4": 3}}, {"k": "fractionbar", "den": 4, "shaded": 3, "bars": 1, "label": "Fraction bar: 3/4"}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "3/4"}]}],
        [{"k": "fractionstrips", "dens": [1, 7, 14], "shade": {"7": 5}}, {"k": "fractionbar", "den": 7, "shaded": 5, "bars": 1, "label": "Fraction bar: 5/7"}, {"k": "numberline", "from": 0, "to": 1, "den": 7, "labels": "ends", "marks": [{"at": "5/7"}]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}),
        ([{"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 1}}, {"k": "fractionbar", "den": 3, "shaded": 1}], {"k": "fractionbar", "den": 3, "shaded": 1}),
        ({"k": "pvchart", "digits": 6750}, {"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": [6000, 6500, 7000], "marks": [6750]}),
        ([{"k": "sharemat", "total": 56, "groups": 7, "mode": "share", "answer": 8}, {"k": "equalgroups", "groups": 7, "each": 8, "total": 56}], {"k": "array", "rows": 7, "cols": 8, "showTotal": True}),
    ],
    "prereq": [
        ([{"k": "fractionstrips", "dens": [1, 2], "shade": {"2": 1}}, {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1, "label": "Fraction bar: 1/2"}], {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1, "label": "Fraction bar: 1/2"}),
        ({"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}),
        ([{"k": "fractionstrips", "dens": [1, 2], "shade": {"2": 1}}, {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1, "label": "Fraction bar: 1/2"}], {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1, "label": "Fraction bar: 1/2"}),
    ],
    "ido": [
        ([{"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 3}}, {"k": "fractionbar", "den": 4, "shaded": 3, "bars": 1, "label": "Fraction bar: 3/4"}], {"k": "fractionbar", "den": 4, "shaded": 3, "bars": 1, "label": "Fraction bar: 3/4"}),
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 3}}, {"k": "fractionbar", "den": 5, "shaded": 3, "bars": 1, "label": "Fraction bar: 3/5"}], {"k": "fractionbar", "den": 5, "shaded": 3, "bars": 1, "label": "Fraction bar: 3/5"}),
        ([{"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 2}}, {"k": "fractionbar", "den": 3, "shaded": 2, "bars": 1, "label": "Fraction bar: 2/3"}], {"k": "fractionbar", "den": 3, "shaded": 2, "bars": 1, "label": "Fraction bar: 2/3"}),
    ],
    "wedo": [
        ([{"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 2}}, {"k": "fractionbar", "den": 3, "shaded": 2, "bars": 1, "label": "Fraction bar: 2/3"}], {"k": "fractionbar", "den": 3, "shaded": 2, "bars": 1, "label": "Fraction bar: 2/3"}),
        ([{"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 1}}, {"k": "fractionbar", "den": 3, "shaded": 1, "bars": 1, "label": "Fraction bar: 1/3"}], {"k": "fractionbar", "den": 3, "shaded": 1, "bars": 1, "label": "Fraction bar: 1/3"}),
        ([{"k": "fractionstrips", "dens": [1, 12], "shade": {"12": 8}}, {"k": "fractionbar", "den": 12, "shaded": 8, "bars": 1, "label": "Fraction bar: 8/12"}], {"k": "fractionbar", "den": 12, "shaded": 8, "bars": 1, "label": "Fraction bar: 8/12"}),
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 2}}, {"k": "fractionbar", "den": 5, "shaded": 2, "bars": 1, "label": "Fraction bar: 2/5"}], {"k": "fractionbar", "den": 5, "shaded": 2, "bars": 1, "label": "Fraction bar: 2/5"}),
    ],
    "youdo": [
        ({"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1, "label": "Fraction bar: 1/2"}, {"k": "fractionbar", "den": 4, "shaded": 2, "bars": 1, "label": "Fraction bar: 2/4"}),
        ([{"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 1}}, {"k": "fractionbar", "den": 3, "shaded": 1, "bars": 1, "label": "Fraction bar: 1/3"}], {"k": "numberline", "from": 0, "to": 1, "den": 3, "labels": "ends", "marks": [{"at": "1/3"}]}),
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 1}}, {"k": "fractionbar", "den": 5, "shaded": 1, "bars": 1, "label": "Fraction bar: 1/5"}], {"k": "fractionbar", "den": 5, "shaded": 1, "bars": 1, "label": "Fraction bar: 1/5"}),
        ([{"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 4}}, {"k": "fractionbar", "den": 7, "shaded": 4, "bars": 1, "label": "Fraction bar: 4/7"}], {"k": "fractionbar", "den": 7, "shaded": 4, "bars": 1, "label": "Fraction bar: 4/7"}),
        ([{"k": "fractionstrips", "dens": [1, 21], "shade": {"21": 3}}, {"k": "fractionbar", "den": 21, "shaded": 3, "bars": 1, "label": "Fraction bar: 3/21"}], {"k": "fractionbar", "den": 21, "shaded": 3, "bars": 1, "label": "Fraction bar: 3/21"}),
        ({"k": "fractionbar", "den": 8, "shaded": 1, "bars": 1, "label": "Fraction bar: 1/8"}, {"k": "fractionbar", "den": 32, "shaded": 4, "bars": 1, "label": "Fraction bar: 4/32"}),
        ([{"k": "fractionstrips", "dens": [1, 20], "shade": {"20": 16}}, {"k": "fractionbar", "den": 20, "shaded": 16, "bars": 1, "label": "Fraction bar: 16/20"}], {"k": "fractionbar", "den": 20, "shaded": 16, "bars": 1, "label": "Fraction bar: 16/20"}),
        ([{"k": "fractionstrips", "dens": [1, 12], "shade": {"12": 9}}, {"k": "fractionbar", "den": 12, "shaded": 9, "bars": 1, "label": "Fraction bar: 9/12"}], {"k": "fractionbar", "den": 12, "shaded": 9, "bars": 1, "label": "Fraction bar: 9/12"}),
    ],
    "exit": [
        ([{"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 3}}, {"k": "fractionbar", "den": 4, "shaded": 3, "bars": 1, "label": "Fraction bar: 3/4"}], {"k": "fractionbar", "den": 4, "shaded": 3, "bars": 1, "label": "Fraction bar: 3/4"}),
        ([{"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 5}}, {"k": "fractionbar", "den": 7, "shaded": 5, "bars": 1, "label": "Fraction bar: 5/7"}], {"k": "fractionbar", "den": 7, "shaded": 5, "bars": 1, "label": "Fraction bar: 5/7"}),
    ],
})
# ---- end best tools ----
