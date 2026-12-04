"""Shared fraction drawings for the G4 W13 lessons (WRM Y5 Autumn Block 4 Steps 6 to 9, plus the custom
CCSS lesson 'Decompose a fraction into a sum of fractions'). Builds on defs/_g4_fractions.py and
defs/g4_recognise_equivalent_fractions.py (imported, never edited):
  xeq     an equation row like eqm, plus coloured fractions ('c', n, d, colour) and < > = circles ('o' or ('o', '<'))
  fbars   rows of fraction bars of the same length, with a stacked label, coloured parts, crossed-out parts
  nline   a number line in equal fraction steps, with marked points and coloured hops
  cards2  fraction cards that can also hold mixed numbers
  order_row  write-in boxes with < (or >) between and a 'smallest → greatest' caption
"""
import math
import svg
from defs.g4_recognise_equivalent_fractions import _box, _frac, _fw, F, BLUE, ORANGE
from defs._g4_fractions import _tok, _tok_w, _wtext, eqm, says, row, col

__all__ = ["bubble", "xeq", "fbars", "R", "nline", "cards2", "order_row", "caption", "says", "row", "col", "eqm",
           "BLUE", "ORANGE", "C1", "C2", "C3", "C4", "C5", "PAL"]

C1, C2, C3, C4, C5 = "#8fc3ea", "#f6b26b", "#a8d98b", "#f2a7c3", "#fbe17a"   # blue, orange, green, pink, yellow
PAL = [C1, C2, C3, C4, C5]
RED = "#C0392B"


# ---------------------------------------------------------------- equation rows
def _xw(it, fs):
    if it == "o" or (isinstance(it, tuple) and it[0] == "o"):
        return fs * 1.55
    if isinstance(it, tuple) and it[0] == "c":
        return _tok_w((it[1], it[2]), fs) + 14
    if isinstance(it, tuple) and it[0] == "cm":          # coloured mixed number ('cm', w, n, d, colour)
        return _tok_w(("m",) + tuple(it[1:4]), fs) + 14
    return _tok_w(it, fs)


def _xt(x, cy, it, fs):
    w = _xw(it, fs)
    if it == "o" or (isinstance(it, tuple) and it[0] == "o"):
        r = fs * 0.68
        out = f'<circle cx="{x + w/2:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="white" stroke="#222" stroke-width="2.5"/>'
        if isinstance(it, tuple) and it[1]:
            out += _wtext(x + w/2, cy - 2, it[1], fs * 1.05)
        return out
    if isinstance(it, tuple) and it[0] in ("c", "cm"):
        col_ = it[-1]
        out = f'<rect x="{x + 2:.1f}" y="{cy - fs*1.22:.1f}" width="{w - 4:.1f}" height="{fs*2.44:.1f}" rx="10" fill="{col_}" stroke="#555" stroke-width="1.2"/>'
        inner = (it[1], it[2]) if it[0] == "c" else ("m",) + tuple(it[1:4])
        return out + _tok(x + 7, cy, inner, fs)
    return _tok(x, cy, it, fs)


def _blank(items):
    for it in items:
        if it in ("box", "o"):
            return True
        if isinstance(it, tuple) and None in it:
            return True
    return False


def xeq(items, fs=38, write=None, gap=12):
    """A row of tokens. (n, d) fraction, ('m', w, n, d) mixed number, ('c', n, d, colour) fraction on a coloured
    patch, ('cm', w, n, d, colour) coloured mixed number, 'o' empty circle for < > =, ('o', '>') filled circle,
    'box' write-in box, str text such as '+' or '='. None anywhere = a box to write in."""
    x, body = 8, ""
    cy = fs * 1.3 + 4
    for it in items:
        body += _xt(x, cy, it, fs)
        x += _xw(it, fs) + gap
    s = svg._svg(round(x - gap + 8), round(cy + fs * 1.3 + 6), body)
    if write is None:
        write = _blank(items)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


def caption(t, w=None, fs=22, color="#555"):
    """One line of small text as an svg (for a caption inside a picture)."""
    w = w or len(t) * fs * 0.56 + 16
    return svg._svg(round(w), round(fs * 1.6), f'<text x="{w/2:.1f}" y="{fs*1.15:.1f}" font-family="{F}" font-size="{fs}" font-weight="700" fill="{color}" text-anchor="middle">{t}</text>')


