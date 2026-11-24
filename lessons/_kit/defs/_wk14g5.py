"""Shared helpers for the G5 W14 lessons (WRM Y6 Autumn Block 3, Fractions A, Steps 1 to 5):
equivalent fractions and simplifying, equivalent fractions on a number line, compare and order (denominator),
compare and order (numerator), add and subtract simple fractions.
Not a lesson (the leading underscore keeps it from auto-loading). Builds on defs/_g4_fractions_b.py,
defs/g4_recognise_equivalent_fractions.py and defs/_cc_b5.py (imported, never edited).
New here: a small coordinate grid for warm-ups, factor lists, a fraction wall wrapper, Arabic key words for the
fraction words the word bank does not have yet, and P / learn notes that take those words."""
import svg
from lessons import BOX, SBOX, choices, _gd  # noqa: F401
from defs.g4_recognise_equivalent_fractions import wall as _wall, arrows, _frac, F  # noqa: F401
from defs._g4_fractions_b import (xeq as _xeq, fbars as _fbars, R, nline, cards2, bubble, row, col, caption, order_row,  # noqa: F401
                                  C1, C2, C3, C4, C5)
from defs._cc_b5 import (AR as _AR, P as _P, guide, finish5, warm_note, frame, vis, T, INK, BLUE as DBLUE)  # noqa: F401
import wordbank as W

# Arabic key words (key words only). From wordbank.py where it has them; the last four are not in the word bank yet
# (flagged for Tim).
AR = dict(_AR)
for _w in ["equivalent fractions", "simplify", "common factor", "factor", "common multiple", "multiple", "order",
           "interval", "half", "sum", "difference", "greatest", "smallest"]:
    AR[_w] = f"{W.ar(_w)} ({W.translit(_w)})"
AR.update({
    "simplest form": "أبسط صورة (absat sura)",
    "common denominator": "مقام مشترك (maqam mushtarak)",
    "common numerator": "بسط مشترك (bast mushtarak)",
    "fraction wall": "جدار الكسور (jidar al-kusur)",
})


def P(*a, ar=(), **kw):
    """_cc_b5.P with this lesson set's Arabic words."""
    d = _P(*a, **kw)
    if ar:
        d["ell"] = d["ell"].rstrip(".") + ". Arabic: " + ", ".join(f"{w} {AR[w]}" for w in ar) + "."
    return d


def learn_note(words, point, say, student, tier2, watch, ar=()):
    ell = "Say each word. Students repeat. Point to the picture."
    if ar:
        ell += " Arabic: " + ", ".join(f"{w} {AR[w]}" for w in ar) + "."
    return _gd(intro=f"In this part we learn 3 words: {', '.join(words)}.", point=point,
               steps=["Say each word. Students repeat it.", "Point to the picture for each word.", "Read the rule together.",
                      "Say the stem: choral, partner, alone."],
               say=say, student=student, ell=ell, tier2=tier2, watch=watch)


# ---------------------------------------------------------------- tools (TOOLS_SPEC.md)
def FB(den, shaded, bars=None):
    d = {"k": "fractionbar", "den": den, "shaded": shaded}
    if bars:
        d["bars"] = bars
    return d


def FL(dens, marks=(), to=1):
    d = {"k": "fractionlines", "dens": list(dens), "to": to}
    if marks:
        d["marks"] = list(marks)
    return d


def NL(den, to=1, marks=(), jumps=()):
    d = {"k": "numberline", "from": 0, "to": to, "den": den}
    if marks:
        d["marks"] = list(marks)
    if jumps:
        d["jumps"] = [list(j) for j in jumps]
    return d


def MC(col, row=None):
    d = {"k": "multchart", "col": col}
    if row:
        d["row"] = row
    return d


# ---------------------------------------------------------------- pictures
import re as _re
_BOXRE = _re.compile(r'<rect (?:data-cell="1" )?x="([-\d.]+)" y="([-\d.]+)" width="([\d.]+)" height="([\d.]+)" fill="white" stroke="#222" stroke-width="2" rx="3"/>')


