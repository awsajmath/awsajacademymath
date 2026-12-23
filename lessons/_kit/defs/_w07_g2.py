"""Shared drawings for the G2 W07 / W08 lessons (WRM Y3 Autumn Block 2 Steps 14 to 20): column addition and
subtraction with exchanges, complements to 100 and estimating. Not a lesson (the leading underscore keeps it from
auto-loading).
- pvc(): a Hundreds / Tens / Ones chart with place value counters (100 green, 10 yellow, 1 red) or base 10
  (flats, rods, cubes). Counters sit in rows of 5 so 10 of them make two full rows: an exchange is a dashed ring
  round those 10. A piece that was exchanged away stays as a dashed, crossed-out ghost.
- colm(): the written column method on an H T O grid: crossed digits and small new digits for an exchange in
  subtraction, small carried digits under the answer in addition, empty boxes to write in.
- enl(): an empty number line with only the numbers that matter, and labeled jumps (complements, estimates).
- tally(), frac_pic(): small warm-up pictures."""
import svg
from lessons import BOX, SBOX
from defs._g2_w09 import frame, eqn, vis, pick, bm, cmp, cards, coins  # noqa: F401
from defs._g2_mult import hsq, sort_rows  # noqa: F401
from defs._g1_add_sub import yn_line, eq  # noqa: F401

F = 'font-family="Andika, sans-serif"'
INK, BLUE, RED_T = "#222", "#1f5fbf", "#d12f2f"
HEAD = ["#d6ecd0", "#fdeebd", "#f8cfca"]
NAME = ["Hundreds", "Tens", "Ones"]
CCOL = ["#3f9b3a", "#f2b705", "#e04a3a"]
CVAL = ["100", "10", "1"]


def W(s):
    """mark a picture as one students write into."""
    return s if 'data-write' in s[:160] else s.replace('<svg ', '<svg data-write="1" ', 1)


# ------------------------------------------------------------------ place value chart (counters or base 10)
def _xline(x1, y1, x2, y2, w=2.8):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{BLUE}" stroke-width="{w}" stroke-linecap="round"/>'


def _counter(cx, cy, r, c, ghost=False):
    if ghost:
        return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="white" stroke="#888" stroke-width="1.8" stroke-dasharray="4,3"/>'
                + _xline(cx - r, cy + r, cx + r, cy - r, 2.2))
    fs = r * (0.78 if c == 0 else 0.95)
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{CCOL[c]}" stroke="{INK}" stroke-width="1.4"/>'
            f'<text x="{cx}" y="{cy+fs*0.36:.1f}" {F} font-weight="700" font-size="{fs:.1f}" fill="{"#222" if c == 1 else "white"}" text-anchor="middle">{CVAL[c]}</text>')


def _piece(kind, c, x, y, ghost=False):
    """one base 10 piece with its top-left at x, y."""
    if kind == "c":
        return _counter(x + 13, y + 13, 13, c, ghost)
    if c == 0:                                     # flat 40 x 40
        if ghost:
            return f'<rect x="{x}" y="{y}" width="40" height="40" fill="white" stroke="#888" stroke-width="1.8" stroke-dasharray="5,4"/>' + _xline(x, y + 40, x + 40, y)
        b = f'<rect x="{x}" y="{y}" width="40" height="40" fill="#8cc63f" stroke="{INK}" stroke-width="1.5"/>'
        for i in range(1, 10):
            b += (f'<line x1="{x+4*i}" y1="{y}" x2="{x+4*i}" y2="{y+40}" stroke="#4d7a1c" stroke-width="0.6"/>'
                  f'<line x1="{x}" y1="{y+4*i}" x2="{x+40}" y2="{y+4*i}" stroke="#4d7a1c" stroke-width="0.6"/>')
        return b
    if c == 1:                                     # rod 9 x 40
        if ghost:
            return f'<rect x="{x}" y="{y}" width="9" height="40" fill="white" stroke="#888" stroke-width="1.6" stroke-dasharray="4,3"/>' + _xline(x - 3, y + 40, x + 12, y)
        b = f'<rect x="{x}" y="{y}" width="9" height="40" fill="#f2c300" stroke="{INK}" stroke-width="1.4"/>'
        for i in range(1, 10):
            b += f'<line x1="{x}" y1="{y+4*i}" x2="{x+9}" y2="{y+4*i}" stroke="#8a6d00" stroke-width="0.7"/>'
        return b
    if ghost:                                      # cube 14 x 14
        return f'<rect x="{x}" y="{y}" width="14" height="14" fill="white" stroke="#888" stroke-width="1.5" stroke-dasharray="3,3"/>' + _xline(x - 2, y + 16, x + 16, y - 2, 2)
    return f'<rect x="{x}" y="{y}" width="14" height="14" fill="#d62828" stroke="{INK}" stroke-width="1.3"/>'


