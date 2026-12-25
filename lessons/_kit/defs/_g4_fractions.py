"""Shared fraction drawings for the G4 (WRM Y5 Autumn Block 4, Fractions A) lessons.
Builds on the stacked-fraction helpers in defs/g4_recognise_equivalent_fractions.py:
mixed numbers (a whole number beside a stacked fraction), circles and bars cut into equal parts,
equation rows with write-in boxes, a named speech bubble and juice bottles."""
import math
import svg
from defs.g4_recognise_equivalent_fractions import _box, _frac, _fw, row, F, BLUE, ORANGE

__all__ = ["eqm", "pies", "barsm", "says", "bottles", "row", "col", "split_bars", "fline", "BLUE", "ORANGE"]

RING = ORANGE


def _wtext(x, cy, t, fs, anchor="middle", weight="700"):
    return f'<text x="{x}" y="{cy + fs*0.35:.1f}" font-family="{F}" font-size="{fs}" font-weight="{weight}" text-anchor="{anchor}">{t}</text>'


def _tok_w(it, fs):
    """width of one token in eqm."""
    if it == "box":
        return fs * 1.6
    if isinstance(it, tuple) and it[0] == "m":
        _, w, n, d = it
        ww = fs * 1.4 if w is None else len(str(w)) * fs * 0.62 + 4
        return ww + 6 + max(_fw(n, d, fs), fs * 1.25 + 4)
    if isinstance(it, tuple):
        return max(_fw(*it, fs=fs), fs * 1.25 + 4)
    return len(it) * fs * 0.55 + 6


def _tok(x, cy, it, fs):
    """draw one token with its left edge at x."""
    w = _tok_w(it, fs)
    if it == "box":
        return _box(x + 2, cy - fs * 0.75, fs * 1.6 - 4, fs * 1.5)
    if isinstance(it, tuple) and it[0] == "m":
        _, wh, n, d = it
        ww = fs * 1.4 if wh is None else len(str(wh)) * fs * 0.62 + 4
        if wh is None:
            out = _box(x + 2, cy - fs * 0.85, ww - 4, fs * 1.7)
        else:
            out = f'<text x="{x + ww/2}" y="{cy + fs*0.45:.1f}" font-family="{F}" font-size="{fs*1.25:.0f}" font-weight="700" text-anchor="middle">{wh}</text>'
        fw = max(_fw(n, d, fs), fs * 1.25 + 4)
        return out + _frac(x + ww + 6 + fw/2, cy, n, d, fs)
    if isinstance(it, tuple):
        return _frac(x + w/2, cy, it[0], it[1], fs)
    return _wtext(x + w/2, cy, it, fs)


def _has_blank(items):
    for it in items:
        if it == "box" or (isinstance(it, tuple) and None in it):
            return True
    return False


def eqm(items, fs=34, write=None):
    """A row of tokens: (n, d) = stacked fraction, ('m', w, n, d) = mixed number, 'box' = write-in box,
    str = text such as '=' or '32 ÷ 7 ='. None anywhere = a box to write in."""
    x, body, gap = 8, "", 14
    cy = fs * 1.3 + 4
    for it in items:
        body += _tok(x, cy, it, fs)
        x += _tok_w(it, fs) + gap
    s = svg._svg(round(x - gap + 8), round(cy + fs * 1.3 + 6), body)
    if write is None:
        write = _has_blank(items)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


def _pie(cx, cy, r, d, k, fill):
    """one circle cut into d equal parts, the first k shaded (starting at 12 o'clock, clockwise)."""
    out = ""
    if k >= d:
        out += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"/>'
    elif k > 0:
        a0, a1 = -math.pi / 2, -math.pi / 2 + 2 * math.pi * k / d
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        big = 1 if k / d > 0.5 else 0
        out += f'<path d="M {cx} {cy} L {x0:.1f} {y0:.1f} A {r} {r} 0 {big} 1 {x1:.1f} {y1:.1f} Z" fill="{fill}"/>'
    if d > 1:
        for i in range(d):
            a = -math.pi / 2 + 2 * math.pi * i / d
            out += f'<line x1="{cx}" y1="{cy}" x2="{cx + r*math.cos(a):.1f}" y2="{cy + r*math.sin(a):.1f}" stroke="#222" stroke-width="2"/>'
    out += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#222" stroke-width="2.5"/>'
    return out


