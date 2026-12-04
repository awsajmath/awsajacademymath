"""Shared drawings for the G5 W07 / W08 decimal lessons: a place value chart where the digits move left (×) or
right (÷) with arrows (the decimal point stays still, placeholder zeros in orange), a place value chart for
column addition and subtraction with the decimal points lined up, a Gattegno chart with ringed values and
'× 10' / '÷ 10' arrows, a powers of 10 table (10¹, 10², 10³) and an equation line with superscript exponents."""
import svg
from defs.g4_recognise_equivalent_fractions import F, ORANGE
from defs._g4_problems import _t, GREEN

BLUE_T = "#1f6fb2"
GREY = "#9aa5b1"
# exponent -> (heading, fill)
PV = {4: ("TTh", "#f3dcef"), 3: ("Th", "#e8d5f0"), 2: ("H", "#cfe8cf"), 1: ("T", "#f6e0a8"), 0: ("O", "#f4b6b0"),
      -1: ("Tth", "#fbe7a1"), -2: ("Hth", "#cfe8cf"), -3: ("Thth", "#cfe2f3")}


def W(s, on=True):
    """mark a picture as one students write into (more room on the sheet)."""
    return s.replace('<svg ', '<svg data-write="1" ', 1) if on else s


def _digits(s):
    """'3,120.5' -> list of (exponent, digit) for every written digit."""
    s = s.replace(",", "")
    ip, _, fp = s.partition(".")
    out = [(len(ip) - 1 - i, d) for i, d in enumerate(ip)]
    out += [(-(i + 1), d) for i, d in enumerate(fp)]
    return out


def _real(ds):
    """exponents of the digits from the first non-zero digit to the last non-zero digit (the ones that move)."""
    nz = [e for e, d in ds if d != "0"]
    if not nz:
        return set()
    hi, lo = max(nz), min(nz)
    return {e for e, d in ds if lo <= e <= hi}


def _fill(dmap):
    """written form of a shifted number: placeholder zeros from the ones place (or the highest digit) down to
    the lowest digit. Returns {exp: (digit, is_placeholder)}."""
    hi, lo = max(max(dmap), 0), min(min(dmap), 0)
    return {e: (dmap[e], False) if e in dmap else ("0", True) for e in range(hi, lo - 1, -1)}


def shifted(num, k):
    """the answer as a string, e.g. shifted('3.12', 3) -> '3,120' (k > 0 multiplies, k < 0 divides)."""
    ds = _digits(num)
    real = _real(ds)
    f = _fill({e + k: d for e, d in ds if e in real})
    hi, lo = max(f), min(f)
    ip = "".join(f[e][0] for e in range(hi, -1, -1))
    fp = "".join(f[e][0] for e in range(-1, lo - 1, -1))
    ip = f"{int(ip):,}"
    return ip + ("." + fp if fp else "")


