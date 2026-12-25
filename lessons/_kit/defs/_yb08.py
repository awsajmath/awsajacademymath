"""Shared drawings for the yb08 batch (G3 W12 / G4 W12): sharing tens and ones into rows (one row per group),
part-whole division, decimal place value charts (ones, tenths, hundredths), hundredths grids, bar models for
inverse operations and a few small text helpers. Not a lesson file (leading underscore)."""
from model_colors import PV as _PV, PV_TINT as _PVT, DEC as _DEC, DEC_TINT as _DECT  # one scheme with the tools
import svg

F = "Andika, sans-serif"
INK = "#222"
PV_COL = {"h": "#3f9b3a", "t": "#f2b705", "o": "#e04a3a"}          # WRM colors: 100 green, 10 yellow, 1 red
PV_HEAD = {"h": "#d6ecd0", "t": "#fdeebd", "o": "#f8cfca"}
DEC_COL = {"o": _PV["O"], "d": _DEC["t"], "c": _DEC["h"]}           # 1 red, 0.1 pink, 0.01 purple (the tool)
DEC_HEAD = {"o": _PVT["O"], "d": _DECT["t"], "c": _DECT["h"]}
BLUE, ORANGE, GREEN = "#9ecbe8", "#f6c17a", "#b9dfb0"


def T(x, y, t, fs=24, w="700", fill=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{F}" font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'


def WR(s, on=True):
    return s.replace('<svg ', '<svg data-write="1" ', 1) if on and 'data-write' not in s[:160] else s


def _box(x, y, w, h, sw=2.5):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="6" fill="white" stroke="{INK}" stroke-width="{sw}"/>'


def _ctr(cx, cy, r, lab, fill):
    fs = r * (0.95 if len(lab) <= 2 else 0.72 if len(lab) <= 3 else 0.6)
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="1.6"/>'
            + T(cx, cy + fs * 0.36, lab, fs, fill="white"))


def row(*svgs, gap=24):
    return svg.side_by_side(*svgs, gap=gap)


def col(*svgs, gap=10):
    return svg.stack(*svgs, gap=gap)


