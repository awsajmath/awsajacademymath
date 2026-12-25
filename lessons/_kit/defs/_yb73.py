"""Shared helpers for year batch yb73 (G1 W04: add by making 10, count objects to 100 by making 10s; G2 W05: add 1s
across a 10, subtract 1s across a 10; G5 W05: place value within 1, place value - integers and decimals, reason from
known facts, solve problems with division). Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb64 note and sheet helpers and adds big, plain pictures:
  nlj        a number line with a tick mark at every whole number, labels under the tick marks, jumps drawn as arcs above
             (a label or a write-in box on each arc); counting back jumps go to the left
  frames     two ten frames side by side: counters in 2 colors that fill the first frame, the rest in the second
             (make 10 / bridge 10); crossed counters for taking away
  cube_rows  single cubes in rows of 10, the last row partly full (count a big set of cubes)
  straws     bundles of 10 straws with a band, then loose straws
  dchart     a decimal place value chart (T O . Tth Hth Thth) with counters, digits or write-in boxes
  bar_more   a bar of equal parts (a known fact) with 1 more part added (or taken away)
  rods       tens rods and ones cubes (base 10), standing up
Every picture uses svg._svg."""
from model_colors import PV as _PV, PV_TINT as _PVT, DEC as _DEC, DEC_TINT as _DECT  # one scheme with the tools
import svg
from lessons import BOX, SBOX, lines, yes_no  # noqa: F401
from defs._yb64 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, choices,  # noqa: F401
                        tf_rows, vis, svgw, _lab, table, W, nc, T, F, INK, RED, YEL, GRN, BLU, FILL, GREY, BLUE_L,
                        BX, WR, MC_T, COL_T, EQG_T, BAR_T, NL_T, PW_T, PV_T, cg, arr, coins_svg)
from defs._yb13 import pw  # noqa: F401

ORANGE = "#e07b00"
TF_T = lambda a, b=0: dict({"k": "tenframe", "count": a}, **({"count2": b} if b else {}))
BU_T = lambda t, o: {"k": "bundles", "tens": t, "ones": o}
HUN_T = lambda **k: dict({"k": "hundred"}, **k)


# ---------------------------------------------------------------- number line with jumps
def nlj(lo, hi, jumps=(), show=None, boxes=(), w=640, fs=28, arc_fs=None, dot=None):
    """a number line from lo to hi with a tick mark at every whole number. show: the tick mark values to label (default: all
    when there are 12 or fewer, else the ends and the jump ends). boxes: check values that get a write-in box instead of
    a label. jumps: [(from, to, label)], label None = a write-in box on the arc. dot: a value marked with a red dot."""
    n = hi - lo
    x0, x1 = 34, w - 34
    u = (x1 - x0) / n
    X = lambda v: x0 + (v - lo) * u
    arc_fs = arc_fs or fs
    top = 30 + (max([min(95, abs(b - a) * u * 0.42 + 26) for a, b, _ in jumps] + [0]))
    y = top + (54 if any(l is None for _, _, l in jumps) else 34)
    if show is None:
        fits = u > fs * 0.6 * max(len(str(lo)), len(str(hi))) + 8
        show = set(range(lo, hi + 1)) if (n <= 12 and fits) else {lo, hi} | {v for j in jumps for v in j[:2]}
    b = f'<line x1="{x0 - 22}" y1="{y}" x2="{x1 + 22}" y2="{y}" stroke="{INK}" stroke-width="3.2"/>'
    for v in range(lo, hi + 1):
        x = X(v)
        b += f'<line x1="{x:.1f}" y1="{y - 12}" x2="{x:.1f}" y2="{y + 12}" stroke="{INK}" stroke-width="2.6"/>'
        if v not in boxes and any(abs(v - q) == 1 for q in boxes) and v not in (lo, hi):
            continue
        if v in boxes:
            bw = max(fs * 0.62 * len(str(v)) + 18, 60)
            b += BX(x - bw / 2, y + 18, bw, fs * 1.45)
        elif v in show:
            b += T(x, y + 22 + fs, v, fs)
    for a, c, lab in jumps:
        xa, xc = X(a), X(c)
        hgt = min(95, abs(c - a) * u * 0.42 + 26)
        mid = (xa + xc) / 2
        b += f'<path d="M{xa:.1f},{y - 6} Q{mid:.1f},{y - hgt * 2:.1f} {xc:.1f},{y - 6}" fill="none" stroke="{ORANGE}" stroke-width="3.4"/>'
        sg = 1 if c > a else -1
        b += f'<polygon points="{xc:.1f},{y - 4} {xc - sg * 13:.1f},{y - 15} {xc - sg * 3:.1f},{y - 19}" fill="{ORANGE}"/>'
        ty = y - hgt - 8
        if lab is None:
            b += BX(mid - 36, ty - 44, 72, 50)
        else:
            b += T(mid, ty - 6, lab, arc_fs, fill=ORANGE)
    if dot is not None:
        b += f'<circle cx="{X(dot):.1f}" cy="{y}" r="9" fill="{RED}"/>'
    h = y + 26 + fs * 1.5
    out = svg._svg(w, round(h), b)
    return WR(out) if (boxes or any(l is None for _, _, l in jumps)) else nc(out)