def cellfix(s):
    """A blank stacked fraction is 2 boxes of the same size; 2 or more of them look like a number track to the sheet
    (4 same-size boxes) and get the whole page width. Draw each denominator box a little wider (1.2 times) so a row of
    blank fractions is read as fractions, not a track."""
    rs = list(_BOXRE.finditer(s))
    out, last = [], 0
    for i, m in enumerate(rs):
        x, y, w, h = (float(v) for v in m.groups())
        prev = rs[i - 1] if i else None
        if prev and abs(float(prev.group(1)) - x) < 0.5 and float(prev.group(2)) < y and abs(float(prev.group(3)) - w) < 0.5:
            nw = w * 1.2
            out.append(s[last:m.start()] + f'<rect x="{x - (nw - w) / 2:.1f}" y="{y}" width="{nw:.1f}" height="{h}" fill="white" stroke="#222" stroke-width="2" rx="3"/>')
            last = m.end()
    out.append(s[last:])
    return mark("".join(out))


def mark(s):
    """Mark the smallest write-in box as the picture's one explicit cell (data-cell="1"): the sheet then sizes the
    picture by that box and never reads a row of blank fractions as a number track."""
    s = s.replace(' data-cell="1"', '')
    rs = list(_BOXRE.finditer(s))
    if not rs:
        return s
    m = min(rs, key=lambda m: float(m.group(4)))
    return s[:m.start()] + m.group(0).replace('<rect ', '<rect data-cell="1" ', 1) + s[m.end():]


def xeq(*a, **kw):
    return cellfix(_xeq(*a, **kw))


_OFF = lambda s: s.replace('fill="white" stroke="#222" stroke-width="2"/>', 'fill="#fefefe" stroke="#222" stroke-width="2"/>')


def fbars(*a, **kw):
    """_g4_fractions_b.fbars, with the empty parts off-white: they are parts to look at (or shade), not number cells,
    so the sheet does not size them as write-in boxes or read a row of them as a number track."""
    return _OFF(_fbars(*a, **kw))


def cmp(a, b, fs=40, sym=None):
    """a ○ b to fill with < > = (sym given = filled in, for a model)."""
    return xeq([a, ("o", sym) if sym else "o", b], fs=fs, write=sym is None)


def pair(a, b, fill=(C1, C2), unit=330, h=48, write=False, fs=34, label=True):
    """Two aligned bars of the same length: a = (n, d), b = (n, d). write=True: blank bars to shade."""
    rows = [R(a[1], 0 if write else a[0], fill=fill[0], lab=a), R(b[1], 0 if write else b[0], fill=fill[1], lab=b)]
    return fbars(rows, unit=unit, h=h, gap=12, fs=fs, write=write, label=label)


def wall(dens, w=520, h=48, fs=17):
    """A fraction wall: 1 whole, then one row per denominator in dens, unit fraction labels in every part."""
    return _OFF(_wall([(d, 0) for d in dens], w=w, h=h, fs=fs))


def factors(rows, fs=28, ring=(), word="Factors"):
    """Factor lists, one line each: rows = [(n, [factors])]. ring = factors to circle (a teacher model)."""
    lh = fs * 1.9
    body = ""
    W = 0
    for i, (n, fs_) in enumerate(rows):
        y = 8 + i * lh + fs
        lab = f"{word} of {n}:"
        body += f'<text x="8" y="{y:.1f}" font-family="{F}" font-size="{fs}" font-weight="700">{lab}</text>'
        x = 8 + len(lab) * fs * 0.52 + 18
        for f in fs_:
            t = str(f)
            cx = x + len(t) * fs * 0.3
            if f in ring:
                body += f'<circle cx="{cx:.1f}" cy="{y - fs*0.35:.1f}" r="{fs*0.72:.1f}" fill="none" stroke="#E08A1E" stroke-width="3"/>'
            body += f'<text x="{cx:.1f}" y="{y:.1f}" font-family="{F}" font-size="{fs}" text-anchor="middle">{t}</text>'
            x += len(t) * fs * 0.6 + fs * 0.9
        W = max(W, x)
    return svg._svg(round(W + 8), round(16 + len(rows) * lh), body)


