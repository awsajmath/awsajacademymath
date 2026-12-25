"""Shared drawings for batch yb14 (builder b): K Sort 3D shapes (WRM Y1 Autumn Block 3 Step 2) and
K Count in 2s (WRM Y1 Summer Block 1 Step 1).
Not a lesson (name starts with _). Big, simple, uncluttered pictures for SPED / ELL Kindergarten:
3D solids inside sorting hoops, a row of solids with a box under each, things that come in pairs (socks, shoes,
eyes on faces, wheels on bikes), ten frames filled 2 at a time, and a number line with jumps of 2."""
import re
import svg
from defs._g1_shapes import solid, SOLID_COL, _mix  # noqa: F401
from defs._pk_b4 import sock, shoe
from defs._k_addition import RED, YEL, GRN, BLU, ORG

_F = 'font-family="Andika, sans-serif"'
INK = "#222"
PAPER = "#fdfdfd"   # near-white card: not taken for a write-in box
JUMP = "#d1495b"


def _w(s):
    return s if 'data-write' in s[:160] else s.replace('<svg ', '<svg data-write="1" ', 1)


def _dims(s):
    return (float(re.search(r'width="([\d.]+)"', s).group(1)), float(re.search(r'height="([\d.]+)"', s).group(1)))


def _nest(s, x, y):
    w, h = _dims(s)
    inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
    return f'<svg x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>', w, h


def _sol(it, size):
    """it: 'cube' or ('cube', 'blue') or ('cube', 'blue', size factor)."""
    if isinstance(it, str):
        it = (it, "blue")
    k = it[2] if len(it) > 2 else 1.0
    return solid(it[0], size * k, it[1], pad=6)


# ---------------------------------------------------------------- 3D shapes
def row3(items, size=96, gap=30, letters=True, box=False, ticks=False, per=None):
    """solids in rows of `per` (default: all in one row) on a shared baseline per row. letters A, B, C above;
    box=True puts a write box under each (ticks=True: a small square box to check mark)."""
    per = per or len(items)
    parts = [_sol(it, size) for it in items]
    dims = [_dims(p) for p in parts]
    cw = max(size * 1.05, max(w for w, _ in dims))
    Hm = max(h for _, h in dims)
    lab = 36 if letters else 4
    bx = (64 if not ticks else 56) if box else 0
    rh = lab + Hm + bx + 8
    vg = 16
    body = ""
    for i, (p, (w, h)) in enumerate(zip(parts, dims)):
        r, c = i // per, i % per
        x = gap / 2 + c * (cw + gap)
        y0 = r * (rh + vg)
        body += _nest(p, x + (cw - w) / 2, y0 + lab + Hm - h)[0]
        if letters:
            body += f'<text x="{x+cw/2:.1f}" y="{y0+27}" {_F} font-size="27" font-weight="700" text-anchor="middle">{chr(65+i)}</text>'
        if box:
            bw = 46 if ticks else 56
            body += f'<rect x="{x+cw/2-bw/2:.1f}" y="{y0+lab+Hm+12:.1f}" width="{bw}" height="{bw}" rx="5" fill="white" stroke="{INK}" stroke-width="2.6"/>'
    cols = min(per, len(items))
    rows = (len(items) + per - 1) // per
    s = svg._svg(round(cols * (cw + gap)), round(rows * (rh + vg) - vg), body)
    return _w(s) if box else s


