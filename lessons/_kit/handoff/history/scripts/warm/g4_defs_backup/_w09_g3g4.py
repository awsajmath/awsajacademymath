"""Shared drawings for the W09 G3/G4 lessons (mixed numbers, improper fractions, equivalent fractions on a number
line, non-unit fractions, primes, multiples of 10/100/1,000 and the 4.OA.C.5 pattern lessons).
Not a lesson file (leading underscore). Builds on defs/_g4_fractions_b.py, defs/_g4_fractions.py and
defs/g4_recognise_equivalent_fractions.py (imported, never edited)."""
import svg
from defs.g4_recognise_equivalent_fractions import _box, _frac, F, BLUE, ORANGE
from defs._g4_fractions_b import xeq, fbars, R, cards2, order_row, bubble, caption, row, col, C1, C2, C3, C4, C5, RED
from defs._g4_fractions import _tok, _tok_w

M = lambda w, n, d: ("m", w, n, d)
O = "o"


def _wr(s, on=True):
    return s.replace('<svg ', '<svg data-write="1" ', 1) if on and 'data-write' not in s[:140] else s


def _t(x, y, t, fs=22, w="700", fill="#222", anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{F}" font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'


# ---------------------------------------------------------------- mixed numbers
def mbars(rows, d, nb, unit=120, h=40, fs=28, write=False, labels=True):
    """Rows of mixed numbers as whole bars side by side (same length bars, so the amounts line up).
    rows = list of (wholes, numerator); each row gets its own colour. labels: False = a box to write the number."""
    rs = []
    for i, (w, n) in enumerate(rows):
        lab = M(w, n, d) if n else (w * d, d)
        rs.append(R(d, w * d + n, nb=nb, fill=[C1, C2, C3, C4][i % 4], lab=lab))
    return fbars(rs, unit=unit, h=h, gap=12, fs=fs, bgap=10, write=write, label=labels)


def cmp(a, b, fs=42, sym=None):
    """a ○ b with an empty circle to write < > =; sym fills it."""
    return xeq([a, (O, sym) if sym else O, b], fs=fs, write=sym is None)


def nl(d, lo, hi, w=600, fs=24, marks=None, boxes=(), arrows=None, top=None, write=False, label_all=False):
    """A number line from lo to hi (whole numbers) cut into d equal steps per whole.
    marks = {step: token} labels under ticks; boxes = steps with a write-in box under them;
    arrows = {step: token or None} an arrow down onto the tick from a label above (None = a write-in box);
    top = {step: token} labels above the line (for a double number line); label_all = every tick as n/d."""
    n = (hi - lo) * d
    x0 = 30
    X = lambda i: x0 + w * i / n
    ya = 0
    if arrows:
        ya = fs * 2.6 + 30
    if top:
        ya = max(ya, fs * 2.6 + 10)
    y = ya + 20
    body = f'<line x1="{x0 - 14}" y1="{y}" x2="{X(n) + 14}" y2="{y}" stroke="#222" stroke-width="3"/>'
    for i in range(n + 1):
        big = i % d == 0
        body += f'<line x1="{X(i):.1f}" y1="{y - (16 if big else 11)}" x2="{X(i):.1f}" y2="{y + (16 if big else 11)}" stroke="#222" stroke-width="{3 if big else 2}"/>'
        if marks and i in marks:
            tk = marks[i]
            body += _tok(X(i) - _tok_w(tk, fs) / 2, y + 22 + fs * 1.15, tk, fs) if isinstance(tk, tuple) else _t(X(i), y + 30 + fs, tk, fs + 4)
        elif i in boxes:
            body += _box(X(i) - 26, y + 22, 52, 62)
        elif big:
            body += _t(X(i), y + 30 + fs, lo + i // d, fs + 4)
        elif label_all:
            body += _frac(X(i), y + 22 + fs * 1.15, i, d, fs)
        if top and i in top:
            tk = top[i]
            body += _tok(X(i) - _tok_w(tk, fs) / 2, y - 22 - fs * 1.15, tk, fs) if isinstance(tk, tuple) else _t(X(i), y - 26, tk, fs + 4)
    if arrows:
        for i, tk in arrows.items():
            x = X(i)
            if tk is None:
                body += _box(x - 26, 4, 52, 62)
            else:
                body += _tok(x - _tok_w(tk, fs) / 2, 4 + fs * 1.2, tk, fs)
            body += (f'<line x1="{x:.1f}" y1="{ya - 6}" x2="{x:.1f}" y2="{y - 18}" stroke="{ORANGE}" stroke-width="3"/>'
                     f'<polygon points="{x - 7:.1f},{y - 24} {x + 7:.1f},{y - 24} {x:.1f},{y - 12}" fill="{ORANGE}"/>')
    H = y + 30 + fs * 2.4 + (10 if boxes else 0)
    return _wr(svg._svg(round(X(n) + 30), round(H), body), write or bool(boxes) or (arrows and None in arrows.values()))


def says_t(name, text, w=300, fs=22, lh=None):
    """A named speech bubble with plain text wrapped onto lines (fractions written as 4/5)."""
    lh = lh or fs * 1.35
    per = max(8, int((w - 30) / (fs * 0.52)))
    lines_, cur = [], ""
    for wd in text.split():
        if len(cur) + len(wd) + 1 > per and cur:
            lines_.append(cur); cur = wd
        else:
            cur = (cur + " " + wd).strip()
    lines_.append(cur)
    h = 44 + len(lines_) * lh + 10
    body = (f'<rect x="3" y="3" width="{w}" height="{h:.0f}" rx="16" fill="white" stroke="#222" stroke-width="2.5"/>'
            f'<path d="M 30 {h + 2:.0f} L 22 {h + 22:.0f} L 50 {h + 2:.0f}" fill="white" stroke="#222" stroke-width="2.5"/>'
            f'<rect x="28" y="{h - 2:.0f}" width="24" height="6" fill="white"/>'
            + _t(18, 32, name + ":", fs - 2, anchor="start"))
    for i, ln in enumerate(lines_):
        body += _t(18, 44 + (i + 0.8) * lh, ln, fs, w="400", anchor="start")
    return svg._svg(w + 8, round(h + 26), body)


def ord_boxes(n=4, sym="<", asc=True, bw=92, bh=70, gap=40, cap=True, fs=34):
    """n wide write-in boxes (room for a mixed number) with sym between, and a 'smallest → greatest' caption."""
    body = ""
    for i in range(n):
        x = 6 + i * (bw + gap)
        body += f'<rect x="{x}" y="6" width="{bw}" height="{bh}" rx="6" fill="white" stroke="#555" stroke-width="2.5"/>'
        if i < n - 1:
            body += _t(x + bw + gap / 2, 6 + bh / 2 + fs * 0.35, "&lt;" if sym == "<" else "&gt;", fs)
    s = _wr(svg._svg(12 + n * bw + (n - 1) * gap, bh + 12, body))
    if not cap:
        return s
    return col(caption("smallest  →  greatest" if asc else "greatest  →  smallest", fs=24), s, gap=2)


def _auto(i, d, lo, mode):
    """label for step i (from lo) of a line in steps of 1/d."""
    v = lo * d + i
    if v == 0:
        return "0"
    if mode == "improper":
        return (v, d)
    if v % d == 0:
        return str(v // d)
    if mode == "wholes":
        return ""
    return M(v // d, v % d, d) if v >= d else (v, d)


def dnl(d1, d2, lo=0, hi=1, top="mixed", bot="mixed", ring=(), w=600, fs=24, gap=46, box_top=(), box_bot=(), write=None, only_top=None, only_bot=None):
    """A double number line: two lines of the same length from lo to hi, the top cut into d1 equal steps per whole,
    the bottom into d2. top / bot: 'mixed' (whole numbers and mixed numbers), 'improper' (every tick as n/d),
    'wholes' (whole numbers only) or 'none'. box_top / box_bot: steps with a write-in box instead of a label.
    ring = top steps to frame in red, straight down through both lines (the matching points).
    only_top / only_bot: label only these steps (whole numbers are always labelled)."""
    x0 = 36
    lab_h = fs * 2.6 + 6
    y1 = lab_h + 22
    y2 = y1 + gap
    n1, n2 = (hi - lo) * d1, (hi - lo) * d2
    body = ""
    for (n, d, y, mode, boxes, up, only) in ((n1, d1, y1, top, box_top, True, only_top), (n2, d2, y2, bot, box_bot, False, only_bot)):
        X = lambda i, n=n: x0 + w * i / n
        body += f'<line x1="{x0 - 12}" y1="{y}" x2="{x0 + w + 12}" y2="{y}" stroke="#222" stroke-width="3"/>'
        for i in range(n + 1):
            big = (lo * d + i) % d == 0
            tl = 15 if big else 10
            body += f'<line x1="{X(i):.1f}" y1="{y - tl}" x2="{X(i):.1f}" y2="{y + tl}" stroke="#222" stroke-width="{3 if big else 2}"/>'
            if i in boxes:
                body += _box(X(i) - 24, (y - 20 - 58) if up else (y + 20), 48, 58)
                continue
            if mode == "none":
                continue
            t = _auto(i, d, lo, mode)
            if only is not None and not big and i not in only:
                continue
            if t == "":
                continue
            if isinstance(t, str):
                body += _t(X(i), (y - 24) if up else (y + 22 + fs + 4), t, fs + 4)
            else:
                tw = _tok_w(t, fs)
                cy = (y - 20 - fs * 1.15) if up else (y + 20 + fs * 1.15)
                body += _tok(X(i) - tw / 2, cy, t, fs)
    for i in ring:
        x = x0 + w * i / n1
        body += f'<rect x="{x - 13:.1f}" y="{y1 - 22}" width="26" height="{gap + 44}" rx="6" fill="none" stroke="{RED}" stroke-width="3"/>'
    H = y2 + 20 + lab_h
    s = svg._svg(round(x0 * 2 + w), round(H), body)
    return _wr(s, write if write is not None else bool(box_top or box_bot))


def table(head, rows, widths, rh=52, fs=24, hfill="#e9eef4"):
    """A simple table. head = column titles; rows = lists of cell texts (None or '' = empty cell to write in)."""
    W = sum(widths)
    body = ""
    y = 4
    for r, cells in enumerate([head] + rows):
        x = 4
        for c, (txt, w) in enumerate(zip(cells, widths)):
            fill = hfill if r == 0 else "white"
            body += f'<rect x="{x}" y="{y}" width="{w}" height="{rh}" fill="{fill}" stroke="#555" stroke-width="2"/>'
            if txt:
                body += _t(x + w / 2, y + rh / 2 + fs * 0.36, txt, fs - (2 if r == 0 else 0), w="700" if r == 0 or c == 0 else "400")
            x += w
        y += rh
    blank = any(not t for row_ in rows for t in row_)
    return _wr(svg._svg(W + 8, y + 4, body), blank)


def chain(items, ops, fs=30, bh=64, gap=96, minw=96):
    """Steps in a row: boxes holding items (None = empty box to write in) with an arrow labelled by each op
    between them, e.g. chain(["342", None, None], ["× 2", "× 10"])."""
    ws = [max(minw, len(str(t or "")) * fs * 0.6 + 30) for t in items]
    body, x = "", 4
    y = 40
    for i, (t, w) in enumerate(zip(items, ws)):
        fill = "#eef5fc" if t else "white"
        body += f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{bh}" rx="10" fill="{fill}" stroke="#444" stroke-width="2.5"/>'
        if t:
            body += _t(x + w / 2, y + bh / 2 + fs * 0.36, t, fs)
        if i < len(ops):
            x1, x2 = x + w + 8, x + w + gap - 8
            yy = y + bh / 2
            body += (f'<line x1="{x1:.0f}" y1="{yy}" x2="{x2 - 10:.0f}" y2="{yy}" stroke="{ORANGE}" stroke-width="3.5"/>'
                     f'<polygon points="{x2 - 14:.0f},{yy - 8} {x2:.0f},{yy} {x2 - 14:.0f},{yy + 8}" fill="{ORANGE}"/>')
            if ops[i]:
                body += _t((x1 + x2) / 2, y - 10, ops[i], fs - 4, fill=ORANGE)
            else:
                body += _box((x1 + x2) / 2 - 34, 0, 68, 34)
        x += w + gap
    s = svg._svg(round(x - gap + 8), y + bh + 6, body)
    return _wr(s, None in items or None in ops or "" in ops)


# ---------------------------------------------------------------- number patterns (4.OA.C.5)
def strack(cells, rule=None, cw=78, ch=64, fs=30, gap=14, rules=None, units=False, label=None, lw=0):
    """A pattern track: boxes in a row (None or '' = empty box to write in). rule = a label such as '+ 3' on an arc
    over every gap; rules = list of labels per gap ('' = none, None = a write-in box)."""
    n = len(cells)
    top = 52 if (rule or rules) else 4
    body = ""
    for i, c in enumerate(cells):
        x = 4 + lw + i * (cw + gap)
        fill = "#eef5fc" if c not in (None, "") else "white"
        body += f'<rect x="{x}" y="{top}" width="{cw}" height="{ch}" rx="8" fill="{fill}" stroke="#444" stroke-width="2.5"/>'
        if c not in (None, ""):
            if units and len(str(c)) > 1:
                c = f'{str(c)[:-1]}<tspan fill="{ORANGE}">{str(c)[-1]}</tspan>'
            elif units:
                c = f'<tspan fill="{ORANGE}">{c}</tspan>'
            body += _t(x + cw / 2, top + ch / 2 + fs * 0.36, c, fs)
    labs = rules if rules is not None else ([rule] * (n - 1) if rule else [])
    for i, lab in enumerate(labs):
        if lab == "":
            continue
        a = 4 + lw + i * (cw + gap) + cw * 0.55
        b = 4 + lw + (i + 1) * (cw + gap) + cw * 0.45
        body += (f'<path d="M{a:.0f},{top - 2} Q{(a + b) / 2:.0f},{top - 30} {b:.0f},{top - 2}" fill="none" stroke="{ORANGE}" stroke-width="2.6"/>'
                 f'<polygon points="{b - 7:.0f},{top - 10} {b + 3:.0f},{top - 9} {b:.0f},{top}" fill="{ORANGE}"/>')
        if lab is None:
            body += _box((a + b) / 2 - 26, 0, 52, 28)
        else:
            body += _t((a + b) / 2, top - 30, lab, fs - 10, fill=ORANGE)
    if label:
        body += _t(4, top + ch / 2 + 8, label, 20, anchor="start", fill="#555")
    W = 8 + lw + n * cw + (n - 1) * gap
    blank = any(c in (None, "") for c in cells) or (rules is not None and None in rules)
    return _wr(svg._svg(W, top + ch + 6, body), blank)


def hopline(lo, hi, step=1, start=None, jump=0, hops=0, label_every=1, w=620, fs=20, write=True):
    """A number line from lo to hi with a tick every `step`, labelled every `label_every` ticks.
    Draws `hops` jumps of size `jump` from `start` (negative jump = back) for students to continue."""
    n = (hi - lo) // step
    x0 = 20
    X = lambda v: x0 + w * (v - lo) / (hi - lo)
    y = 64
    body = (f'<line x1="{x0 - 12}" y1="{y}" x2="{x0 + w + 12}" y2="{y}" stroke="#222" stroke-width="3"/>'
            f'<polygon points="{x0 - 16},{y} {x0 - 6},{y - 6} {x0 - 6},{y + 6}" fill="#222"/>'
            f'<polygon points="{x0 + w + 16},{y} {x0 + w + 6},{y - 6} {x0 + w + 6},{y + 6}" fill="#222"/>')
    for i in range(n + 1):
        v = lo + i * step
        lab = i % label_every == 0
        body += f'<line x1="{X(v):.1f}" y1="{y - (11 if lab else 7)}" x2="{X(v):.1f}" y2="{y + (11 if lab else 7)}" stroke="#222" stroke-width="2"/>'
        if lab:
            body += _t(X(v), y + 16 + fs, v, fs, w="700" if v == start else "400")
    if start is not None:
        body += f'<circle cx="{X(start):.1f}" cy="{y}" r="7" fill="#1f6fb2"/>'
        for k in range(hops):
            a, b = X(start + k * jump), X(start + (k + 1) * jump)
            body += f'<path d="M{a:.1f},{y - 4} Q{(a + b) / 2:.1f},{y - 50} {b:.1f},{y - 4}" fill="none" stroke="{ORANGE}" stroke-width="2.6"/>'
            body += _t((a + b) / 2, y - 34, f'{"+" if jump > 0 else "−"} {abs(jump)}', fs - 2, fill=ORANGE)
    return _wr(svg._svg(round(x0 * 2 + w), round(y + 26 + fs), body), write)


# ---------------------------------------------------------------- growing shape patterns (4.OA.C.5)
SHAPES = {
    "line": lambda n, a=1, b=0: [(0, c) for c in range(a * n + b)],
    "rect2": lambda n: [(r, c) for r in range(2) for c in range(n)],
    "rect3": lambda n: [(r, c) for r in range(3) for c in range(n)],
    "L": lambda n: [(r, 0) for r in range(n + 1)] + [(n, c) for c in range(1, n + 1)],
    "plus": lambda n: [(n, n)] + [(n + d * k, n) for k in range(1, n + 1) for d in (1, -1)] + [(n, n + d * k) for k in range(1, n + 1) for d in (1, -1)],
    "T": lambda n: [(0, c) for c in range(2 * n + 1)] + [(r, n) for r in range(1, n + 1)],
    "stair": lambda n: [(r, c) for r in range(n) for c in range(r + 1)],
}


def fig(cells, s=22, fill=None, new=()):
    """one figure made of unit squares at (row, col) cells; cells in `new` are shaded orange (just added)."""
    if not cells:
        return svg._svg(s, s, "")
    R = max(r for r, _ in cells) + 1
    Cc = max(c for _, c in cells) + 1
    body = ""
    for (r, c) in cells:
        f = "#f6b26b" if (r, c) in new else (fill or C1)
        body += f'<rect x="{3 + c * s}" y="{3 + r * s}" width="{s}" height="{s}" fill="{f}" stroke="#2b4a66" stroke-width="2"/>'
    return svg._svg(Cc * s + 6, R * s + 6, body)


def steps_row(kind, n=3, s=22, draw_next=True, show_new=False, start=1, fs=22, gap=34, **kw):
    """Steps start..start+n-1 of a growing shape pattern side by side with 'Step k' captions; draw_next adds an
    empty dashed box for the next step (students draw it)."""
    f = SHAPES[kind]
    figs, caps = [], []
    prev = set()
    for k in range(start, start + n):
        cells = f(k, **kw) if kw else f(k)
        if show_new and k > start:
            # line the previous step up with this one (best overlap) so only the squares really added are orange
            sh = max(((dr, dc) for dr in range(-k, k + 1) for dc in range(-k, k + 1)),
                     key=lambda t: (len(set(cells) & {(r + t[0], c + t[1]) for r, c in prev}), -abs(t[0]) - abs(t[1])))
            new = set(cells) - {(r + sh[0], c + sh[1]) for r, c in prev}
        else:
            new = set()
        figs.append(fig(cells, s=s, new=new))
        caps.append(f"Step {k}")
        prev = set(cells)
    import re
    dims = [(float(re.search(r'width="([\d.]+)"', x).group(1)), float(re.search(r'height="([\d.]+)"', x).group(1))) for x in figs]
    H = max(h for _, h in dims)
    nxt = f(start + n, **kw) if kw else f(start + n)
    if draw_next:
        nw = (max(c for _, c in nxt) + 1) * s + 6
        nh = (max(r for r, _ in nxt) + 1) * s + 6
        dims.append((max(nw, 90), max(nh, H)))
        H = max(H, nh)
        caps.append(f"Step {start + n}")
    body, x = "", 6
    cap_w = fs * 0.62 * 6 + 8
    for i, (w, h) in enumerate(dims):
        cw = max(w, cap_w)
        if i < len(figs):
            inner = re.sub(r'^<svg[^>]*>|</svg>$', '', figs[i])
            body += f'<svg x="{x + (cw - w) / 2}" y="{H - h + 4}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>'
        else:
            body += f'<rect x="{x + (cw - w) / 2}" y="4" width="{w}" height="{H}" rx="8" fill="none" stroke="#888" stroke-width="2" stroke-dasharray="7 5"/>'
        body += _t(x + cw / 2, H + 14 + fs, caps[i], fs, fill="#555")
        x += cw + gap
    return _wr(svg._svg(round(x - gap + 6), round(H + 24 + fs), body), draw_next)


def step_table(vals, label="Squares", cw=70, rh=50, fs=24):
    """Step | 1 | 2 | 3 ... with a row of counts (None = write in)."""
    n = len(vals)
    head = ["Step"] + [str(i + 1) for i in range(n)]
    rows = [[label] + ["" if v is None else str(v) for v in vals]]
    return table(head, rows, [118] + [cw] * n, rh=rh, fs=fs)