def blank_factors(nums, fs=28, cells=6):
    """'Factors of n:' with a row of empty boxes to write in, one line each."""
    lh = fs * 2.1
    body = ""
    W = 0
    for i, n in enumerate(nums):
        y = 10 + i * lh
        lab = f"Factors of {n}:"
        body += f'<text x="8" y="{y + fs*1.05:.1f}" font-family="{F}" font-size="{fs}" font-weight="700">{lab}</text>'
        x = 8 + len(lab) * fs * 0.52 + 18
        for k in range(cells):
            body += f'<rect x="{x:.1f}" y="{y:.1f}" width="{fs*1.5:.1f}" height="{fs*1.45:.1f}" rx="3" fill="white" stroke="#222" stroke-width="2"/>'
            x += fs * 1.5 + 8
        W = max(W, x)
    s = svg._svg(round(W + 8), round(14 + len(nums) * lh), body)
    return s.replace('<svg ', '<svg data-write="1" ', 1)


def coord(points, n=6, cell=34, write=False):
    """A first-quadrant grid 0 to n with labeled points: points = [(label, x, y)]. write=True: students plot."""
    x0, y0 = 40, 10
    body = ""
    for i in range(n + 1):
        x = x0 + i * cell
        y = y0 + i * cell
        body += f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y0 + n*cell}" stroke="#bbb" stroke-width="1.4"/>'
        body += f'<line x1="{x0}" y1="{y}" x2="{x0 + n*cell}" y2="{y}" stroke="#bbb" stroke-width="1.4"/>'
        body += f'<text x="{x}" y="{y0 + n*cell + 24}" font-family="{F}" font-size="18" text-anchor="middle">{i}</text>'
        body += f'<text x="{x0 - 12}" y="{y0 + (n - i)*cell + 6}" font-family="{F}" font-size="18" text-anchor="end">{i}</text>'
    body += f'<line x1="{x0}" y1="{y0 + n*cell}" x2="{x0 + n*cell + 8}" y2="{y0 + n*cell}" stroke="#222" stroke-width="2.6"/>'
    body += f'<line x1="{x0}" y1="{y0 + n*cell}" x2="{x0}" y2="{y0 - 6}" stroke="#222" stroke-width="2.6"/>'
    for lab, px, py in points:
        cx, cy = x0 + px * cell, y0 + (n - py) * cell
        body += f'<circle cx="{cx}" cy="{cy}" r="6" fill="#d12f2f"/>'
        body += f'<text x="{cx + 9}" y="{cy - 8}" font-family="{F}" font-size="22" font-weight="700" fill="#d12f2f">{lab}</text>'
    s = svg._svg(x0 + n * cell + 20, y0 + n * cell + 32, body)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


def machine(start, ops, fs=30):
    """A function machine row: start → [op] → [op] → box."""
    body, x = "", 8
    cy = fs * 1.2 + 6
    def txt(x, t, w="700"):
        return f'<text x="{x:.1f}" y="{cy + fs*0.35:.1f}" font-family="{F}" font-size="{fs}" font-weight="{w}" text-anchor="middle">{t}</text>'
    w0 = len(str(start)) * fs * 0.62 + 10
    body += txt(x + w0 / 2, start)
    x += w0
    for op in ops + [None]:
        body += f'<line x1="{x + 6:.1f}" y1="{cy}" x2="{x + 40:.1f}" y2="{cy}" stroke="#222" stroke-width="3"/>'
        body += f'<polygon points="{x + 48:.1f},{cy} {x + 36:.1f},{cy - 8} {x + 36:.1f},{cy + 8}" fill="#222"/>'
        x += 54
        if op is None:
            body += f'<rect x="{x:.1f}" y="{cy - fs*0.9:.1f}" width="{fs*2.4:.1f}" height="{fs*1.8:.1f}" rx="4" fill="white" stroke="#222" stroke-width="2.4"/>'
            x += fs * 2.4
        else:
            bw = len(op) * fs * 0.6 + 30
            body += f'<rect x="{x:.1f}" y="{cy - fs*1.1:.1f}" width="{bw:.1f}" height="{fs*2.2:.1f}" rx="10" fill="#fff3c4" stroke="#222" stroke-width="2.2"/>'
            body += txt(x + bw / 2, op)
            x += bw
    s = svg._svg(round(x + 8), round(cy * 2), body)
    return s.replace('<svg ', '<svg data-write="1" ', 1)


