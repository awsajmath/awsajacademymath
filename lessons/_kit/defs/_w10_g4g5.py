"""Shared drawings for the W10 G4/G5 lessons: comparison bar models (one bar n times as long as the other),
compensation bar pairs (same total), shifted gaps on a number line (same difference), a 1-100 grid with
shading / rings / crosses, a divisibility rules card, dot arrays for factor pairs, and factor trees."""
import svg
from defs.g4_recognise_equivalent_fractions import F, BLUE, ORANGE
from defs._g4_problems import _t, GREEN, LGREEN, LORANGE

RED = "#C0392B"
PINK = "#f6c9c3"


def _write(s, on=True):
    return s.replace('<svg ', '<svg data-write="1" ', 1) if on else s


def _brace_h(x1, x2, y, down=True):
    d = 12 if down else -12
    return (f'<path d="M {x1:.1f} {y:.1f} L {x1:.1f} {y + d:.1f} L {x2:.1f} {y + d:.1f} L {x2:.1f} {y:.1f}" '
            f'fill="none" stroke="#222" stroke-width="2.5"/>')


# ---------------------------------------------------------------- comparison bars
def cmp_bars(rows, unit=62, h=52, lw=96, fs=26, write=False):
    """Comparison bar model. rows = list of dicts:
    name, n (number of equal cells), cell (label in every cell, '' = empty), right (label after the bar, '?' orange),
    fill, dashed (cells drawn with dashed dividers), mid (one label across the whole bar instead of cell labels),
    under = (from_cell, to_cell, label): a bracket under part of the bar."""
    maxn = max(r["n"] for r in rows)
    y, body = 8, ""
    for r in rows:
        x0 = lw
        fill = r.get("fill", BLUE)
        if r.get("dashed") and isinstance(fill, list):
            fill = fill[0]
        body += _t(lw - 12, y + h / 2 + fs * 0.36, r.get("name", ""), fs - 2, anchor="end")
        n = r["n"]
        if r.get("dashed"):
            body += f'<rect x="{x0}" y="{y}" width="{n * unit}" height="{h}" fill="{fill}" stroke="#222" stroke-width="2.5"/>'
            for i in range(1, n if not r.get("plain") else 1):
                body += f'<line x1="{x0 + i * unit}" y1="{y}" x2="{x0 + i * unit}" y2="{y + h}" stroke="#555" stroke-width="2" stroke-dasharray="6 5"/>'
        else:
            for i in range(n):
                f_ = fill[i] if isinstance(fill, list) else fill
                body += f'<rect x="{x0 + i * unit}" y="{y}" width="{unit}" height="{h}" fill="{f_}" stroke="#222" stroke-width="2.5"/>'
                c = r.get("cell", "")
                c = c[i] if isinstance(c, list) else c
                if c and not r.get("mid"):
                    body += _t(x0 + i * unit + unit / 2, y + h / 2 + fs * 0.36, c, fs, fill=ORANGE if c == "?" else "#222")
        if r.get("mid"):
            m = r["mid"]
            body += f'<rect x="{x0 + n * unit / 2 - len(m) * fs * 0.32 - 8}" y="{y + 8}" width="{len(m) * fs * 0.64 + 16}" height="{h - 16}" rx="6" fill="white"/>'
            body += _t(x0 + n * unit / 2, y + h / 2 + fs * 0.36, m, fs, fill=ORANGE if "?" in m else "#222")
        rt = r.get("right")
        if rt:
            body += _t(x0 + n * unit + 14, y + h / 2 + fs * 0.4, rt, fs + (4 if rt == "?" else 0),
                       fill=ORANGE if "?" in rt else "#222", anchor="start")
        y += h
        if r.get("under"):
            a, b, lab = r["under"]
            body += _brace_h(x0 + a * unit, x0 + b * unit, y + 6)
            body += _t(x0 + (a + b) * unit / 2, y + 44, lab, fs - 2, fill=RED if "?" in lab else "#222")
            y += 52
        y += 18
    W = lw + maxn * unit + 20 + max(len(r.get("right") or "") for r in rows) * fs * 0.6 + 10
    return _write(svg._svg(round(W), round(y - 10), body), write)


