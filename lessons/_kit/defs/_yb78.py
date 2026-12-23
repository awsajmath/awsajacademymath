"""Shared helpers for year batch yb78 (G4 W01: numbers to 10,000, 100,000 and 1,000,000, read and write numbers to
1,000,000, powers of 10; G5 W01: numbers to 1,000,000 and 10,000,000, read and write numbers to 10,000,000, powers
of 10). Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb64 / yb48 note and sheet helpers and adds big, plain place value pictures:
  pvc     a place value chart (M HTh TTh Th H T O), optional group row (Millions | Thousands | Ones), with grey
          counters, digits, write-in boxes or empty cells; a red ring around one column; values under the columns
  gat     a Gattegno chart (rows of 1 to 9, 10 to 90, ...), cells ringed, an arrow between two cells
  nline   a number line with labeled ends (and marks), an arrow at a value, an empty box under a mark
  shift   a digit chart with two rows: a number and the number 10 / 100 / 1,000 times the size (or one-tenth),
          arrows showing the digits move left (or right)
  pwl     a part-whole model with wide ovals that hold 6- and 7-digit numbers
Every picture uses svg._svg."""
import svg
from lessons import BOX, SBOX, lines  # noqa: F401
from defs._yb64 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, choices,  # noqa: F401
                        tf_rows, vis, W, nc, T, INK, RED, YEL, GRN, BLU, PV_T, MC_T, COL_T, NL_T, PW_T, WR, BX)

KEYS = ["M", "HTh", "TTh", "Th", "H", "T", "O"]
HEAD = {"M": "#d9e8f5", "HTh": "#e8d6cf", "TTh": "#e3d7f3", "Th": "#dceaf7", "H": "#d6ecd0", "T": "#fdeebd", "O": "#f8cfca"}
GROUP = {"M": ("Millions", "#cfe0f2"), "HTh": ("Thousands", "#cfe0f2"), "TTh": ("Thousands", "#cfe0f2"),
         "Th": ("Thousands", "#cfe0f2"), "H": ("Ones", "#f6c9c4"), "T": ("Ones", "#f6c9c4"), "O": ("Ones", "#f6c9c4")}
SUB = {"M": "O", "HTh": "H", "TTh": "T", "Th": "O", "H": "H", "T": "T", "O": "O"}
PLACE = {"M": 1000000, "HTh": 100000, "TTh": 10000, "Th": 1000, "H": 100, "T": 10, "O": 1}
GREYC = "#6b7480"


def digs(n, cols):
    """the digits of n for the columns cols (leading empty columns give '')."""
    s = str(n).replace(",", "")
    s = s.rjust(len(cols))
    return [c.strip() for c in s[-len(cols):]]


def ncols(n):
    return KEYS[7 - len(str(n).replace(",", "")):]