def pies(d, k, n=None, r=44, gap=22, ring=False, fill=BLUE, labels=False):
    """Circles each cut into d equal parts, k parts shaded in all (whole circles first). n = number of circles
    (default: just enough). ring = an orange ring around each whole circle. labels = '1 whole' under full circles."""
    n = n or max(1, math.ceil(k / d))
    body, pad = "", 10
    lab_h = 30 if labels else 0
    for i in range(n):
        cx = pad + r + i * (2 * r + gap)
        cy = pad + r
        kk = max(0, min(d, k - i * d))
        body += _pie(cx, cy, r, d, kk, fill)
        if ring and kk == d:
            body += f'<rect x="{cx - r - 7}" y="{cy - r - 7}" width="{2*r + 14}" height="{2*r + 14}" rx="16" fill="none" stroke="{RING}" stroke-width="3.5"/>'
        if labels and kk == d:
            body += f'<text x="{cx}" y="{cy + r + 30}" font-family="{F}" font-size="19" font-weight="700" text-anchor="middle">1 whole</text>'
    W = 2 * pad + n * 2 * r + (n - 1) * gap
    return svg._svg(round(W), round(2 * pad + 2 * r + lab_h), body)


def barsm(d, k, n=None, w=240, h=38, gap=None, ring=False, fill=BLUE, write=False):
    """Bars stacked one under another, each cut into d equal parts, k parts shaded in all (full bars first).
    n = number of bars (default: just enough). ring = an orange ring around each full bar.
    write = students shade it (data-write)."""
    n = n or max(1, math.ceil(k / d))
    gap = gap if gap is not None else (16 if ring else 8)
    body, x0 = "", 10
    cw = w / d
    for r in range(n):
        y = 10 + r * (h + gap)
        kk = max(0, min(d, k - r * d))
        for i in range(d):
            body += f'<rect x="{x0 + i*cw:.1f}" y="{y}" width="{cw:.1f}" height="{h}" fill="{fill if i < kk else "white"}" stroke="#222" stroke-width="2"/>'
        if ring and kk == d:
            body += f'<rect x="{x0 - 6}" y="{y - 5}" width="{w + 12}" height="{h + 10}" rx="10" fill="none" stroke="{RING}" stroke-width="3.5"/>'
    s = svg._svg(w + 2 * x0, round(20 + n * (h + gap) - gap), body)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


def says(name, tokens, w=330, fs=24):
    """A named speech bubble. tokens = list of (n, d) fractions, ('m', w, n, d) mixed numbers or text."""
    h = 130
    body = f'<rect x="3" y="3" width="{w}" height="{h}" rx="16" fill="white" stroke="#222" stroke-width="2"/>'
    body += f'<text x="18" y="32" font-family="{F}" font-weight="700" font-size="19">{name}:</text>'
    x, cy = 20, 84
    for t in tokens:
        if isinstance(t, str):
            tw = len(t) * fs * 0.55 + 6
            body += _wtext(x + tw/2, cy, t, fs)
            x += tw + 8
        else:
            body += _tok(x, cy, t, fs)
            x += _tok_w(t, fs) + 8
    return svg._svg(w + 6, h + 6, body)