# ---------------------------------------------------------------- ten frames
def _frame(x0, y0, cell, cols, cross=()):
    """one ten frame at (x0, y0); cols = 10 fills (None = empty); cross = indexes with a cross on them."""
    b = ""
    for i in range(10):
        x, y = x0 + (i % 5) * cell, y0 + (i // 5) * cell
        b += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
        c = cols[i]
        if c:
            b += (f'<circle cx="{x + cell / 2}" cy="{y + cell / 2}" r="{cell * 0.37}" fill="{c}" stroke="{INK}" '
                  f'stroke-width="1.6" data-cell="0"/>')
        if i in cross:
            d = cell * 0.3
            cx, cy = x + cell / 2, y + cell / 2
            b += (f'<line x1="{cx - d}" y1="{cy - d}" x2="{cx + d}" y2="{cy + d}" stroke="{INK}" stroke-width="4"/>'
                  f'<line x1="{cx - d}" y1="{cy + d}" x2="{cx + d}" y2="{cy - d}" stroke="{INK}" stroke-width="4"/>')
    return b


def frames(a, add=0, cell=56, gap=36, c1=RED, c2=BLU, full=0, cross1=(), cross2=(), second=True):
    """a counters (c1) then `add` counters (c2) across two ten frames: the first frame fills to 10, the rest go in the
    second frame. full: extra full frames (tens) drawn first, in c1. cross1 / cross2: counters crossed out (taking away)
    in the first / second (ones) frame."""
    fills = [c1] * a + [c2] * add
    fw = 5 * cell
    b, x = "", 4
    for _ in range(full):
        b += _frame(x, 4, cell, [c1] * 10, cross1)
        x += fw + gap
        cross1 = ()
    b += _frame(x, 4, cell, (fills + [None] * 10)[:10], cross1 if not full else cross2)
    x += fw + gap
    if second:
        b += _frame(x, 4, cell, (fills[10:] + [None] * 10)[:10], cross2 if not full else ())
        x += fw + gap
    return nc(svg._svg(round(x - gap + 4), 8 + 2 * cell, b))


def frames_start(a, add, cell=56, gap=36, c1=RED, c2=BLU):
    """the START of "fill the ten frame first": `a` counters (c1) in the first frame, the second frame empty, and the
    `add` counters (c2) loose in a row under the frames, so the child moves them (picture audit G1: the frames were
    already filled, which drew the split for the child)."""
    fw = 5 * cell
    b = _frame(4, 4, cell, ([c1] * a + [None] * 10)[:10], ()) + _frame(4 + fw + gap, 4, cell, [None] * 10, ())
    r = cell * 0.36
    y = 4 + 2 * cell + 22 + r
    x0 = 4 + (2 * fw + gap) / 2 - (add - 1) * (2 * r + 10) / 2
    for i in range(add):
        b += f'<circle cx="{x0 + i * (2 * r + 10):.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c2}" stroke="{INK}" stroke-width="2"/>'
    return nc(svg._svg(round(2 * fw + gap + 8), round(y + r + 6), b))


# ---------------------------------------------------------------- base 10 and counting pictures
def rods(t, o, s=30, gap=10, add=0, c_add=BLU):
    """t tens rods (10 cubes standing up) then o ones cubes in a column of 5s; `add` more cubes in c_add."""
    b, x = "", 4
    for _ in range(t):
        for j in range(10):
            b += f'<rect x="{x}" y="{4 + j * s}" width="{s}" height="{s}" fill="#f2c300" stroke="{INK}" stroke-width="2" data-cell="0"/>'
        x += s + gap
    x += gap
    allc = ["#7cc16b"] * o + [c_add] * add
    for i, c in enumerate(allc):
        cx = x + (i // 5) * (s + 8)
        cy = 4 + 10 * s - (i % 5 + 1) * (s + 8) + 8
        b += f'<rect x="{cx}" y="{cy}" width="{s}" height="{s}" fill="{c}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
    if allc:
        x += ((len(allc) + 4) // 5) * (s + 8)
    return nc(svg._svg(round(x + 4), 8 + 10 * s, b))


def cube_rows(n, per=10, s=34, gap=4, col="#2f6fd1"):
    """n single cubes in rows of `per` (a small gap after 5), the last row partly full."""
    b = ""
    rows = (n + per - 1) // per
    for i in range(n):
        r, c = divmod(i, per)
        x = 4 + c * (s + gap) + (10 if c >= 5 else 0)
        y = 4 + r * (s + 10)
        b += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="3" fill="{col}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
    return nc(svg._svg(round(8 + per * (s + gap) + 10), round(8 + rows * (s + 10) - 10), b))


def straws(t, o, h=150, sw=9, gap=4, bgap=30):
    """t bundles of 10 straws (a red band around each) then o loose straws."""
    b, x = "", 6
    for _ in range(t):
        x0 = x
        for j in range(10):
            b += f'<rect x="{x}" y="6" width="{sw}" height="{h}" rx="3" fill="#f2c300" stroke="{INK}" stroke-width="1.4" data-cell="0"/>'
            x += sw + gap
        b += f'<rect x="{x0 - 4}" y="{6 + h / 2 - 9}" width="{x - gap - x0 + 8}" height="18" rx="4" fill="{RED}" stroke="{INK}" stroke-width="1.4" data-cell="0"/>'
        x += bgap
    for j in range(o):
        b += f'<rect x="{x}" y="6" width="{sw}" height="{h}" rx="3" fill="#f2c300" stroke="{INK}" stroke-width="1.4" data-cell="0"/>'
        x += sw + 14
    return nc(svg._svg(round(x + 4), h + 12, b))


# ---------------------------------------------------------------- decimal place value chart
DH = {"T": ("Tens", "#fdeebd", "#f2b705", "10"), "O": ("Ones", "#f8cfca", "#e04a3a", "1"),
      "t": ("Tenths", _DECT["t"], _DEC["t"], "0.1"), "h": ("Hundredths", _DECT["h"], _DEC["h"], "0.01"),
      "th": ("Thousandths", _DECT["th"], _DEC["th"], "0.001")}


def dchart(cols, vals, mode="counters", cw=150, r=19, rh=None, fs=52, short=False):
    """a place value chart with columns from T, O, t, h, th. vals: one per column: a count of counters (counters mode)
    or a digit / '' / None (a write-in box) in digits mode. The decimal point sits on the line after Ones."""
    hh = 46
    # Tim, 4 Dec: decimal counters (0.1, 0.01, 0.001) are big enough to read: a larger counter, a larger label
    if mode == "counters" and any(v and len(DH[k][3]) >= 4 for k, v in zip(cols, vals)): r = max(r, 23)
    per = max(1, min(5, int((cw - 10) // (2 * r + 6))))
    mx = max([v or 0 for v in vals if isinstance(v, int)] + [0]) if mode == "counters" else 0
    nr = max(1, (mx + per - 1) // per)
    rh = rh or (max(84, nr * (2 * r + 6) + 18) if mode == "counters" else 92)
    b, write = "", False
    for j, (k, v) in enumerate(zip(cols, vals)):
        name, head, cc, lab = DH[k]
        if short and (cw - 10) / (len(name) * 0.56) < 16:     # Tim, 4 Dec: the whole word whenever it fits
            name = {"Tenths": "Tth", "Hundredths": "Hth", "Thousandths": "Thth"}.get(name, name)
        x = 4 + j * cw
        b += (f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{head}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
              + T(x + cw / 2, 2 + hh / 2 + 8, name, min(24, (cw - 10) / (len(name) * 0.56)))
              + f'<rect x="{x}" y="{2 + hh}" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2" data-cell="0"/>')
        if mode == "counters" and v:
            for i in range(v):
                rr, c2 = divmod(i, per)
                m = min(per, v - rr * per)
                cx = x + cw / 2 + (c2 - (m - 1) / 2) * (2 * r + 6)
                cy = 2 + hh + rh / 2 + (rr - (nr - 1) / 2) * (2 * r + 6)
                f2 = r * (0.9 if len(lab) <= 2 else 0.72 if len(lab) <= 3 else 0.62 if len(lab) <= 4 else 0.53)
                b += (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{cc}" stroke="{INK}" stroke-width="1.5" data-cell="0"/>'
                      + T(cx, cy + f2 * 0.36, lab, f2, fill="white"))
        elif mode == "digits":
            if v is None:
                write = True
                b += BX(x + cw / 2 - 34, 2 + hh + rh / 2 - 34, 68, 68)
            elif v != "":
                b += T(x + cw / 2, 2 + hh + rh / 2 + fs * 0.36, str(v), fs, w="400")
    if "O" in cols and cols.index("O") + 1 < len(cols):
        px = 4 + (cols.index("O") + 1) * cw
        b += f'<circle cx="{px}" cy="{2 + hh + rh - 16}" r="14" fill="{INK}"/>'   # the decimal point: about 3x (Tim, 4 Dec)
    out = svg._svg(round(8 + len(cols) * cw), round(4 + hh + rh), b)
    return WR(out) if write else nc(out)


def num_digits(cols, number):
    """map '0.463' or '23.07' onto the columns (aligned on Ones); missing columns are ''."""
    whole, _, frac = number.replace(",", "").partition(".")
    out = {k: "" for k in cols}
    oi = cols.index("O")
    for i, ch in enumerate(reversed(whole)):
        if oi - i >= 0: out[cols[oi - i]] = ch
    for i, ch in enumerate(frac):
        if oi + 1 + i < len(cols): out[cols[oi + 1 + i]] = ch
    return [out[k] for k in cols]


# ---------------------------------------------------------------- bar model: a known fact and 1 more group
def bar_more(n, v, more=1, total=None, pw_=86, h=64, fs=30, sub=False):
    """n equal parts labeled v (a known fact, total written over them), then `more` parts drawn dashed (one more
    group) with '?' over the whole. sub=True: the last part is crossed out (one group less)."""
    b = ""
    x0, y = 6, 58
    allp = n + (0 if sub else more)
    for i in range(allp):
        x = x0 + i * pw_
        extra = i >= n
        dash = ' stroke-dasharray="8 5"' if extra else ""
        fill = "#fdeebd" if extra else BLUE_L
        b += f'<rect x="{x}" y="{y}" width="{pw_}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="2.6"{dash} data-cell="0"/>'
        b += T(x + pw_ / 2, y + h / 2 + fs * 0.36, v, fs)
        if sub and i >= n - more:
            b += (f'<line x1="{x + 8}" y1="{y + 8}" x2="{x + pw_ - 8}" y2="{y + h - 8}" stroke="{RED}" stroke-width="4"/>')
    kn = n * pw_
    b += (f'<path d="M{x0},{y - 8} L{x0},{y - 18} L{x0 + kn},{y - 18} L{x0 + kn},{y - 8}" fill="none" stroke="{INK}" stroke-width="2.4"/>'
          + T(x0 + kn / 2, y - 26, total if total is not None else "", fs))
    yb = y + h
    W_ = x0 + allp * pw_ + 6
    b += (f'<path d="M{x0},{yb + 8} L{x0},{yb + 18} L{x0 + allp * pw_},{yb + 18} L{x0 + allp * pw_},{yb + 8}" fill="none" '
          f'stroke="{RED}" stroke-width="2.4"/>' + T(x0 + allp * pw_ / 2, yb + 18 + fs * 1.1, "?", fs, fill=RED))
    return nc(svg._svg(round(W_), round(yb + 26 + fs * 1.1), b))


def tframes(t, o, take=0, cell=50, gap=24, c1=RED, per=2):
    """t full ten frames (tens) and a frame with o ones, `per` frames to a row; `take` counters crossed out: the ones
    first (from the end), then the rest from the last full ten (subtract across a 10)."""
    from_o = min(take, o)
    from_t = take - from_o
    fw, fh = 5 * cell, 2 * cell
    b = ""
    for i in range(t + 1):
        x = 4 + (i % per) * (fw + gap)
        y = 4 + (i // per) * (fh + gap)
        if i < t:
            cr = tuple(range(10 - from_t, 10)) if i == t - 1 else ()
            b += _frame(x, y, cell, [c1] * 10, cr)
        else:
            b += _frame(x, y, cell, ([c1] * o + [None] * 10)[:10], tuple(range(o - from_o, o)))
    rows = (t + per) // per
    cols = min(per, t + 1)
    return nc(svg._svg(round(8 + cols * (fw + gap) - gap), round(8 + rows * (fh + gap) - gap), b))
