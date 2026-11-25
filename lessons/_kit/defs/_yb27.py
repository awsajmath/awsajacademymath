"""Shared helpers for year batch yb27 (G3 W09: subtract two 4-digit numbers with no exchange, efficient subtraction).
Not a lesson (the leading underscore keeps it from auto-loading).
- pvsub(): a Th | H | T | O chart with ONLY the greater number as place value counters; the counters taken away are
  crossed out (WRM: "build only the greater number, then cross out").
- cmpbars(): two bars to compare (a longer and a shorter amount) with the difference marked "?".
- towers(): pairs of cube towers side by side (constant difference: 6 - 4, 5 - 3, 4 - 2).
- nline(): an open number line with labeled points and jumps; jump labels or points can be write-in boxes.
- adjust(): two small column grids side by side (the original subtraction and the adjusted one).
Every picture uses svg._svg (width, height, viewBox)."""
import svg
from defs._yb24 import pvc, colm, HEAD, INK, F  # noqa: F401
from defs._g3_place_value import fmt
from defs._yb18 import nc

GREEN = "#2e8b3a"
SUBT = lambda a, b: {"k": "column", "a": fmt(a), "b": fmt(b), "op": "-", "mode": "steps"}
PVT = lambda n: {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": fmt(n)}
NLT = lambda lo, hi, step, jumps: {"k": "numberline", "from": lo, "to": hi, "step": step, "labels": "ends", "jumps": jumps}
CMPT = lambda l1, v1, l2, v2: {"k": "barmodel", "mode": "compare", "bars": [{"label": l1, "value": v1}, {"label": l2, "value": v2}], "diff": "?"}


def _d4(n):
    s = str(n).rjust(4, "0")
    return tuple(int(c) for c in s)


def pvsub(a, b, cw=118, r=12):
    """only the greater number a as counters; b's counters crossed out in each place."""
    import re
    s = pvc([_d4(a)], cross={0: _d4(b)}, cw=cw, r=r, labels=[""])
    w, h = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s).groups()
    w2 = float(w) - 33
    s = s.replace(f'viewBox="0 0 {w} {h}"', f'viewBox="33 0 {w2:g} {h}"', 1)
    return re.sub(r'width="[\d.]+"', f'width="{w2:g}"', s, count=1)


def cmpbars(l1, v1, l2, v2, W=560, h=54, fs=22, ask="?"):
    """two bars from the same start: l1 (v1, longer) on top, l2 (v2) below, a bracket with `ask` for the difference."""
    lx = 110
    sc = (W - lx - 20) / max(v1, v2)
    w1, w2 = v1 * sc, v2 * sc
    b = ""
    for i, (lab, v, w, col) in enumerate(((l1, v1, w1, "#cfe3f6"), (l2, v2, w2, "#fde7b0"))):
        y = 8 + i * (h + 26)
        b += (f'<text x="{lx-10}" y="{y+h/2+8}" {F} font-size="{fs}" font-weight="700" text-anchor="end">{lab}</text>'
              f'<rect x="{lx}" y="{y}" width="{w:.1f}" height="{h}" fill="{col}" stroke="{INK}" stroke-width="2.2"/>'
              f'<text x="{lx+w/2:.1f}" y="{y+h/2+8}" {F} font-size="{fs+2}" text-anchor="middle">{fmt(v)}</text>')
    y2 = 8 + h + 26
    x1, x2 = lx + w2, lx + w1
    b += (f'<rect x="{x1:.1f}" y="{y2}" width="{x2-x1:.1f}" height="{h}" fill="white" stroke="{INK}" stroke-width="2" stroke-dasharray="7,5"/>'
          f'<text x="{(x1+x2)/2:.1f}" y="{y2+h/2+9}" {F} font-size="{fs+4}" font-weight="700" text-anchor="middle">{ask}</text>')
    return svg._svg(W, y2 + h + 8, b)


def towers(pairs, s=26, gap=60):
    """cube towers in pairs: pairs = [(6, 4), (5, 3), ...]; red tower then blue tower, sitting on one base line."""
    top = max(max(p) for p in pairs)
    H = top * s + 12
    x, b = 8, ""
    for a, c in pairs:
        for k, (n, col) in enumerate(((a, "#d64545"), (c, "#3f6fd1"))):
            for j in range(n):
                b += f'<rect x="{x}" y="{H-6-(j+1)*s}" width="{s}" height="{s}" fill="{col}" stroke="{INK}" stroke-width="1.6"/>'
            x += s + 8
        x += gap
    return nc(svg._svg(x - gap + 6, H, b))


def nline(points, jumps, W=620, fs=22, boxes=(), jboxes=(), labels=None):
    """open number line: points (values, spaced by value), jumps between neighbours with labels (jumps list).
    boxes: point indexes drawn as write-in boxes; jboxes: jump indexes whose label is a write-in box."""
    L, R = 70, W - 70
    lo, hi = min(points), max(points)
    X = lambda v: L + (v - lo) / (hi - lo) * (R - L)
    y = 78
    b = f'<line x1="{L-26}" y1="{y}" x2="{R+26}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for k, v in enumerate(points):
        x = X(v)
        b += f'<line x1="{x:.1f}" y1="{y-14}" x2="{x:.1f}" y2="{y+14}" stroke="{INK}" stroke-width="3"/>'
        if k in boxes:
            b += f'<rect x="{x-48:.1f}" y="{y+22}" width="96" height="42" rx="5" fill="white" stroke="#333" stroke-width="2.2"/>'
        else:
            t = labels[k] if labels else fmt(v)
            b += f'<text x="{x:.1f}" y="{y+46}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{t}</text>'
    for i, ((p, q), t) in enumerate(zip(zip(points, points[1:]), jumps)):
        x1, x2 = X(p), X(q)
        b += f'<path d="M{x1:.1f},{y-6} Q{(x1+x2)/2:.1f},{y-66} {x2:.1f},{y-6}" fill="none" stroke="{GREEN}" stroke-width="3"/>'
        if i in jboxes:
            b += f'<rect x="{(x1+x2)/2-34:.1f}" y="{y-74}" width="68" height="38" rx="5" fill="white" stroke="#333" stroke-width="2.2"/>'
        elif t:
            b += f'<text x="{(x1+x2)/2:.1f}" y="{y-44}" {F} font-size="{fs}" font-weight="700" fill="{GREEN}" text-anchor="middle">{t}</text>'
    s = svg._svg(W, y + 72, b)
    return s.replace("<svg ", '<svg data-write="1" ', 1) if (boxes or jboxes) else s


def cstack(*svgs, gap=14):
    """pictures one under another, each centered (a chart on top, its column method below)."""
    import re
    dims = [(float(re.search(r'width="([\d.]+)"', s).group(1)), float(re.search(r'height="([\d.]+)"', s).group(1))) for s in svgs]
    W = max(w for w, h in dims)
    parts, y = "", 0
    for s, (w, h) in zip(svgs, dims):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
        vb = re.search(r'viewBox="([^"]+)"', s).group(1)
        parts += f'<svg x="{(W-w)/2:.1f}" y="{y}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'
        y += h + gap
    out = svg._svg(W, y - gap, parts)
    return out.replace("<svg ", '<svg data-write="1" ', 1) if any("data-write" in s[:200] for s in svgs) else out
