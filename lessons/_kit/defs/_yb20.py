"""Shared helpers for batch yb20 (G2 fractions: numerators, the whole, fractions on a number line, counting in
fractions; G3: partition shapes, count beyond 1, efficient multiplication, the whole, multiply by 10 and by 100).
Not a lesson (leading underscore). Imports finished helpers (never edits them) and adds:
  fnl      a 0 to `hi` fraction number line: stacked labels, write-in boxes, lettered points, an arrow, jumps,
           a halfway mark, a blank line (only 0 and 1) or wrong (uneven) marks
  vcol     a vertical (column) calculation: digits right-aligned in place value columns, write-in answer row
  pvx      two place value charts with counters, before and after x 10 or x 100, and an arrow between
  strip    a bar of labeled parts (10 | 10 | 10 ...)
  big, fr  large-type line / sentence frame
Every picture uses svg._svg (width, height, viewBox)."""
import re
import svg
from lessons import BOX, SBOX, choices, _gd  # noqa: F401
from defs._cc_b2 import finish, sheet_guide, warm_guide, poly  # noqa: F401
from defs.g4_recognise_equivalent_fractions import _box, _frac
from defs._g3_place_value import _counter, HEAD
from defs._g4_fractions import barsm, pies  # noqa: F401
from defs._g4_fractions_b import xeq, cards2  # noqa: F401
from defs._w07_g3 import (gshape, rparts, cparts, hexparts, triparts, row, col, lab, paint_bar, mline, track,  # noqa: F401
                          says_t, M, C1, C2)

F = 'font-family="Andika, sans-serif"'
INK = "#222"
ORANGE = "#E08A1E"
RED = "#d12f2f"
BLUE = "#1f6fb2"

SFB = f'<span class="sfrac fbox"><span class="fn">{BOX}</span><span class="fd">{BOX}</span></span>'   # stacked fraction answer box
big = lambda t: f'<p class="big">{t}</p>'
fr = lambda t: f'<p class="frame">{t}</p>'
NC = lambda s: re.sub(r'<rect\b', '<rect data-cell="0"', s)   # plain picture: its white squares are not write-in cells
WR = lambda s: s if 'data-write' in s[:120] else s.replace('<svg ', '<svg data-write="1" ', 1)