def pvc(n=None, cols=None, mode="counters", group=False, ring=None, vals=False, cw=None, r=10, fs=40, dig=None,
        write_cols=None):
    """a place value chart. n: the number (or None); cols: the column keys (default: just enough for n).
    mode: "counters" (grey counters, up to 9 a column), "digits", "write" (an empty box in every column), "empty".
    group: a top row Millions | Thousands | Ones and H T O headings (the WRM grouped chart). ring: column index (or
    list) ringed in red. vals: the value of each digit written under its column. dig: a list of digits/strings to
    use instead of n ('?' = a write-in box). write_cols: column indexes that get a box instead of their digit."""
    cols = cols or ncols(n)
    k = len(cols)
    d = dig if dig is not None else (digs(n, cols) if n is not None else [""] * k)
    cw = cw or (66 if mode == "counters" else 64)
    lx, y, b = 4, 4, ""
    if group:
        i = 0
        while i < k:
            g, col = GROUP[cols[i]]
            j = i
            while j + 1 < k and GROUP[cols[j + 1]][0] == g:
                j += 1
            b += (f'<rect x="{lx + i * cw}" y="{y}" width="{(j - i + 1) * cw}" height="34" fill="{col}" stroke="{INK}" '
                  f'stroke-width="2" data-cell="0"/>' + T(lx + (i + j + 1) * cw / 2, y + 25, g, min(22, (j - i + 1) * cw * 1.7 / len(g))))
            i = j + 1
        y += 34
    for c, key in enumerate(cols):
        lab = SUB[key] if group else key
        b += (f'<rect x="{lx + c * cw}" y="{y}" width="{cw}" height="34" fill="{HEAD[key]}" stroke="{INK}" stroke-width="2" '
              f'data-cell="0"/>' + T(lx + c * cw + cw / 2, y + 25, lab, 22 if len(lab) < 3 else 19))
    y += 34
    bh = {"counters": 5 * (2 * r + 5) + 12, "digits": fs * 1.55, "write": fs * 1.6, "empty": fs * 1.4}[mode]
    wr = False
    for c in range(k):
        x = lx + c * cw
        b += f'<rect x="{x}" y="{y}" width="{cw}" height="{bh:.0f}" fill="#fefefe" stroke="{INK}" stroke-width="2" data-cell="0"/>'
        v = d[c]
        boxed = mode == "write" or (write_cols and c in write_cols) or v == "?"
        if boxed:
            wr = True
            b += BX(x + 7, y + 7, cw - 14, bh - 14, 1.8)
        elif mode == "counters" and v:
            m = int(v)
            for i in range(m):
                cx = x + cw / 2 + (-1 if i % 2 == 0 else 1) * (r + 2.5) if m > 1 else x + cw / 2
                if m % 2 == 1 and i == m - 1 and m > 1:
                    cx = x + cw / 2
                cy = y + 8 + r + (i // 2) * (2 * r + 5)
                b += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{GREYC}" stroke="{INK}" stroke-width="1.3" data-cell="0"/>'
        elif mode == "digits" and v:
            b += T(x + cw / 2, y + bh / 2 + fs * 0.36, v, fs, w="400")
    y += bh
    rings = ring if isinstance(ring, (list, tuple)) else ([] if ring is None else [ring])
    for c in rings:
        x = lx + c * cw
        top = 4 + (34 if group else 0)
        b += (f'<rect x="{x + 3}" y="{top + 2}" width="{cw - 6}" height="{y - top - 4:.0f}" rx="{cw / 2 - 4:.0f}" fill="none" '
              f'stroke="{RED}" stroke-width="4" data-cell="0"/>')
    if vals and n is not None:
        y += 8
        for c, key in enumerate(cols):
            v = d[c]
            if v and v != "?":
                t = f"{int(v) * PLACE[key]:,}"
                f2 = min(20, cw * 1.5 / max(len(t), 1))
                b += T(lx + c * cw + cw / 2, y + 18, t, f2, fill=BLU)
        y += 26
    s = svg._svg(round(lx * 2 + k * cw), round(y + 4), b)
    return W(s) if wr else nc(s)


def gat(rows=(1, 10, 100, 1000), hl=(), arrow=None, cw=None, fs=22, write=None, ds=range(1, 10)):
    """a Gattegno chart: one row per power (1 to 9 × p), the biggest row on top. hl: [(p, digit)] cells ringed.
    arrow: ((p1, d1), (p2, d2)) an arrow from one cell to another. write: (p, digit) shows an empty box there."""
    rows = sorted(rows, reverse=True)
    lw = max(len(f"{9 * p:,}") for p in rows)
    cw = cw or max(56, lw * fs * 0.62 + 12)
    rh = fs * 1.9
    b = ""
    pos = {}
    for i, p in enumerate(rows):
        y = 4 + i * rh
        fill = ["#fdeebd", "#d6ecd0", "#dceaf7", "#e3d7f3", "#e8d6cf", "#f8cfca", "#d9e8f5"][i % 7]
        for k_, dd in enumerate(ds):
            x = 4 + k_ * cw
            b += f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw:.1f}" height="{rh:.1f}" fill="{fill}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
            pos[(p, dd)] = (x + cw / 2, y + rh / 2)
            if write == (p, dd):
                b += BX(x + 5, y + 5, cw - 10, rh - 10, 1.8)
            else:
                b += T(x + cw / 2, y + rh / 2 + fs * 0.36, f"{dd * p:,}", fs, w="400")
    for p, dd in hl:
        cx, cy = pos[(p, dd)]
        b += (f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{cw / 2 - 2:.1f}" ry="{rh / 2 - 2:.1f}" fill="none" stroke="{RED}" '
              f'stroke-width="3.5" data-cell="0"/>')
    if arrow:
        (x1, y1), (x2, y2) = pos[arrow[0]], pos[arrow[1]]
        dy = 1 if y2 > y1 else -1
        y1 += dy * rh * 0.32; y2 -= dy * rh * 0.32
        x1 += cw * 0.3; x2 += cw * 0.3
        b += (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2 - dy * 10:.1f}" stroke="{BLU}" stroke-width="4"/>'
              f'<polygon points="{x2:.1f},{y2:.1f} {x2 - 8:.1f},{y2 - dy * 14:.1f} {x2 + 8:.1f},{y2 - dy * 14:.1f}" fill="{BLU}"/>')
    s = svg._svg(round(8 + len(ds) * cw), round(8 + len(rows) * rh), b)
    return W(s) if write else nc(s)


