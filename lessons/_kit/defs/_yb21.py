"""Helpers for year batch yb21 (G3 W07 compare and order numbers to 10,000, divide a 2-digit number by 10;
G4 W07 multiply and divide by 10, 100 and 1,000, and upgrades of the G4 written multiplication and division lessons).
Not a lesson file (leading underscore).

Teacher-note helpers come from defs/_yb05.py (intros, fit_boxes, warm_guide). Pictures: place value charts with
digits (whole numbers and decimals, an arrow showing the digits move), place value charts with counters for
comparing, number lines to 10,000 and a Gattegno chart. Every picture uses svg._svg (width, height, viewBox)."""
from model_colors import PV as _PV, PV_TINT as _PVT, DEC as _DEC, DEC_TINT as _DECT  # one scheme with the tools
import svg
from lessons import BOX, SBOX, choices, _gd  # noqa: F401
from defs._yb05 import intros, fit_boxes, warm_guide, B  # noqa: F401

F = "Andika, sans-serif"
INK = "#222"
# WRM place value colors (counters and column heads)
COL = {"TTh": (_PV["TTh"], _PVT["TTh"]), "Th": ("#2f6fd1", "#d3e3f8"), "H": ("#3f9b3a", "#d6ecd0"),
       "T": ("#f2b705", "#fdeebd"), "O": ("#e04a3a", "#f8cfca"), "Tth": (_DEC["t"], _DECT["t"]),
       "Hth": (_DEC["h"], _DECT["h"]), "Thth": (_DEC["th"], _DECT["th"])}
NAME = {"TTh": "TTh", "Th": "Th", "H": "H", "T": "T", "O": "O", "Tth": "Tth", "Hth": "Hth", "Thth": "Thth"}
VAL = {"Th": "1,000", "H": "100", "T": "10", "O": "1", "Tth": "0.1", "Hth": "0.01"}
ORANGE = "#e07b00"


def T(x, y, t, fs=24, w="700", fill=INK, anchor="middle"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{F}" font-size="{fs}" font-weight="{w}" fill="{fill}" '
            f'text-anchor="{anchor}">{t}</text>')


def WR(s, on=True):
    return s.replace('<svg ', '<svg data-write="1" ', 1) if on and 'data-write' not in s[:160] else s


FR = lambda t: f'<p class="frame">{t}</p>'
BIG = lambda t: f'<p class="big">{t}</p>'


def tf():
    """True / False choice chips (test format)."""
    return choices(["True", "False"])


def row(*s, gap=30):
    return svg.side_by_side(*s, gap=gap)


def col(*s, gap=12):
    return svg.stack(*s, gap=gap)