def _txt(x, y, t, fs, color=INK, weight="700", anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{t}</text>'


# ---------------------------------------------------------------- fraction number line
def fnl(d, hi=1, w=560, fs=26, labels="all", boxes=(), letters=None, arrow=None, hops=(), back=False, half=False,
        blank=False, uneven=None, dots=(), hop_label=None, top_labels=None, over=None, guides=0, grow=True):
    """A number line from 0 to hi in steps of 1/d (check i is at i/d).
    labels: "all" | "ends" (whole numbers only) | "none" | a set of check numbers to label.
    boxes: check numbers that get a stacked write-in box (box over a bar over box) under the line.
    letters: {check: "A"} lettered points (dot on the line, letter above).
    arrow: a tick mark with a red arrow down onto the line.
    jumps: (from_tick, to_tick) pairs drawn as jumps above the line (back=True: arrowheads point left).
    hop_label: (n, d) written over each jump.
    half: an orange mark and "halfway" over the middle of 0 to 1.
    blank: only 0 and 1 (and the whole numbers) are drawn: students draw the tick marks.
    uneven: inner check positions (0..1) for a WRONG drawing (parts not equal).
    dots: tick marks with an orange dot.  top_labels: {check: (n, d)} stacked labels ABOVE the line.
    over: (n, d) written over every interval, or "box" (a stacked write-in box over every interval).
    guides: k gray dots under the line at k equal steps (help to draw equal parts on a blank line)."""
    n = d * hi
    x0 = 34
    step = w / n
    fsl = fs
    top = 20
    if hops: top += fs * 2.4 + 30 if hop_label else 46
    if letters or arrow is not None: top += fs + 22
    if half: top = max(top, fs * 1.6 + 40)
    if top_labels: top += fs * 2.3 + 10
    if over: top += fs * 2.4 + 16
    y = top + 14
    b = f'<line x1="{x0 - 12}" y1="{y}" x2="{x0 + w + 12}" y2="{y}" stroke="{INK}" stroke-width="3.2"/>'
    ticks = range(n + 1)
    if uneven is not None:
        xs = [x0] + [x0 + w * u for u in uneven] + [x0 + w]
    elif blank:
        xs = [x0 + w * k / hi for k in range(hi + 1)]
    else:
        xs = [x0 + i * step for i in ticks]
    for j, x in enumerate(xs):
        i = j if not blank else j * d
        whole = (uneven is None and not blank and i % d == 0) or blank or (uneven is not None and j in (0, len(xs) - 1))
        hh = 17 if whole else 12
        b += f'<line x1="{x:.1f}" y1="{y - hh}" x2="{x:.1f}" y2="{y + hh}" stroke="{INK}" stroke-width="{3 if whole else 2.4}"/>'
        if uneven is not None or blank:
            if whole:
                val = 0 if j == 0 else (hi if uneven is not None else i // d)
                b += _txt(x, y + 26 + fs, val, fs + 4)
            continue
        if i in boxes:
            b += _frac(x, y + 22 + fs * 1.15, None, None, fs)
            continue
        show = labels == "all" or (labels == "ends" and whole) or (isinstance(labels, (set, list, tuple, frozenset)) and i in labels) \
            or (whole and labels != "none")
        if not show: continue
        if whole:
            b += _txt(x, y + 26 + fs, i // d, fs + 4)
        else:
            b += _frac(x, y + 22 + fs * 1.15, i, d, fsl)
    for i, (nn, dd) in (top_labels or {}).items():
        b += _frac(x0 + i * step, y - 28 - fs * 1.15, nn, dd, fsl)
    if over:
        for j in range(len(xs) - 1):
            cx = (xs[j] + xs[j + 1]) / 2
            b += _frac(cx, y - 22 - fs * 1.15, *(over if over != "box" else (None, None)), fs)
    for k in range(1, guides):
        b += f'<circle cx="{x0 + w * k / guides:.1f}" cy="{y + 10}" r="4.5" fill="#5f6b78"/>'
    for i in dots:
        b += f'<circle cx="{x0 + i * step:.1f}" cy="{y}" r="8" fill="{ORANGE}" stroke="{INK}" stroke-width="1.5"/>'
    for i, t in (letters or {}).items():
        x = x0 + i * step
        b += f'<circle cx="{x:.1f}" cy="{y}" r="8" fill="{BLUE}" stroke="{INK}" stroke-width="1.5"/>'
        b += _txt(x, y - 24, t, fs + 2, BLUE)
    if arrow is not None:
        x = x0 + arrow * step
        b += (f'<line x1="{x:.1f}" y1="{y - fs - 30}" x2="{x:.1f}" y2="{y - 12}" stroke="{RED}" stroke-width="4"/>'
              f'<polygon points="{x - 9:.1f},{y - 20} {x + 9:.1f},{y - 20} {x:.1f},{y - 6}" fill="{RED}"/>')
    if half:
        x = x0 + w / 2 / hi
        b += f'<line x1="{x:.1f}" y1="{y - 26}" x2="{x:.1f}" y2="{y}" stroke="{ORANGE}" stroke-width="4" stroke-dasharray="6 4"/>'
        b += _txt(x, y - 34, "halfway", fs - 4, ORANGE)
    for a, c in hops:
        xa, xb = x0 + a * step, x0 + c * step
        m = (xa + xb) / 2
        hgt = 34
        b += f'<path d="M {xa:.1f} {y - 5} Q {m:.1f} {y - 2 * hgt} {xb:.1f} {y - 5}" fill="none" stroke="{ORANGE}" stroke-width="3.5"/>'
        tip = xb
        sgn = -1 if c > a else 1
        b += f'<polygon points="{tip:.1f},{y - 4} {tip + sgn * 13:.1f},{y - 13} {tip + sgn * 3:.1f},{y - 18}" fill="{ORANGE}"/>'
        if hop_label:
            b += _frac(m, y - hgt - fs * 1.2 - 4, hop_label[0], hop_label[1], fs - 4)
    H = y + 26 + fs * 2.5 + 6
    W = x0 * 2 + w
    if grow:   # an invisible white square: the sheet sizes a picture from its write-in cells, so the line grows to fill its cell
        q = round(min(140, max(24, W * 0.2)))
        b = f'<rect x="0" y="0" width="{q}" height="{q}" fill="white" stroke="white" stroke-width="0"/>' + b
    s = svg._svg(round(W), round(max(H, (q + 2) if grow else 0)), b)
    return WR(s) if boxes or blank or over == "box" or grow else s


# ---------------------------------------------------------------- vertical (column) calculation
def vcol(top, bot, op="×", ans=None, heads=None, cw=58, rh=62, fs=40):
    """A column calculation. top / bot / ans: strings right-aligned in the columns; ans None = an empty answer row
    to write in (grid squares). heads: e.g. "HTO" or "ThHTO" (colored column heads); None = no heads."""
    ncol = max(len(heads or ""), len(str(top)), len(str(bot)) + 0, len(str(ans or "")), 1)
    if ans is None: ncol = max(ncol, len(str(heads or "")) or ncol)
    lx = 48
    b, y = "", 4
    hc = {"Th": HEAD.get("th", "#e3d4f2"), "H": HEAD.get("h", "#cfe8c8"), "T": HEAD.get("t", "#fbe3a6"), "O": HEAD.get("o", "#f6c1bd")}
    if heads:
        names = ["Th", "H", "T", "O"][-ncol:]
        for c, nm in enumerate(names):
            b += (f'<rect x="{lx + c * cw}" y="{y}" width="{cw}" height="34" fill="{hc[nm]}" stroke="{INK}" stroke-width="1.8"/>'
                  + _txt(lx + c * cw + cw / 2, y + 24, nm, 20))
        y += 34
    pad = lambda s: (" " * ncol + str(s))[-ncol:]
    for r, val in enumerate([top, bot]):
        v = pad(val)
        for c in range(ncol):
            b += f'<rect x="{lx + c * cw}" y="{y}" width="{cw}" height="{rh}" fill="white" stroke="#b9c2cc" stroke-width="1.2"/>'
            if v[c].strip(): b += _txt(lx + c * cw + cw / 2, y + rh / 2 + fs * 0.36, v[c], fs, weight="400")
        if r == 1: b += _txt(lx / 2, y + rh / 2 + fs * 0.36, op, fs)
        y += rh
    b += f'<line x1="{lx - 10}" y1="{y}" x2="{lx + ncol * cw + 6}" y2="{y}" stroke="{INK}" stroke-width="3.5"/>'
    v = pad(ans) if ans is not None else " " * ncol
    for c in range(ncol):
        b += f'<rect x="{lx + c * cw}" y="{y + 3}" width="{cw}" height="{rh}" fill="white" stroke="#b9c2cc" stroke-width="1.2"/>'
        if v[c].strip(): b += _txt(lx + c * cw + cw / 2, y + 3 + rh / 2 + fs * 0.36, v[c], fs, BLUE)
    y += rh + 3
    b += f'<line x1="{lx - 10}" y1="{y + 2}" x2="{lx + ncol * cw + 6}" y2="{y + 2}" stroke="{INK}" stroke-width="3.5"/>'
    s = svg._svg(lx + ncol * cw + 10, y + 6, b)
    return WR(s) if ans is None else s


# ---------------------------------------------------------------- place value charts
def pvc(digits, cols=("H", "T", "O"), cw=104, bh=112, mode="counters", r=15):
    """one place value chart; digits = counts per column (same order as cols). mode counters | digits | blank."""
    key = {"Th": "th", "H": "h", "T": "t", "O": "o"}
    hh = 32
    b = ""
    for i, (nm, n) in enumerate(zip(cols, digits)):
        x = 2 + i * cw
        k = key[nm]
        b += (f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{HEAD[k]}" stroke="{INK}" stroke-width="1.5"/>'
              + _txt(x + cw / 2, 2 + hh / 2 + 7, nm, 20)
              + f'<rect x="{x}" y="{2 + hh}" width="{cw}" height="{bh}" fill="white" stroke="{INK}" stroke-width="1.5"/>')
        y0 = 2 + hh
        if mode == "counters" and n:
            dd = 2 * r + 5; per = 3
            ncol = (n + per - 1) // per
            xx = x + cw / 2 - (ncol - 1) * dd / 2
            for j in range(n):
                b += _counter(xx + (j // per) * dd, y0 + 8 + r + (j % per) * dd, r, k)
        elif mode == "digits" and n is not None:
            b += _txt(x + cw / 2, y0 + bh / 2 + 14, n, 40, weight="400")
    s = svg._svg(4 + len(cols) * cw, 4 + hh + bh, b)
    return WR(s) if mode == "blank" else s


def pvx(n, k=10, cols=("H", "T", "O"), after=True, cw=96, r=13):
    """n in a place value chart with counters, an arrow "x k", and the chart after (counters moved k times bigger).
    after=False: the second chart is blank (students draw the counters)."""
    def digs(v):
        s = str(v).rjust(len(cols), "0")[-len(cols):]
        return [int(c) for c in s]
    bh = 3 * (2 * r + 5) + 12
    top = pvc(digs(n), cols, cw=cw, bh=bh, r=r)
    bot = pvc(digs(n * k), cols, cw=cw, bh=bh, r=r) if after else pvc([0] * len(cols), cols, cw=cw, bh=bh, mode="blank")
    W = 4 + len(cols) * cw
    H1 = 4 + 32 + bh
    gap = 56
    ax = W - cw * 0.5
    arrow = (f'<line x1="{W / 2}" y1="{H1 + 6}" x2="{W / 2}" y2="{H1 + gap - 12}" stroke="{BLUE}" stroke-width="4"/>'
             f'<polygon points="{W / 2 - 10},{H1 + gap - 16} {W / 2 + 10},{H1 + gap - 16} {W / 2},{H1 + gap - 2}" fill="{BLUE}"/>'
             + _txt(W / 2 + 18, H1 + gap / 2 + 9, f"× {k:,}", 26, BLUE, anchor="start"))
    _ = ax
    inner = lambda s: s[s.index('>') + 1:s.rindex('</svg>')]
    body = inner(top) + arrow + f'<g transform="translate(0,{H1 + gap})">{inner(bot)}</g>'
    s = svg._svg(W + 90, H1 * 2 + gap, body)
    return WR(s) if not after else s


# ---------------------------------------------------------------- bars
def strip(vals, cw=56, h=50, fill="#fbe3a6", fs=24):
    """a bar of equal labeled parts, e.g. strip([10] * 5)."""
    b = ""
    for i, v in enumerate(vals):
        x = 2 + i * cw
        b += f'<rect x="{x}" y="2" width="{cw}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="1.8"/>' + _txt(x + cw / 2, 2 + h / 2 + fs * 0.36, v, fs)
    return svg._svg(4 + len(vals) * cw, h + 4, b)


def tens_rods(n, s=15, color="#f2c300", gap=10):
    """n tens rods side by side (each 10 cubes tall)."""
    b = ""
    for k in range(n):
        x = 4 + k * (s + gap)
        for i in range(10):
            b += f'<rect x="{x}" y="{4 + i * s}" width="{s}" height="{s}" fill="{color}" stroke="{INK}" stroke-width="1.3"/>'
    return svg._svg(8 + n * (s + gap) - gap, 8 + 10 * s, b)


def flats(n, s=7.5, per_row=5, gap=12, color="#7cc16b"):
    """n hundreds flats (10 by 10 squares)."""
    b = ""
    for k in range(n):
        x0 = 4 + (k % per_row) * (10 * s + gap); y0 = 4 + (k // per_row) * (10 * s + gap)
        b += f'<rect x="{x0}" y="{y0}" width="{10 * s}" height="{10 * s}" fill="{color}" stroke="{INK}" stroke-width="1.6"/>'
        for i in range(1, 10):
            b += (f'<line x1="{x0 + i * s}" y1="{y0}" x2="{x0 + i * s}" y2="{y0 + 10 * s}" stroke="{INK}" stroke-width="0.6"/>'
                  f'<line x1="{x0}" y1="{y0 + i * s}" x2="{x0 + 10 * s}" y2="{y0 + i * s}" stroke="{INK}" stroke-width="0.6"/>')
    cols = min(n, per_row); rows = (n + per_row - 1) // per_row
    return svg._svg(8 + cols * (10 * s + gap) - gap, 8 + rows * (10 * s + gap) - gap, b)


def pw(whole, parts, r=62, fs=44, gap=30):
    """a part-whole model: the whole in a circle on top, the parts in circles below, joined by lines.
    whole / parts: a number or text ("1"), a fraction (n, d), or None (a write-in box: stacked for a fraction part)."""
    n = len(parts)
    W = n * (2 * r) + (n - 1) * gap + 8
    cx0 = W / 2
    ytop, ybot = r + 4, r * 3 + 40
    b = ""
    xs = [4 + r + k * (2 * r + gap) for k in range(n)]
    for x in xs:
        b += f'<line x1="{cx0}" y1="{ytop + r - 4}" x2="{x}" y2="{ybot - r + 4}" stroke="{INK}" stroke-width="2.5"/>'
    def node(x, y, v):
        o = f'<circle cx="{x}" cy="{y}" r="{r}" fill="white" stroke="{INK}" stroke-width="2.5"/>'
        if v is None:
            o += _frac(x, y, None, None, fs)
        elif isinstance(v, tuple):
            o += _frac(x, y + 2, v[0], v[1], fs)
        else:
            o += _txt(x, y + fs * 0.38, v, fs + 4)
        return o
    b += node(cx0, ytop, whole)
    for x, v in zip(xs, parts):
        b += node(x, ybot, v)
    s = svg._svg(round(W), round(ybot + r + 6), b)
    return WR(s) if (whole is None or None in parts) else s


def sq_split(kind, shade=1, s=150):
    """a square cut into 4 equal parts: kind "quarters" (2 by 2 small squares) or "strips" (4 tall strips) or
    "thirds" (3 tall strips); `shade` parts shaded blue."""
    b = f'<rect x="4" y="4" width="{s}" height="{s}" fill="white" stroke="{INK}" stroke-width="3"/>'
    if kind == "quarters":
        cells = [(0, 0), (1, 0), (0, 1), (1, 1)]
        for k, (cx, cy) in enumerate(cells[:shade]):
            b += f'<rect x="{4 + cx * s / 2}" y="{4 + cy * s / 2}" width="{s / 2}" height="{s / 2}" fill="#9fc6ef"/>'
        b += (f'<line x1="{4 + s / 2}" y1="4" x2="{4 + s / 2}" y2="{4 + s}" stroke="{INK}" stroke-width="2.5"/>'
              f'<line x1="4" y1="{4 + s / 2}" x2="{4 + s}" y2="{4 + s / 2}" stroke="{INK}" stroke-width="2.5"/>')
    else:
        n = 4 if kind == "strips" else 3
        for k in range(shade):
            b += f'<rect x="{4 + k * s / n:.1f}" y="4" width="{s / n:.1f}" height="{s}" fill="#9fc6ef"/>'
        for k in range(1, n):
            b += f'<line x1="{4 + k * s / n:.1f}" y1="4" x2="{4 + k * s / n:.1f}" y2="{4 + s}" stroke="{INK}" stroke-width="2.5"/>'
    b += f'<rect x="4" y="4" width="{s}" height="{s}" fill="none" stroke="{INK}" stroke-width="3"/>'
    return svg._svg(s + 8, s + 8, b)


def coins(vals, r=34):
    """plain dirham / riyal coin circles labeled with the value (generic, no real designs)."""
    b, x = "", 4
    for v in vals:
        b += (f'<circle cx="{x + r}" cy="{r + 4}" r="{r}" fill="#e9d9a6" stroke="{INK}" stroke-width="2"/>'
              + _txt(x + r, r + 4 + 8, v, 20))
        x += 2 * r + 12
    return svg._svg(x - 8, 2 * r + 8, b)


def notes(vals, w=120, h=62):
    """plain riyal notes labeled QR n."""
    b, x = "", 4
    for v in vals:
        b += (f'<rect x="{x}" y="4" width="{w}" height="{h}" rx="6" fill="#cfe8c8" stroke="{INK}" stroke-width="2"/>'
              + _txt(x + w / 2, 4 + h / 2 + 9, f"QR {v}", 24))
        x += w + 12
    return svg._svg(x - 8, h + 8, b)


# ---------------------------------------------------------------- no slash fractions in plain-text teacher notes
_DEN = {2: ("half", "halves"), 3: ("third", "thirds"), 4: ("quarter", "quarters"), 5: ("fifth", "fifths"), 6: ("sixth", "sixths"),
        7: ("seventh", "sevenths"), 8: ("eighth", "eighths"), 9: ("ninth", "ninths"), 10: ("tenth", "tenths"),
        11: ("eleventh", "elevenths"), 12: ("twelfth", "twelfths"), 1: ("whole", "wholes")}
_FRW = re.compile(r'(?<![\w/.:\-])(?:(\d+)\s+)?(\d+)\s*/\s*(\d{1,3}(?:,\d{3})+|\d+)(?![\w/])')


_ONES = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen",
         "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
_TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
_ORDW = {"one": "first", "two": "second", "three": "third", "five": "fifth", "eight": "eighth", "nine": "ninth", "twelve": "twelfth"}


def _cardinal(n):
    if n < 20: return _ONES[n]
    if n < 100: return _TENS[n // 10] + ("-" + _ONES[n % 10] if n % 10 else "")
    if n < 1000: return _ONES[n // 100] + " hundred" + (" " + _cardinal(n % 100) if n % 100 else "")
    return _cardinal(n // 1000) + " thousand" + (" " + _cardinal(n % 1000) if n % 1000 else "")


def den_word(d, plural=True):
    """a denominator in words for any d up to 999,999: 16 -> 'sixteenths', 100 -> 'hundredths', 24 -> 'twenty-fourths'
    (never '16ths' or '100ths'). 100 and 1,000 read as 'hundredth' and 'thousandth', as in a place value chart."""
    if d in (100, 1000): w = {100: "hundredth", 1000: "thousandth"}[d]
    else:
        c = _cardinal(d); head, _, last = c.rpartition("-") if "-" in c.split(" ")[-1] else c.rpartition(" ")
        sep = "-" if "-" in c.split(" ")[-1] else " "
        o = _ORDW.get(last, last[:-1] + "ieth" if last.endswith("y") else last + "th")
        w = (head + sep if head else "") + o
    return w + "s" if plural else w


def fwords(t, four="quarter"):
    """'3/5' -> '3 fifths', '1 2/4' -> '1 and 2 quarters' in the TEXT of html (tags and attributes untouched).
    The slide notes are plain text, so a teacher reads the fraction in words there (the sheet and the guide panel
    stack written fractions)."""
    den = {**_DEN, **({4: ("fourth", "fourths")} if four == "fourth" else {})}
    def one(m):
        w, n, d = m.group(1), int(m.group(2)), int(m.group(3).replace(",", ""))
        nm = den.get(d, (den_word(d, False), den_word(d)))[0 if n == 1 else 1]
        return f"{w} and {n} {nm}" if w else f"{n} {nm}"
    out, i = [], 0
    for m in re.finditer(r'<[^>]+>', t):
        out.append(_FRW.sub(one, t[i:m.start()])); out.append(m.group(0)); i = m.end()
    out.append(_FRW.sub(one, t[i:]))
    return "".join(out)


def fstack(t):
    """'3/5' in the TEXT of html (not inside <svg>) -> a stacked fraction (the same markup as render_html.frac_html)."""
    def one(m):
        w = f'<span class="mixw">{m.group(1)}</span>' if m.group(1) else ""
        return f'{w}<span class="sfrac"><span class="fn">{m.group(2)}</span><span class="fd">{m.group(3)}</span></span>'
    out, i = [], 0
    for m in re.finditer(r'<svg\b.*?</svg>|<[^>]+>', t, re.S):
        out.append(_FRW.sub(one, t[i:m.start()])); out.append(m.group(0)); i = m.end()
    out.append(_FRW.sub(one, t[i:]))
    return "".join(out)


def no_slash(L, four="quarter"):
    """Call last in a lesson def: teacher notes and key-word meanings get fractions in words; warm-up and check
    HTML gets stacked fractions (those strings reach the slides page unstacked)."""
    for sec in ("prereq", "ido", "wedo", "youdo", "exit"):
        for p in L.get(sec, []):
            for k in ("guide", "notes", "slide"):
                if isinstance(p.get(k), str): p[k] = fwords(p[k], four)
            if sec == "prereq" and isinstance(p.get("q"), str): p["q"] = fstack(p["q"])
            if sec == "exit" and isinstance(p.get("a"), str): p["a"] = fwords(p["a"], four)
    for w in L.get("warm4", []):
        w["q"] = fstack(w["q"]); w["slide"] = fwords(w.get("slide", ""), four); w["a"] = fwords(str(w.get("a", "")), four)
    for k in ("warm_guide", "learn_guide"):
        if isinstance(L.get(k), str): L[k] = fwords(L[k], four)
    L["guide"] = {k: fwords(v, four) if isinstance(v, str) else v for k, v in L.get("guide", {}).items()}
    it = L.get("intro", {})
    if "vocab" in it: it["vocab"] = [(a, fwords(b, four)) for a, b in it["vocab"]]
    return L