def order_row(n=4, sym="<", fs=36, asc=True, cap=True):
    """n write-in fractions with sym between, and a caption 'smallest → greatest' (or 'greatest → smallest')."""
    items = []
    for i in range(n):
        items.append((None, None))
        if i < n - 1:
            items.append(sym)
    e = xeq(items, fs=fs, write=True, gap=10)
    if not cap:
        return e
    t = "smallest  →  greatest" if asc else "greatest  →  smallest"
    return col(caption(t, fs=26), e, gap=2)


# ---------------------------------------------------------------- fraction bars
def R(d, k=0, **kw):
    """One row for fbars: d equal parts per bar, k parts shaded in all.
    kw: segs=[(count, colour), ...] shade by colour instead of one fill; fill=colour; cross=n parts crossed out
    (the last n shaded); lab=(n, d) / ('m', w, n, d) / 'box' / None label at the left (default k/d); nb=number of bars."""
    return dict(d=d, k=k, **kw)


def fbars(rows, unit=300, h=44, gap=16, fs=30, bgap=12, label=True, write=False, lab_w=None):
    """Rows of fraction bars, each bar 'unit' long, so the same amount lines up. A row with k > d uses more bars
    side by side (whole bars first). Label (stacked fraction) at the left of each row."""
    body = ""
    labs = []
    for r in rows:
        lab = r.get("lab", (r["k"], r["d"]))
        labs.append(lab)
    if label:
        lw = lab_w or max([(_tok_w(l, fs) if l not in (None, "box") else fs * 1.6) for l in labs] + [fs]) + 16
    else:
        lw = 0
    rh = max(h, fs * 2.5 if label else h)
    W = 0
    for ri, r in enumerate(rows):
        d, k = r["d"], r["k"]
        nb = r.get("nb") or max(1, math.ceil(k / d))
        y0 = 6 + ri * (rh + gap)
        yb = y0 + (rh - h) / 2
        # colour of each shaded part
        cols = []
        if r.get("segs"):
            for cnt, c in r["segs"]:
                cols += [c] * cnt
        else:
            cols = [r.get("fill", C1)] * k
        cross = r.get("cross", 0)
        cw = unit / d
        for b in range(nb):
            x0 = lw + 6 + b * (unit + bgap)
            for i in range(d):
                j = b * d + i
                fill = cols[j] if j < len(cols) else "white"
                body += f'<rect x="{x0 + i*cw:.1f}" y="{yb:.1f}" width="{cw:.1f}" height="{h}" fill="{fill}" stroke="#222" stroke-width="2"/>'
                if cross and k - cross <= j < k:
                    body += (f'<line x1="{x0 + i*cw + 4:.1f}" y1="{yb + h - 4:.1f}" x2="{x0 + (i+1)*cw - 4:.1f}" y2="{yb + 4:.1f}" '
                             f'stroke="{RED}" stroke-width="3.5" stroke-linecap="round"/>')
            body += f'<rect x="{x0:.1f}" y="{yb:.1f}" width="{unit}" height="{h}" fill="none" stroke="#222" stroke-width="3"/>'
            W = max(W, x0 + unit + 6)
        if label:
            lab = labs[ri]
            cy = y0 + rh / 2
            if lab == "box":
                body += _frac(lw / 2, cy, None, None, fs)
            elif lab is not None:
                body += _tok(6, cy, lab, fs) if isinstance(lab, tuple) and lab[0] == "m" else _frac(lw / 2, cy, lab[0], lab[1], fs)
    H = 12 + len(rows) * (rh + gap) - gap
    s = svg._svg(round(W), round(H), body)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


