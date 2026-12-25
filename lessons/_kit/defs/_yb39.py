"""Shared helpers for year batch yb39 (G2 W18: non-unit fractions of a set, reasoning with fractions of an amount;
G3 W18: multiply a 2-digit number by a 1-digit number, divide a 2-digit number by a 1-digit number (2), with
remainders; G4 W18: equivalent fractions and decimals (hundredths), equivalent fractions and decimals, thousandths
as fractions; G5 W18: add or multiply?, fraction of an amount, fraction of an amount: find the whole).
Not a lesson (the leading underscore keeps it from auto-loading).
  fbar     a bar model: d equal parts, counters or a label (or a write-in box) in each part, shaded parts, the whole
           above with a brace, an optional brace under some parts
  kgrid    a thousandths grid: 10 columns (tenths) of 10 boxes (hundredths), each box cut into 10 slivers
  pvd      a decimal place value chart (ones, tenths, hundredths, thousandths) with counters, digits or empty
  fline    one number line, labels above (fractions) and below (decimals), write-in boxes, arrows
  cgrid    a written column method grid (H T O), any rows, lines, carried digits, side labels (partial products)
  groups   counters (cubes) in circled equal groups, with the ones left over apart (remainders)
  rem_box  a "left over" box with counters, to sit beside a sharing chart
  arrows2  two numbers linked by a top arrow (a to b) and a bottom arrow (b to a): +6 / -6 or x4 / ÷4
  cbars    comparison bars: b as a + more (additive) or as k copies of a (multiplicative)
  dnl2     a double number line: two separate lines, values lined up, a "x k" arrow down at the right
  seqrow   a number sequence in boxes, empty boxes to write in
  done     attach the notes (p["g"] -> p["guide"]), teacher wording with fractions in words, old warm rows
Every picture uses svg._svg (width, height, viewBox). Fractions in pictures are stacked (never a/b)."""
from model_colors import PV as _PV, PV_TINT as _PVT, DEC as _DEC, DEC_TINT as _DECT  # one scheme with the tools
import re
import svg
from lessons import BOX, SBOX, choices, coins_svg, notes_svg, _gd  # noqa: F401
from defs.g4_recognise_equivalent_fractions import _frac, _fw
from defs._g4_fractions_b import xeq, cards2  # noqa: F401
from defs._yb08 import share, pwd, hgrid, row, col  # noqa: F401
from defs._yb22 import mc, tf_rows  # noqa: F401
from defs._cc_b2 import sheet_guide  # noqa: F401

FF = "Andika, sans-serif"
INK = "#222"
SHADE = "#9ecbe8"
LIGHT = "#fffdf2"
RED, YEL, BLUE, ORANGE, GREEN = "#d62828", "#f2c300", "#2f6fd1", "#E08A1E", "#3f9b3a"
PV_COL = {"h": "#3f9b3a", "t": "#f2b705", "o": "#e04a3a"}
PV_HEAD = {"h": "#d6ecd0", "t": "#fdeebd", "o": "#f8cfca"}


def T(x, y, t, fs=24, w="700", fill=INK, anchor="middle"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FF}" font-size="{fs:.1f}" font-weight="{w}" fill="{fill}" '
            f'text-anchor="{anchor}">{t}</text>')


def BX(x, y, w, h, sw=2.4):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="5" fill="white" stroke="{INK}" stroke-width="{sw}" data-cell="1"/>'


def WR(s, on=True):
    return s.replace('<svg ', '<svg data-write="1" ', 1) if on and 'data-write' not in s[:160] else s


def NC(s):
    return re.sub(r'<(rect|circle)\b(?![^>]*data-cell)', r'<\1 data-cell="0"', s)


big = lambda t: f'<p class="big">{t}</p>'
fr = lambda t: f'<p class="frame">{t}</p>'
vis = lambda s: f'<div class="vis">{s}</div>'
SFB = f'<span class="sfrac fbox"><span class="fn">{BOX}</span><span class="fd">{BOX}</span></span>'   # stacked answer box


def _lab(cx, cy, v, fs, bw=None, bh=None):
    """a label centered at (cx, cy): None = a write-in box, (n, d) = a stacked fraction, else text."""
    if v is None:
        bw, bh = bw or fs * 2.6, bh or fs * 1.6
        return BX(cx - bw / 2, cy - bh / 2, bw, bh)
    if isinstance(v, tuple):
        return _frac(cx, cy, v[0], v[1], fs * 0.8)
    if v == "?":
        return T(cx, cy + fs * 0.36, "?", fs * 1.1, fill=RED)
    return T(cx, cy + fs * 0.36, v, fs)