# ---------------------------------------------------------------- number lines (Step 2)
def eqline(d, hi=1, w=320, fs=40, labs=None, boxes=(), arrows=(), top=None, toplabs=None, bar=None, hops=(),
           letters=None, ends=True):
    """A number line 0 to hi with a tick at every 1/d.
    labs {step: (n, d) or text}: labels under ticks. boxes: steps with an empty stacked fraction under them.
    arrows: steps with a red arrow pointing down to the tick. top: a second denominator, its ticks drawn above the
    line in blue (the same points, a second name). toplabs {k: (n, top)}: labels above those ticks.
    bar (bd, bk): a fraction bar above the line, one whole long, bk of bd parts shaded.
    hops [(a, b)]: jumps from step a to step b drawn above the line. letters {step: 'A'}: lettered points."""
    n = d * hi
    x0 = 34
    step = w / n
    X = lambda i: x0 + i * step
    up = 14
    if bar: up += 64
    if top: up += 18 + (fs * 2.3 if toplabs else 0)
    if hops: up += 64
    if arrows or letters: up += 50
    y = up + 20
    body = ""
    if bar:
        bd, bk = bar
        bw = w / hi / bd
        for k in range(bd):
            body += (f'<rect x="{x0 + k*bw:.1f}" y="10" width="{bw:.1f}" height="46" fill="{C2 if k < bk else "#fefefe"}" '
                     f'stroke="#222" stroke-width="2.2"/>')
        body += f'<line x1="{x0 + bk*bw:.1f}" y1="10" x2="{x0 + bk*bw:.1f}" y2="{y}" stroke="#d12f2f" stroke-width="2.4" stroke-dasharray="6 5"/>'
    body += f'<line x1="{x0 - 14}" y1="{y}" x2="{x0 + w + 14}" y2="{y}" stroke="#222" stroke-width="3"/>'
    for i in range(n + 1):
        whole = i % d == 0
        t = 17 if whole else 12
        body += f'<line x1="{X(i):.1f}" y1="{y - t}" x2="{X(i):.1f}" y2="{y + t}" stroke="#222" stroke-width="{3.2 if whole else 2.4}"/>'
    if top:
        tstep = w / (top * hi)
        for k in range(top * hi + 1):
            xx = x0 + k * tstep
            body += f'<line x1="{xx:.1f}" y1="{y - 30}" x2="{xx:.1f}" y2="{y}" stroke="{DBLUE}" stroke-width="3.6"/>'
            if toplabs and k in toplabs:
                body += _lab(xx, y - 40 - fs * 1.05, toplabs[k], fs, DBLUE)
    if hops:
        for a, b in hops:
            xa, xb = X(a), X(b)
            m = (xa + xb) / 2
            body += (f'<path d="M {xa:.1f} {y - 6} Q {m:.1f} {y - 110} {xb:.1f} {y - 6}" fill="none" stroke="#d12f2f" stroke-width="3.2"/>'
                     f'<polygon points="{xb:.1f},{y - 5} {xb - 13:.1f},{y - 17} {xb - 3:.1f},{y - 20}" fill="#d12f2f"/>')
    for i in arrows:
        body += (f'<line x1="{X(i):.1f}" y1="{y - 62}" x2="{X(i):.1f}" y2="{y - 22}" stroke="#d12f2f" stroke-width="3.4"/>'
                 f'<polygon points="{X(i):.1f},{y - 16} {X(i) - 9:.1f},{y - 30} {X(i) + 9:.1f},{y - 30}" fill="#d12f2f"/>')
    for i, t in (letters or {}).items():
        body += (f'<circle cx="{X(i):.1f}" cy="{y}" r="7" fill="#d12f2f"/>'
                 f'<text x="{X(i):.1f}" y="{y - 26}" font-family="{F}" font-size="{fs}" font-weight="700" fill="#d12f2f" text-anchor="middle">{t}</text>')
    low = y + 22 + fs * 1.1
    if ends:
        for i in range(0, n + 1, d):
            if i not in (labs or {}) and i not in boxes:
                body += f'<text x="{X(i):.1f}" y="{y + 26 + fs:.1f}" font-family="{F}" font-size="{fs + 4}" font-weight="700" text-anchor="middle">{i // d}</text>'
    for i, v in (labs or {}).items():
        body += _lab(X(i), low, v, fs)
    for i in boxes:
        body += _frac(X(i), low, None, None, fs)
    H = low + fs * 1.15 + 8 if (labs or boxes) else y + 30 + fs + 6
    s = cellfix(svg._svg(round(x0 + w + 30), round(H), body))
    return s.replace('<svg ', '<svg data-write="1" ', 1) if boxes else s