# layout per kind: (items per row, x pitch, y pitch, item w, item h, column widths)
_LAY = {"c": dict(per=(5, 5, 5), px=(30, 30, 30), py=(30, 30, 30), iw=(26, 26, 26), ih=(26, 26, 26), cw=(172, 172, 172)),
        "b": dict(per=(3, 10, 5), px=(47, 14, 19), py=(47, 47, 19), iw=(40, 9, 14), ih=(40, 40, 14), cw=(160, 160, 112))}


def pvc(rows, kind="c", sign="+", ring=(), cross=None, ghost=None, write=False, heads=True, labels=None):
    """Hundreds / Tens / Ones chart. rows = [(h, t, o), ...] (None = an empty row to draw in).
    kind 'c' = place value counters, 'b' = base 10. sign = the sign drawn left of the 2nd row ('' for none).
    ring = [(row, col), ...]: a dashed ring around the first 10 pieces of that cell (an exchange).
    cross = {row: (h, t, o)}: cross out the last n pieces of each cell (taken away).
    ghost = {row: (h, t, o)}: n extra dashed, crossed-out pieces at the end of the cell (exchanged away).
    labels = text written left of each row instead of the sign (e.g. ['', '+'])."""
    L_ = _LAY[kind]
    cross, ghost = cross or {}, ghost or {}
    lx = 34 if (len(rows) > 1 or labels) else 4
    cw = L_["cw"]
    X0 = [lx, lx + cw[0], lx + cw[0] + cw[1]]
    body, y = "", 3
    if heads:
        for c in range(3):
            body += (f'<rect x="{X0[c]}" y="{y}" width="{cw[c]}" height="30" fill="{HEAD[c]}" stroke="{INK}" stroke-width="2"/>'
                     f'<text x="{X0[c]+cw[c]/2}" y="{y+21}" {F} font-size="18" font-weight="700" text-anchor="middle">{NAME[c]}</text>')
        y += 30
    for r, row in enumerate(rows):
        g = ghost.get(r, (0, 0, 0))
        n = [0, 0, 0] if row is None else list(row)
        tot = [n[c] + g[c] for c in range(3)]
        nr = [max(1, -(-tot[c] // L_["per"][c])) for c in range(3)]
        h = max(nr[c] * L_["py"][c] - (L_["py"][c] - L_["ih"][c]) for c in range(3)) + 16
        if row is None:
            h = max(h, 70)
        if write:                                   # room to draw the exchange (10 new tens or ones)
            h = max(h, 104)
        for c in range(3):
            body += f'<rect x="{X0[c]}" y="{y}" width="{cw[c]}" height="{h}" fill="white" stroke="{INK}" stroke-width="2"/>'
            per, px, py = L_["per"][c], L_["px"][c], L_["py"][c]
            k = min(per, tot[c]) if tot[c] else 0
            gx = X0[c] + (cw[c] - (k - 1) * px - L_["iw"][c]) / 2 if k else X0[c]
            cr = cross.get(r, (0, 0, 0))[c]
            for i in range(tot[c]):
                x, yy = gx + (i % per) * px, y + 8 + (i // per) * py
                gh = i >= n[c]
                body += _piece(kind, c, x, yy, ghost=gh)
                if not gh and i >= n[c] - cr:
                    iw, ih = L_["iw"][c], L_["ih"][c]
                    body += _xline(x - 2, yy + ih + 2, x + iw + 2, yy - 2)
            if (r, c) in ring and n[c] >= 10:
                if kind == "c" or c == 2:
                    rw, rh = 4 * px + L_["iw"][c] + 10, py + L_["ih"][c] + 10
                else:
                    rw, rh = ((per - 1) * px + L_["iw"][c] + 10, L_["ih"][c] + 10) if c == 1 else (2 * px + 50, 2 * py + 50)
                body += f'<rect x="{gx-5:.1f}" y="{y+3}" width="{rw:.1f}" height="{rh}" rx="9" fill="none" stroke="{BLUE}" stroke-width="2.8" stroke-dasharray="7,4"/>'
        lab = (labels[r] if labels else (sign if r == 1 else ("=" if r > 1 and sign in ("+", "−") and r == len(rows) - 1 and len(rows) > 2 else "")))
        if lab:
            body += f'<text x="{lx/2}" y="{y+h/2+10}" {F} font-size="30" font-weight="700" text-anchor="middle">{lab}</text>'
        y += h
    out = svg._svg(X0[2] + cw[2] + 3, y + 3, body)
    return W(out) if (write or any(r is None for r in rows)) else out


# ------------------------------------------------------------------ written column method
def colm(top, bot, op="+", ans=None, carry=None, exch=None, gets=(), cw=54, rh=54, heads=True, ans_rows=1):
    """H T O column method. top / bot / ans are strings right-aligned into 3 columns: a digit, ' ' (no digit) or
    '?' (an empty box to write a missing digit). ans None = three empty boxes.
    carry = {col: '1'}: small carried digit under the answer (addition; col 0 = hundreds).
    exch = {col: 'new digit'}: cross out the top digit and write the new one small above it (subtraction).
    gets = cols whose top digit gets a small 1 in front (it now has 10 more).
    A calculation to work out (ans None) leaves room for the student's own exchange marks: a strip above the
    top digits in subtraction, an empty row under the answer in addition."""
    room = ans is None
    pad = lambda s: (" " * 3 + s)[-3:]
    top, bot = pad(top), pad(bot)
    ans = "???" if ans is None else pad(ans)
    carry, exch = carry or {}, exch or {}
    lx = 40
    body, y = "", 3
    ex_h = 26 if (exch or gets) else (30 if room and op != "+" else 0)
    crow = 22 if carry else (30 if room and op == "+" else 0)
    if heads:
        for c in range(3):
            body += (f'<rect x="{lx+c*cw}" y="{y}" width="{cw}" height="30" fill="{HEAD[c]}" stroke="{INK}" stroke-width="2"/>'
                     f'<text x="{lx+c*cw+cw/2}" y="{y+21}" {F} font-size="19" font-weight="700" text-anchor="middle">{"HTO"[c]}</text>')
        y += 30
    y_top = y
    hgt = ex_h + rh
    write = False

    def cell(x, yy, h, ch, big=True):
        nonlocal write
        b = ""
        if ch == "?":
            write = True
            b += f'<rect x="{x+8}" y="{yy+(h-rh)+7}" width="{cw-16}" height="{rh-14}" rx="4" fill="white" stroke="#555" stroke-width="1.8"/>'
        elif ch.strip():
            b += f'<text x="{x+cw/2}" y="{yy+(h-rh)+rh/2+13}" {F} font-size="36" text-anchor="middle">{ch}</text>'
        return b

    # grid boxes
    rows_h = [hgt, rh, rh * ans_rows + crow]
    for k, h in enumerate(rows_h):
        for c in range(3):
            body += f'<rect x="{lx+c*cw}" y="{y}" width="{cw}" height="{h}" fill="white" stroke="#9aa3ad" stroke-width="1.2"/>'
        y += h
    y = y_top
    for c in range(3):
        x = lx + c * cw
        body += cell(x, y, hgt, top[c])
        if c in exch:
            body += _xline(x + cw / 2 - 13, y + hgt - 12, x + cw / 2 + 13, y + ex_h + 10, 3)
            body += f'<text x="{x+cw/2+2}" y="{y+21}" {F} font-size="22" fill="{BLUE}" font-weight="700" text-anchor="middle">{exch[c]}</text>'
        if c in gets:
            body += f'<text x="{x+cw/2-16}" y="{y+ex_h+20}" {F} font-size="20" fill="{BLUE}" font-weight="700" text-anchor="middle">1</text>'
    y += hgt
    for c in range(3):
        body += cell(lx + c * cw, y, rh, bot[c])
    body += f'<text x="{lx/2+2}" y="{y+rh/2+12}" {F} font-size="34" font-weight="700" text-anchor="middle">{op}</text>'
    y += rh
    body += f'<line x1="{lx-6}" y1="{y}" x2="{lx+3*cw+4}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for c in range(3):
        body += cell(lx + c * cw, y, rh, ans[c])
    y += rh * ans_rows
    if crow:
        for c, d in carry.items():
            body += f'<text x="{lx+c*cw+cw/2}" y="{y+17}" {F} font-size="19" fill="{BLUE}" font-weight="700" text-anchor="middle">{d}</text>'
        y += crow
        body += f'<line x1="{lx-6}" y1="{y}" x2="{lx+3*cw+4}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    else:
        body += f'<line x1="{lx-6}" y1="{y}" x2="{lx+3*cw+4}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    out = svg._svg(lx + 3 * cw + 8, y + 4, body)
    return W(out) if write else out


def side(*pics, gap=34):
    """pictures side by side; a write-in part makes the whole picture a write-in one (side_by_side drops the
    parts' own root tags, so the mark must go on the new root)."""
    out = svg.side_by_side(*pics, gap=gap)
    return W(out) if any('data-write' in p[:200] for p in pics) else out


# ------------------------------------------------------------------ empty number line
def enl(points, jumps=(), Wd=620, dots=(), lab=None, boxes=(), arrows=()):
    """an empty number line: marks only at `points` (spaced by value), each labeled (lab = {value: text};
    a value in `boxes` gets an empty box instead). jumps = (a, b, text): arcs above, text None = a box."""
    lo, hi = min(points), max(points)
    L, R = 40, Wd - 40
    X = lambda v: L + (v - lo) / (hi - lo) * (R - L)
    top = (88 if any(t is None for _a, _b, t in jumps) else 70) if jumps else 30
    if arrows:
        top = max(top, 74)
    y = top + 10
    b = f'<line x1="{L-22}" y1="{y}" x2="{R+22}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    lab = lab or {}
    write = False
    for v in points:
        x = X(v)
        b += f'<line x1="{x:.1f}" y1="{y-12}" x2="{x:.1f}" y2="{y+12}" stroke="{INK}" stroke-width="2.6"/>'
        if v in boxes:
            write = True
            b += f'<rect x="{x-27:.1f}" y="{y+18}" width="54" height="34" rx="5" fill="white" stroke="#555" stroke-width="1.8"/>'
        else:
            t = lab.get(v, str(v))
            if t:
                b += f'<text x="{x:.1f}" y="{y+42}" {F} font-size="23" text-anchor="middle">{t}</text>'
    for a, c, t in jumps:
        x1, x2 = X(a), X(c)
        col = "#2e8b3a" if c > a else RED_T
        hgt = min(52, 18 + abs(x2 - x1) * 0.3)
        mx = (x1 + x2) / 2
        b += f'<path d="M{x1:.1f},{y-5} Q{mx:.1f},{y-5-2*hgt:.1f} {x2:.1f},{y-5}" fill="none" stroke="{col}" stroke-width="3"/>'
        dx = -1 if c > a else 1
        b += svg.arc_head(mx, y-5-2*hgt, x2, y-5, col)
        ty = y - 5 - hgt - 6
        if t is None:
            write = True
            b += f'<rect x="{mx-26:.1f}" y="{ty-26:.1f}" width="52" height="30" rx="4" fill="white" stroke="#555" stroke-width="1.8"/>'
        elif t:
            b += f'<text x="{mx:.1f}" y="{ty:.1f}" {F} font-weight="700" font-size="20" fill="{col}" text-anchor="middle">{t}</text>'
    for v in dots:
        b += f'<circle cx="{X(v):.1f}" cy="{y}" r="7" fill="#e07b00" stroke="{INK}" stroke-width="1.5"/>'
    for v, t in arrows:
        x = X(v)
        b += (f'<rect x="{x-36:.1f}" y="4" width="72" height="34" rx="5" fill="white" stroke="#555" stroke-width="1.8"/>'
              f'<text x="{x:.1f}" y="29" {F} font-weight="700" font-size="21" text-anchor="middle">{t}</text>'
              f'<line x1="{x:.1f}" y1="40" x2="{x:.1f}" y2="{y-16}" stroke="#e07b00" stroke-width="3"/>'
              f'<polygon points="{x-7:.1f},{y-21} {x+7:.1f},{y-21} {x:.1f},{y-8}" fill="#e07b00"/>')
    out = svg._svg(Wd, y + 58, b)
    return W(out) if write else out


def nl100(lo, hi, value, Wd=560):
    """a line from lo to hi (a hundred apart) with tens marks, the halfway mark in red and an arrow at value."""
    from defs._g2_numberline import nl
    return nl(lo, hi, 10, labels=[lo, hi], red=[(lo + hi) // 2], red_labels=True, arrows=[(value, str(value))], W=Wd, abw=70)


# ------------------------------------------------------------------ small warm-up pictures
def tally(n, h=40):
    """tally marks: groups of 5 (4 strokes and a slash)."""
    b, x = "", 6
    for g in range(0, n, 5):
        k = min(5, n - g)
        for i in range(min(k, 4)):
            b += f'<line x1="{x+i*11}" y1="4" x2="{x+i*11}" y2="{4+h}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
        if k == 5:
            b += f'<line x1="{x-6}" y1="{h-2}" x2="{x+40}" y2="10" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
        x += 4 * 11 + 22 if k == 5 else k * 11 + 10
    return svg._svg(x, h + 8, b)


def frac_pic(kind, parts, shaded, s=74):
    """a rectangle cut into `parts` equal columns, or a square cut into quarters (kind 'sq'), `shaded` filled."""
    b = ""
    if kind == "rect":
        w = 2 * s / parts
        for i in range(parts):
            b += f'<rect x="{4+i*w:.1f}" y="4" width="{w:.1f}" height="{s*0.8:.0f}" fill="{"#9ecbe8" if i < shaded else "white"}" stroke="{INK}" stroke-width="2.2"/>'
        out = svg._svg(2 * s + 8, s * 0.8 + 8, b)
        return svg.whole_ring(out, 4, 4, 2 * s, round(s * 0.8)) if shaded >= parts else out
    q = s / 2
    for i in range(4):
        x, y = 4 + (i % 2) * q, 4 + (i // 2) * q
        b += f'<rect x="{x}" y="{y}" width="{q}" height="{q}" fill="{"#9ecbe8" if i < shaded else "white"}" stroke="{INK}" stroke-width="2.2"/>'
    out = svg._svg(s + 8, s + 8, b)
    return svg.whole_ring(out, 4, 4, s, s) if shaded >= 4 else out


def speech(name, words, w=250):
    """a speech box in a large font: the name, then the words (| = new line)."""
    rows = words.split("|")
    w = max(w, int(34 + 15 * max(len(r) for r in rows)))
    h = 44 + 34 * len(rows)
    b = f'<rect x="3" y="3" width="{w}" height="{h}" rx="14" fill="white" stroke="{INK}" stroke-width="2.4"/>'
    b += f'<text x="16" y="32" {F} font-weight="700" font-size="21">{name} says:</text>'
    for i, ln in enumerate(rows):
        b += f'<text x="16" y="{68+i*34}" {F} font-size="27">{ln}</text>'
    return svg._svg(w + 6, h + 6, b)


def calc_cards(items, w=138):
    """calculations on cards, in one row (for sorting)."""
    return cards(items, w=w, h=48, gap=12)


def sorter(items, heads=("Across a 10", "Across a 100"), w=138, tw=470, lw=180):
    """calculations on cards above a sorting table to write them in."""
    return W(svg.stack(calc_cards(items, w=w), sort_rows(list(heads), w=tw, lw=lw, h=58), gap=16))