def pv_shift(num, k, op=None, show=True, arrows=True, span=None, cw=66, fs=34, rh=60, band=70, model=False):
    """Place value chart: num in the top row, num × 10^k (k < 0: ÷) in the bottom row, with an arrow from every
    digit to its new column. The decimal point is a fixed dot on the Ones | Tenths line in both rows.
    Zeros that only hold a place are gray on top and orange in the answer. show=False leaves the bottom row
    empty for students to write in. span = (highest, lowest) exponent of the columns."""
    ds = _digits(num)
    real = _real(ds)
    moved = {e + k: d for e, d in ds if e in real}
    ans = _fill(moved)
    if span is None:
        exps = [e for e, _ in ds] + list(ans) + [0, -1]
        span = (max(exps), min(exps))
    hi, lo = span
    cols = list(range(hi, lo - 1, -1))
    lw = 112 if op else 12
    hh = 42
    y1 = 4 + hh
    y2 = y1 + rh + band
    Wd = lw + cw * len(cols) + 8
    H = y2 + rh + 8
    x = lambda e: lw + (hi - e) * cw
    body = ""
    for e in cols:
        lab, fill = PV[e]
        body += f'<rect x="{x(e)}" y="4" width="{cw}" height="{hh}" fill="{fill}" stroke="#222" stroke-width="2"/>'
        body += _t(x(e) + cw / 2, 4 + hh / 2 + 8, lab, 21 if len(lab) < 4 else 18)
        for yy in (y1, y2):
            body += f'<rect x="{x(e)}" y="{yy}" width="{cw}" height="{rh}" fill="white" stroke="#222" stroke-width="2"/>'
        if e != hi:
            body += f'<line x1="{x(e)}" y1="{y1 + rh}" x2="{x(e)}" y2="{y2}" stroke="#c9d3dc" stroke-width="1.5" stroke-dasharray="5 5"/>'
    # the decimal point: fixed on the Ones | Tenths line
    if hi >= 0 > lo:
        px = x(-1)
        body += f'<line x1="{px}" y1="4" x2="{px}" y2="{y2 + rh}" stroke="#222" stroke-width="3.5"/>'
        for yy in (y1, y2):
            body += f'<circle cx="{px}" cy="{yy + rh * 0.74}" r="7" fill="#222"/>'
    # top row
    for e, d in ds:
        body += _t(x(e) + cw / 2, y1 + rh / 2 + fs * 0.36, d, fs, fill="#222" if e in real else GREY)
    # arrows
    if arrows and k:
        for e, d in ds:
            if e not in real:
                continue
            x1, x2 = x(e) + cw / 2, x(e + k) + cw / 2
            ya, yb = y1 + rh + 6, y2 - 6
            import math
            a = math.atan2(yb - ya, x2 - x1)
            # the line runs into the head along the arrow (it used to stop straight above the tip, so the heads looked bent)
            body += f'<line x1="{x1:.1f}" y1="{ya}" x2="{x2 - 10 * math.cos(a):.1f}" y2="{yb - 10 * math.sin(a):.1f}" stroke="{ORANGE}" stroke-width="3"/>'
            p1 = (x2 - 16 * math.cos(a - 0.45), yb - 16 * math.sin(a - 0.45))
            p2 = (x2 - 16 * math.cos(a + 0.45), yb - 16 * math.sin(a + 0.45))
            body += f'<polygon points="{x2:.1f},{yb} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{ORANGE}"/>'
    if op:
        body += _t(lw / 2 + 2, y1 + rh + band / 2 + 10, op, 28, fill=ORANGE)
    # bottom row (model=True with show=False: the row is part of the model, its places in grey; strand tests write below)
    if model and not show:
        for e in cols:
            body += _t(x(e) + cw / 2, y2 + rh / 2 + 8, PV[e][0], 20, fill="#9aa5b1")
    if show:
        for e, (d, ph) in ans.items():
            body += _t(x(e) + cw / 2, y2 + rh / 2 + fs * 0.36, d, fs, fill=ORANGE if ph else BLUE_T)
    return W(svg._svg(Wd, H, body), not show)


def pv_calc(top, bottom, op="+", ans=None, pad=False, carries=None, span=None, cw=62, fs=32, rh=56):
    """Column addition or subtraction on a place value chart with the decimal points lined up.
    top, bottom, ans are strings ('2.5', '3.16'); ans=None leaves the answer row empty to write in.
    pad=True shows placeholder zeros (orange) in empty decimal columns. carries = {exp: '1'}: a small red
    exchanged digit at the top of that column of the top row."""
    rows = [_digits(top), _digits(bottom)] + ([_digits(ans)] if ans else [])
    exps = [e for r in rows for e, _ in r] + [0, -1]
    if span is None:
        span = (max(exps), min(exps))
    hi, lo = span
    cols = list(range(hi, lo - 1, -1))
    lw, hh = 52, 40
    Wd = lw + cw * len(cols) + 8
    ys = [4 + hh + i * rh for i in range(2)]
    ya = ys[1] + rh + 10
    H = ya + rh + 8
    x = lambda e: lw + (hi - e) * cw
    body = ""
    for e in cols:
        lab, fill = PV[e]
        body += f'<rect x="{x(e)}" y="4" width="{cw}" height="{hh}" fill="{fill}" stroke="#222" stroke-width="2"/>'
        body += _t(x(e) + cw / 2, 4 + hh / 2 + 8, lab, 20 if len(lab) < 4 else 17)
        for yy in ys + [ya]:
            body += f'<rect x="{x(e)}" y="{yy}" width="{cw}" height="{rh}" fill="white" stroke="#222" stroke-width="2"/>'
    body += f'<line x1="{lw - 40}" y1="{ya - 5}" x2="{Wd - 6}" y2="{ya - 5}" stroke="#222" stroke-width="3.5"/>'
    body += _t(lw / 2 - 2, ys[1] + rh / 2 + 12, op, 34)
    if hi >= 0 > lo:
        px = x(-1)
        body += f'<line x1="{px}" y1="4" x2="{px}" y2="{ya + rh}" stroke="#222" stroke-width="3.5"/>'
        for yy in ys + [ya]:
            body += f'<circle cx="{px}" cy="{yy + rh * 0.74}" r="6.5" fill="#222"/>'
    for r, yy in zip(rows, ys + [ya]):
        col = BLUE_T if yy == ya else "#222"
        for e, d in r:
            body += _t(x(e) + cw / 2, yy + rh / 2 + fs * 0.36, d, fs, fill=col)
    if pad:
        dmin = min(e for r in rows[:2] for e, _ in r)
        for r, yy in zip(rows[:2], ys):
            have = {e for e, _ in r}
            for e in range(-1, dmin - 1, -1):
                if e not in have:
                    body += _t(x(e) + cw / 2, yy + rh / 2 + fs * 0.36, "0", fs, fill=ORANGE)
    for e, c in (carries or {}).items():
        body += _t(x(e) + 12, ys[0] + 19, c, 18, fill="#C0392B")
    return W(svg._svg(Wd, H, body), ans is None)