def times_bars(small, k, name_s, name_b, right_s=None, right_b=None, cell_b=None, unit=None, **kw):
    """The usual pair: one bar of 1 cell (small) and one of k cells, each cell = small."""
    unit = unit or (62 if k <= 7 else 52)
    return cmp_bars([dict(name=name_s, n=1, cell=str(small), right=right_s, fill=LORANGE),
                     dict(name=name_b, n=k, cell=str(small) if cell_b is None else cell_b, right=right_b)], unit=unit, **kw)


# ---------------------------------------------------------------- same total: compensation bars
def comp_bars(top, bottom, w=440, h=54, fs=26, changes=None, total=None):
    """Two bars of the same length. top / bottom = [(value, label), (value, label)] (value sets the width).
    changes = (left_change, right_change) text such as ('− 1', '+ 1') written between the bars."""
    tot = top[0][0] + top[1][0]
    x0, y0 = 10, 44 if total else 8
    body = ""
    if total:
        body += _brace_h(x0, x0 + w, y0 - 8, down=False) + _t(x0 + w / 2, y0 - 26, total, fs)
    gap = 40 if changes else 12
    for j, parts in enumerate([top, bottom]):
        y = y0 + j * (h + gap)
        x = x0
        for i, (v, lab) in enumerate(parts):
            cw = w * v / tot
            fill = [BLUE, LGREEN][i] if j == 0 else [BLUE, LGREEN][i]
            if lab == "?":
                fill = LORANGE
            body += f'<rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{h}" fill="{fill}" stroke="#222" stroke-width="2.5"/>'
            body += _t(x + cw / 2, y + h / 2 + fs * 0.36, lab, fs + (6 if lab == "?" else 0), fill=ORANGE if lab == "?" else "#222")
            x += cw
    if changes:
        cy = y0 + h + gap / 2 + 9
        xs = [x0 + w * top[0][0] / tot / 2, x0 + w * (top[0][0] + top[1][0] / 2) / tot]
        for xx, c in zip(xs, changes):
            col = RED if c.strip().startswith("−") else GREEN
            body += _t(xx, cy, c, fs, fill=col)
    H = y0 + 2 * h + gap + 8
    return svg._svg(w + 2 * x0, H, body)


# ---------------------------------------------------------------- same difference: shifted gaps
def diff_line(a, b, c, d, labels=None, shift=None, w=480, fs=24):
    """Two number lines one under another. Top: a gap from a to b. Bottom: c to d (same length, shifted).
    labels = (la, lb, lc, ld) to print ('?' orange); shift = text over both arrows, e.g. '− 1'."""
    la, lb, lc, ld = labels or (str(a), str(b), str(c), str(d))
    lo, hi = min(a, c), max(b, d)
    pad = (hi - lo) * 0.18 + 1
    sc = lambda v: 30 + (v - lo + pad) / (hi - lo + 2 * pad) * (w - 60)
    body = ""
    ys = [56, 150]
    col = RED if (shift or "").strip().startswith("−") else GREEN
    if shift:
        for v1, v2 in [(a, c), (b, d)]:
            body += (f'<line x1="{sc(v1):.1f}" y1="{ys[0] + 12}" x2="{sc(v2):.1f}" y2="{ys[1] - 30}" stroke="{col}" stroke-width="2.5" stroke-dasharray="5 4"/>'
                     f'<path d="M {sc(v2) - 6:.1f} {ys[1] - 38} L {sc(v2):.1f} {ys[1] - 28} L {sc(v2) + 6:.1f} {ys[1] - 38}" fill="none" stroke="{col}" stroke-width="2.5"/>')
            body += f'<rect x="{(sc(v1) + sc(v2)) / 2 + 8:.1f}" y="{(ys[0] + ys[1]) / 2 - 24:.1f}" width="{len(shift) * fs * 0.55 + 10:.1f}" height="{fs + 6}" rx="6" fill="white"/>'
            body += _t((sc(v1) + sc(v2)) / 2 + 13, (ys[0] + ys[1]) / 2 - 3, shift, fs - 2, fill=col, anchor="start")
    for j, (p, q, lp, lq) in enumerate([(a, b, la, lb), (c, d, lc, ld)]):
        y = ys[j]
        body += f'<line x1="14" y1="{y}" x2="{w - 14}" y2="{y}" stroke="#222" stroke-width="2.5"/>'
        body += f'<rect x="{sc(p):.1f}" y="{y - 22}" width="{sc(q) - sc(p):.1f}" height="14" fill="{RED}" opacity="0.85"/>'
        for v, l in [(p, lp), (q, lq)]:
            body += f'<line x1="{sc(v):.1f}" y1="{y - 10}" x2="{sc(v):.1f}" y2="{y + 10}" stroke="#222" stroke-width="2.5"/>'
            ty = y - 30 if j == 0 else y + 34
            body += _t(sc(v), ty, l, fs + (4 if l == "?" else 0), fill=ORANGE if l == "?" else "#222")
    return svg._svg(w, 192, body)