def hoops3(groups, labels, w=250, h=190, gap=26, size=62, per=2, write=None):
    """sorting hoops with solids inside. groups: one list of solid items per hoop (None or [] = empty hoop).
    labels: text, or None for a blank label to write on."""
    pad, top = 8, 30
    body = ""
    for n, lab in enumerate(labels):
        cx = pad + w / 2 + n * (w + gap)
        cy = top + h / 2 + 6
        body += f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{w/2:.1f}" ry="{h/2:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>'
        tw = max(130, 15 * len(lab or "") + 34)
        if lab != "":
            body += f'<rect x="{cx-tw/2:.1f}" y="{top-22:.1f}" width="{tw}" height="44" rx="10" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        if lab:
            body += f'<text x="{cx:.1f}" y="{top+9:.1f}" {_F} font-size="25" font-weight="700" text-anchor="middle">{lab}</text>'
        g = groups[n] if groups else None
        if g:
            parts = [_sol(it, size) for it in g]
            rows = (len(parts) + per - 1) // per
            cs = size * 1.18
            for i, p in enumerate(parts):
                c, r = i % per, i // per
                inrow = min(per, len(parts) - r * per)
                pw, ph = _dims(p)
                gx = cx - inrow * cs / 2 + c * cs + (cs - pw) / 2
                gy = cy + 12 - rows * cs / 2 + r * cs + (cs - ph) / 2
                body += _nest(p, gx, gy)[0]
    W = pad * 2 + len(labels) * w + (len(labels) - 1) * gap
    s = svg._svg(round(W), round(top + h + 18), body)
    if write is None:
        write = any(l is None for l in labels) or not groups or any(not g for g in groups)
    return _w(s) if write else s


def tower(kinds, size=70, color="blue"):
    """solids stacked one on top of the other (bottom first)."""
    parts = [_sol(k if not isinstance(k, str) else (k, color), size) for k in kinds]
    dims = [_dims(p) for p in parts]
    W = max(w for w, _ in dims)
    H = sum(h for _, h in dims) - 12 * (len(parts) - 1)
    body, y = "", H
    for p, (w, h) in zip(parts, dims):
        y -= h
        body += _nest(p, (W - w) / 2, y)[0]
        y += 12
    return svg._svg(round(W), round(H), body)


def towers(towers_, gap=40):
    """several stacked towers side by side on one baseline."""
    dims = [_dims(t) for t in towers_]
    Hm = max(h for _, h in dims)
    body, x = "", 6
    for t, (w, h) in zip(towers_, dims):
        body += _nest(t, x, Hm - h + 4)[0]
        x += w + gap
    body += f'<line x1="0" y1="{Hm+6}" x2="{x-gap+12}" y2="{Hm+6}" stroke="#8a6d3b" stroke-width="5"/>'
    return svg._svg(round(x - gap + 12), round(Hm + 10), body)


# ---------------------------------------------------------------- pairs
def face(cx, cy, s):
    """a child's face: 2 big eyes."""
    h = s / 2
    return (f'<circle cx="{cx}" cy="{cy}" r="{h*0.92}" fill="#f2c9a0" stroke="{INK}" stroke-width="2.4"/>'
            f'<path d="M{cx-h*0.9},{cy-h*0.15} Q{cx-h*0.85},{cy-h*1.05} {cx},{cy-h*0.95} Q{cx+h*0.85},{cy-h*1.05} {cx+h*0.9},{cy-h*0.15} '
            f'Q{cx+h*0.5},{cy-h*0.6} {cx},{cy-h*0.55} Q{cx-h*0.5},{cy-h*0.6} {cx-h*0.9},{cy-h*0.15} Z" fill="#4a3426"/>'
            f'<circle cx="{cx-h*0.35}" cy="{cy-h*0.05}" r="{h*0.2}" fill="white" stroke="{INK}" stroke-width="2"/>'
            f'<circle cx="{cx+h*0.35}" cy="{cy-h*0.05}" r="{h*0.2}" fill="white" stroke="{INK}" stroke-width="2"/>'
            f'<circle cx="{cx-h*0.32}" cy="{cy-h*0.02}" r="{h*0.1}" fill="{INK}"/>'
            f'<circle cx="{cx+h*0.38}" cy="{cy-h*0.02}" r="{h*0.1}" fill="{INK}"/>'
            f'<path d="M{cx-h*0.3},{cy+h*0.4} Q{cx},{cy+h*0.65} {cx+h*0.3},{cy+h*0.4}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')


def bike(cx, cy, s, col=BLU):
    """a bike with 2 big wheels, about s wide."""
    h = s / 2
    r = h * 0.42
    lx, rx, wy = cx - h * 0.55, cx + h * 0.55, cy + h * 0.3
    return (f'<circle cx="{lx}" cy="{wy}" r="{r}" fill="white" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="{rx}" cy="{wy}" r="{r}" fill="white" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="{lx}" cy="{wy}" r="3" fill="{INK}"/><circle cx="{rx}" cy="{wy}" r="3" fill="{INK}"/>'
            f'<path d="M{lx},{wy} L{cx-h*0.08},{wy} L{cx+h*0.35},{cy-h*0.25} L{cx-h*0.25},{cy-h*0.25} Z M{cx-h*0.08},{wy} L{cx-h*0.3},{cy-h*0.42} '
            f'M{cx+h*0.35},{cy-h*0.25} L{rx},{wy} M{cx+h*0.35},{cy-h*0.25} L{cx+h*0.28},{cy-h*0.55}" fill="none" stroke="{col}" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<line x1="{cx-h*0.42}" y1="{cy-h*0.45}" x2="{cx-h*0.15}" y2="{cy-h*0.45}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
            f'<line x1="{cx+h*0.18}" y1="{cy-h*0.58}" x2="{cx+h*0.4}" y2="{cy-h*0.55}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')


def glove(cx, cy, h, col):
    """a mitten."""
    return (f'<path d="M{cx-h*0.45},{cy+h*0.85} L{cx-h*0.5},{cy-h*0.2} Q{cx-h*0.5},{cy-h*0.85} {cx},{cy-h*0.85} '
            f'Q{cx+h*0.45},{cy-h*0.85} {cx+h*0.45},{cy-h*0.2} L{cx+h*0.45},{cy+h*0.85} Z" fill="{col}" stroke="{INK}" stroke-width="2"/>'
            f'<path d="M{cx-h*0.48},{cy+h*0.05} Q{cx-h*0.95},{cy-h*0.05} {cx-h*0.8},{cy-h*0.45} Q{cx-h*0.65},{cy-h*0.6} {cx-h*0.48},{cy-h*0.3}" '
            f'fill="{col}" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="{cx-h*0.5}" y="{cy+h*0.6}" width="{h*0.98}" height="{h*0.28}" fill="white" stroke="{INK}" stroke-width="1.6"/>')


COLS = [RED, BLU, GRN, ORG, "#7b4bb7", "#e85d9a", YEL]


def pairs(n, kind="sock", s=64, per=None, loops=True, pgap=30, vgap=22, nums=None):
    """n pairs of things (sock, shoe, glove: 2 in each pair; eyes: one face per pair; bike: one bike per pair),
    laid out in rows of `per` pairs. loops=True rings each pair."""
    per = per or n
    lab = 40 if nums else 0
    vgap += lab
    body, W = "", 0
    single = kind in ("eyes", "bike")
    pw = (s * 1.25 if kind == "bike" else s * 1.05) if single else 2 * s + 6
    for i in range(n):
        r, c = i // per, i % per
        x0 = 10 + c * (pw + pgap)
        y0 = 8 + r * (s + 24 + vgap)
        col = COLS[i % len(COLS)]
        cy = y0 + 12 + s / 2
        if kind == "eyes":
            body += face(x0 + pw / 2, cy, s)
        elif kind == "bike":
            body += bike(x0 + pw / 2, cy, s * 1.2, col)
        else:
            f = {"sock": sock, "shoe": shoe, "glove": glove}[kind]
            for j in range(2):
                body += f(x0 + s / 2 + j * (s + 6), cy, s / 2 * (0.95 if kind != "shoe" else 0.85), col)
        if loops:
            body += f'<rect x="{x0-7}" y="{y0}" width="{pw+14}" height="{s+24}" rx="18" fill="none" stroke="{BLU}" stroke-width="3"/>'
        if nums:
            body += f'<text x="{x0+pw/2:.1f}" y="{y0+s+24+32}" {_F} font-size="30" font-weight="700" fill="{BLU}" text-anchor="middle">{nums[i]}</text>'
        W = max(W, x0 + pw + 12)
    rows = (n + per - 1) // per
    return svg._svg(round(W), round(8 + rows * (s + 24 + vgap) - vgap + lab + 6), body)


def scatter(n, kind="sock", s=58, per=5, seed=4):
    """n single socks / gloves (not in pairs), loose in rows, to circle in 2s."""
    import random
    rnd = random.Random(seed)
    body = ""
    f = {"sock": sock, "glove": glove, "shoe": shoe}[kind]
    cell = s + 20
    for i in range(n):
        r, c = i // per, i % per
        cx = 10 + cell / 2 + c * cell + rnd.uniform(-6, 6) + (r % 2) * cell * 0.3
        cy = 8 + cell / 2 + r * cell + rnd.uniform(-5, 5)
        body += f(cx, cy, s / 2 * 0.95, COLS[(i // 2) % len(COLS)])
    rows = (n + per - 1) // per
    return _w(svg._svg(round(20 + per * cell + cell * 0.3), round(16 + rows * cell), body))


# ---------------------------------------------------------------- counting models
def tf2(n, cell=30, col1="#f28c28", col2="#2f6fd0", horiz=False):
    """a ten frame filled 2 at a time; pairs alternate colors. Upright (2 wide, 5 tall, filled from the bottom)
    or horiz=True (5 wide, 2 tall, filled one column of 2 at a time from the left)."""
    body = ""
    for p_ in range(5):
        for j in range(2):
            if horiz:
                x, y = 4 + p_ * cell, 4 + j * cell
            else:
                x, y = 4 + j * cell, 4 + (4 - p_) * cell
            body += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="{INK}" stroke-width="2"/>'
            if p_ * 2 + j < n:
                body += f'<circle cx="{x+cell/2}" cy="{y+cell/2}" r="{cell*0.38}" fill="{col1 if p_ % 2 == 0 else col2}" stroke="{INK}" stroke-width="1.4"/>'
    return svg._svg(8 + 5 * cell, 8 + 2 * cell, body) if horiz else svg._svg(8 + 2 * cell, 8 + 5 * cell, body)


def tf2s(ns, cell=30, gap=26, boxes=False, horiz=False, write=None):
    """several ten frames filled 2 at a time, in a row (a box under each when boxes=True)."""
    body, x = "", 4
    fw, fh = (5 * cell, 2 * cell) if horiz else (2 * cell, 5 * cell)
    for n in ns:
        body += _nest(tf2(n, cell, horiz=horiz), x, 4)[0]
        if boxes:
            body += f'<rect x="{x+4+fw/2-30}" y="{fh+22}" width="60" height="54" rx="6" fill="white" stroke="{INK}" stroke-width="2.6"/>'
        x += 8 + fw + gap
    s = svg._svg(round(x - gap + 4), round(fh + 16 + (66 if boxes else 0)), body)
    return _w(s) if (boxes if write is None else write) else s


def nl2(lo=0, hi=20, start=None, jumps=0, step=2, back=False, circles=(), blanks=(), unit=34, fs=22, label=True, write=None, every=1):
    """number line lo..hi with a tick mark for every number. `jumps` arcs of `step` from `start` (forward, or back=True),
    each with an arrowhead on its end; '+2' (or '-2') over each arc. Numbers in `circles` are ringed;
    numbers in `blanks` are shown as an empty box to write in."""
    n = hi - lo
    x0, y0 = 24, 86 if jumps else 30
    body = f'<line x1="{x0-12}" y1="{y0}" x2="{x0+n*unit+12}" y2="{y0}" stroke="{INK}" stroke-width="3"/>'
    for i in range(n + 1):
        x, v = x0 + i * unit, lo + i
        big_ = v % 2 == 0
        body += f'<line x1="{x}" y1="{y0-(11 if big_ else 7)}" x2="{x}" y2="{y0+(11 if big_ else 7)}" stroke="{INK}" stroke-width="{2.6 if big_ else 1.8}"/>'
        if (v - lo) % every:
            continue
        if v in blanks:
            bw = min(max(unit * 1.5, fs * 1.9), unit * every * 0.9)
            body += f'<rect x="{x-bw/2:.1f}" y="{y0+16}" width="{bw:.1f}" height="{min(fs*1.6, bw/1.55):.1f}" rx="4" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        else:
            body += f'<text x="{x}" y="{y0+14+fs}" {_F} font-size="{fs}" text-anchor="middle">{v}</text>'
        if v in circles:
            body += f'<circle cx="{x}" cy="{y0+14+fs*0.64}" r="{fs*0.78}" fill="none" stroke="{BLU}" stroke-width="3"/>'
    if jumps:
        p = start if start is not None else lo
        d = -step if back else step
        for _ in range(jumps):
            a, b = x0 + (p - lo) * unit, x0 + (p + d - lo) * unit
            cx, cy = (a + b) / 2, y0 - 62
            body += (f'<path d="M{a + (3 if d > 0 else -3)},{y0-13} Q{cx},{cy} {b - (3 if d > 0 else -3)},{y0-13}" fill="none" stroke="{JUMP}" stroke-width="3"/>'
                     + svg.arc_head(cx, cy, b - (3 if d > 0 else -3), y0 - 13, JUMP))
            if label:
                body += f'<text x="{cx}" y="{y0-44}" {_F} font-size="{fs*0.85:.0f}" font-weight="700" fill="{JUMP}" text-anchor="middle">{"+" if d > 0 else "−"}{step}</text>'
            p += d
    out = svg._svg(round(2 * x0 + n * unit), round(y0 + 22 + fs * 1.7), body)
    wr = bool(blanks) if write is None else write
    return _w(out) if wr else out


def vstack(*parts, gap=18, write=True):
    """pictures one under the other, centered."""
    dims = [_dims(p) for p in parts]
    W = max(w for w, _ in dims)
    body, y = "", 0
    for p, (w, h) in zip(parts, dims):
        body += _nest(p, (W - w) / 2, y)[0]
        y += h + gap
    s = svg._svg(round(W), round(y - gap), body)
    return _w(s) if write else s


def hstack(*parts, gap=24, write=True):
    """pictures side by side, centered on one line."""
    dims = [_dims(p) for p in parts]
    H = max(h for _, h in dims)
    body, x = "", 0
    for p, (w, h) in zip(parts, dims):
        body += _nest(p, x, (H - h) / 2)[0]
        x += w + gap
    s = svg._svg(round(x - gap), round(H), body)
    return _w(s) if write else s
