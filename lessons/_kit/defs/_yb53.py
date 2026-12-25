"""Shared helpers for year batch yb53 (G2 W23: solve problems with time, horizontal and vertical; G3 W23: convert,
estimate, calculate and solve problems with money (riyals with decimals), triangles; G4 W23: 3D shapes, regular and
irregular polygons, area of compound shapes). Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb19 / yb38 / yb44 / yb48 note, sheet and picture helpers and adds big, plain pictures: a time number
line with jumps, a duration bar, horizontal / vertical line sets, labeled triangles, 3D solids with labels, and
compound rectilinear shapes split into rectangles. Every picture uses svg._svg."""
import math
import svg
from lessons import BOX, SBOX, lines, money_svg  # noqa: F401
from defs._yb19 import (gd, N, attach, finish_warm, guide, big, fr, frs, pick, wq, Wm, calc, TF, choices,  # noqa: F401
                        keep_amounts, W, nc, col_sum, col, F, INK, shop, bar2, vis, cards)
from defs._yb38 import mc, tf_rows, T  # noqa: F401
from defs._yb44 import clk, blank, digital, clocks, tool, show_time  # noqa: F401

RED, BLUE, GRN = "#c0392b", "#1f4e8c", "#2e7d32"
FILL = "#dcebfa"


def jline(points, jumps, w=560, fs=22):
    """a number line for time (or money). points: [(x 0..1, "label")]; "?" = an empty box to write in.
    jumps: [(i, j, "label")] arcs from point i to point j (blue, forward)."""
    y0, L = 110, w - 60
    X = lambda t: 30 + t * L
    b = f'<line x1="10" y1="{y0}" x2="{w-10}" y2="{y0}" stroke="{INK}" stroke-width="3"/>'
    write = False
    for t, lab in points:
        x = X(t)
        b += f'<line x1="{x}" y1="{y0-12}" x2="{x}" y2="{y0+12}" stroke="{INK}" stroke-width="2.6"/>'
        if lab == "?":
            write = True
            b += f'<rect x="{x-46}" y="{y0+18}" width="92" height="52" fill="white" stroke="{INK}" stroke-width="2"/>'
        else:
            b += f'<text x="{x}" y="{y0+40}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{lab}</text>'
    for i, j, lab in jumps:
        x1, x2 = X(points[i][0]), X(points[j][0])
        hgt = min(70, 24 + abs(x2 - x1) * 0.22)
        b += (f'<path d="M{x1},{y0-6} Q{(x1+x2)/2},{y0-6-2*hgt} {x2},{y0-6}" fill="none" stroke="{BLUE}" stroke-width="2.6"/>'
              f'<polygon points="{x2},{y0-4} {x2-7},{y0-16} {x2+3},{y0-17}" fill="{BLUE}"/>')
        if lab == "?":
            write = True
            b += f'<rect x="{(x1+x2)/2-34}" y="{y0-hgt-46}" width="68" height="40" fill="white" stroke="{BLUE}" stroke-width="2"/>'
        else:
            b += f'<text x="{(x1+x2)/2}" y="{y0-hgt-12}" {F} font-size="{fs}" font-weight="700" fill="{BLUE}" text-anchor="middle">{lab}</text>'
    out = svg._svg(w, y0 + 78, b)
    return W(out) if write else out


def tbar(parts, whole, w=520, h=70, fs=28, colors=("#d6ecd0", "#fdeebd", "#cfe3f6")):
    """a duration bar model: parts = [(width weight, "label")], whole label above with a brace line. "?" = empty."""
    tot = sum(p for p, _ in parts)
    b = (f'<line x1="6" y1="20" x2="{w+4}" y2="20" stroke="{INK}" stroke-width="2"/>'
         f'<line x1="6" y1="12" x2="6" y2="28" stroke="{INK}" stroke-width="2"/><line x1="{w+4}" y1="12" x2="{w+4}" y2="28" stroke="{INK}" stroke-width="2"/>'
         f'<rect x="{w/2-90}" y="2" width="180" height="34" fill="white"/>'
         f'<text x="{4+w/2}" y="27" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{whole}</text>')
    x, write = 4, False
    for i, (p, lab) in enumerate(parts):
        pw = w * p / tot
        b += f'<rect x="{x:.1f}" y="40" width="{pw:.1f}" height="{h}" fill="{colors[i % 3]}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
        if lab == "?":
            write = True
            b += f'<text x="{x+pw/2:.1f}" y="{40+h/2+fs*0.36}" {F} font-size="{fs+6}" font-weight="700" text-anchor="middle">?</text>'
        else:
            ls = lab.split("|")
            for k, t in enumerate(ls):
                b += f'<text x="{x+pw/2:.1f}" y="{40+h/2+fs*0.36+(k-(len(ls)-1)/2)*(fs+2):.1f}" {F} font-size="{fs}" text-anchor="middle">{t}</text>'
        x += pw
    return svg._svg(w + 8, h + 48, b)