# ---------------------------------------------------------------- place value chart with digits
def pvd(cols, rows, cw=74, rh=64, fs=40, shift=None, labels=None, hl=None, head=26):
    """A place value chart. cols: column keys ("Th", "H", "T", "O", "Tth", "Hth"). rows: list of dicts col -> digit
    (None = a dashed box to write in). The decimal point sits on the line after the ones column when a tenths column
    follows. shift=(n, "left"|"right"): × or ÷ by 10, 100, 1,000 shown with the jumps (Tim, 4 Dec; DESIGN_RULES 4,
    variant 1b, as defs/_w07_g5.pv_shift): the leading digit of row 0 (ringed) jumps one place at a time above the
    chart, each jump labeled "× 10" or "÷ 10", the move named above ("÷ 100: 2 places right") and the caption under the
    chart says every digit moves. Never straight arrows. labels: {row: text} on the right of a row (e.g. "× 10"); with
    shift the label of row 1 is the move named above the jumps. hl: {(row, col key): fill}."""
    n = len(cols)
    hh = 46
    labels = dict(labels or {})
    sh = None
    if shift and len(rows) >= 2:
        sh = _shift_hops(cols, rows, shift, labels.pop(1, None), cw)
    gap = 14 if sh else 0
    top = sh["band"] if sh else 0                         # the jump band between the column heads and row 0
    lw = (max(len(t) for t in labels.values()) * 15 + 30) if labels else 0
    W = max(n * cw + 8 + lw, sh["w"] if sh else 0)
    H = hh + top + len(rows) * rh + gap + 6 + (sh["cap_h"] if sh else 0)
    b = ""
    for j, k in enumerate(cols):
        x = 4 + j * cw
        b += (f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{COL[k][1]}" stroke="{INK}" stroke-width="2"/>'
              + T(x + cw / 2, 2 + hh / 2 + 9, NAME[k], head if len(k) < 3 else head * 0.85))
        if sh and j:                                      # the columns carry on through the jump band
            b += f'<line x1="{x}" y1="{2 + hh}" x2="{x}" y2="{2 + hh + top}" stroke="#c9d3dc" stroke-width="1.5" stroke-dasharray="5 5"/>'
    ys = []
    for i, r in enumerate(rows):
        y = 2 + hh + top + i * rh + (gap if i >= 1 else 0)
        ys.append(y)
        for j, k in enumerate(cols):
            x = 4 + j * cw
            fill = (hl or {}).get((i, k), "white")
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
            v = r.get(k, "")
            if v is None:
                b += (f'<rect x="{x + 10}" y="{y + 8}" width="{cw - 20}" height="{rh - 20}" rx="5" fill="white" '
                      f'stroke="{INK}" stroke-width="2" stroke-dasharray="6 4"/>')
            elif v != "":
                b += T(x + cw / 2, y + rh / 2 + fs * 0.36, v, fs)
        if labels and i in labels:
            b += T(4 + n * cw + 14, y + rh / 2 + 9, labels[i], 26, anchor="start", fill=ORANGE)
    if "O" in cols and cols.index("O") + 1 < n:          # the decimal point, on top of the cells and boxes
        px = 4 + (cols.index("O") + 1) * cw
        for y in ys:
            b += f'<circle cx="{px}" cy="{y + rh - 6}" r="6.5" fill="{INK}" stroke="white" stroke-width="1.5"/>'
    if sh:
        b += sh["draw"](ys[0], rh, ys[-1] + rh)
    return WR(svg._svg(round(W), round(H), b), any(v is None for r in rows for v in r.values()))


def _shift_hops(cols, rows, shift, op, cw):
    """The jumps of pvd(shift=...): sizes and draw(y of row 0, row height, bottom of the chart). op: the move's own label
    ("÷ 100"); "?" in it hides the move (jumps labeled "?", the move not named)."""
    from defs._w07_g5 import hop, _halo, _tw, HOP_GAP
    k_, d = shift
    s = 1 if d == "right" else -1
    n = len(cols)
    lead = next((j for j, c in enumerate(cols) if rows[0].get(c, "") not in ("", None, "0")), None)
    hide = bool(op and "?" in op)
    places = f"{k_} place{'s' if k_ != 1 else ''} {d}"
    opt = op or (("× " if d == "left" else "÷ ") + f"{10 ** k_:,}")
    big = opt if hide else f"{opt}: {places}"
    cap = "Every digit moves the same number of places." if hide else f"Every digit moves {places}."
    bfs, cfs = 24, 18
    r = cw / 2
    band = (r - HOP_GAP) + 10 + 30 + 34
    w = max(6 + _tw(big, bfs) + 8, 4 + _tw(cap, cfs) + 8)
    cx = lambda j: 4 + j * cw + cw / 2

    def draw(y0, rh, ybot):
        out = ""
        if lead is not None:
            yb = y0 - 4
            for i in range(k_):
                ja, jb = lead + i * s, lead + (i + 1) * s
                if not 0 <= jb < n:
                    break
                a, b_ = cx(ja), cx(jb)
                out += hop(a + s * HOP_GAP, b_ - s * HOP_GAP, yb, r - HOP_GAP)
                out += _halo((a + b_) / 2, yb - (r - HOP_GAP) - 10, "?" if hide else ("× 10" if d == "left" else "÷ 10"), 17)
            out += _halo(6, yb - (r - HOP_GAP) - 40, big, bfs, anchor="start")
            rr = min(cw, rh) / 2 - 6
            out += (f'<circle cx="{cx(lead):.1f}" cy="{y0 + rh / 2:.1f}" r="{rr:.1f}" fill="none" stroke="{ORANGE}" '
                    f'stroke-width="2.5"/>')
        out += T(max(4 + n * cw / 2, 8 + _tw(cap, cfs) / 2), ybot + 8 + cfs * .8, cap, cfs, w="400", fill="#333")
        return out
    return dict(band=band, w=w, cap_h=cfs + 14, draw=draw)