def bottles(n, w=58, h=130, gap=14):
    """n juice bottles, each labeled 1/2 l."""
    body = ""
    for i in range(n):
        x = 6 + i * (w + gap)
        body += (f'<rect x="{x + w*0.32:.1f}" y="4" width="{w*0.36:.1f}" height="14" rx="2" fill="#5aa55a" stroke="#222" stroke-width="1.5"/>'
                 f'<path d="M {x + w*0.32:.1f} 18 L {x + w*0.32:.1f} 30 Q {x} 40 {x} 56 L {x} {h} Q {x} {h + 4} {x + 4} {h + 4} '
                 f'L {x + w - 4} {h + 4} Q {x + w} {h + 4} {x + w} {h} L {x + w} 56 Q {x + w} 40 {x + w*0.68:.1f} 30 L {x + w*0.68:.1f} 18 Z" '
                 f'fill="#F6B73C" stroke="#222" stroke-width="2"/>'
                 f'<rect x="{x + 4}" y="66" width="{w - 8}" height="54" rx="4" fill="white" stroke="#222" stroke-width="1.2"/>')
        body += _frac(x + w/2 - 7, 92, 1, 2, 19) + f'<text x="{x + w/2 + 9}" y="99" font-family="{F}" font-size="20" font-weight="700">l</text>'
    return svg._svg(12 + n * (w + gap) - gap, h + 10, body)


def col(*svgs, gap=10):
    """Pictures one under another, centered. Keeps data-write if any part has it."""
    import re
    dims = [(float(re.search(r'width="([\d.]+)"', x).group(1)), float(re.search(r'height="([\d.]+)"', x).group(1))) for x in svgs]
    W = max(w for w, _ in dims)
    parts, y = "", 0
    for sv, (w, h) in zip(svgs, dims):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', sv)
        vb = re.search(r'viewBox="([^"]+)"', sv).group(1)
        parts += f'<svg x="{(W - w) / 2}" y="{y}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'
        y += h + gap
    out = svg._svg(round(W), round(y - gap), parts)
    return out.replace('<svg ', '<svg data-write="1" ', 1) if any('data-write' in x for x in svgs) else out


def split_bars(d, k, s, w=320, h=46, shade_bottom=True, gap=14):
    """Two bars of the same length: the top one in d parts with k shaded; the bottom one the same with every part
    split by dashed lines into s smaller parts (shaded the same, or blank for students to shade)."""
    body, x0 = "", 6
    cw = w / d
    for r in range(2):
        y = 6 + r * (h + gap)
        for i in range(d):
            fill = BLUE if i < k and (r == 0 or shade_bottom) else "white"
            body += f'<rect x="{x0 + i*cw:.1f}" y="{y}" width="{cw:.1f}" height="{h}" fill="{fill}" stroke="#222" stroke-width="2.5"/>'
            if r == 1:
                for j in range(1, s):
                    xx = x0 + i * cw + j * cw / s
                    body += f'<line x1="{xx:.1f}" y1="{y}" x2="{xx:.1f}" y2="{y + h}" stroke="#222" stroke-width="1.6" stroke-dasharray="5 4"/>'
    s_ = svg._svg(w + 2 * x0, 2 * h + gap + 12, body)
    return s_ if shade_bottom else s_.replace('<svg ', '<svg data-write="1" ', 1)


def fline(d, split=1, w=460, fs=28, label_split=False):
    """A 0 to 1 number line in d equal steps, labeled with stacked fractions below; each step is cut by small
    dashed tick marks into `split` smaller steps (blue) for students to count."""
    x0, x1, y = 24, 24 + w, 40
    body = f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="#222" stroke-width="3"/>'
    for i in range(d * split + 1):
        x = x0 + w * i / (d * split)
        if i % split == 0:
            body += f'<line x1="{x:.1f}" y1="{y - 16}" x2="{x:.1f}" y2="{y + 16}" stroke="#222" stroke-width="3"/>'
            j = i // split
            if j == 0 or j == d:
                body += f'<text x="{x:.1f}" y="{y + 22 + fs * 1.15 + fs * 0.4:.1f}" font-family="{F}" font-size="{fs + 4}" font-weight="700" text-anchor="middle">{j // d}</text>'
            else:
                body += _frac(x, y + 22 + fs * 1.15, j, d, fs)
        else:
            body += f'<line x1="{x:.1f}" y1="{y - 10}" x2="{x:.1f}" y2="{y + 10}" stroke="#1f6fb2" stroke-width="2.5" stroke-dasharray="4 3"/>'
    return svg._svg(x1 + 24, round(y + 22 + fs * 2.3 + 8), body)