def nline(lo, hi, step, label=None, at=None, box=None, w=520, fs=30, ticks_lab=False, arrow_lab=None):
    """a number line lo..hi with a mark every step. label: values to write under marks (default the ends).
    at: an arrow above this value. box: an empty box under this value (to write in). ticks_lab: label every mark."""
    n = round((hi - lo) / step)
    m = max(40, len(f"{hi:,}") * fs * 0.31 + 8)
    x0, x1, y = m, w - m, 62
    u = (x1 - x0) / (hi - lo)
    b = f'<line x1="{x0 - 14}" y1="{y}" x2="{x1 + 14}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    labs = set(label or ([lo, hi] if not ticks_lab else [lo + i * step for i in range(n + 1)]))
    wr = False
    for i in range(n + 1):
        v = lo + i * step
        x = x0 + (v - lo) * u
        big_ = v in labs or v == lo or v == hi
        b += f'<line x1="{x:.1f}" y1="{y - (13 if big_ else 9)}" x2="{x:.1f}" y2="{y + (13 if big_ else 9)}" stroke="{INK}" stroke-width="2.4"/>'
    for v in labs:
        x = x0 + (v - lo) * u
        b += T(x, y + 22 + fs, f"{v:,}", fs, w="400")
    if box is not None:
        x = x0 + (box - lo) * u
        bw = max(80, len(f"{box:,}") * fs * 0.7)
        b += BX(x - bw / 2, y + 18, bw, fs * 1.6, 2)
        b += f'<line x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="{y + 18}" stroke="{RED}" stroke-width="2.4"/>'
        wr = True
    if at is not None:
        x = x0 + (at - lo) * u
        b += (f'<line x1="{x:.1f}" y1="4" x2="{x:.1f}" y2="{y - 16}" stroke="{RED}" stroke-width="4"/>'
              f'<polygon points="{x:.1f},{y - 8} {x - 8:.1f},{y - 22} {x + 8:.1f},{y - 22}" fill="{RED}"/>')
        if arrow_lab:
            b += T(x + 12, 22, arrow_lab, fs, fill=RED, anchor="start")
    s = svg._svg(w, round(y + 30 + fs * 1.8), b)
    return W(s) if wr else nc(s)


def shift(a, cols, places=1, down=False, b_=None, fs=38, cw=60, lab=None):
    """two rows of a digit chart: a on top and b_ under it (b_ None = write-in boxes for every digit of the answer;
    a string uses '?' for boxes). places: how many columns the digits move (left, or right when down=True).
    The move is shown with the jumps (Tim, 4 Dec; DESIGN_RULES 4, variant 1b; defs/_yb21._shift_hops): the leading
    digit (ringed) jumps one place at a time above the chart, the move named above it (lab, e.g. '× 100'; a '?' in lab
    hides the move) and the caption under the chart says every digit moves. Never straight arrows."""
    from defs._yb21 import _shift_hops
    k = len(cols)
    top = digs(a, cols)
    num_a = int(str(a).replace(",", ""))
    res = num_a // 10 ** places if down else num_a * 10 ** places
    bot = digs(res, cols) if b_ is None else digs(b_, cols)
    if b_ is None:
        bot = ["?" if c else "" for c in bot]
    lx, y = 4, 4
    hp = _shift_hops(list(cols), [dict(zip(cols, top)), {}], (places, "right" if down else "left"), lab, cw)
    b = ""
    for c, key in enumerate(cols):
        b += (f'<rect x="{lx + c * cw}" y="{y}" width="{cw}" height="34" fill="{HEAD[key]}" stroke="{INK}" stroke-width="2" '
              f'data-cell="0"/>' + T(lx + c * cw + cw / 2, y + 25, key, 22 if len(key) < 3 else 19))
        if c:                                  # the columns carry on through the jump band
            b += (f'<line x1="{lx + c * cw}" y1="{y + 34}" x2="{lx + c * cw}" y2="{y + 34 + hp["band"]:.1f}" stroke="#c9d3dc" '
                  f'stroke-width="1.5" stroke-dasharray="5 5"/>')
    y += 34 + hp["band"]
    rh = fs * 1.6
    gap = 14
    wr = False
    for ri, row in enumerate((top, bot)):
        yy = y + ri * (rh + gap)
        for c in range(k):
            x = lx + c * cw
            b += f'<rect x="{x}" y="{yy:.0f}" width="{cw}" height="{rh:.0f}" fill="#fefefe" stroke="{INK}" stroke-width="2" data-cell="0"/>'
            v = row[c]
            if ri == 1 and b_ == "":           # a model row (strand tests: the answer box is below): its places, in grey
                b += (f'<text x="{x + cw / 2:.0f}" y="{yy + rh / 2 + 8:.0f}" text-anchor="middle" font-size="22" '
                      f'font-family="Andika, sans-serif" fill="#9aa5b1">{cols[c]}</text>')
            if v == "?":
                wr = True
                b += BX(x + 7, yy + 6, cw - 14, rh - 12, 1.8)
            elif v:
                b += T(x + cw / 2, yy + rh / 2 + fs * 0.36, v, fs, w="400")
    b += hp["draw"](y, rh, y + 2 * rh + gap)
    wtot = max(lx * 2 + k * cw, hp["w"])
    s = svg._svg(round(wtot), round(y + 2 * rh + gap + 6 + hp["cap_h"]), b)
    return W(s) if wr else nc(s)