def ccards(items, fs=24, h=64, gap=16, fill="#efe6fa", maxw=170):
    """word cards in a row (each sized to its text; 2 lines if it has a '|')."""
    b, x = "", 4
    for t in items:
        ls = t.split("|")
        cw = min(maxw, max(len(s) for s in ls) * fs * 0.56 + 24)
        b += f'<rect x="{x}" y="4" width="{cw:.0f}" height="{h}" rx="6" fill="{fill}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
        for k, s in enumerate(ls):
            y = 4 + h / 2 + fs * 0.36 + (k - (len(ls) - 1) / 2) * (fs + 2)
            b += f'<text x="{x+cw/2:.0f}" y="{y:.0f}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{s}</text>'
        x += cw + gap
    return nc(svg._svg(x - gap + 4, h + 8, b))


def gm(notes=(), coins=()):
    """Grade 3 money picture: plain QR notes and coins labeled as riyal decimals (0.25)."""
    return money_svg(notes=list(notes), coins=list(coins), grade="Grade 3")


def tri(pts, s=60, fs=26, labels=None, ticks=None, right=None, fill=FILL, write=False, angles=None, dash=(), marks=()):
    """a triangle (or any polygon) from unit points (y down). labels per side (None = none), placed outside each side;
    tick marks = equal-side marks per side; right = index of a right-angle vertex; dash = dashed red lines ((x1, y1), (x2, y2))
    in unit points (split lines, cut-outs); marks = [(x, y, "A")] region letters."""
    n = len(pts)
    P = [(x * s, y * s) for x, y in pts]
    area2 = sum(P[k][0] * P[(k + 1) % n][1] - P[(k + 1) % n][0] * P[k][1] for k in range(n))
    sg = 1 if area2 > 0 else -1
    labs = []
    xs, ys = [p[0] for p in P], [p[1] for p in P]
    for i in range(n):
        if not (labels and labels[i]): continue
        (x1, y1), (x2, y2) = P[i], P[(i + 1) % n]
        dx, dy = x2 - x1, y2 - y1
        d = math.hypot(dx, dy) or 1
        vx, vy = dy / d * sg, -dx / d * sg            # outward normal
        hw = len(str(labels[i])) * fs * 0.29
        off = fs * 0.75 + abs(vx) * hw
        lx, ly = (x1 + x2) / 2 + vx * off, (y1 + y2) / 2 + vy * off
        # picture fixes (G4): two labels in a notch used to sit on top of each other ("3 m" over "4 m"). Only a label
        # that touches an earlier one moves: it slides along its own side (never past its ends) until it is clear;
        # if the side is too short, it goes just inside the shape, beside the same side.
        def _clear(x, y, h=hw):
            return not any(abs(a[0] - x) < a[3] + h + fs * 0.5 and abs(a[1] - y) < fs * 1.15 for a in labs)
        if not _clear(lx, ly):
            ux, uy = dx / d, dy / d
            hit = None
            for k in range(1, 14):
                st = k * fs * 0.3
                if st > d / 2: break
                hit = next(((lx + ux * sd * st, ly + uy * sd * st) for sd in (1, -1)
                            if _clear(lx + ux * sd * st, ly + uy * sd * st)), None)
                if hit: break
            if not hit:
                ix, iy = (x1 + x2) / 2 - vx * off, (y1 + y2) / 2 - vy * off
                if _clear(ix, iy): hit = (ix, iy)
            if hit: lx, ly = hit
        labs.append((lx, ly, str(labels[i]), hw))
        xs += [lx - hw - 4, lx + hw + 4]
        ys += [ly - fs * 0.7, ly + fs * 0.7]
    pad = 10
    minx, miny = min(xs) - pad, min(ys) - pad
    Wd, Hd = max(xs) + pad - minx, max(ys) + pad - miny
    P = [(x - minx, y - miny) for x, y in P]
    b = (f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in P)}" fill="{fill}" stroke="{INK}" '
         f'stroke-width="4" stroke-linejoin="round" data-cell="0"/>')
    for i in range(n):
        if ticks and ticks[i]:
            (x1, y1), (x2, y2) = P[i], P[(i + 1) % n]
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            dx, dy = x2 - x1, y2 - y1
            d = math.hypot(dx, dy)
            nx, ny = -dy / d, dx / d
            for k in range(ticks[i]):
                o = (k - (ticks[i] - 1) / 2) * 8
                tx, ty = mx + dx / d * o, my + dy / d * o
                b += f'<line x1="{tx-nx*9:.1f}" y1="{ty-ny*9:.1f}" x2="{tx+nx*9:.1f}" y2="{ty+ny*9:.1f}" stroke="{INK}" stroke-width="3"/>'
    for lx, ly, t, _hw in labs:
        b += f'<text x="{lx-minx:.1f}" y="{ly-miny+fs*0.36:.1f}" {F} font-size="{fs}" font-weight="700" fill="{RED if t == "?" else INK}" text-anchor="middle">{t}</text>'
    if right is not None:
        c, a, d_ = P[right], P[right - 1], P[(right + 1) % n]
        q = 16
        u = ((a[0] - c[0]), (a[1] - c[1])); v = ((d_[0] - c[0]), (d_[1] - c[1]))
        lu, lv = math.hypot(*u), math.hypot(*v)
        u = (u[0] / lu * q, u[1] / lu * q); v = (v[0] / lv * q, v[1] / lv * q)
        b += (f'<path d="M{c[0]+u[0]:.1f},{c[1]+u[1]:.1f} L{c[0]+u[0]+v[0]:.1f},{c[1]+u[1]+v[1]:.1f} L{c[0]+v[0]:.1f},{c[1]+v[1]:.1f}" '
              f'fill="none" stroke="{INK}" stroke-width="2.4"/>')
    for (x1, y1), (x2, y2) in dash:
        b += (f'<line x1="{x1*s-minx:.1f}" y1="{y1*s-miny:.1f}" x2="{x2*s-minx:.1f}" y2="{y2*s-miny:.1f}" stroke="{RED}" '
              f'stroke-width="3.4" stroke-dasharray="10 7"/>')
    for x, y, t in marks:
        b += f'<text x="{x*s-minx:.1f}" y="{y*s-miny+fs*0.4:.1f}" {F} font-size="{fs+6}" font-weight="700" fill="{BLUE}" text-anchor="middle">{t}</text>'
    out = svg._svg(round(Wd), round(Hd), b)
    return W(out) if write else out