def _fmt(v):
    s = f"{v:,.2f}".rstrip("0").rstrip(".")
    return s


GATT = [[100 * i for i in range(1, 10)], [10 * i for i in range(1, 10)], list(range(1, 10)),
        [i / 10 for i in range(1, 10)], [i / 100 for i in range(1, 10)]]


def gattegno(ring=(), arrows=(), cw=64, rh=42, fs=19):
    """Gattegno chart (100s to hundredths). ring = values to ring orange; arrows = (from, to, label): an arrow in
    the margin from the row of one value to the row of the other, with its label (e.g. '× 10')."""
    import math
    body = ""
    pos = {}
    for r, row in enumerate(GATT):
        for c, v in enumerate(row):
            xx, yy = 6 + c * cw, 6 + r * rh
            lab = _fmt(v)
            pos[lab] = (xx + cw / 2, yy + rh / 2)
            fill = ["#cfe8cf", "#f6e0a8", "#f4b6b0", "#fbe7a1", "#e3f0e3"][r]
            body += f'<rect x="{xx}" y="{yy}" width="{cw}" height="{rh}" fill="{fill}" stroke="#555" stroke-width="1.5"/>'
            body += _t(xx + cw / 2, yy + rh / 2 + fs * 0.36, lab, fs, w="400")
    for v in ring:
        cx, cy = pos[v]
        body += f'<ellipse cx="{cx}" cy="{cy}" rx="{cw / 2 - 3}" ry="{rh / 2 - 3}" fill="none" stroke="{ORANGE}" stroke-width="4"/>'
    right = 6 + 9 * cw
    for i, (a, b, lab) in enumerate(arrows):
        y1, y2 = pos[a][1], pos[b][1]
        ax = right + 22 + i * 104
        body += f'<line x1="{right}" y1="{y1}" x2="{ax}" y2="{y1}" stroke="{ORANGE}" stroke-width="2" stroke-dasharray="4 4"/>'
        body += f'<line x1="{right}" y1="{y2}" x2="{ax}" y2="{y2}" stroke="{ORANGE}" stroke-width="2" stroke-dasharray="4 4"/>'
        d = 1 if y2 > y1 else -1
        body += f'<line x1="{ax}" y1="{y1}" x2="{ax}" y2="{y2 - d * 10}" stroke="{ORANGE}" stroke-width="3.5"/>'
        body += f'<polygon points="{ax},{y2} {ax - 8},{y2 - d * 14} {ax + 8},{y2 - d * 14}" fill="{ORANGE}"/>'
        body += _t(ax + 10, (y1 + y2) / 2 + 8, lab, 22, fill=ORANGE, anchor="start")
    extra = (len(arrows) * 104 + 20) if arrows else 0
    return svg._svg(right + 6 + extra, 5 * rh + 12, body)


def gatt_pair(rows, cw=64, rh=42, fs=19):
    """Two Gattegno charts side by side: rows = [(ring list, arrows list), (ring list, arrows list)]."""
    return svg.side_by_side(*[gattegno(r, a, cw, rh, fs) for r, a in rows], gap=26)


# ---------------------------------------------------------------- powers of 10
_MET = {}