def digits(cols, number):
    """'4,05' style helper: map a number string onto columns, aligned on the ones (decimal point aware)."""
    s = number.replace(",", "")
    whole, _, frac = s.partition(".")
    out = {}
    oi = cols.index("O")
    for i, ch in enumerate(reversed(whole)):
        if oi - i >= 0:
            out[cols[oi - i]] = ch
    for i, ch in enumerate(frac):
        if oi + 1 + i < len(cols):
            out[cols[oi + 1 + i]] = ch
    return out


def pvc_cmp(nums, cw=96, r=13, gap=4, names=None, write=False):
    """Two (or more) numbers to 9,999 as place value counters in a Th H T O chart, one row each, with an optional
    name on the left of each row. Counters fill each cell in rows of up to 3 (up to 9 counters)."""
    cols = ["Th", "H", "T", "O"]
    hh = 44
    per = 3
    rh = 3 * (2 * r + gap) + 14
    nw = (max(len(n) for n in names) * 14 + 24) if names else 0
    b = ""
    for j, k in enumerate(cols):
        x = 4 + nw + j * cw
        b += (f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{COL[k][1]}" stroke="{INK}" stroke-width="2"/>'
              + T(x + cw / 2, 2 + hh / 2 + 9, k, 26))
    for i, num in enumerate(nums):
        y = 2 + hh + i * rh
        ds = [int(c) for c in f"{num:04d}"]
        if names:
            b += T(4 + nw - 10, y + rh / 2 + 8, names[i], 24, anchor="end")
        for j, k in enumerate(cols):
            x = 4 + nw + j * cw
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2"/>'
            d = ds[j]
            nr = (d + per - 1) // per
            for c in range(d):
                rr, cc = divmod(c, per)
                inrow = min(per, d - rr * per)
                cx = x + cw / 2 + (cc - (inrow - 1) / 2) * (2 * r + gap)
                cy = y + rh / 2 + (rr - (nr - 1) / 2) * (2 * r + gap)
                lab = VAL[k]
                fsz = r * (0.9 if len(lab) <= 2 else 0.62 if len(lab) <= 3 else 0.5)
                b += (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{COL[k][0]}" stroke="{INK}" stroke-width="1.4"/>'
                      + T(cx, cy + fsz * 0.36, lab, fsz, fill="white"))
    W = 8 + nw + 4 * cw
    H = 4 + hh + len(nums) * rh
    return WR(svg._svg(round(W), round(H), b), write)


def cmp_chart(a, b_, cw=78, rh=62, fs=40, ring=None):
    """Two numbers in a Th H T O chart, one per row, digits lined up. ring: the column index to ring (where the
    digits first differ)."""
    C = ["Th", "H", "T", "O"]
    s = pvd(C, [digits(C, f"{a}"), digits(C, f"{b_}")], cw=cw, rh=rh, fs=fs)
    if ring is None:
        return s
    x = 4 + ring * cw
    ringsvg = (f'<rect x="{x + 3}" y="{2 + 46 + 3}" width="{cw - 6}" height="{2 * rh - 6}" rx="14" fill="none" '
               f'stroke="{ORANGE}" stroke-width="5"/>')
    return s.replace('</svg>', ringsvg + '</svg>')