def _brace_up(x1, x2, y, h=14):
    """a brace over [x1, x2], tip pointing up at y - h."""
    m = (x1 + x2) / 2
    return (f'<path d="M{x1:.1f},{y:.1f} Q{x1:.1f},{y-h/2:.1f} {x1+12:.1f},{y-h/2:.1f} L{m-10:.1f},{y-h/2:.1f} Q{m:.1f},{y-h/2:.1f} {m:.1f},{y-h:.1f} '
            f'Q{m:.1f},{y-h/2:.1f} {m+10:.1f},{y-h/2:.1f} L{x2-12:.1f},{y-h/2:.1f} Q{x2:.1f},{y-h/2:.1f} {x2:.1f},{y:.1f}" fill="none" stroke="{INK}" stroke-width="2.4"/>')


def _brace_dn(x1, x2, y, h=14):
    m = (x1 + x2) / 2
    return (f'<path d="M{x1:.1f},{y:.1f} Q{x1:.1f},{y+h/2:.1f} {x1+12:.1f},{y+h/2:.1f} L{m-10:.1f},{y+h/2:.1f} Q{m:.1f},{y+h/2:.1f} {m:.1f},{y+h:.1f} '
            f'Q{m:.1f},{y+h/2:.1f} {m+10:.1f},{y+h/2:.1f} L{x2-12:.1f},{y+h/2:.1f} Q{x2:.1f},{y+h/2:.1f} {x2:.1f},{y:.1f}" fill="none" stroke="{INK}" stroke-width="2.4"/>')


def _ctr(cx, cy, r, fill=RED, lab=None):
    out = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="1.5" data-cell="0"/>'
    if lab:
        fs = r * (0.95 if len(lab) <= 2 else 0.75)
        out += T(cx, cy + fs * 0.36, lab, fs, fill="white" if fill != YEL else INK)
    return out