def pwl(whole, parts, fs=30, gap=18):
    """a part-whole model with wide ovals (big numbers). None = an empty oval to write in."""
    def wd(v):
        return max(110, len(f"{v}") * fs * 0.62 + 34) if v is not None else 150
    pw_ = [wd(p) for p in parts]
    tot = sum(pw_) + gap * (len(parts) - 1)
    Wd = max(tot, wd(whole)) + 8
    h = fs * 2.1
    wx, wy = Wd / 2, 4 + h / 2
    py = wy + h * 1.9
    b = ""
    x = (Wd - tot) / 2
    cx = []
    for w_ in pw_:
        cx.append(x + w_ / 2)
        x += w_ + gap
    for c in cx:
        b += f'<line x1="{wx:.1f}" y1="{wy:.1f}" x2="{c:.1f}" y2="{py:.1f}" stroke="{INK}" stroke-width="2.4"/>'

    def ov(c, y, v, w_, fill):
        o = f'<ellipse cx="{c:.1f}" cy="{y:.1f}" rx="{w_ / 2:.1f}" ry="{h / 2:.1f}" fill="{fill}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        if v is not None:
            o += T(c, y + fs * 0.36, v, fs, w="400")
        return o
    b += ov(wx, wy, whole, wd(whole), "#fff3cf")
    for c, v, w_ in zip(cx, parts, pw_):
        b += ov(c, py, v, w_, "white")
    s = svg._svg(round(Wd), round(py + h / 2 + 4), b)
    return W(s) if None in [whole, *parts] else nc(s)


def words_box(n=1):
    """lines to write a number in words."""
    return lines(n)


def PVT(n, cols=None, show="hidden"):
    """the place value chart tool loaded with n."""
    d = {"k": "pvchart", "digits": n, "show": show}
    if cols:
        d["cols"] = list(cols)
    return d


def Q(lead, a, slide, pic=None, line=None, calc=False):
    """a check (prereq) item: lead text, optional picture, an answer line ({B} = box)."""
    d = dict(q=wq(lead, pic, line), a=a, slide=slide)
    if calc:
        d["calc"] = True
    return d


def bx(ans, n=None):
    """an answer box as wide as the answer (data-aw = its length in characters, or n)."""
    return f'<span class="box" data-aw="{n or max(4, len(str(ans)) + 2)}"></span>'


def eq_svg(rows, fs=44, bw=None, gap=14):
    """a number sentence drawn as a picture so it never runs out of its cell. rows: a list of rows, each a list of
    tokens: a string is written (numbers, + = −), None is an empty box. Rows are centered. bw: box width (default:
    fits the longest number)."""
    longest = max([len(t) for r in rows for t in r if t] + [5])
    bw = bw or longest * fs * 0.6 + 24
    bh = fs * 1.45
    def tw(t):
        return bw if t is None else max(len(t) * fs * 0.6, fs * 0.6)
    widths = [sum(tw(t) for t in r) + gap * (len(r) - 1) for r in rows]
    Wd = max(widths) + 12
    b, y, wr = "", 6, False
    for r, wdt in zip(rows, widths):
        x = (Wd - wdt) / 2
        for t in r:
            if t is None:
                b += BX(x, y, bw, bh, 2.2)
                wr = True
            else:
                b += T(x + tw(t) / 2, y + bh / 2 + fs * 0.36, t, fs, w="400")
            x += tw(t) + gap
        y += bh + 12
    s = svg._svg(round(Wd), round(y), b)
    return W(s) if wr else nc(s)


def expand(n, given=(), lead=True, per=3):
    """expanded form of n as boxes (given: indexes of parts written in): 'n =' then the parts, `per` to a row."""
    s = str(n).replace(",", "")
    parts = [str(int(c) * 10 ** (len(s) - 1 - i)) for i, c in enumerate(s) if c != "0"]
    parts = [f"{int(p):,}" for p in parts]
    toks = [p if i in given else None for i, p in enumerate(parts)]
    rows, cur = [], []
    for i, t in enumerate(toks):
        cur.append(t)
        if i < len(toks) - 1:
            cur.append("+")
        if len(cur) >= per * 2 - 1 or i == len(toks) - 1:
            rows.append(cur)
            cur = []
    if lead:
        rows.insert(0, [f"{int(s):,}", "="])
    return eq_svg(rows), " + ".join(parts)
