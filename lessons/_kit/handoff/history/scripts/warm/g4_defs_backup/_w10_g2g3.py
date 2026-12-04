"""Shared drawing helpers for the W10 lessons: G2 Multiplication - equal groups, G2 Use arrays,
G3 Equivalent fraction families. Not a lesson (the leading underscore keeps it from auto-loading)."""
import random
import svg
from defs._g2_mult import _POS, F, RED, BLUE, GRN, YEL, TEAL, ORG

WR = lambda s: s if 'data-write' in s[:120] else s.replace('<svg ', '<svg data-write="1" ', 1)


def plates(counts, r=10, colors=None, S=None, gap=16, shape="plate", per_row=6):
    """plates (or bags/boxes) holding counts[i] counters each (0..6), dice pattern; colors = one colour per plate."""
    S = S or 5 * r + 16
    body = ""
    for g, k in enumerate(counts):
        x0 = 4 + (g % per_row) * (S + gap); y0 = 4 + (g // per_row) * (S + gap)
        c = (colors or [BLUE])[g % len(colors or [BLUE])]
        if shape == "plate":
            body += f'<circle cx="{x0+S/2}" cy="{y0+S/2}" r="{S/2}" fill="#fff8e1" stroke="#222" stroke-width="2"/>'
        else:
            body += f'<rect x="{x0}" y="{y0}" width="{S}" height="{S}" rx="10" fill="#fff8e1" stroke="#222" stroke-width="2"/>'
        for fx, fy in _POS.get(k, []):
            body += f'<circle cx="{x0+fx*S}" cy="{y0+fy*S}" r="{r}" fill="{c}" stroke="#222" stroke-width="1.3"/>'
    n = len(counts); cols = min(n, per_row); rows = (n + per_row - 1) // per_row
    return svg._svg(8 + cols * S + (cols - 1) * gap, 8 + rows * S + (rows - 1) * gap, body)


def bags(counts, r=9, color=RED):
    """bags of apples: a tied bag shape with counts[i] apples (circles) inside."""
    W, H, gap = 74, 86, 18
    body = ""
    for g, k in enumerate(counts):
        x0 = 4 + g * (W + gap)
        body += (f'<path d="M{x0+24},{4} L{x0+50},{4} L{x0+44},{18} Q{x0+W},{30} {x0+W-2},{H-8} Q{x0+W/2},{H+6} {x0+2},{H-8} '
                 f'Q{x0},{30} {x0+30},{18} Z" fill="#e8f2fb" stroke="#222" stroke-width="2"/>'
                 f'<line x1="{x0+28}" y1="{17}" x2="{x0+46}" y2="{17}" stroke="{ORG}" stroke-width="4"/>')
        for fx, fy in _POS[k]:
            body += f'<circle cx="{x0+8+fx*(W-16)}" cy="{26+fy*(H-36)}" r="{r}" fill="{color}" stroke="#222" stroke-width="1.3"/>'
    n = len(counts)
    return svg._svg(8 + n * W + (n - 1) * gap, H + 8, body)


def rings(n, S=86, gap=18, per_row=6):
    """n empty circles to draw counters in (a picture students write into)."""
    body = ""
    for g in range(n):
        x0 = 4 + (g % per_row) * (S + gap); y0 = 4 + (g // per_row) * (S + gap)
        body += f'<circle cx="{x0+S/2}" cy="{y0+S/2}" r="{S/2}" fill="white" stroke="#222" stroke-width="2.4"/>'
    cols = min(n, per_row); rows = (n + per_row - 1) // per_row
    return WR(svg._svg(8 + cols * S + (cols - 1) * gap, 8 + rows * S + (rows - 1) * gap, body))


def match(left, right, lw=150, gap=90, rh=None, fs=22):
    """two columns to join with a line: left = short labels, right = small svgs. A dot beside each."""
    import re
    dims = [(float(re.search(r'width="([\d.]+)"', s).group(1)), float(re.search(r'height="([\d.]+)"', s).group(1))) for s in right]
    rw = max(w for w, _ in dims)
    rh = rh or max(max(h for _, h in dims), 62) + 14
    body = ""
    for i, t in enumerate(left):
        y = 4 + i * rh
        lines_ = t.split("|")
        body += f'<rect x="4" y="{y+(rh-14-62)/2+3}" width="{lw}" height="62" rx="8" fill="#dbeafb" stroke="#222" stroke-width="2"/>'
        for j, ln in enumerate(lines_):
            ty = y + (rh - 14) / 2 + 3 + (j - (len(lines_) - 1) / 2) * (fs+3) + fs*0.35
            body += f'<text x="{4+lw/2}" y="{ty}" {F} font-size="{fs}" text-anchor="middle">{ln}</text>'
        body += f'<circle cx="{lw+18}" cy="{y+(rh-14)/2+3}" r="6" fill="#222"/>'
    for i, s in enumerate(right):
        w, h = dims[i]; y = 4 + i * rh
        x = lw + gap + 30
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
        vb = re.search(r'viewBox="([^"]+)"', s).group(1)
        body += f'<circle cx="{x-14}" cy="{y+(rh-14)/2+3}" r="6" fill="#222"/>'
        body += f'<rect x="{x-4}" y="{y}" width="{rw+8}" height="{rh-14+6}" rx="8" fill="white" stroke="#222" stroke-width="1.6"/>'
        body += f'<svg x="{x}" y="{y+3+(rh-14-h)/2}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'
    return WR(svg._svg(lw + gap + 40 + rw, 8 + len(left) * rh - 8, body))


def arr(rows, cols, r=12, gap=32, color=RED, lines=None, hollow=False, counts=None):
    """array of counters. lines='rows' or 'cols' draws a line through each row/column (reading the array).
    hollow=True leaves the middle empty (not an array). counts = counters in each row (unequal rows)."""
    body = ""
    counts = counts or [cols] * rows
    mx = max(counts)
    for i in range(rows):
        for j in range(counts[i]):
            if hollow and 0 < i < rows - 1 and 0 < j < counts[i] - 1:
                continue
            body += f'<circle cx="{8+r+j*gap}" cy="{8+r+i*gap}" r="{r}" fill="{color}" stroke="#222" stroke-width="1.4"/>'
    W, H = 16 + 2 * r + (mx - 1) * gap, 16 + 2 * r + (rows - 1) * gap
    if lines == "rows":
        for i in range(rows):
            y = 8 + r + i * gap
            body += f'<line x1="2" y1="{y}" x2="{W-2}" y2="{y}" stroke="#222" stroke-width="2.4"/>'
    if lines == "cols":
        for j in range(mx):
            x = 8 + r + j * gap
            body += f'<line x1="{x}" y1="2" x2="{x}" y2="{H-2}" stroke="#222" stroke-width="2.4"/>'
    return svg._svg(W, H, body)


def scatter(n, r=12, w=300, h=110, seed=3, color=RED):
    """n loose counters, not in an array."""
    rnd = random.Random(seed)
    pts = []
    while len(pts) < n:
        x, y = rnd.uniform(r + 6, w - r - 6), rnd.uniform(r + 6, h - r - 6)
        if all((x - a) ** 2 + (y - b) ** 2 > (2.6 * r) ** 2 for a, b in pts):
            pts.append((x, y))
    body = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}" stroke="#222" stroke-width="1.4"/>' for x, y in pts)
    return svg._svg(w, h, body)


def card_row(texts, fs=21, h=46, pad=18, gap=14, fill="#dbeafb"):
    """text cards in a row (e.g. 5 × 3)."""
    body, x = "", 3
    for t in texts:
        w = len(t) * fs * 0.52 + 2 * pad
        body += (f'<rect x="{x}" y="3" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="#222" stroke-width="2"/>'
                 f'<text x="{x+w/2}" y="{3+h/2+7}" {F} font-size="{fs}" text-anchor="middle">{t}</text>')
        x += w + gap
    return svg._svg(x - gap + 3, h + 6, body)


def part_split(d, k, split, s=2, w=380, h=56, fill="#9ecbe8"):
    """one bar in d parts, the first k shaded; only the parts listed in `split` are cut (dashed) into s pieces.
    Shows a WRONG split (not every part split)."""
    body, x0, cw = "", 6, w / d
    for i in range(d):
        x = x0 + i * cw
        body += f'<rect x="{x:.1f}" y="6" width="{cw:.1f}" height="{h}" fill="{fill if i < k else "white"}" stroke="#222" stroke-width="2.5"/>'
        if i in split:
            for j in range(1, s):
                xx = x + j * cw / s
                body += f'<line x1="{xx:.1f}" y1="6" x2="{xx:.1f}" y2="{6+h}" stroke="#222" stroke-width="1.8" stroke-dasharray="5 4"/>'
    return svg._svg(w + 12, h + 12, body)


def family_bars(d, k, splits, w=360, h=46, gap=12, fill="#9ecbe8"):
    """the same bar several times: first in d parts (k shaded), then once for each s in `splits`,
    with every part cut by dashed lines into s smaller parts. Reads as a fraction family."""
    body, x0, cw = "", 6, w / d
    for r, s in enumerate([1] + list(splits)):
        y = 6 + r * (h + gap)
        for i in range(d):
            x = x0 + i * cw
            body += f'<rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{h}" fill="{fill if i < k else "white"}" stroke="#222" stroke-width="2.5"/>'
            for j in range(1, s):
                xx = x + j * cw / s
                body += f'<line x1="{xx:.1f}" y1="{y}" x2="{xx:.1f}" y2="{y+h}" stroke="#222" stroke-width="1.8" stroke-dasharray="5 4"/>'
    n = 1 + len(splits)
    return svg._svg(w + 12, 12 + n * h + (n - 1) * gap, body)