# ---------------------------------------------------------------- dividing: share into rows
def share(rows, tens, ones, cw=170, r=18, rh=None, head=True, blank=False, pile=None, ring=None, write=False, gap=6):
    """A Tens | Ones place value chart with one row per group. Each row holds `tens` ten counters and `ones` one
    counters (blank=True: empty rows to draw in). pile=(t, o): the counters still to share, drawn on the left.
    ring: a row index to ring (one group)."""
    per_t = max(1, min(tens, 4)) if tens else 1
    need = max(tens, ones // 2 + ones % 2 if ones > 5 else ones, 1)
    rh = rh or (2 * r + 16 if ones <= 6 and tens <= 4 else 2 * (2 * r + gap) + 12)
    hh = 40 if head else 0
    x0 = 4
    b = ""
    if pile:
        pt, po = pile
        items = ["t"] * pt + ["o"] * po
        pc = 3
        for i, k in enumerate(items):
            cx = 4 + r + (i % pc) * (2 * r + gap)
            cy = hh + 4 + r + (i // pc) * (2 * r + gap)
            b += _ctr(cx, cy, r, "10" if k == "t" else "1", PV_COL[k])
        prow = (len(items) + pc - 1) // pc
        x0 = 4 + pc * (2 * r + gap) + 30
        ph = hh + 8 + prow * (2 * r + gap)
    else:
        ph = 0
    for j, (name, k) in enumerate((("Tens", "t"), ("Ones", "o"))):
        x = x0 + j * cw
        if head:
            b += (f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{PV_HEAD[k]}" stroke="{INK}" stroke-width="2"/>'
                  + T(x + cw / 2, 2 + hh / 2 + 8, name, 22))
        for i in range(rows):
            y = 2 + hh + i * rh
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2"/>'
            if blank:
                continue
            n = tens if k == "t" else ones
            per = n if n <= 4 else (n + 1) // 2
            nr = 1 if n <= 4 else 2
            for c in range(n):
                rr, cc = divmod(c, per)
                tot_w = per * (2 * r + gap) - gap
                cx = x + (cw - tot_w) / 2 + r + cc * (2 * r + gap)
                cy = y + rh / 2 + (rr - (nr - 1) / 2) * (2 * r + gap)
                b += _ctr(cx, cy, r, "10" if k == "t" else "1", PV_COL[k])
    if ring is not None:
        y = 2 + hh + ring * rh
        b += f'<rect x="{x0 - 6}" y="{y - 4}" width="{2 * cw + 12}" height="{rh + 8}" rx="12" fill="none" stroke="{ORANGE}" stroke-width="4" stroke-dasharray="9 6"/>'
    H = max(4 + hh + rows * rh + (6 if ring is not None else 0), ph)
    return WR(svg._svg(round(x0 + 2 * cw + 8), round(H + 2), b), write or blank)


def pwd(whole, parts, d, res=(None, None), ans=None, fs=30, r=32, gap=56, show_eq=True):
    """Part-whole division: the whole on top, its 2 parts below, an arrow down from each part marked "÷ d" to the
    result. Any value None is an empty box (or empty circle) to write in. The last line reads res1 + res2 = ans."""
    n = len(parts)
    items = [(res[0], 56), ("+", 20), (res[1], 56), ("=", 20), (ans, 92)]
    tw = sum(w for _, w in items) + 4 * 8
    W0 = n * 2 * r + (n - 1) * gap + 40
    W = max(W0, tw + 10) if show_eq and n == 2 else W0
    off = (W - W0) / 2
    wx, wy = W / 2, 4 + r
    py = wy + 2.3 * r
    b = ""
    xs = [off + 20 + r + i * (2 * r + gap) for i in range(n)]
    for x in xs:
        b += f'<line x1="{wx:.1f}" y1="{wy:.1f}" x2="{x:.1f}" y2="{py:.1f}" stroke="{INK}" stroke-width="2.5"/>'

    def circ(cx, cy, v, fill):
        t = T(cx, cy + fs * 0.36, f"{v:,}" if isinstance(v, int) else v, fs if len(str(v)) <= 3 else fs * 0.8) if v is not None else ""
        return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="2.5"/>' + t
    b += circ(wx, wy, whole, "#fff8e1")
    ay = py + r + 54
    bw, bh = 74, 54
    for x, p, q in zip(xs, parts, res):
        b += circ(x, py, p, "white")
        b += f'<line x1="{x:.1f}" y1="{py + r:.1f}" x2="{x:.1f}" y2="{ay - bh / 2 - 8:.1f}" stroke="{INK}" stroke-width="2.5"/>'
        b += f'<polygon points="{x - 7:.1f},{ay - bh / 2 - 16:.1f} {x + 7:.1f},{ay - bh / 2 - 16:.1f} {x:.1f},{ay - bh / 2 - 4:.1f}" fill="{INK}"/>'
        b += T(x + 16, py + r + 28, f"÷ {d}", fs * 0.8, anchor="start")
        if q is None:
            b += _box(x - bw / 2, ay - bh / 2, bw, bh)
        else:
            b += T(x, ay + fs * 0.36, q, fs)
    H = ay + bh / 2 + 6
    if show_eq and n == 2:
        y = H + 32
        # the line under the results: [r1] + [r2] = [ans]
        x = (W - tw) / 2
        for v, w in items:
            if v is None:
                b += _box(x, y - 27, w, 54)
            else:
                b += T(x + w / 2, y + 10, v, fs)
            x += w + 8
        H = y + 31
    return WR(svg._svg(round(W), round(H), b), any(v is None for v in list(parts) + list(res) + [ans, whole]))


# ---------------------------------------------------------------- decimals
def dpv(o, d, c, mode="counters", cw=150, r=17, rh=None, hund=True, write=False):
    """Ones | Tenths | Hundredths chart with the decimal point drawn on the line between ones and tenths.
    mode: counters (1, 0.1, 0.01 counters), digits, blank (empty to write in)."""
    cols = [("Ones", "o", o, "1"), ("Tenths", "d", d, "0.1")] + ([("Hundredths", "c", c, "0.01")] if hund else [])
    hh = 42
    big = max(o, d, c) if mode == "counters" else 0
    per = max(1, min(5, int((cw - 10) // (2 * r + 6))))
    nr = max(1, (big + per - 1) // per)
    rh = rh or (max(70, nr * (2 * r + 6) + 18) if mode == "counters" else 76)
    b = ""
    for j, (name, k, n, lab) in enumerate(cols):
        x = 4 + j * cw
        b += (f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{DEC_HEAD[k]}" stroke="{INK}" stroke-width="2"/>'
              + T(x + cw / 2, 2 + hh / 2 + 7, name, min(22, (cw - 10) / (len(name) * 0.56)))
              + f'<rect x="{x}" y="{2 + hh}" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2"/>')
        if mode == "counters":
            for i in range(n):
                rr, cc = divmod(i, per)
                nn = min(per, n - rr * per)
                cx = x + cw / 2 + (cc - (nn - 1) / 2) * (2 * r + 6)
                cy = 2 + hh + 9 + r + rr * (2 * r + 6)
                cyo = (rh - (nr * (2 * r + 6) - 6)) / 2 - 9
                b += _ctr(cx, cy + cyo, r, lab, DEC_COL[k])
        elif mode == "digits":
            b += T(x + cw / 2, 2 + hh + rh / 2 + 16, str(n), 46)
    # decimal point on the line between ones and tenths, at the bottom
    px = 4 + cw
    b += f'<circle cx="{px}" cy="{2 + hh + rh - 12}" r="7" fill="{INK}"/>'
    return WR(svg._svg(round(8 + len(cols) * cw), round(4 + hh + rh), b), write or mode == "blank")


def hgrid(n, cell=22, fill=BLUE, write=False, cols_first=True, c2=None, tenths=None):
    """A 10 by 10 grid (1 whole) with n hundredths shaded, filled down full columns first (so the tenths show).
    c2: a second color for the squares past the full columns."""
    b = ""
    full, extra = divmod(n, 10)
    for cc in range(10):
        for rr in range(10):
            k = cc * 10 + rr
            f = "white"
            if k < n:
                f = fill if (cc < full or c2 is None) else c2
            b += f'<rect x="{4 + cc * cell}" y="{4 + rr * cell}" width="{cell}" height="{cell}" fill="{f}" stroke="#888" stroke-width="1"/>'
    for cc in range(11):
        b += f'<line x1="{4 + cc * cell}" y1="4" x2="{4 + cc * cell}" y2="{4 + 10 * cell}" stroke="{INK}" stroke-width="{3 if cc in (0, 10) else 1.8}"/>'
    b += f'<rect x="4" y="4" width="{10 * cell}" height="{10 * cell}" fill="none" stroke="{INK}" stroke-width="3"/>'
    return WR(svg._svg(8 + 10 * cell, 8 + 10 * cell, b), write)


def dline(lo, hi, steps=10, labels=None, boxes=(), arrows=(), w=640, fs=24, dp=2):
    """A number line from lo to hi with `steps` equal intervals. labels: {i: text} under tick marks (None: both ends);
    boxes: check indexes with a write-in box under them; arrows: check indexes (or fractions of a check mark) with an arrow."""
    x0, y = 40, 56
    X = lambda i: x0 + w * i / steps
    labels = labels if labels is not None else {0: f"{lo}", steps: f"{hi}"}
    b = f'<line x1="{x0 - 18}" y1="{y}" x2="{X(steps) + 18}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for i in range(steps + 1):
        big = i in (0, steps) or (steps == 10 and i == 5)
        b += f'<line x1="{X(i):.1f}" y1="{y - (16 if big else 11)}" x2="{X(i):.1f}" y2="{y + (16 if big else 11)}" stroke="{INK}" stroke-width="{3 if big else 2}"/>'
    for i, t in labels.items():
        b += T(X(i), y + 46, t, fs)
    for i in boxes:
        bw = fs * 2.9
        b += _box(X(i) - bw / 2, y + 22, bw, fs * 1.9)
    for a in arrows:
        b += (f'<line x1="{X(a):.1f}" y1="{y - 50}" x2="{X(a):.1f}" y2="{y - 16}" stroke="{ORANGE}" stroke-width="4"/>'
              f'<polygon points="{X(a) - 9:.1f},{y - 26} {X(a) + 9:.1f},{y - 26} {X(a):.1f},{y - 10}" fill="{ORANGE}"/>')
    H = y + 22 + (fs * 1.9 + 6 if boxes else fs + 30)
    return WR(svg._svg(round(x0 * 2 + w), round(H), b), bool(boxes))


# ---------------------------------------------------------------- bar model (inverse operations)
def bar(parts, whole, lens=None, w=520, h=56, fs=28, fills=(BLUE, ORANGE, GREEN)):
    """A whole bar on top and its parts below. A value None is a box to write in. lens: the drawn part lengths
    (default: the values; a None part gets what is left of the whole)."""
    if lens is None:
        known = sum(p for p in parts if isinstance(p, (int, float)))
        miss = [p for p in parts if not isinstance(p, (int, float))]
        rest = (whole - known) / len(miss) if miss and isinstance(whole, (int, float)) else known / max(1, len(parts))
        lens = [p if isinstance(p, (int, float)) else rest for p in parts]
    vals = lens
    tot = sum(vals)
    # picture fixes (G4): a part too short for its number ("3,265" in a thin strip printed as "3,26") is drawn just
    # wide enough for its label; the other parts share what is left. Parts that already fit are unchanged.
    def _need(p):
        if p is None or p == "_": return fs * 3.6 + 12
        t = f"{p:,}" if isinstance(p, int) else str(p)
        return len(t) * fs * 0.62 + 18
    pxs = [w * v / tot for v in vals]
    need = [_need(p) for p in parts]
    if any(a < n for a, n in zip(pxs, need)) and sum(need) < w:
        fixed = [i for i in range(len(parts)) if pxs[i] < need[i]]
        while True:
            left = w - sum(need[i] for i in fixed)
            free = [i for i in range(len(parts)) if i not in fixed]
            ft = sum(vals[i] for i in free) or 1
            more = [i for i in free if left * vals[i] / ft < need[i]]
            if not more: break
            fixed += more
        pxs = [need[i] if i in fixed else left * vals[i] / ft for i in range(len(parts))]
        vals, tot = pxs, w
    x0 = 6
    b = ""

    def lab(cx, cy, v):
        if v is None:
            return _box(cx - fs * 1.8, cy - fs * 0.85, fs * 3.6, fs * 1.7, sw=2.2)
        return T(cx, cy + fs * 0.36, f"{v:,}" if isinstance(v, int) else v, fs)
    b += f'<rect x="{x0}" y="4" width="{w}" height="{h}" fill="#f4f4f4" stroke="{INK}" stroke-width="2.5"/>' + lab(x0 + w / 2, 4 + h / 2, whole)
    x = x0
    for i, (p, v) in enumerate(zip(parts, vals)):
        pw = w * v / tot
        b += f'<rect x="{x:.1f}" y="{8 + h}" width="{pw:.1f}" height="{h}" fill="{fills[i % len(fills)]}" stroke="{INK}" stroke-width="2.5"/>'
        b += lab(x + pw / 2, 8 + h + h / 2, p if not isinstance(p, str) or p != "_" else None)
        x += pw
    return WR(svg._svg(round(w + 12), round(2 * h + 14), b), None in parts or whole is None)


# ---------------------------------------------------------------- text helpers
def big(s):
    return f'<p class="big">{s}</p>'


def frame(s):
    return f'<p class="frame">{s}</p>'


def dcounters(o=0, d=0, c=0, r=22, per=5, gap=8):
    """Loose decimal place value counters (no chart): 1 (red), 0.1 (blue), 0.01 (purple), one row block per kind,
    `per` counters to a row."""
    b, y, W = "", 4, 0
    for n, lab, k in ((o, "1", "o"), (d, "0.1", "d"), (c, "0.01", "c")):
        if not n:
            continue
        nr = (n + per - 1) // per
        for i in range(n):
            rr, cc = divmod(i, per)
            cx = 4 + r + cc * (2 * r + gap)
            cy = y + r + rr * (2 * r + gap)
            b += _ctr(cx, cy, r, lab, DEC_COL[k])
        W = max(W, 8 + min(n, per) * (2 * r + gap) - gap)
        y += nr * (2 * r + gap) + 8
    return svg._svg(round(W), round(y - 4), b)


def drawbox(w=300, h=150):
    """An empty frame to draw in."""
    return WR(svg._svg(w + 8, h + 8, f'<rect x="4" y="4" width="{w}" height="{h}" rx="10" fill="white" stroke="#888" stroke-width="2.5" stroke-dasharray="8 6"/>'))


def pw(whole, parts, r=40, gap=40, fs=28):
    """Part-whole model with large text (decimals fit). None = an empty circle to write in."""
    n = len(parts)
    W = n * 2 * r + (n - 1) * gap + 8
    wx, wy = W / 2, 4 + r
    py = wy + 2.5 * r
    b = ""
    xs = [4 + r + i * (2 * r + gap) for i in range(n)]
    for x in xs:
        b += f'<line x1="{wx:.1f}" y1="{wy:.1f}" x2="{x:.1f}" y2="{py:.1f}" stroke="{INK}" stroke-width="2.5"/>'

    def circ(cx, cy, v, fill):
        t = T(cx, cy + fs * 0.36, v, fs if len(str(v)) <= 4 else fs * 0.85) if v is not None else ""
        return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="2.5"/>' + t
    b += circ(wx, wy, whole, "#fff8e1")
    for x, p in zip(xs, parts):
        b += circ(x, py, p, "white")
    return WR(svg._svg(round(W), round(py + r + 4), b), None in parts or whole is None)


def cards(digits, w=60, h=76, fs=40, gap=14):
    """Digit cards."""
    b = ""
    for i, d in enumerate(digits):
        x = 4 + i * (w + gap)
        b += f'<rect x="{x}" y="4" width="{w}" height="{h}" rx="8" fill="#fdeef2" stroke="{INK}" stroke-width="2.5"/>' + T(x + w / 2, 4 + h / 2 + fs * 0.36, d, fs)
    return svg._svg(8 + len(digits) * (w + gap) - gap, h + 8, b)
