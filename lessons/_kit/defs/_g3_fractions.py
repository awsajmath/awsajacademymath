"""Shared fraction drawings for the G3 (WRM Y4 Spring Block 3) add and subtract fractions lessons.
Not a lesson file (leading underscore). Builds on the stacked-fraction helpers of the G4 fraction lessons:
eqm (equation rows with stacked fractions, mixed numbers and write-in boxes), _frac, row and col.
New here: bars colored by addend (with crossed-out parts for subtraction), a fraction part-whole model and a
fraction number line with count-on / count-back jumps."""
import svg
from defs.g4_recognise_equivalent_fractions import _box, _frac, _fw, row, F
from defs._g4_fractions import eqm, col, pies, barsm, says, _tok, _tok_w

__all__ = ["cbar", "pwf", "fnl", "eqm", "row", "col", "pies", "barsm", "says", "M", "COLS", "wbars", "diffbar", "mixbar"]

M = lambda w, n, d: ("m", w, n, d)
COLS = ["#F6C445", "#7FB3E0", "#8BC98A", "#E9A6C8"]        # yellow, blue, green, pink: one colour per addend
GREY = "#c9ced4"


def _wr(s):
    return s.replace('<svg ', '<svg data-write="1" ', 1) if 'data-write' not in s else s


def cbar(d, parts=(), n=None, w=380, h=52, cross=0, write=False, gap=14, cols=None):
    """Bars each cut into d equal parts, filled in order with `parts` (a list of counts, one color each),
    running on to the next bar past a whole. n = number of bars (default just enough).
    cross = the last `cross` shaded parts are crossed out (taken away). write = students shade it."""
    cols = cols or COLS
    total = sum(parts)
    n = n or max(1, -(-total // d))
    fill = []
    for i, k in enumerate(parts):
        fill += [cols[i % len(cols)]] * k
    body, x0, cw = "", 8, w / d
    for b in range(n):
        y = 8 + b * (h + gap)
        for i in range(d):
            j = b * d + i
            c = fill[j] if j < len(fill) else "white"
            x = x0 + i * cw
            body += f'<rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{h}" fill="{c}" stroke="#222" stroke-width="2.2"/>'
            if cross and total - cross <= j < total:
                body += (f'<path d="M{x+6:.1f},{y+6} L{x+cw-6:.1f},{y+h-6} M{x+cw-6:.1f},{y+6} L{x+6:.1f},{y+h-6}" '
                         f'stroke="#c0392b" stroke-width="3.2" stroke-linecap="round"/>')
    s = svg._svg(round(w + 2 * x0), round(16 + n * (h + gap) - gap), body)
    if d > 1 and not write:
        for b in range(min(n, len(fill) // d)): s = svg.whole_ring(s, x0, 8 + b * (h + gap), w, h, pad=5)
    return _wr(s) if write else s


def wbars(d, wholes, frac, w=300, h=46, gap=12, cross=0):
    """A mixed number as bars: `wholes` full bars then one bar with `frac` parts shaded (all one color).
    cross = parts crossed out from the end (take away)."""
    return cbar(d, [wholes * d + frac], w=w, h=h, gap=gap, cross=cross, cols=[COLS[1]])


def _item_w(it, fs):
    return _tok_w(it, fs) if it is not None else fs * 1.6


def pwf(whole, parts, r=46, fs=24, gap=26):
    """Part-whole model with fractions: whole on top, parts below. Items are (n, d), ('m', w, n, d) or None
    (an empty circle to write in). A None inside a fraction gives a box."""
    n = len(parts)
    W = n * 2 * r + (n - 1) * gap + 8
    wx, wy = W / 2, 4 + r
    py = wy + 2.7 * r
    body = ""
    for i in range(n):
        px = 4 + r + i * (2 * r + gap)
        body += f'<line x1="{wx}" y1="{wy}" x2="{px}" y2="{py}" stroke="#222" stroke-width="2.2"/>'

    def circ(cx, cy, it, fill):
        out = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="#222" stroke-width="2.2"/>'
        if it is not None:
            tw = _tok_w(it, fs)
            out += _tok(cx - tw / 2, cy, it, fs)
        return out
    body += circ(wx, wy, whole, "#fff8e1")
    for i, p in enumerate(parts):
        body += circ(4 + r + i * (2 * r + gap), py, p, "white")
    s = svg._svg(round(W), round(py + r + 4), body)
    blank = whole is None or None in parts or any(isinstance(x, tuple) and None in x for x in [whole] + list(parts))
    return _wr(s) if blank else s


def fnl(d, wholes=1, start=None, jump=0, w=560, labels="wholes", fs=20, write_end=False, mark_start=True, lo=0, marks=None):
    """Fraction number line from 0 to `wholes`, each whole cut into d equal steps.
    labels: 'wholes' (0, 1, 2 …), 'all' (every step as a fraction n/d) or 'none'.
    start = step index where the jumps begin (e.g. 4 for 4/9); jump = number of unit steps (+ forward, − back),
    drawn as arcs. write_end = an empty box above where the jumps land.
    lo = the whole number at the left end (a line from 2 to 4: lo=2, wholes=2).
    marks = {step index: token} extra labels under tick marks, e.g. {6: ('m', 2, 6, 8)} for 2 6/8."""
    steps = d * wholes
    x0, y = 30, (96 if (jump or write_end) else 34)
    X = lambda i: x0 + w * i / steps
    body = f'<line x1="{x0-12}" y1="{y}" x2="{X(steps)+12}" y2="{y}" stroke="#222" stroke-width="3"/>'
    for i in range(steps + 1):
        big = i % d == 0
        body += f'<line x1="{X(i):.1f}" y1="{y-(16 if big else 11)}" x2="{X(i):.1f}" y2="{y+(16 if big else 11)}" stroke="#222" stroke-width="{3 if big else 2}"/>'
        if big and labels != "none":
            body += f'<text x="{X(i):.1f}" y="{y+46}" font-family="{F}" font-size="{fs+6}" font-weight="700" text-anchor="middle">{lo + i // d}</text>'
        elif marks and i in marks:
            tw = _tok_w(marks[i], fs - 2)
            body += _tok(X(i) - tw / 2, y + 40, marks[i], fs - 2)
        elif labels == "all":
            body += _frac(X(i), y + 36, i, d, fs - 4)
    if start is not None and jump:
        sgn = 1 if jump > 0 else -1
        for k in range(abs(jump)):
            a, b = X(start + sgn * k), X(start + sgn * (k + 1))
            body += f'<path d="M{a:.1f},{y-4} Q{(a+b)/2:.1f},{y-44} {b:.1f},{y-4}" fill="none" stroke="#E08A1E" stroke-width="2.6"/>'
        e = X(start + jump)
        body += svg.arc_head((a+b)/2, y-44, e, y-4, "#E08A1E")
        if mark_start:
            body += f'<circle cx="{X(start):.1f}" cy="{y}" r="7" fill="#1f6fb2"/>'
        if write_end:
            body += _box(e - 30, 4, 60, 40)
    H = y + (72 if marks else 60 if labels == "all" else 56)
    s = svg._svg(round(X(steps) + 30), H, body)
    return _wr(s) if write_end else s


def diffbar(d, a, b, w=380, h=50, gap=40):
    """Difference: a top bar with a parts shaded and a bottom bar with b parts shaded (same length);
    a bracket with ? over the gap from b to a on the bottom bar."""
    x0, cw = 8, w / d
    body = ""
    for r, k in enumerate((a, b)):
        y = 8 + r * (h + gap)
        for i in range(d):
            body += f'<rect x="{x0 + i*cw:.1f}" y="{y}" width="{cw:.1f}" height="{h}" fill="{COLS[0] if i < k else "white"}" stroke="#222" stroke-width="2.2"/>'
    yb = 8 + h + gap / 2
    x1, x2 = x0 + b * cw, x0 + a * cw
    body += (f'<line x1="{x1:.1f}" y1="{yb}" x2="{x2:.1f}" y2="{yb}" stroke="#1f6fb2" stroke-width="2.6"/>'
             f'<polygon points="{x1:.1f},{yb} {x1+10:.1f},{yb-6} {x1+10:.1f},{yb+6}" fill="#1f6fb2"/>'
             f'<polygon points="{x2:.1f},{yb} {x2-10:.1f},{yb-6} {x2-10:.1f},{yb+6}" fill="#1f6fb2"/>'
             f'<line x1="{x2:.1f}" y1="8" x2="{x2:.1f}" y2="{8 + 2*h + gap}" stroke="#1f6fb2" stroke-width="1.6" stroke-dasharray="5 4"/>'
             f'<rect x="{(x1+x2)/2-10:.1f}" y="{yb-10}" width="20" height="20" fill="white"/>'     # the ? sits in the arrow, clear of both bars
             f'<text x="{(x1+x2)/2:.1f}" y="{yb+8}" font-family="{F}" font-size="22" font-weight="700" text-anchor="middle" fill="#1f6fb2">?</text>')
    return svg._svg(round(w + 2 * x0), round(16 + 2 * h + gap), body)


def mixbar(d, wholes, n, xw=0, xp=0, w=320, h=34, gap=10, write=False):
    """A mixed number as bars: `wholes` full bars and one bar with n parts shaded (blue).
    xw = whole bars crossed out with one big X (taking wholes, from the top);
    xp = shaded parts crossed out from the end (taking a fraction, across a whole if needed)."""
    total = wholes * d + n
    nb = wholes + (1 if n else 0)
    x0, cw = 8, w / d
    body = ""
    for b in range(nb):
        y = 8 + b * (h + gap)
        for i in range(d):
            j = b * d + i
            x = x0 + i * cw
            body += f'<rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{h}" fill="{COLS[1] if j < total else "white"}" stroke="#222" stroke-width="2"/>'
            if xp and total - xp <= j < total and b >= xw:
                body += (f'<path d="M{x+5:.1f},{y+5} L{x+cw-5:.1f},{y+h-5} M{x+cw-5:.1f},{y+5} L{x+5:.1f},{y+h-5}" '
                         f'stroke="#c0392b" stroke-width="3" stroke-linecap="round"/>')
        if b < xw:
            body += (f'<path d="M{x0+4},{y+4} L{x0+w-4},{y+h-4} M{x0+w-4},{y+4} L{x0+4},{y+h-4}" '
                     f'stroke="#c0392b" stroke-width="3.4" stroke-linecap="round"/>')
    s = svg._svg(round(w + 2 * x0), round(16 + nb * (h + gap) - gap), body)
    return _wr(s) if write else s