# ---------------------------------------------------------------- bar model
def fbar(d, whole=False, parts=None, shade=(), counters=None, w=None, h=74, fs=30, under=None, r=11, per=None,
         fills=None, write=None, cfill=RED):
    """A bar of d equal parts.
    whole: the label over the whole bar with a brace (number / text / "?" / None = box; False = no brace).
    parts: one label per part (None = box, "" = nothing, "?" = a red ?, (n, d) = stacked fraction).
    shade: part indexes to shade (an int k = the first k parts). counters: counters in every part (int).
    under: (i0, i1, label) a brace under parts i0..i1 with a label (same kinds as whole)."""
    if isinstance(shade, int):
        shade = range(shade)
    shade = set(shade)
    parts = parts if parts is not None else [""] * d
    per = per or (counters if counters and counters <= 5 else (counters + 1) // 2 if counters and counters <= 10 else 5)
    nrow = ((counters or 0) + per - 1) // per if counters else 1
    if counters:
        h = max(h, nrow * (2 * r + 6) + 16)
    pw = (w / d) if w else max(64, min(110, 560 / d), (per * (2 * r + 6) + 14) if counters else 0)
    W_ = pw * d
    top = 4 + (fs * 1.9 + 18 if whole is not False else 0)
    b = ""
    for i in range(d):
        x = 6 + i * pw
        f = (fills[i] if fills else (SHADE if i in shade else LIGHT))
        b += f'<rect x="{x:.1f}" y="{top:.1f}" width="{pw:.1f}" height="{h}" fill="{f}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
        if counters:
            for j in range(counters):
                rr, cc = divmod(j, per)
                m = min(per, counters - rr * per)
                cx = x + pw / 2 + (cc - (m - 1) / 2) * (2 * r + 6)
                cy = top + h / 2 + (rr - (nrow - 1) / 2) * (2 * r + 6)
                b += _ctr(cx, cy, r, cfill)
        elif parts[i] != "":
            b += _lab(x + pw / 2, top + h / 2, parts[i], fs, bw=min(pw - 12, fs * 2.6), bh=min(h - 14, fs * 1.6))
    if whole is not False:
        b += _brace_up(6, 6 + W_, top - 4, 16)
        b += _lab(6 + W_ / 2, top - 22 - fs * 0.55, whole, fs, bh=fs * 1.5)
    H = top + h + 6
    if under:
        i0, i1, lab = under
        x1, x2 = 6 + i0 * pw, 6 + (i1 + 1) * pw
        b += _brace_dn(x1 + 2, x2 - 2, top + h + 4, 16)
        b += _lab((x1 + x2) / 2, top + h + 26 + fs * 0.6, lab, fs, bh=fs * 1.5)
        H = top + h + 34 + fs * 1.4
    if write is None:
        write = whole is None or None in parts or (under is not None and under[2] is None)
    return WR(svg._svg(round(W_ + 12), round(H), b), write)


# ---------------------------------------------------------------- thousandths grid
def kgrid(n, cell=34, fill="#2f7fc1", write=False):
    """A thousandths grid: 10 columns of 10 boxes; each box is cut into 10 thin slivers. n thousandths are shaded:
    full columns first (1 column = 100 thousandths), then boxes down the next column (1 box = 10), then slivers."""
    b = ""
    d = "".join(f"M{4 + c * cell + cell * k / 10:.1f},4V{4 + 10 * cell}" for c in range(10) for k in range(1, 10))
    b += f'<path d="{d}" stroke="#e1e5e8" stroke-width="0.35" fill="none"/>'
    cols, rest = divmod(n, 100)
    boxes, sl = divmod(rest, 10)
    sh = f'fill="{fill}" fill-opacity="0.72" data-cell="0"'
    if cols:
        b += f'<rect x="4" y="4" width="{cols * cell}" height="{10 * cell}" {sh}/>'
    if boxes:
        b += f'<rect x="{4 + cols * cell}" y="4" width="{cell}" height="{boxes * cell}" {sh}/>'
    if sl:
        b += f'<rect x="{4 + cols * cell}" y="{4 + boxes * cell}" width="{cell * sl / 10:.1f}" height="{cell}" {sh}/>'
    d = "".join(f"M4,{4 + k * cell}H{4 + 10 * cell}" for k in range(1, 10))
    b += f'<path d="{d}" stroke="{INK}" stroke-width="1.2" fill="none"/>'
    d = "".join(f"M{4 + k * cell},4V{4 + 10 * cell}" for k in range(1, 10))
    b += f'<path d="{d}" stroke="{INK}" stroke-width="2.2" fill="none"/>'
    b += f'<rect x="4" y="4" width="{10 * cell}" height="{10 * cell}" fill="none" stroke="{INK}" stroke-width="3"/>'
    return WR(svg._svg(8 + 10 * cell, 8 + 10 * cell, b), write)


def grids(*ns, cell=20, gap=26, k=False):
    """hundred squares (or thousandths grids with k=True) side by side: grids(100, 51) shows 1.51."""
    return svg.side_by_side(*[kgrid(n, cell=cell) if k else NC(hgrid(n, cell=cell)) for n in ns], gap=gap)


# ---------------------------------------------------------------- decimal place value chart
DHEAD = {"O": ("Ones", _PVT["O"], _PV["O"], "1"), "t": ("Tenths", _DECT["t"], _DEC["t"], "0.1"),
         "h": ("Hundredths", _DECT["h"], _DEC["h"], "0.01"), "th": ("Thousandths", _DECT["th"], _DEC["th"], "0.001")}
FLAB = {"O": "1", "t": (1, 10), "h": (1, 100), "th": (1, 1000)}


def pvd(cols, vals, mode="counters", cw=150, r=19, frac=False, point=True, write=None):
    """A place value chart with the columns given ("O", "t", "h", "th"). vals: one value per column (a count of
    counters, a digit, or None = empty box in digits mode). mode: counters | digits | blank.
    frac=True labels the counters 1/10, 1/100, 1/1000 (stacked) instead of 0.1, 0.01, 0.001."""
    hh = 44
    per = max(1, min(5, int((cw - 10) // (2 * r + 6))))
    mx = max([v or 0 for v in vals]) if mode == "counters" else 0
    nr = max(1, (mx + per - 1) // per)
    rh = max(80, nr * (2 * r + 6) + 18) if mode == "counters" else 86
    b = ""
    for j, (k, v) in enumerate(zip(cols, vals)):
        name, head, cc, lab = DHEAD[k]
        x = 4 + j * cw
        b += (f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{head}" stroke="{INK}" stroke-width="2"/>'
              + T(x + cw / 2, 2 + hh / 2 + 7, name, min(21, (cw - 10) / (len(name) * 0.56)))
              + f'<rect x="{x}" y="{2 + hh}" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2" data-cell="0"/>')
        if mode == "counters" and v:
            for i in range(v):
                rr, c2 = divmod(i, per)
                m = min(per, v - rr * per)
                cx = x + cw / 2 + (c2 - (m - 1) / 2) * (2 * r + 6)
                cy = 2 + hh + rh / 2 + (rr - (nr - 1) / 2) * (2 * r + 6)
                b += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{cc}" stroke="{INK}" stroke-width="1.5" data-cell="0"/>'
                fl = FLAB[k] if frac else lab
                if isinstance(fl, tuple):
                    fs = r * (0.62 if fl[1] < 100 else 0.5 if fl[1] < 1000 else 0.42)
                    b += (T(cx, cy - fs * 0.18, fl[0], fs, fill="white") + f'<line x1="{cx - r * 0.62:.1f}" y1="{cy + 1:.1f}" x2="{cx + r * 0.62:.1f}" y2="{cy + 1:.1f}" stroke="white" stroke-width="1.6"/>'
                          + T(cx, cy + fs * 1.02, fl[1], fs, fill="white"))
                else:
                    fs = r * (0.9 if len(fl) <= 1 else 0.72 if len(fl) <= 3 else 0.6 if len(fl) <= 4 else 0.5)
                    b += T(cx, cy + fs * 0.36, fl, fs, fill="white")
        elif mode == "digits":
            if v is None:
                b += BX(x + cw / 2 - 30, 2 + hh + rh / 2 - 30, 60, 60)
            else:
                b += T(x + cw / 2, 2 + hh + rh / 2 + 17, str(v), 48)
    if point and "O" in cols and len(cols) > 1:
        px = 4 + (cols.index("O") + 1) * cw
        b += f'<circle cx="{px}" cy="{2 + hh + rh - 12}" r="7" fill="{INK}"/>'
    if write is None:
        write = mode == "blank" or (mode == "digits" and None in vals)
    return WR(svg._svg(round(8 + len(cols) * cw), round(4 + hh + rh), b), write)


# ---------------------------------------------------------------- number line (fractions above, decimals below)
def fline(steps, top=None, bot=None, w=620, fs=26, arrows=(), big_at=None, write=None):
    """One number line with `steps` equal intervals. top / bot: {check: label} above / below the line; a label None
    is a write-in box, (n, d) a stacked fraction, ('m', w, n, d) a mixed number, else text. arrows: tick marks (may be
    halfway, e.g. 2.5) with an orange arrow down onto the line."""
    top, bot = top or {}, bot or {}
    x0 = 44
    X = lambda i: x0 + w * i / steps
    y = fs * 2.6 + 28
    big_at = big_at if big_at is not None else (0, steps)
    b = f'<line x1="{x0 - 20}" y1="{y}" x2="{X(steps) + 20}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for i in range(steps + 1):
        bg = i in big_at
        b += f'<line x1="{X(i):.1f}" y1="{y - (17 if bg else 11)}" x2="{X(i):.1f}" y2="{y + (17 if bg else 11)}" stroke="{INK}" stroke-width="{3 if bg else 2}"/>'

    def lab(i, v, up):
        cx = X(i)
        cy = (y - 24 - fs * 1.1) if up else (y + 24 + fs * 1.1)
        if v is None:
            return BX(cx - fs * 1.5, cy - fs * 0.95, fs * 3, fs * 1.9)
        if isinstance(v, tuple) and v[0] == "m":
            ww = len(str(v[1])) * fs * 0.7
            return T(cx - _fw(v[2], v[3], fs * 0.85) / 2 - 2, cy + fs * 0.42, v[1], fs * 1.15, anchor="end") + _frac(cx + ww * 0.15, cy, v[2], v[3], fs * 0.85)
        if isinstance(v, tuple):
            return _frac(cx, cy, v[0], v[1], fs * 0.9)
        return T(cx, cy + fs * 0.36, v, fs)
    for i, v in top.items():
        b += lab(i, v, True)
    for i, v in bot.items():
        b += lab(i, v, False)
    for a in arrows:
        xa = X(a)
        b += (f'<line x1="{xa:.1f}" y1="{y - 54}" x2="{xa:.1f}" y2="{y - 18}" stroke="{ORANGE}" stroke-width="4"/>'
              f'<polygon points="{xa - 9:.1f},{y - 26} {xa + 9:.1f},{y - 26} {xa:.1f},{y - 10}" fill="{ORANGE}"/>')
    H = y + 30 + fs * 2.3
    if write is None:
        write = None in top.values() or None in bot.values()
    return WR(svg._svg(round(2 * x0 + w), round(H), b), write)


# ---------------------------------------------------------------- written column method
CHEAD = {k: _PVT[k] for k in ("Th", "H", "T", "O")}


def cgrid(rows, n=3, lines=(1,), op=None, carry=None, side=None, cw=56, rh=58, fs=38, heads=True, write=None):
    """A column method grid with n place value columns (H T O for n=3). rows: strings right-aligned into the
    columns; a char '?' is an empty write-in box, ' ' nothing. lines: row indexes with a line UNDER them.
    op: {row: '×'} a sign left of that row. carry: {(row, col): '1'} a small digit at the bottom of that cell.
    side: {row: 'text'} a label to the right of the row (e.g. '2 × 4')."""
    keys = ["Th", "H", "T", "O"][4 - n:]
    lx = 48
    op, carry, side = op or {}, carry or {}, side or {}
    sw = max([len(s) for s in side.values()] + [0]) * fs * 0.5 + (24 if side else 0)
    b, y = "", 3
    if heads:
        for c, k in enumerate(keys):
            b += (f'<rect x="{lx + c * cw}" y="{y}" width="{cw}" height="34" fill="{CHEAD[k]}" stroke="{INK}" stroke-width="2"/>'
                  + T(lx + c * cw + cw / 2, y + 25, k, 21))
        y += 34
    wr = False
    for ri, s in enumerate(rows):
        s = (" " * n + s)[-n:]
        for c in range(n):
            x = lx + c * cw
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="#fefefe" stroke="#9aa3ad" stroke-width="1.2" data-cell="0"/>'
            ch = s[c]
            if ch == "?":
                wr = True
                b += BX(x + 7, y + 7, cw - 14, rh - 14, 1.8)
            elif ch.strip():
                b += T(x + cw / 2, y + rh / 2 + fs * 0.36, ch, fs, w="400")
            if (ri, c) in carry:
                b += T(x + cw / 2 + cw * 0.3, y + rh - 5, carry[(ri, c)], fs * 0.5, fill=BLUE)
        if ri in op:
            b += T(lx / 2, y + rh / 2 + fs * 0.36, op[ri], fs)
        if ri in side:
            b += T(lx + n * cw + 16, y + rh / 2 + fs * 0.3, side[ri], fs * 0.62, w="700", fill="#555", anchor="start")
        y += rh
        if ri in lines:
            b += f'<line x1="{lx - 8}" y1="{y}" x2="{lx + n * cw + 6}" y2="{y}" stroke="{INK}" stroke-width="3.2"/>'
    if write is None:
        write = wr
    return WR(svg._svg(round(lx + n * cw + 8 + max(sw, lx - 8)), round(y + 4), b), write)


# ---------------------------------------------------------------- remainders
def groups(total, size, r=15, gap=6, per_row=None, label=True, ring=True):
    """total counters (cubes) in circled equal groups of `size`; the ones left over sit apart, not circled."""
    g, rem = divmod(total, size)
    per = per_row or (size if size <= 5 else (size + 1) // 2)
    nr = (size + per - 1) // per
    gw = per * (2 * r + gap) - gap + 20
    gh = nr * (2 * r + gap) - gap + 20
    b, x = "", 6
    for k in range(g):
        if ring:
            b += f'<rect x="{x}" y="6" width="{gw}" height="{gh}" rx="18" fill="none" stroke="{BLUE}" stroke-width="2.6" data-cell="0"/>'
        for j in range(size):
            rr, cc = divmod(j, per)
            b += _ctr(x + 10 + r + cc * (2 * r + gap), 16 + r + rr * (2 * r + gap), r, YEL)
        x += gw + 14
    H = gh + 12
    if rem:
        x += 10
        for j in range(rem):
            rr, cc = divmod(j, per)
            b += _ctr(x + 10 + r + cc * (2 * r + gap), 16 + r + rr * (2 * r + gap), r, RED)
        rw = max(min(rem, per) * (2 * r + gap) - gap + 20, 110)
        if label:
            b += T(x + rw / 2, gh + 34, "left over", 20, fill=RED)
            H = gh + 44
        x += rw + 6
    return NC(svg._svg(round(x + 4), round(H), b))


def rem_box(tens=0, ones=0, r=18, title="Left over"):
    """a dashed box holding the counters left over after sharing (place value counters 10 and 1)."""
    items = ["10"] * tens + ["1"] * ones
    n = max(1, len(items))
    per = min(3, n)
    nr = (n + per - 1) // per
    w = max(per * (2 * r + 6) + 24, 118)
    h = nr * (2 * r + 6) + 50
    b = (f'<rect x="4" y="4" width="{w}" height="{h}" rx="12" fill="#fff6f0" stroke="{RED}" stroke-width="2.4" stroke-dasharray="7 5" data-cell="0"/>'
         + T(4 + w / 2, 28, title, 19, fill=RED))
    for i, lab in enumerate(items):
        rr, cc = divmod(i, per)
        m = min(per, len(items) - rr * per)
        cx = 4 + w / 2 + (cc - (m - 1) / 2) * (2 * r + 6)
        b += _ctr(cx, 44 + r + rr * (2 * r + 6), r, PV_COL["t" if lab == "10" else "o"], lab)
    return NC(svg._svg(round(w + 8), round(h + 8), b))


# ---------------------------------------------------------------- add or multiply
def _arc(x1, x2, y, up=True, lab="", fs=28, col=BLUE):
    m = (x1 + x2) / 2
    dy = -46 if up else 46
    tip = (x2, y) if up else (x1, y)
    b = f'<path d="M{(x1 if up else x2):.1f},{y:.1f} Q{m:.1f},{y + 2 * dy:.1f} {tip[0]:.1f},{tip[1]:.1f}" fill="none" stroke="{col}" stroke-width="3.2"/>'
    tx, ty = tip
    if up:
        b += f'<polygon points="{tx:.1f},{ty:.1f} {tx - 4:.1f},{ty - 16:.1f} {tx + 11:.1f},{ty - 9:.1f}" fill="{col}"/>'
    else:
        b += f'<polygon points="{tx:.1f},{ty:.1f} {tx + 4:.1f},{ty + 16:.1f} {tx - 11:.1f},{ty + 9:.1f}" fill="{col}"/>'
    ly = y + dy - (fs * 0.3 if up else -fs * 0.9)
    if lab is None:
        b += BX(m - fs * 1.6, ly - fs * 1.05, fs * 3.2, fs * 1.6)
    else:
        b += T(m, ly, lab, fs, fill=col)
    return b


def arrows2(a, b_, top=None, bot=None, fs=34, bw=110, gap=150):
    """two numbers in boxes; an arrow above from a to b (top label) and an arrow below from b to a (bot label).
    a, b_, top or bot None = a write-in box; top / bot False = no arrow."""
    x1, x2 = 6, 6 + bw + gap
    y0, bh = 96, 76
    b = ""
    for x, v in ((x1, a), (x2, b_)):
        b += f'<rect x="{x}" y="{y0}" width="{bw}" height="{bh}" rx="14" fill="#eef4fb" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
        b += BX(x + 18, y0 + 12, bw - 36, bh - 24) if v is None else T(x + bw / 2, y0 + bh / 2 + fs * 0.36, v, fs)
    if top is not False:
        b += _arc(x1 + bw / 2 + 10, x2 + bw / 2 - 10, y0 - 4, True, top, fs * 0.82)
    if bot is not False:
        b += _arc(x1 + bw / 2 + 10, x2 + bw / 2 - 10, y0 + bh + 4, False, bot, fs * 0.82, col=ORANGE)
    write = None in (a, b_, top, bot)
    return WR(svg._svg(x2 + bw + 8, y0 + bh + 100, b), write)


def cbars(a, b_, k=None, unit=None, h=58, fs=28, names=("A", "B"), more="auto", write=None):
    """comparison bars. k: b_ drawn as k copies of a (multiplicative); else b_ = a + (b_ - a) (additive), the extra
    part labeled `more` (default "+ d"; None = a box)."""
    unit = unit or min(64, 520 / max(b_, 1))
    lx = 46
    b = ""
    y1, y2 = 6, 6 + h + 22
    b += T(lx / 2, y1 + h / 2 + 10, names[0], 26) + T(lx / 2, y2 + h / 2 + 10, names[1], 26)
    b += f'<rect x="{lx}" y="{y1}" width="{a * unit:.1f}" height="{h}" fill="{SHADE}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>' + T(lx + a * unit / 2, y1 + h / 2 + fs * 0.36, a, fs)
    if k:
        for i in range(k):
            b += f'<rect x="{lx + i * a * unit:.1f}" y="{y2}" width="{a * unit:.1f}" height="{h}" fill="{SHADE}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>' + T(lx + (i + 0.5) * a * unit, y2 + h / 2 + fs * 0.36, a, fs)
    else:
        d = b_ - a
        b += f'<rect x="{lx}" y="{y2}" width="{a * unit:.1f}" height="{h}" fill="{SHADE}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>' + T(lx + a * unit / 2, y2 + h / 2 + fs * 0.36, a, fs)
        b += f'<rect x="{lx + a * unit:.1f}" y="{y2}" width="{d * unit:.1f}" height="{h}" fill="#f6c17a" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        lab = f"+ {d}" if more == "auto" else more
        b += _lab(lx + (a + d / 2) * unit, y2 + h / 2, lab, fs, bw=min(d * unit - 10, fs * 2.6), bh=h - 14)
    W_ = lx + b_ * unit + 8
    if write is None:
        write = more is None and not k
    return WR(svg._svg(round(W_), round(y2 + h + 6), b), write)


def dnl2(top, bot, fs=28, w=560, ktop=None, kdown=None, names=None):
    """a double number line: two separate lines lined up. top / bot: lists of labels at equal steps (None = box).
    kdown: a label for an arrow down at the right end (e.g. '× 3'). names: labels left of the lines."""
    n = len(top) - 1
    lx = 70 if names else 30
    X = lambda i: lx + w * i / n
    y1 = 20 + fs * 1.6
    y2 = y1 + 110
    b = ""
    for y in (y1, y2):
        b += f'<line x1="{lx - 14}" y1="{y}" x2="{X(n) + 14}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
        for i in range(n + 1):
            b += f'<line x1="{X(i):.1f}" y1="{y - 12}" x2="{X(i):.1f}" y2="{y + 12}" stroke="{INK}" stroke-width="2.4"/>'
    for i in range(n + 1):
        b += f'<line x1="{X(i):.1f}" y1="{y1 + 16}" x2="{X(i):.1f}" y2="{y2 - 16}" stroke="#b5bcc4" stroke-width="1.6" stroke-dasharray="5 5"/>'
        for v, cy in ((top[i], y1 - 20 - fs * 0.5), (bot[i], y2 + 22 + fs * 0.55)):
            b += BX(X(i) - fs * 1.2, cy - fs * 0.8, fs * 2.4, fs * 1.6) if v is None else T(X(i), cy + fs * 0.36, v, fs)
    if names:
        b += T(lx - 30, y1 + 8, names[0], 22, fill="#555") + T(lx - 30, y2 + 8, names[1], 22, fill="#555")
    if kdown:
        xa = X(n) + 44
        b += (f'<line x1="{xa}" y1="{y1}" x2="{xa}" y2="{y2 - 14}" stroke="{ORANGE}" stroke-width="3.4"/>'
              f'<polygon points="{xa - 9},{y2 - 22} {xa + 9},{y2 - 22} {xa},{y2 - 4}" fill="{ORANGE}"/>' + T(xa + 12, (y1 + y2) / 2 + 9, kdown, fs * 0.85, fill=ORANGE, anchor="start"))
    W_ = X(n) + (60 + fs * 0.6 * len(kdown) if kdown else 30)
    return WR(svg._svg(round(W_), round(y2 + 30 + fs * 1.2), b), None in top or None in bot)


def seqrow(items, cw=84, ch=70, fs=36, gap=18):
    """a number sequence in boxes, commas between; None = an empty box to write in."""
    b = ""
    for i, v in enumerate(items):
        x = 6 + i * (cw + gap)
        if v is None:
            b += BX(x, 6, cw, ch, 2.6)
        else:
            b += f'<rect x="{x}" y="6" width="{cw}" height="{ch}" rx="8" fill="#eef4fb" stroke="{INK}" stroke-width="2.4" data-cell="0"/>' + T(x + cw / 2, 6 + ch / 2 + fs * 0.36, v, fs)
        if i < len(items) - 1:
            b += T(x + cw + gap / 2, 6 + ch - 4, ",", fs)
    return WR(svg._svg(12 + len(items) * (cw + gap) - gap, ch + 12, b), None in items)


# ---------------------------------------------------------------- teacher wording: fractions in words
_ORD = {2: ("half", "halves"), 3: ("third", "thirds"), 4: ("quarter", "quarters"), 5: ("fifth", "fifths"),
        6: ("sixth", "sixths"), 7: ("seventh", "sevenths"), 8: ("eighth", "eighths"), 9: ("ninth", "ninths"),
        10: ("tenth", "tenths"), 11: ("eleventh", "elevenths"), 12: ("twelfth", "twelfths"), 15: ("fifteenth", "fifteenths"),
        20: ("twentieth", "twentieths"), 25: ("twenty-fifth", "twenty-fifths"), 50: ("fiftieth", "fiftieths"),
        100: ("hundredth", "hundredths"), 1000: ("thousandth", "thousandths")}
_FR = re.compile(r"(?<![\w/.])(?:(\d+)\s+)?(\d+)\s*/\s*(\d+)(?![\w/])")


def fword(n, d, w=None):
    n, d = int(n), int(d)
    f = f"{n} {_ORD[d][0 if n == 1 else 1]}" if d in _ORD else f"{n} over {d}"
    return f"{w} and {f}" if w else f


def fwords(html):
    if not html or "/" not in html:
        return html
    out, i = [], 0
    for m in re.finditer(r"<[^>]+>", html):
        out.append(_FR.sub(lambda m2: fword(m2.group(2), m2.group(3), m2.group(1)), html[i:m.start()]))
        out.append(m.group(0))
        i = m.end()
    out.append(_FR.sub(lambda m2: fword(m2.group(2), m2.group(3), m2.group(1)), html[i:]))
    return "".join(out)


def _fw_note(g):
    return {k: ([fwords(x) for x in v] if isinstance(v, list) and v and isinstance(v[0], str) else fwords(v) if isinstance(v, str) else v)
            for k, v in g.items()}


def wguide(strands, tier2):
    return _gd(intro="In this warm-up we practice 4 skills from before.",
               steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
               point="Warm-up is review, not new learning. Boxes 1 and 2 are easier, 3 and 4 harder. Rotate: " + ", ".join(strands) + ".",
               ell="Read each box aloud once. Point to the key word.", tier2=tier2,
               watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")


def guide(one, dnm, model, avoid, rotate, checks, gate, vocab, words, routine, route, ido_watch, talk, wedo_watch,
          stuck, indep, skip, exits, show, stems, support):
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    g = {
        "Title": f"<h4>Lesson in one sentence</h4><p>{one}</p><div class=\"dnm\"><b>Do not miss:</b> {dnm}</div>"
                 f"<h4>Key model</h4><p>{model}</p><h4>Avoid</h4><p>{avoid}</p>",
        "Warm-up": f"<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: {rotate}.</p>",
        "Check": f"<h4>Prerequisite check</h4><ul>{li(checks)}</ul><div class=\"dnm\"><b>Gate:</b> {gate}</div>",
        "Learn": f"<h4>Teach 3 words only</h4><ul>{li(f'<b>{w}</b> = {m}' for w, m in vocab)}</ul>"
                 f"<h4>Teacher words</h4><ul>{li(words)}</ul><h4>Routine</h4><p>{routine}</p>",
        "I Do": f"<h4>Teaching route</h4><ol>{li(route)}</ol><h4>Watch for</h4><ul>{li(ido_watch)}</ul>",
        "We Do": f"<h4>Partner talk</h4><p>{talk}</p><h4>Watch for</h4><ul>{li(wedo_watch)}</ul><h4>If stuck</h4><p>{stuck}</p>",
        "You Do": f"<h4>Independent work</h4><p>{indep}</p><h4>Skip if overloaded</h4><p>{skip}</p>",
        "Exit": f"<h4>Exit ticket (about 4 minutes)</h4><ul>{li(exits)}</ul><h4>Show call</h4><p>{show}</p>",
        "Sheet": sheet_guide(stems, support),
    }
    return {k: fwords(v) for k, v in g.items()}


def done(L, warm_strands, warm_tier2, learn):
    """finish a lesson: each problem's note dict p['g'] becomes its Guide D note (fractions in words), I Do / We Do
    slide notes in words, multi-step problems (work=True) never calc cells, old-style warm rows from warm4."""
    for sec in ("prereq", "ido", "wedo", "youdo", "exit"):
        for i, p in enumerate(L[sec]):
            g = p.pop("g")
            need = ["intro", "point", "ell", "tier2", "watch"] + (["steps", "tell"] if sec == "youdo" else [])
            miss = [k for k in need if not g.get(k)]
            assert not miss, (L["id"], sec, i, miss)
            p["guide"] = _gd(**_fw_note(g))
            if p.get("notes"):
                p["notes"] = fwords(p["notes"])
            if p.get("work") is True:
                p["calc"] = False
    L["warm"] = [dict(low={k: w[k] for k in ("q", "a", "slide")}, high={k: w[k] for k in ("q", "a", "slide")}) for w in L["warm4"]]
    L["warm_domains"] = [w["strand"] for w in L["warm4"]]
    L["warm_guide"] = wguide(warm_strands, warm_tier2)
    L["learn_guide"] = _gd(**_fw_note(learn))
    return L


def C(expr, a, strand, when, slide=None):
    """a bare calculation warm-up box (option A grid cell)."""
    return dict(q=big(expr), a=a, slide=slide or expr + " ___", strand=strand, when=when, calc=True)


def Wb(q, a, slide, strand, when):
    return dict(q=q, a=a, slide=slide, strand=strand, when=when, calc=False)


# tools
BAR_T = lambda total, groups, each: {"k": "barmodel", "mode": "share", "total": total, "groups": groups, "each": each}
FB_T = lambda d, k=0: {"k": "fractionbar", "den": d, "shaded": k}
CNT_T = lambda n, rows=None: dict({"k": "counters", "n": n}, **({"rows": rows} if rows else {}))
MC_T = lambda c: {"k": "multchart", "col": c}
EQG_T = lambda g, e, r=0: dict({"k": "equalgroups", "groups": g, "each": e, "total": g * e + r}, **({"remainder": r} if r else {}))
PV_T = lambda d, cols=None: dict({"k": "pvchart", "digits": d}, **({"cols": list(cols)} if cols else {}))
COL_T = lambda op, a, b, mode="steps": {"k": "column", "op": op, "a": a, "b": b, "mode": mode}
DG_T = lambda n, n2=0: dict({"k": "decimalgrid", "shaded": n}, **({"shaded2": n2} if n2 else {}))
NL_T = lambda lo, hi, step, **kw: dict({"k": "numberline", "from": lo, "to": hi, "step": step}, **kw)
PW_T = lambda w, p: {"k": "partwhole", "whole": w, "parts": p}


def padx(s, left=0, right=0):
    """widen a picture's viewBox (and width) by left / right margins, e.g. to center a chart with a label column."""
    m = re.search(r'viewBox="([-0-9.]+) ([-0-9.]+) ([0-9.]+) ([0-9.]+)"', s)
    x, y, w, h = (float(v) for v in m.groups())
    s = s.replace(m.group(0), f'viewBox="{x - left:g} {y:g} {w + left + right:g} {h:g}"', 1)
    return re.sub(r'(<svg[^>]*?\swidth=")([0-9.]+)"', lambda k: f'{k.group(1)}{float(k.group(2)) + left + right:g}"', s, count=1)


def share1(rows, tens, ones, r=16, gap=5, head=True):
    """a Tens | Ones chart with one row per group, all the counters of a cell in ONE line (a short, wide picture)."""
    cwt = max(110, tens * (2 * r + gap) + 24)
    cwo = max(110, ones * (2 * r + gap) + 24)
    rh = 2 * r + 16
    hh = 40 if head else 0
    b = ""
    x = 4
    for name, k, n, cw in (("Tens", "t", tens, cwt), ("Ones", "o", ones, cwo)):
        if head:
            b += f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{PV_HEAD[k]}" stroke="{INK}" stroke-width="2"/>' + T(x + cw / 2, 2 + hh / 2 + 8, name, 22)
        for i in range(rows):
            y = 2 + hh + i * rh
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2" data-cell="0"/>'
            tw = n * (2 * r + gap) - gap
            for c in range(n):
                b += _ctr(x + (cw - tw) / 2 + r + c * (2 * r + gap), y + rh / 2, r, PV_COL[k], "10" if k == "t" else "1")
        x += cw
    return NC(svg._svg(round(x + 4), round(4 + hh + rows * rh), b))