# ---------------------------------------------------------------- 1-100 grid
def grid100(upto=100, cols=10, cell=40, shade=(), ring=(), cross=(), fs=17, write=False, start=1):
    """A hundred square (or part of one). shade = blue cells, ring = ringed numbers, cross = crossed out."""
    body = ""
    n = upto - start + 1
    rows = (n + cols - 1) // cols
    for i in range(n):
        v = start + i
        x, y = 4 + (i % cols) * cell, 4 + (i // cols) * cell
        fill = BLUE if v in shade else "white"
        body += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="{fill}" stroke="#555" stroke-width="1.5"/>'
        body += _t(x + cell / 2, y + cell / 2 + fs * 0.36, v, fs, w="700" if v in ring else "400")
        if v in ring:
            body += f'<circle cx="{x + cell / 2}" cy="{y + cell / 2}" r="{cell / 2 - 3}" fill="none" stroke="{GREEN}" stroke-width="3"/>'
        if v in cross:
            body += f'<line x1="{x + 6}" y1="{y + cell - 6}" x2="{x + cell - 6}" y2="{y + 6}" stroke="{RED}" stroke-width="3"/>'
    return _write(svg._svg(cols * cell + 8, rows * cell + 8, body), write)


# ---------------------------------------------------------------- divisibility rules card
RULES = [("2", "ones digit is 0, 2, 4, 6 or 8 (even)"), ("5", "ones digit is 0 or 5"), ("10", "ones digit is 0"),
         ("3", "digit sum is divisible by 3"), ("9", "digit sum is divisible by 9"),
         ("4", "halve it: the answer is even"), ("6", "divisible by 2 AND by 3")]


def rules_card(which=None, hi=None, w=560, rh=40, fs=21):
    """The divisibility rules reference card. which = list of divisors to show (default all); hi = one to highlight."""
    rs = [r for r in RULES if which is None or r[0] in which]
    body = ""
    for i, (d, t) in enumerate(rs):
        y = 4 + i * rh
        on = d == hi
        kind = "ones" if "ones" in t else ("sum" if "sum" in t else "other")
        bg = {"ones": "#eef5fb", "sum": "#eef8ee", "other": "#fff6ea"}[kind]
        body += f'<rect x="4" y="{y}" width="{w}" height="{rh}" fill="{"#fff3b0" if on else bg}" stroke="{GREEN if on else "#7a8794"}" stroke-width="{4 if on else 1.5}"/>'
        body += f'<rect x="4" y="{y}" width="64" height="{rh}" fill="none" stroke="#7a8794" stroke-width="1.5"/>'
        body += _t(36, y + rh / 2 + fs * 0.38, "÷" + d, fs + 2)
        body += _t(82, y + rh / 2 + fs * 0.36, t, fs, w="400", anchor="start")
    return svg._svg(w + 8, len(rs) * rh + 8, body)


def digit_sum(n, fs=30, blank=True):
    """digits of n spread out with + signs and the sum (a box when blank)."""
    from defs._g4_fractions import eqm
    ds = list(str(n))
    toks = []
    for i, d in enumerate(ds):
        toks += [d] + (["+"] if i < len(ds) - 1 else [])
    toks += ["=", "box" if blank else str(sum(map(int, ds)))]
    return eqm(toks, fs=fs)


# ---------------------------------------------------------------- arrays for factor pairs
def arrays(n, pairs, r=9, gap=24, label=True, fs=22):
    """Dot rectangles for n: one for each (rows, cols) in pairs, side by side, labeled rows × cols."""
    body, x = "", 8
    H = 0
    for (a, b) in pairs:
        wd, ht = b * gap, a * gap
        bw = max(wd, 70)
        x += (bw - wd) / 2
        for i in range(a):
            for j in range(b):
                body += f'<circle cx="{x + j * gap + gap / 2}" cy="{8 + i * gap + gap / 2}" r="{r}" fill="#1f6fb2"/>'
        body += f'<rect x="{x}" y="8" width="{wd}" height="{ht}" rx="6" fill="none" stroke="{ORANGE}" stroke-width="2.5"/>'
        if label:
            body += _t(x + wd / 2, 8 + ht + 30, f"{a} × {b}", fs)
        x -= (bw - wd) / 2
        x += max(wd, 70) + 34
        H = max(H, ht + (44 if label else 12))
    return svg._svg(round(x - 26), round(H + 8), body)


# ---------------------------------------------------------------- factor trees
def _leaves(t):
    return 1 if not isinstance(t, tuple) else sum(_leaves(c) for c in t[1])


def factor_tree(tree, leaf_w=78, lh=82, bw=62, bh=46, fs=26, write=None):
    """tree = value or (value, [left, right]); value None = an empty box to write in.
    Prime leaves (ends of branches) get a green ring."""
    body = []
    has_blank = [False]

    def draw(t, x0, depth):
        v, kids = (t[0], t[1]) if isinstance(t, tuple) else (t, [])
        wdt = _leaves(t) * leaf_w
        cx, cy = x0 + wdt / 2, 10 + depth * lh + bh / 2
        xs = x0
        for c in kids:
            cw = _leaves(c) * leaf_w
            body.append(f'<line x1="{cx}" y1="{cy + bh / 2}" x2="{xs + cw / 2}" y2="{cy + lh - bh / 2}" stroke="#222" stroke-width="2.5"/>')
            draw(c, xs, depth + 1)
            xs += cw
        leaf = not kids
        stroke, sw = (GREEN, 4) if leaf and v is not None else ("#222", 2.5)
        if v is None:
            has_blank[0] = True
        body.append(f'<rect x="{cx - bw / 2}" y="{cy - bh / 2}" width="{bw}" height="{bh}" rx="12" fill="{"#eef8ee" if leaf and v is not None else "white"}" stroke="{stroke}" stroke-width="{sw}"/>')
        if v is not None:
            body.append(_t(cx, cy + fs * 0.36, v, fs))

    def depth(t):
        return 1 if not isinstance(t, tuple) else 1 + max(depth(c) for c in t[1])
    draw(tree, 4, 0)
    s = svg._svg(_leaves(tree) * leaf_w + 8, (depth(tree) - 1) * lh + bh + 20, "".join(body))
    return _write(s, has_blank[0] if write is None else write)


def tick_table(nums, divs, cw=96, nw=130, rh=50, fs=24):
    """a check mark table as a picture: one row per number, an empty box per divisor (students check or X)."""
    body = ""
    W = nw + cw * len(divs)
    body += f'<rect x="4" y="4" width="{W}" height="{rh}" fill="#eef5fb" stroke="#555" stroke-width="2"/>'
    body += _t(4 + nw / 2, 4 + rh / 2 + fs * 0.36, "Number", fs - 2)
    for j, d in enumerate(divs):
        x = 4 + nw + j * cw
        body += f'<line x1="{x}" y1="4" x2="{x}" y2="{4 + rh * (len(nums) + 1)}" stroke="#555" stroke-width="2"/>'
        body += _t(x + cw / 2, 4 + rh / 2 + fs * 0.36, f"÷ {d}?", fs - 2)
    for i, n in enumerate(nums):
        y = 4 + rh * (i + 1)
        body += f'<rect x="4" y="{y}" width="{W}" height="{rh}" fill="none" stroke="#555" stroke-width="2"/>'
        body += _t(4 + nw / 2, y + rh / 2 + fs * 0.36, f"{n:,}", fs)
    return _write(svg._svg(W + 8, rh * (len(nums) + 1) + 8, body))
