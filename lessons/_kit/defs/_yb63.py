"""Shared helpers for year batch yb63 (G4 W31: calculate with timetables, count through zero in 1s, compare and order
negative numbers; G5 W31: use ratio language, introduction to the ratio symbol, ratio and fractions, square and cube
numbers; K W32: count in 5s, recognise equal groups, sort 3-D shapes). Not a lesson (the leading underscore keeps it
from auto-loading).
Re-exports the yb58 / yb48 note and sheet helpers and adds big, plain pictures: number lines through zero (the true
minus sign), thermometers in degrees Celsius, bus timetables, time lines with jumps to the next o'clock, square dot
arrays, cubes built from small cubes, two-color counter rows with rings round each "for every" group, ratio bars,
and hands of 5 fingers. Every picture uses svg._svg (width, height, viewBox)."""
import svg
from lessons import BOX, SBOX  # noqa: F401
from defs._yb58 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, choices, nc, W,  # noqa: F401
                        tf_rows, vis, svgw, _lab, INK, RED, YEL, GRN, BLU, FILL, GREY, GRIDC, BLUE_L, row3, solid,
                        thing3d, mixrow, flat)
from defs._yb48 import table, dnl, bar_parts  # noqa: F401
from defs._yb51 import finish  # noqa: F401

F = 'font-family="Andika, sans-serif"'
M = "−"          # the true minus sign (−), never a hyphen
ORANGE = "#f08a24"
PURP = "#7b4bb7"
SKIN = "#f3c9a0"


def ns(v):
    """a number with the true minus sign."""
    return (M + str(-v)) if isinstance(v, (int, float)) and v < 0 else str(v)