def _w(t, fs):
    """text width in Andika bold (from the font's own advance widths)."""
    if not _MET:
        try:
            from fontTools.ttLib import TTFont
            import os
            f = TTFont(os.path.join(os.path.dirname(__file__), "..", "fonts", "andika-latin-700-normal.woff"))
            cm, hm = f.getBestCmap(), f["hmtx"]
            _MET["u"] = f["head"].unitsPerEm
            _MET["w"] = {c: hm[g][0] for c, g in cm.items()}
        except Exception:
            _MET["u"], _MET["w"] = 1000, {}
    return sum(_MET["w"].get(ord(ch), 560) for ch in str(t)) / _MET["u"] * fs


def ex_line(tokens, fs=34, gap=10):
    """An equation with superscript exponents. tokens: 'text', ('^', '2') a raised exponent, ('^', None) a
    raised empty box, None an empty box on the line."""
    x, body, blank = 8, "", False
    cy = fs + 22
    for t in tokens:
        if t is None:
            body += f'<rect x="{x}" y="{cy - fs * 0.95:.1f}" width="{fs * 1.7:.1f}" height="{fs * 1.3:.1f}" rx="5" fill="white" stroke="#222" stroke-width="2.5"/>'
            x += fs * 1.7 + gap
            blank = True
        elif isinstance(t, tuple):
            v = t[1]
            sf = fs * 0.62
            if v is None:
                body += f'<rect x="{x - gap + 3:.1f}" y="{cy - fs * 1.45:.1f}" width="{sf * 1.6:.1f}" height="{sf * 1.35:.1f}" rx="4" fill="white" stroke="#222" stroke-width="2.2"/>'
                x += sf * 1.6 - gap + 3 + gap
                blank = True
            else:
                body += _t(x - gap + 3, cy - fs * 0.52, v, sf, anchor="start")
                x += _w(v, sf) - gap + 3 + gap
        else:
            body += _t(x, cy, t, fs, anchor="start")
            x += _w(t, fs) + gap
    return W(svg._svg(round(x + 4), round(cy + fs * 0.45 + 8), body), blank)


def ex_lines(*rows, fs=32, gap=8):
    """several ex_line equations one under another, left aligned."""
    return svg.stack(*[ex_line(r, fs=fs) for r in rows], gap=gap).replace('<svg ', '<svg data-write="1" ', 1) \
        if any(None in r or ("^", None) in r for r in rows) else svg.stack(*[ex_line(r, fs=fs) for r in rows], gap=gap)


def pow_table(rows, fs=26, rh=58, widths=(150, 260, 160)):
    """A powers of 10 table. rows = [(power, means, number)] with power as ('10', '2'); None = empty box.
    Columns: Power of 10 | Means | Number."""
    heads = ["Power", "Means", "Number"]
    x0, body = 4, ""
    xs = [x0, x0 + widths[0], x0 + widths[0] + widths[1]]
    Wd = sum(widths)
    blank = False
    for j, h in enumerate(heads):
        body += f'<rect x="{xs[j]}" y="4" width="{widths[j]}" height="44" fill="#eef5fb" stroke="#555" stroke-width="2"/>'
        body += _t(xs[j] + widths[j] / 2, 34, h, 22)
    for i, r in enumerate(rows):
        y = 48 + i * rh
        for j, v in enumerate(r):
            body += f'<rect x="{xs[j]}" y="{y}" width="{widths[j]}" height="{rh}" fill="white" stroke="#555" stroke-width="2"/>'
            cx, cy = xs[j] + widths[j] / 2, y + rh / 2 + fs * 0.36
            if v is None:
                bw_ = widths[j] - 40
                body += f'<rect x="{cx - bw_ / 2}" y="{y + 9}" width="{bw_}" height="{rh - 18}" rx="5" fill="white" stroke="#222" stroke-width="2"/>'
                blank = True
            elif isinstance(v, tuple):
                b, e = v
                bw = _w(b, fs)
                body += _t(cx - 8, cy, b, fs)
                if e is None:
                    body += f'<rect x="{cx - 8 + bw / 2 + 2:.1f}" y="{y + 6}" width="22" height="24" rx="3" fill="white" stroke="#222" stroke-width="2"/>'
                    blank = True
                else:
                    body += _t(cx - 8 + bw / 2 + 2, cy - fs * 0.5, e, fs * 0.66, anchor="start", fill=ORANGE)
            else:
                body += _t(cx, cy, v, fs, fill="#222")
    return W(svg._svg(Wd + 8, 48 + len(rows) * rh + 6, body), blank)