def nline(lo, hi, steps=10, marks=(), labels=None, boxes=(), w=620, fs=22):
    """A number line from lo to hi with `steps` equal intervals. marks: [(value, name)] arrows above the line;
    labels: {check: text} (None: every check mark); boxes: check indexes with a write-in box under them."""
    x0, y = 36, 74
    X = lambda v: x0 + w * (v - lo) / (hi - lo)
    b = f'<line x1="{x0 - 14}" y1="{y}" x2="{x0 + w + 14}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    step = (hi - lo) / steps
    for i in range(steps + 1):
        v = lo + i * step
        big = i in (0, steps)
        b += (f'<line x1="{X(v):.1f}" y1="{y - (14 if big else 10)}" x2="{X(v):.1f}" y2="{y + (14 if big else 10)}" '
              f'stroke="{INK}" stroke-width="{3 if big else 2}"/>')
        if i in boxes:
            b += f'<rect x="{X(v) - 34:.1f}" y="{y + 18}" width="68" height="34" rx="4" fill="white" stroke="{INK}" stroke-width="2"/>'
        elif labels is None or i in labels:
            t = labels[i] if labels else f"{int(v):,}"
            b += T(X(v), y + 40, t, fs)
    for v, name in marks:
        b += (f'<line x1="{X(v):.1f}" y1="{y - 48}" x2="{X(v):.1f}" y2="{y - 16}" stroke="{ORANGE}" stroke-width="3"/>'
              f'<polygon points="{X(v) - 7:.1f},{y - 22} {X(v) + 7:.1f},{y - 22} {X(v):.1f},{y - 12}" fill="{ORANGE}"/>'
              + T(X(v), y - 54, name, fs, fill=ORANGE))
    return WR(svg._svg(round(x0 * 2 + w), y + 58, b), bool(boxes))


def cards(nums, w=120, h=64, fs=30, gap=16):
    """Number cards in a row (to order)."""
    b = ""
    for i, n in enumerate(nums):
        x = 4 + i * (w + gap)
        b += (f'<rect x="{x}" y="4" width="{w}" height="{h}" rx="8" fill="#fff8e1" stroke="{INK}" stroke-width="2.5"/>'
              + T(x + w / 2, 4 + h / 2 + fs * 0.36, n, fs))
    return svg._svg(8 + len(nums) * (w + gap) - gap, h + 8, b)


def gattegno(rows=("1000", "100", "10", "1", "0.1"), ring=(), cw=62, rh=44, fs=20):
    """A Gattegno chart: rows of 1-9 times each power of ten (greatest on top). ring: [(row, digit)] counters."""
    b = ""
    for i, base in enumerate(rows):
        bv = float(base)
        for d in range(1, 10):
            v = bv * d
            t = (f"{v:,.0f}" if v >= 1 else f"{v:.2f}".rstrip("0"))
            x, y = 4 + (d - 1) * cw, 4 + i * rh
            fill = COL[{"1000": "Th", "100": "H", "10": "T", "1": "O", "0.1": "Tth", "0.01": "Hth"}[base]][1]
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>'
            b += T(x + cw / 2, y + rh / 2 + 7, t, fs if len(t) < 5 else fs * 0.85, w="400")
            if (i, d) in ring:
                b += f'<circle cx="{x + cw / 2}" cy="{y + rh / 2}" r="{rh / 2 - 3}" fill="none" stroke="{ORANGE}" stroke-width="4"/>'
    return svg._svg(8 + 9 * cw, 8 + len(rows) * rh, b)


def says(name, text, w=330, fs=24):
    from defs._w09_g3g4 import says_t
    return says_t(name, text, w=w, fs=fs)