def T(x, y, t, fs=26, w="700", fill=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'


# ---------------------------------------------------------------- number lines through zero (G4)
def nline(lo, hi, unit=None, w=560, fs=26, every=1, blanks=(), arrows=(), dots=(), rings=(), jumps=(), letters=None,
          zero=True, write=False):
    """a horizontal number line from lo to hi in 1s. every: label every n (0 always labeled). blanks: values shown as
    an empty box (to write in). arrows: {value: label} or values: a red arrow down onto the line (label above).
    dots: values with a blue dot. rings: labels circled. jumps: [(a, b)] arcs above (counting on or back).
    letters: {value: "A"} letter above a mark (place it). zero: the 0 label bold."""
    n = hi - lo
    unit = unit or (w - 60) / n
    x0 = 30
    top = 30 + (fs + 30 if (arrows or letters) else 0) + (44 if jumps else 0)
    y0 = top
    X = lambda v: x0 + (v - lo) * unit
    b = f'<line x1="{x0 - 16}" y1="{y0}" x2="{X(hi) + 16}" y2="{y0}" stroke="{INK}" stroke-width="3"/>'
    b += (f'<polygon points="{x0 - 22},{y0} {x0 - 10},{y0 - 7} {x0 - 10},{y0 + 7}" fill="{INK}"/>'
          f'<polygon points="{X(hi) + 22},{y0} {X(hi) + 10},{y0 - 7} {X(hi) + 10},{y0 + 7}" fill="{INK}"/>')
    bw, bh = max(fs * 1.9, unit * 0.86), fs * 1.45
    for i in range(n + 1):
        v, x = lo + i, X(lo + i)
        big_ = v == 0 or (v - lo) % every == 0
        b += f'<line x1="{x:.1f}" y1="{y0 - (12 if big_ else 8)}" x2="{x:.1f}" y2="{y0 + (12 if big_ else 8)}" stroke="{INK}" stroke-width="{2.6 if big_ else 1.8}"/>'
        if v in blanks:
            b += f'<rect x="{x - bw / 2:.1f}" y="{y0 + 16}" width="{bw:.1f}" height="{bh:.1f}" rx="4" fill="white" stroke="{INK}" stroke-width="2.2"/>'
        elif big_:
            b += T(x, y0 + 16 + fs, ns(v), fs, "700" if (v == 0 and zero) else "400")
        if v in rings:
            b += f'<circle cx="{x:.1f}" cy="{y0 + 16 + fs * 0.62:.1f}" r="{fs * 0.95:.1f}" fill="none" stroke="{BLU}" stroke-width="3"/>'
        if v in dots:
            b += f'<circle cx="{x:.1f}" cy="{y0}" r="{max(8, fs * 0.3):.1f}" fill="{BLU}" stroke="{INK}" stroke-width="1.5"/>'
    arr = arrows if isinstance(arrows, dict) else {a: "" for a in arrows}
    for v, lab in arr.items():
        x = X(v)
        b += (f'<line x1="{x:.1f}" y1="{y0 - 50}" x2="{x:.1f}" y2="{y0 - 16}" stroke="{RED}" stroke-width="4"/>'
              f'<polygon points="{x:.1f},{y0 - 9} {x - 9:.1f},{y0 - 24} {x + 9:.1f},{y0 - 24}" fill="{RED}"/>')
        if lab:
            b += T(x, y0 - 58, lab, fs, fill=RED)
    for v, lab in (letters or {}).items():
        x = X(v)
        b += (f'<line x1="{x:.1f}" y1="{y0 - 40}" x2="{x:.1f}" y2="{y0 - 14}" stroke="{BLU}" stroke-width="3"/>'
              + T(x, y0 - 48, lab, fs, fill=BLU))
    for a, c in jumps:
        xa, xc = X(a), X(c)
        mid = (xa + xc) / 2
        b += (f'<path d="M{xa:.1f},{y0 - 12} Q{mid:.1f},{y0 - 58} {xc:.1f},{y0 - 12}" fill="none" stroke="{ORANGE}" stroke-width="3.2"/>')
        d = 1 if c > a else -1
        b += f'<polygon points="{xc:.1f},{y0 - 11} {xc - d * 11:.1f},{y0 - 20} {xc - d * 3:.1f},{y0 - 25}" fill="{ORANGE}"/>'
    H = y0 + 16 + bh + 8
    out = svg._svg(round(X(hi) + 34), round(H), b)
    return W(out) if (write or blanks) else nc(out)


def vline(lo, hi, unit=40, fs=26, blanks=(), arrows=(), every=1, write=False):
    """a vertical number line (greater at the top)."""
    n = hi - lo
    x0, ytop = 70, 26
    Y = lambda v: ytop + (hi - v) * unit
    b = f'<line x1="{x0}" y1="{ytop - 14}" x2="{x0}" y2="{Y(lo) + 14}" stroke="{INK}" stroke-width="3"/>'
    for i in range(n + 1):
        v = lo + i
        y = Y(v)
        b += f'<line x1="{x0 - 12}" y1="{y:.1f}" x2="{x0 + 12}" y2="{y:.1f}" stroke="{INK}" stroke-width="2.4"/>'
        if v in blanks:
            b += f'<rect x="{x0 + 18}" y="{y - fs * 0.72:.1f}" width="{fs * 2.4:.1f}" height="{fs * 1.44:.1f}" rx="4" fill="white" stroke="{INK}" stroke-width="2.2"/>'
        elif (v - lo) % every == 0 or v == 0:
            b += T(x0 + 22, y + fs * 0.36, ns(v), fs, "700" if v == 0 else "400", anchor="start")
    for v in arrows:
        y = Y(v)
        b += (f'<line x1="{x0 - 56}" y1="{y:.1f}" x2="{x0 - 18}" y2="{y:.1f}" stroke="{RED}" stroke-width="4"/>'
              f'<polygon points="{x0 - 12},{y:.1f} {x0 - 26},{y - 8:.1f} {x0 - 26},{y + 8:.1f}" fill="{RED}"/>')
    out = svg._svg(x0 + 22 + fs * 2.6, round(Y(lo) + 30), b)
    return W(out) if (write or blanks) else nc(out)


def thermo(t, lo=-10, hi=10, unit=18, fs=22, label_every=2, name=None, blank=False, h_bulb=26):
    """a thermometer in °C: scale lo..hi (marks every 1, labels every label_every), red liquid up to t.
    blank=True: a box under it to write the temperature. name: a word above (a city or a day)."""
    x0 = 46
    top = 18 + (fs + 12 if name else 0)
    Y = lambda v: top + 14 + (hi - v) * unit
    tw = 26
    yb = Y(lo) + 18
    b = ""
    if name:
        b += T(x0 + 30, fs + 6, name, fs)
    b += (f'<rect x="{x0}" y="{top}" width="{tw}" height="{yb - top}" rx="{tw / 2}" fill="white" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
          f'<circle cx="{x0 + tw / 2}" cy="{yb + h_bulb * 0.6}" r="{h_bulb}" fill="{RED}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>')
    b += f'<rect x="{x0 + 7}" y="{Y(t):.1f}" width="{tw - 14}" height="{yb + 8 - Y(t):.1f}" fill="{RED}" data-cell="0"/>'
    for v in range(lo, hi + 1):
        y = Y(v)
        L = 14 if v % label_every == 0 else 8
        b += f'<line x1="{x0 + tw}" y1="{y:.1f}" x2="{x0 + tw + L}" y2="{y:.1f}" stroke="{INK}" stroke-width="{2.2 if L > 8 else 1.4}"/>'
        if v % label_every == 0:
            b += T(x0 + tw + 20, y + fs * 0.36, ns(v), fs, "700" if v == 0 else "400", anchor="start")
    H = yb + h_bulb * 1.7
    if blank:
        b += f'<rect x="{x0 - 22}" y="{H}" width="104" height="{fs * 1.8:.1f}" rx="5" fill="white" stroke="{INK}" stroke-width="2.2"/>'
        b += T(x0 + 106, H + fs * 1.25, "°C", fs, anchor="start")
        H += fs * 1.8 + 8
        return W(svg._svg(x0 + tw + 20 + fs * 2.4 + 20, round(H), b))
    b += T(x0 + tw / 2 + h_bulb + 8, yb + h_bulb * 0.9, "°C", fs * 0.9, anchor="start")
    return nc(svg._svg(round(x0 + tw + 20 + fs * 2.4), round(H), b))


def thermos(specs, gap=26, **k):
    """several thermometers side by side: specs = [(t, name), ...]."""
    return svg.side_by_side(*[thermo(t, name=n, **k) for t, n in specs], gap=gap)


def track(vals, cell=70, h=62, fs=30):
    """a number track: values (None = empty box), negatives shown with the true minus sign."""
    b = ""
    for i, v in enumerate(vals):
        x = 4 + i * cell
        b += f'<rect x="{x}" y="4" width="{cell}" height="{h}" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        if v is not None:
            b += T(x + cell / 2, 4 + h / 2 + fs * 0.36, ns(v), fs, "700" if v == 0 else "400")
    out = svg._svg(8 + len(vals) * cell, h + 8, b)
    return W(out) if None in vals else nc(out)


def cards(vals, w=92, h=70, gap=18, fs=32):
    """number cards to order (negatives with the true minus sign)."""
    b = ""
    for i, v in enumerate(vals):
        x = 4 + i * (w + gap)
        b += f'<rect x="{x}" y="4" width="{w}" height="{h}" rx="10" fill="#fff8e1" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        b += T(x + w / 2, 4 + h / 2 + fs * 0.36, ns(v), fs)
    return nc(svg._svg(len(vals) * (w + gap) - gap + 8, h + 8, b))


# ---------------------------------------------------------------- timetables and time lines (G4)
def ttable(head, rows, cw0=185, cw=132, rh=58, fs=34, hfill="#dcebfa"):
    """a timetable: head = ["", "Bus 1", "Bus 2"], rows = [["School", "08:10", "08:40"], ...]. '' = the bus does
    not stop there (a gray cell); '?' = a red ? to find."""
    nc_ = len(head)
    widths = [cw0] + [cw] * (nc_ - 1)
    Wd, Hd = sum(widths) + 8, rh * (len(rows) + 1) + 8
    b, y = "", 4
    for r, cells in enumerate([head] + rows):
        x = 4
        for c, t in enumerate(cells):
            fillc = hfill if r == 0 else ("#eef1f4" if c == 0 else ("#d9dde2" if t in ("", "-") else "white"))
            b += f'<rect x="{x}" y="{y}" width="{widths[c]}" height="{rh}" fill="{fillc}" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
            if t not in ("", "-"):
                col = RED if t == "?" else INK
                b += T(x + (14 if c == 0 else widths[c] / 2), y + rh / 2 + fs * 0.36, t, fs, "700" if (r == 0 or c == 0) else "400",
                       fill=col, anchor="start" if c == 0 else "middle")
            x += widths[c]
        y += rh
    return nc(svg._svg(Wd, Hd, b))


def _mins(t):
    h, m = t.split(":")
    return int(h) * 60 + int(m)


def tline(times, jumps=None, w=560, fs=32, blanks=(), scale=None, write=None):
    """a time line (an open number line): times = ["09:54", "10:00", "11:00", "11:12"] placed in order (the space
    grows with the minutes, but every jump gets room); jumps = labels for the arcs between neighbours ("6 min",
    "1 h", "?"). blanks: indexes of times shown as an empty box. '?' labels are red."""
    ms = [_mins(t) for t in times]
    gaps = [max(b - a, 1) for a, b in zip(ms, ms[1:])]
    # space each jump by the square root of its minutes, so small jumps still have room for a label
    sp = [max(g ** 0.5, 3.6) for g in gaps]
    tot = sum(sp)
    x0, x1 = 50, w - 50
    xs = [x0]
    for s in sp:
        xs.append(xs[-1] + (x1 - x0) * s / tot)
    y0 = 40 + (fs + 44 if jumps else 0)
    b = f'<line x1="{x0 - 24}" y1="{y0}" x2="{x1 + 24}" y2="{y0}" stroke="{INK}" stroke-width="3"/>'
    for i, (x, t) in enumerate(zip(xs, times)):
        b += f'<line x1="{x:.1f}" y1="{y0 - 12}" x2="{x:.1f}" y2="{y0 + 12}" stroke="{INK}" stroke-width="2.6"/>'
        if i in blanks:
            b += f'<rect x="{x - fs * 1.6:.1f}" y="{y0 + 16}" width="{fs * 3.2:.1f}" height="{fs * 1.5:.1f}" rx="4" fill="white" stroke="{INK}" stroke-width="2.2"/>'
        else:
            b += T(x, y0 + 18 + fs, t, fs)
    for i, lab in enumerate(jumps or []):
        if lab is None: continue
        xa, xc = xs[i], xs[i + 1]
        mid = (xa + xc) / 2
        b += f'<path d="M{xa + 3:.1f},{y0 - 13} Q{mid:.1f},{y0 - 62} {xc - 3:.1f},{y0 - 13}" fill="none" stroke="{ORANGE}" stroke-width="3.2"/>'
        b += f'<polygon points="{xc - 3:.1f},{y0 - 12} {xc - 14:.1f},{y0 - 20} {xc - 6:.1f},{y0 - 26}" fill="{ORANGE}"/>'
        b += T(mid, y0 - 46, lab, fs, fill=RED if "?" in lab else INK)
    out = svg._svg(w, round(y0 + 26 + fs * 1.6), b)
    return W(out) if (write or blanks or (jumps and any(j and "?" in j for j in jumps))) else nc(out)


def digital(t, w=190, h=80, fs=48, label=None):
    """a digital clock face showing t ("09:54")."""
    b = (f'<rect x="4" y="4" width="{w}" height="{h}" rx="12" fill="#1f2a36" stroke="{INK}" stroke-width="3" data-cell="0"/>'
         f'<text x="{4 + w / 2}" y="{4 + h / 2 + fs * 0.36}" font-family="monospace" font-size="{fs}" font-weight="700" fill="#7CFC9A" text-anchor="middle">{t}</text>')
    H = h + 8
    if label:
        b += T(4 + w / 2, h + 8 + 30, label, 26)
        H += 40
    return nc(svg._svg(w + 8, H, b))


def clocks(*specs, gap=40):
    """digital clocks side by side: specs = (time, label)."""
    return svg.side_by_side(*[digital(t, label=l) for t, l in specs], gap=gap)


# ---------------------------------------------------------------- squares and cubes (G5)
def sq_array(n, r=None, gap=None, col=BLU, frame=True, size=200):
    """an n by n dot array (a square number), drawn about `size` px wide, in a light square frame."""
    gap = gap or size / n
    r = r or gap * 0.32
    b = ""
    if frame:
        b += f'<rect x="4" y="4" width="{n * gap + 8:.1f}" height="{n * gap + 8:.1f}" rx="6" fill="#eef5fc" stroke="{GREY}" stroke-width="2" data-cell="0"/>'
    for i in range(n):
        for j in range(n):
            b += f'<circle cx="{8 + gap / 2 + j * gap:.1f}" cy="{8 + gap / 2 + i * gap:.1f}" r="{r:.1f}" fill="{col}" stroke="{INK}" stroke-width="1.2" data-cell="0"/>'
    return nc(svg._svg(round(n * gap + 16), round(n * gap + 16), b))


def rect_array(rows, cols, size=None, gap=34, col=BLU):
    """a rows by cols dot array (not square unless rows == cols)."""
    r = gap * 0.32
    b = f'<rect x="4" y="4" width="{cols * gap + 8}" height="{rows * gap + 8}" rx="6" fill="#eef5fc" stroke="{GREY}" stroke-width="2" data-cell="0"/>'
    for i in range(rows):
        for j in range(cols):
            b += f'<circle cx="{8 + gap / 2 + j * gap:.1f}" cy="{8 + gap / 2 + i * gap:.1f}" r="{r:.1f}" fill="{col}" stroke="{INK}" stroke-width="1.2" data-cell="0"/>'
    return nc(svg._svg(cols * gap + 16, rows * gap + 16, b))


def cube_stack(n, s=None, size=210, col="#5fb5ee", top="#a8d8f8", side="#3d93cf"):
    """an n by n by n cube built from small cubes (isometric-style: front, top and right faces)."""
    s = s or size / (n * 1.45)
    d = s * 0.5            # depth offset per cube (right and up)
    W_ = n * s + n * d + 8
    H_ = n * s + n * d + 8
    ox, oy = 4, 4 + n * d
    b = ""
    # draw back to front: depth k from back (n-1) to front (0); rows from bottom to top; columns left to right
    for k in range(n - 1, -1, -1):
        for r in range(n):
            for c in range(n):
                x = ox + c * s + k * d
                y = oy + (n - 1 - r) * s - k * d
                # front face
                b += f'<rect x="{x:.1f}" y="{y:.1f}" width="{s:.1f}" height="{s:.1f}" fill="{col}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
                if r == n - 1:   # top face
                    b += (f'<polygon points="{x:.1f},{y:.1f} {x + d:.1f},{y - d:.1f} {x + s + d:.1f},{y - d:.1f} {x + s:.1f},{y:.1f}" '
                          f'fill="{top}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>')
                if c == n - 1:   # right face
                    b += (f'<polygon points="{x + s:.1f},{y:.1f} {x + s + d:.1f},{y - d:.1f} {x + s + d:.1f},{y + s - d:.1f} {x + s:.1f},{y + s:.1f}" '
                          f'fill="{side}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>')
    return nc(svg._svg(round(W_), round(H_), b))


def vst(*pics, gap=16):
    return svg.stack(*pics, gap=gap)


def side(*pics, gap=40):
    return svg.side_by_side(*pics, gap=gap)


def labeled(pics, labels, gap=40, fs=30):
    """pictures side by side on one baseline, a label under each."""
    import re
    dims = []
    for p in pics:
        m = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', p)
        dims.append((float(m.group(1)), float(m.group(2))))
    Hm = max(h for _, h in dims)
    x, b = 0, ""
    for p, (w, h), lab in zip(pics, dims, labels):
        inner = p[p.index('>') + 1:p.rindex('</svg>')]
        b += f'<svg x="{x:.1f}" y="{Hm - h:.1f}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>'
        b += T(x + w / 2, Hm + fs + 8, lab, fs)
        x += w + gap
    return nc(svg._svg(round(x - gap), round(Hm + fs + 16), b))


# ---------------------------------------------------------------- ratio (G5)
def _ctr(cx, cy, r, col, kind="counter"):
    if kind == "square":
        return f'<rect x="{cx - r:.1f}" y="{cy - r:.1f}" width="{2 * r:.1f}" height="{2 * r:.1f}" rx="3" fill="{col}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
    if kind == "tri":
        return f'<polygon points="{cx:.1f},{cy - r:.1f} {cx + r:.1f},{cy + r * 0.8:.1f} {cx - r:.1f},{cy + r * 0.8:.1f}" fill="{col}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
    if kind == "star":
        import math
        pts = []
        for i in range(10):
            a = math.pi / 2 + i * math.pi / 5
            rr = r if i % 2 == 0 else r * 0.45
            pts.append(f"{cx + rr * math.cos(a):.1f},{cy - rr * math.sin(a):.1f}")
        return f'<polygon points="{" ".join(pts)}" fill="{col}" stroke="{INK}" stroke-width="1.8" data-cell="0"/>'
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{col}" stroke="{INK}" stroke-width="2" data-cell="0"/>'


def groups(pattern, k, r=20, gap=8, sep=26, ring=True, per=None, vgap=22):
    """k "for every" groups side by side; each group = pattern [(n, color, kind)], stacked in rows inside the ring
    (one row per item kind). per = groups per row of the picture."""
    per = per or k
    rows = len(pattern)
    gw = max(n for n, *_ in pattern) * (2 * r + gap) - gap + 20
    gh = rows * (2 * r + gap) - gap + 20
    b = ""
    for g in range(k):
        gx = 6 + (g % per) * (gw + sep)
        gy = 6 + (g // per) * (gh + vgap)
        if ring:
            b += f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" rx="18" fill="none" stroke="{RED}" stroke-width="3.2" data-cell="0"/>'
        for ri, (n, col, *kind) in enumerate(pattern):
            kd = kind[0] if kind else "counter"
            rw = n * (2 * r + gap) - gap
            for i in range(n):
                b += _ctr(gx + (gw - rw) / 2 + r + i * (2 * r + gap), gy + 10 + r + ri * (2 * r + gap), r, col, kd)
    nrow = (k + per - 1) // per
    return nc(svg._svg(round(12 + min(k, per) * (gw + sep) - sep), round(12 + nrow * (gh + vgap) - vgap), b))


def crow(items, r=22, gap=10, per=None, vgap=14):
    """a plain set of counters (no rings): items = [(n, color, kind), ...] one row per item kind; per wraps rows."""
    b, y = "", 6
    wmax = 0
    for n, col, *kind in items:
        kd = kind[0] if kind else "counter"
        p = per or n
        for i in range(n):
            cx = 6 + r + (i % p) * (2 * r + gap)
            cy = y + r + (i // p) * (2 * r + gap)
            b += _ctr(cx, cy, r, col, kd)
        wmax = max(wmax, min(n, p) * (2 * r + gap) - gap)
        y += ((n + p - 1) // p) * (2 * r + gap) - gap + vgap
    return nc(svg._svg(round(wmax + 12), round(y - vgap + 6), b))


def mixed(seq, r=22, gap=10, per=8):
    """counters in a given order: seq = list of colors (or (color, kind)) in reading order, `per` to a row."""
    b = ""
    for i, it in enumerate(seq):
        col, kd = (it, "counter") if isinstance(it, str) else it
        b += _ctr(6 + r + (i % per) * (2 * r + gap), 6 + r + (i // per) * (2 * r + gap), r, col, kd)
    rows = (len(seq) + per - 1) // per
    return nc(svg._svg(round(12 + min(len(seq), per) * (2 * r + gap) - gap), round(12 + rows * (2 * r + gap) - gap), b))


def rbars(rows, cell=56, fs=28, lab_w=130, total=None, q=None, vgap=14, nums=False):
    """ratio bars: rows = [(label, n, color)], each a bar of n equal parts (same part size in every row).
    total: a bracket and label on the right ("40 in all"). q: {row: "?"} a red label at the end of that row.
    nums: write the part value in each part ({row: value})."""
    b = ""
    y = 6
    maxn = max(n for _, n, _ in rows)
    for i, (lab, n, col) in enumerate(rows):
        b += T(lab_w - 12, y + cell / 2 + fs * 0.36, lab, fs, anchor="end")
        for j in range(n):
            x = lab_w + j * cell
            b += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="{col}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
            if nums and i in nums:
                b += T(x + cell / 2, y + cell / 2 + fs * 0.36, nums[i], fs * 0.9)
        if q and i in q:
            b += T(lab_w + n * cell + 14, y + cell / 2 + fs * 0.36, q[i], fs, fill=RED, anchor="start")
        y += cell + vgap
    y -= vgap
    Wd = lab_w + maxn * cell + 20 + (70 if q else 0)
    if total:
        xb = lab_w + maxn * cell + 14
        b += (f'<path d="M{xb},{6} L{xb + 14},{6} L{xb + 14},{y} L{xb},{y}" fill="none" stroke="{INK}" stroke-width="2.4"/>'
              + T(xb + 24, (6 + y) / 2 + fs * 0.36, total, fs, anchor="start"))
        Wd = xb + 24 + len(total) * fs * 0.55 + 10
    return nc(svg._svg(round(Wd), round(y + 6), b))


def fbar(n, shaded, cell=60, col=BLU, col2="#f4f4f4", fs=26, labels=None):
    """one bar of n equal parts, the first `shaded` parts colored (a fraction of the whole)."""
    b = ""
    for j in range(n):
        x = 6 + j * cell
        b += f'<rect x="{x}" y="6" width="{cell}" height="{cell}" fill="{col if j < shaded else col2}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
    out = svg._svg(12 + n * cell, cell + 12, b)
    if n > 1 and shaded >= n: out = svg.whole_ring(out, 6, 6, n * cell, cell)
    return nc(out)


# ---------------------------------------------------------------- K: hands of 5, groups of 5
def hand(s=1.0, x0=0, y0=0, col=SKIN):
    """one open hand, 5 fingers up (about 110 x 150 at s = 1)."""
    b = f'<rect x="{x0 + 8 * s:.1f}" y="{y0 + 66 * s:.1f}" width="{92 * s:.1f}" height="{76 * s:.1f}" rx="{24 * s:.1f}" fill="{col}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
    for f in range(4):
        fx = x0 + (12 + f * 21) * s
        hgt = (60 + (8 if f in (1, 2) else 0)) * s
        b += f'<rect x="{fx:.1f}" y="{y0 + 74 * s - hgt:.1f}" width="{17 * s:.1f}" height="{hgt:.1f}" rx="{8 * s:.1f}" fill="{col}" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
    b += (f'<rect x="{x0 + 92 * s:.1f}" y="{y0 + 76 * s:.1f}" width="{17 * s:.1f}" height="{44 * s:.1f}" rx="{8 * s:.1f}" fill="{col}" stroke="{INK}" '
          f'stroke-width="2.2" transform="rotate(-35 {x0 + 100 * s:.1f} {y0 + 110 * s:.1f})" data-cell="0"/>')
    return b


def hands(n, s=0.62, gap=14, per=None, nums=None, fs=26):
    """n open hands in a row (each = 5 fingers). nums: list of labels under each hand (None = an empty box)."""
    per = per or n
    hw, hh = 118 * s, 146 * s
    extra = (fs * 1.9 + 8) if nums is not None else 0
    b = ""
    for i in range(n):
        x = 4 + (i % per) * (hw + gap)
        y = 4 + (i // per) * (hh + extra + 12)
        b += hand(s, x, y)
        if nums is not None:
            v = nums[i]
            bw = max(hw * 0.78, fs * 1.8)
            if v is None:
                b += f'<rect x="{x + hw / 2 - bw / 2:.1f}" y="{y + hh + 4:.1f}" width="{bw:.1f}" height="{fs * 1.7:.1f}" rx="5" fill="white" stroke="{INK}" stroke-width="2.2"/>'
            else:
                b += T(x + hw / 2, y + hh + 4 + fs * 1.2, v, fs)
    rows = (n + per - 1) // per
    out = svg._svg(round(8 + min(n, per) * (hw + gap) - gap), round(8 + rows * (hh + extra + 12) - 12), b)
    return W(out) if (nums is not None and None in nums) else nc(out)


def thermo_h(t, lo=-10, hi=10, unit=None, w=560, fs=26, label_every=1, name=None):
    """a thermometer lying down (fills a wide cell): bulb on the left, scale in °C left to right, red liquid up to t."""
    n = hi - lo
    unit = unit or (w - 110) / n
    bx, y0, th = 34, 30 + (fs + 8 if name else 0), 26
    X = lambda v: bx + 40 + (v - lo) * unit
    b = ""
    if name:
        b += T(X((lo + hi) / 2), fs, name, fs)
    b += (f'<rect x="{bx}" y="{y0}" width="{X(hi) + 16 - bx:.1f}" height="{th}" rx="{th / 2}" fill="white" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
          f'<circle cx="{bx}" cy="{y0 + th / 2}" r="{th}" fill="{RED}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
          f'<rect x="{bx}" y="{y0 + 7}" width="{X(t) - bx:.1f}" height="{th - 14}" fill="{RED}" data-cell="0"/>')
    for v in range(lo, hi + 1):
        x = X(v)
        big_ = (v - lo) % label_every == 0 or v == 0
        b += f'<line x1="{x:.1f}" y1="{y0 + th}" x2="{x:.1f}" y2="{y0 + th + (14 if big_ else 8)}" stroke="{INK}" stroke-width="{2.2 if big_ else 1.4}"/>'
        if big_:
            b += T(x, y0 + th + 18 + fs, ns(v), fs, "700" if v == 0 else "400")
    b += T(X(hi) + 30, y0 + th + 18 + fs, "°C", fs, anchor="start")
    return nc(svg._svg(round(X(hi) + 30 + fs * 1.6), round(y0 + th + 26 + fs), b))


def dnl2(top, bot, labels, w=560, fs=34, lab_w=None, gap=90):
    """a double number line for ratios: labels = (top name, bottom name) in a left column; top / bot = values at
    equal marks (None = an empty box to write in)."""
    lab_w = lab_w or max(len(labels[0]), len(labels[1])) * fs * 0.56 + 16
    n = len(top)
    x0, x1 = lab_w + 24, w - fs * 0.95 - 10
    yt = fs + 18 if None not in top else round(fs * 1.35 + 18)   # room for a write-in box (14 + 1.35 fs) above the top line
    yb = yt + gap
    b = ""
    for y, name in ((yt, labels[0]), (yb, labels[1])):
        b += f'<line x1="{x0 - 10}" y1="{y}" x2="{x1 + 10}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
        b += T(lab_w, y + fs * 0.36, name, fs, fill=BLU, anchor="end")
    bw, bh = fs * 1.9, fs * 1.35
    for i in range(n):
        x = x0 + (x1 - x0) * i / max(n - 1, 1)
        for y, v, above in ((yt, top[i], True), (yb, bot[i], False)):
            b += f'<line x1="{x:.1f}" y1="{y - 10}" x2="{x:.1f}" y2="{y + 10}" stroke="{INK}" stroke-width="2.5"/>'
            ty = y - 16 if above else y + 16 + fs
            if v is None:
                by = y - 14 - bh if above else y + 14
                b += f'<rect x="{x - bw / 2:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="4" fill="white" stroke="{INK}" stroke-width="2.2"/>'
            else:
                b += T(x, ty, v, fs)
    out = svg._svg(w, round(yb + 20 + fs * 1.4), b)
    return W(out) if (None in top or None in bot) else nc(out)


def segbar(parts, cell=70, fs=34, total=None):
    """one bar split into all the parts of a ratio: parts = [(n, color, label)]; each part of the bar holds its label,
    a brace under each colored group shows how many parts it has; total: a label over the whole bar."""
    n = sum(p[0] for p in parts)
    top = fs + 16 if total else 6
    b, x = "", 6
    if total:
        b += (f'<path d="M6,{top - 4} L6,{top - 12} L{6 + n * cell},{top - 12} L{6 + n * cell},{top - 4}" fill="none" stroke="{INK}" stroke-width="2.4"/>'
              + T(6 + n * cell / 2, top - 18, total, fs))
    for k, col, lab in parts:
        for j in range(k):
            b += f'<rect x="{x}" y="{top}" width="{cell}" height="{cell}" fill="{col}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
            b += T(x + cell / 2, top + cell / 2 + fs * 0.36, lab, fs)
            x += cell
    return nc(svg._svg(12 + n * cell, top + cell + 8, b))