def row(pics, gap=40, letters=True, fs=28):
    """pictures side by side, bottoms lined up, a letter (A, B, C) under each."""
    import re
    dims = lambda s: [float(v) for v in re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', s).groups()]
    inner = lambda s: re.sub(r'^<svg[^>]*>|</svg>$', '', s.strip())
    H = max(dims(p)[1] for p in pics)
    b, x = "", 4
    for i, p in enumerate(pics):
        w, h = dims(p)
        b += f'<g transform="translate({x:.1f},{H-h:.1f})">{inner(p)}</g>'
        if letters:
            b += f'<text x="{x+w/2:.1f}" y="{H+fs+6:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{chr(65+i)}</text>'
        x += w + gap
    return nc(svg._svg(x - gap + 4, H + (fs + 14 if letters else 4), b))


def dotgrid(cols=8, rows=5, cell=44, r=4):
    """dotty paper to draw shapes on (write-in)."""
    b = "".join(f'<circle cx="{14+i*cell}" cy="{14+j*cell}" r="{r}" fill="#555"/>' for i in range(cols) for j in range(rows))
    return W(svg._svg(28 + (cols - 1) * cell, 28 + (rows - 1) * cell, b))


def lineset(kinds, box=120, fs=30, gap=26, col=INK, per=None, letters=True):
    """lines in rows, each in its own space with a letter under it. kinds: 'h' horizontal, 'v' vertical,
    'hs' short horizontal, 'vs' short vertical, 's' slanted up, 'd' slanted down, 'c' curved. per = lines per row."""
    per = per or len(kinds)
    lh = fs + 14 if letters else 0
    b = ""
    for i, k in enumerate(kinds):
        x0 = 4 + (i % per) * (box + gap)
        y0 = 4 + (i // per) * (box + lh + gap / 2)
        cx, cy, r = x0 + box / 2, y0 + box / 2, box * 0.42
        seg = dict(h=(cx - r, cy, cx + r, cy), v=(cx, cy - r, cx, cy + r), hs=(cx - r * 0.45, cy, cx + r * 0.45, cy),
                   vs=(cx, cy - r * 0.45, cx, cy + r * 0.45), s=(cx - r * 0.8, cy + r * 0.6, cx + r * 0.8, cy - r * 0.6),
                   d=(cx - r * 0.5, cy - r * 0.85, cx + r * 0.5, cy + r * 0.85)).get(k)
        if seg:
            b += f'<line x1="{seg[0]:.1f}" y1="{seg[1]:.1f}" x2="{seg[2]:.1f}" y2="{seg[3]:.1f}" stroke="{col}" stroke-width="8" stroke-linecap="round"/>'
        else:
            b += f'<path d="M{cx-r:.1f},{cy+r*0.3:.1f} Q{cx:.1f},{cy-r*1.2:.1f} {cx+r:.1f},{cy+r*0.3:.1f}" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round"/>'
        if letters:
            b += f'<text x="{cx:.1f}" y="{y0+box+fs+4:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{chr(65+i)}</text>'
    rows = (len(kinds) + per - 1) // per
    return nc(svg._svg(8 + min(per, len(kinds)) * (box + gap) - gap, 8 + rows * (box + lh) + (rows - 1) * gap / 2, b))


def grid(cols=10, rows=5, cell=36):
    """square grid paper to draw on (write-in)."""
    b = "".join(f'<line x1="{6+i*cell}" y1="6" x2="{6+i*cell}" y2="{6+rows*cell}" stroke="#9aa8b6" stroke-width="1.4"/>' for i in range(cols + 1))
    b += "".join(f'<line x1="6" y1="{6+j*cell}" x2="{6+cols*cell}" y2="{6+j*cell}" stroke="#9aa8b6" stroke-width="1.4"/>' for j in range(rows + 1))
    return W(svg._svg(12 + cols * cell, 12 + rows * cell, b))


def letters(txt, fs=72, gap=46):
    """big capital letters in a row (to find straight lines in them)."""
    b = "".join(f'<text x="{10+i*(fs*0.7+gap)+fs*0.35:.0f}" y="{fs+4}" font-family="Arial, sans-serif" font-size="{fs}" font-weight="700" '
                f'text-anchor="middle">{c}</text>' for i, c in enumerate(txt))
    return nc(svg._svg(20 + len(txt) * (fs * 0.7 + gap) - gap, fs + 20, b))


def rline(lo, hi, t, lab, mid=None, w=460, fs=34, blank=False):
    """a rounding number line from lo to hi (labels), the halfway point (mid label, dashed check) and a red arrow at
    t (0..1) with its amount above. blank=True leaves an empty box over the arrow instead (write the amount)."""
    y0, x0, L = 130, 66, w - 132
    X = lambda u: x0 + u * L
    b = (f'<line x1="{x0-20}" y1="{y0}" x2="{x0+L+20}" y2="{y0}" stroke="{INK}" stroke-width="3"/>'
         + "".join(f'<line x1="{X(i/10):.1f}" y1="{y0-(14 if i in (0, 10) else 8)}" x2="{X(i/10):.1f}" y2="{y0+(14 if i in (0, 10) else 8)}" '
                   f'stroke="{INK}" stroke-width="{3 if i in (0, 10) else 1.6}"/>' for i in range(11))
         + f'<text x="{X(0)}" y="{y0+44}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{lo}</text>'
         + f'<text x="{X(1)}" y="{y0+44}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{hi}</text>')
    if mid:
        b += (f'<line x1="{X(.5)}" y1="{y0-22}" x2="{X(.5)}" y2="{y0+22}" stroke="{GRN}" stroke-width="3" stroke-dasharray="6 4"/>'
              f'<text x="{X(.5)}" y="{y0+44}" {F} font-size="{fs-4}" fill="{GRN}" font-weight="700" text-anchor="middle">{mid}</text>')
    xa = X(t)
    b += f'<polygon points="{xa},{y0-6} {xa-11},{y0-30} {xa+11},{y0-30}" fill="{RED}"/><line x1="{xa}" y1="{y0-30}" x2="{xa}" y2="{y0-52}" stroke="{RED}" stroke-width="4"/>'
    if blank:
        b += f'<rect x="{xa-55}" y="{y0-112}" width="110" height="52" fill="white" stroke="{RED}" stroke-width="2.4"/>'
    else:
        b += f'<text x="{xa}" y="{y0-62}" {F} font-size="{fs}" font-weight="700" fill="{RED}" text-anchor="middle">{lab}</text>'
    out = svg._svg(w, y0 + 56, b)
    return W(out) if blank else out