# ---------------------------------------------------------------- number lines
def nline(d, hi=1, w=520, fs=26, labels="all", marks=(), hops=(), ring=(), tick_boxes=False):
    """A number line from 0 to hi in steps of 1/d.
    labels: 'all' (every step as a fraction), 'ends' (only whole numbers), 'none', or a set of step numbers to label.
    marks: step numbers to show with a dot and an arrow down from a label above.
    hops: [(steps, colour, label)] coloured jumps from 0 in turn; label = (n, d), None (a box) or '' (no label).
    tick_boxes: a write-in box under every unlabelled tick."""
    n = d * hi
    x0, x1 = 28, 28 + w
    top = 0
    if hops:
        top = fs * 2.6 + 40
    elif marks:
        top = 30
    y = top + 30
    body = f'<line x1="{x0 - 10}" y1="{y}" x2="{x1 + 10}" y2="{y}" stroke="#222" stroke-width="3"/>'
    step = w / n
    for i in range(n + 1):
        x = x0 + i * step
        whole = i % d == 0
        body += f'<line x1="{x:.1f}" y1="{y - (16 if whole else 11)}" x2="{x:.1f}" y2="{y + (16 if whole else 11)}" stroke="#222" stroke-width="{3 if whole else 2.2}"/>'
        show = labels == "all" or (labels == "ends" and whole) or (isinstance(labels, (set, list, tuple)) and i in labels) or whole and labels != "none"
        if show:
            if whole:
                body += f'<text x="{x:.1f}" y="{y + 24 + fs*1.0:.1f}" font-family="{F}" font-size="{fs + 4}" font-weight="700" text-anchor="middle">{i // d}</text>'
            else:
                body += _frac(x, y + 22 + fs * 1.1, i, d, fs)
        elif tick_boxes:
            body += _box(x - fs * 0.55, y + 20, fs * 1.1, fs * 1.0)
    # hops
    pos = 0
    for st, c, lab in hops:
        xa, xb = x0 + pos * step, x0 + (pos + st) * step
        m = (xa + xb) / 2
        hgt = 30 + min(30, st * 6)
        body += (f'<path d="M {xa:.1f} {y - 4} Q {m:.1f} {y - 2*hgt} {xb:.1f} {y - 4}" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/>'
                 f'<path d="M {xa:.1f} {y - 4} Q {m:.1f} {y - 2*hgt} {xb:.1f} {y - 4}" fill="none" stroke="#333" stroke-width="1.2" opacity="0.5"/>'
                 f'<polygon points="{xb:.1f},{y - 3} {xb - 12:.1f},{y - 16} {xb - 2:.1f},{y - 18}" fill="#333"/>')
        if lab != "":
            ly = y - hgt - fs * 1.15 - 4
            body += f'<rect x="{m - fs*0.9:.1f}" y="{ly - fs*1.1:.1f}" width="{fs*1.8:.1f}" height="{fs*2.2:.1f}" rx="8" fill="{c}"/>'
            body += _frac(m, ly, *(lab if lab else (None, None)), fs=fs)
        pos += st
    # marks
    for i in marks:
        x = x0 + i * step
        body += f'<circle cx="{x:.1f}" cy="{y}" r="8" fill="{ORANGE}" stroke="#222" stroke-width="1.5"/>'
    for i in ring:
        x = x0 + i * step
        body += f'<circle cx="{x:.1f}" cy="{y + 22 + fs*1.1:.1f}" r="{fs*1.25:.1f}" fill="none" stroke="{ORANGE}" stroke-width="3"/>'
    H = y + 22 + fs * 2.4 + 8
    s = svg._svg(x1 + 30, round(H), body)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if tick_boxes or any(l is None for _, _, l in hops) else s


# ---------------------------------------------------------------- cards
def cards2(items, fs=32, cw=None, ch=110, gap=18, write=True):
    """A row of cards; items are (n, d) fractions or ('m', w, n, d) mixed numbers."""
    body = ""
    widths = [max(cw or 0, _tok_w(it, fs) + 30) for it in items]
    x = 4
    for it, w in zip(items, widths):
        body += f'<rect x="{x}" y="4" width="{w:.1f}" height="{ch}" rx="12" fill="#f4f8fc" stroke="#7a8794" stroke-width="2"/>'
        body += _tok(x + (w - _tok_w(it, fs)) / 2, 4 + ch / 2, it, fs)
        x += w + gap
    s = svg._svg(round(x - gap + 4), ch + 8, body)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


def bubble(name, items, fs=36, pad=16):
    """A named speech bubble holding an xeq row (fractions drawn large)."""
    import re
    e = xeq(items, fs=fs, write=False)
    w = float(re.search(r'width="([\d.]+)"', e).group(1)); h = float(re.search(r'height="([\d.]+)"', e).group(1))
    inner = re.sub(r'^<svg[^>]*>|</svg>$', '', e)
    W, top = max(w + 2 * pad, 140), 34
    H = top + h + pad
    body = (f'<rect x="3" y="3" width="{W:.0f}" height="{H:.0f}" rx="18" fill="white" stroke="#222" stroke-width="2.5"/>'
            f'<path d="M 30 {H + 2:.0f} L 22 {H + 22:.0f} L 50 {H + 2:.0f}" fill="white" stroke="#222" stroke-width="2.5"/>'
            f'<rect x="28" y="{H - 2:.0f}" width="24" height="6" fill="white"/>'
            f'<text x="18" y="30" font-family="{F}" font-size="22" font-weight="700">{name}:</text>'
            f'<svg x="{(W - w) / 2 + 3:.1f}" y="{top}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>')
    return svg._svg(round(W + 8), round(H + 26), body)