def _lab(x, cy, v, fs, fill="#222"):
    """a stacked fraction (n, d) or a plain text label centered at x (cy = the fraction line)."""
    if isinstance(v, tuple):
        return _frac(x, cy, v[0], v[1], fs).replace('fill="#222"', f'fill="{fill}"') if fill != "#222" else _frac(x, cy, v[0], v[1], fs)
    return f'<text x="{x:.1f}" y="{cy + fs*0.4:.1f}" font-family="{F}" font-size="{fs + 4}" font-weight="700" fill="{fill}" text-anchor="middle">{v}</text>'


# ---------------------------------------------------------------- flat stacking
def _parts(svgs):
    import re
    out = []
    for x in svgs:
        w = float(re.search(r'width="([\d.]+)"', x).group(1)); h = float(re.search(r'height="([\d.]+)"', x).group(1))
        vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', x).group(1).replace(",", " ").split()]
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', x.strip())
        out.append((w, h, vb, inner))
    return out


def _g(x, y, w, h, vb, inner):
    sx, sy = w / vb[2], h / vb[3]
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({sx:.4f} {sy:.4f}) translate({-vb[0]} {-vb[1]})">{inner}</g>'


def col(*svgs, gap=10):
    """Pictures one under another, centered, in ONE flat svg (no nested svg), so the sheet sizes the whole picture
    by its smallest write-in box. Keeps data-write if any part has it."""
    ps = _parts(svgs)
    W = max(p[0] for p in ps)
    body, y = "", 0
    for w, h, vb, inner in ps:
        body += _g((W - w) / 2, y, w, h, vb, inner)
        y += h + gap
    out = mark(svg._svg(round(W), round(y - gap), body))
    return out.replace('<svg ', '<svg data-write="1" ', 1) if any('data-write' in x for x in svgs) else out


def row(*svgs, gap=24):
    """Pictures side by side, centered vertically, in ONE flat svg."""
    ps = _parts(svgs)
    H = max(p[1] for p in ps)
    body, x = "", 0
    for w, h, vb, inner in ps:
        body += _g(x, (H - h) / 2, w, h, vb, inner)
        x += w + gap
    out = mark(svg._svg(round(x - gap), round(H), body))
    return out.replace('<svg ', '<svg data-write="1" ', 1) if any('data-write' in x for x in svgs) else out


def order(n=3, sym="<", fs=32, asc=True):
    """n blank fractions with sym between, under a caption 'smallest → greatest' (or 'greatest → smallest')."""
    items = []
    for i in range(n):
        items.append((None, None))
        if i < n - 1:
            items.append(sym)
    t = "smallest  →  greatest" if asc else "greatest  →  smallest"
    return col(caption(t, fs=24), xeq(items, fs=fs, gap=14), gap=4)
