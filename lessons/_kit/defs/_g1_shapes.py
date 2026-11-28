"""Shared drawings for the G1 shape lessons (WRM Y2 Autumn Block 3, Steps 3 to 8).
Big flat 2D shapes (with vertex rings, symmetry lines, dots), squared and dotty drawing grids, sorting hoops,
and clean 3D solids (cube, cuboid, pyramids, prism drawn from real 3D points with the visible faces shaded;
cylinder, cone and sphere drawn by hand). No gradients or ids, so a picture can appear many times on one page."""
import math
import svg
from lessons import BOX, SBOX
from defs.g1_count_sides_on_2d_shapes import (reg, turn, star, FILLS, ORANGE, _F,  # noqa: F401  (re-exported)
                                              SQUARE, TRI, PENT, HEX, OCT, RECT, THIN, L_SHAPE, ARROW, SCALENE, TRI_R,
                                              HOUSE, C_HEX, NOTCH8, CHEVRON, BOW, PLUS, KIM5, PENT_IRR)

RED = "#d62828"
INK = "#222"
GRIDC = "#aab6c2"
GAP = '<span style="display:inline-block;min-width:30mm;border-bottom:1.5px solid #222"></span>'
GAPS = '<span style="display:inline-block;min-width:16mm;border-bottom:1.5px solid #222"></span>'

# extra outlines
RIGHT_TRI = [(0, 0), (0, 2), (2, 2)]
ISO = [(1, 0), (2, 2.2), (0, 2.2)]
TALL_RECT = [(0, 0), (1.2, 0), (1.2, 2.2), (0, 2.2)]
KITE = [(1, 0), (1.8, 0.9), (1, 2.6), (0.2, 0.9)]
DIAMOND = [(1, 0), (2, 1.3), (1, 2.6), (0, 1.3)]
TRAP = [(0.6, 0), (2.0, 0), (2.6, 1.4), (0, 1.4)]
PARA = [(0.6, 0), (2.6, 0), (2.0, 1.2), (0, 1.2)]
ARROW7 = [(0, 0.7), (1.6, 0.7), (1.6, 0), (2.8, 1.2), (1.6, 2.4), (1.6, 1.7), (0, 1.7)]   # 7 vertices
HOUSE_R = [(0, 0), (1.6, 0), (2.6, 0.8), (1.6, 1.6), (0, 1.6)]                            # points right
CROSS = [(1, 0), (2, 0), (2, 1), (3, 1), (3, 2), (2, 2), (2, 3), (1, 3), (1, 2), (0, 2), (0, 1), (1, 1)]
T_SHAPE = [(0, 0), (3, 0), (3, 1), (2, 1), (2, 3), (1, 3), (1, 1), (0, 1)]
SAM4 = [(1.1, 0), (2.2, 2.4), (1.1, 1.85), (0, 2.4)]                                       # 'triangle' with 4 sides
SLIM_TRI = [(0, 2), (2.6, 0), (2.2, 2)]
PENT_FAT = [(1.3, 0), (2.6, 0.9), (2.1, 2.2), (0.5, 2.2), (0, 0.9)]


def _w(s):
    return s.replace('<svg ', '<svg data-write="1" ', 1)


def _pp(P):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in P)


def _bounds(p):
    if p == "circle":
        return -1, -1, 1, 1
    if p == "oval":
        return -1.5, -1, 1.5, 1
    if p == "semi":
        return -1, -1, 1, 0
    xs, ys = [q[0] for q in p], [q[1] for q in p]
    return min(xs), min(ys), max(xs), max(ys)


def _item(it):
    if isinstance(it, dict):
        return it
    if isinstance(it, tuple):
        return dict(p=it[0], fill=it[1])
    return dict(p=it)


def _body(it, ox, oy, size, sw=4, vext=None):
    """draw one shape (polygon or circle / oval / semicircle) fitted in a size box at (ox, oy).
    item keys: p, fill, rings (True or 'num'), vline (x in shape units), dots [(x, y, color)], dash (outline only)."""
    it = _item(it)
    p = it["p"]
    x0, y0, x1, y1 = _bounds(p)
    w, h = x1 - x0, y1 - y0
    k = size / max(w, h)
    ox += (size - w * k) / 2
    oy += (size - h * k) / 2
    T = lambda x, y: (ox + (x - x0) * k, oy + (y - y0) * k)
    fill = FILLS.get(it.get("fill", "blue"), it.get("fill", "blue"))
    st = f'stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"'
    if p == "circle":
        cx, cy = T(0, 0)
        b = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{k:.1f}" fill="{fill}" {st}/>'
    elif p == "oval":
        cx, cy = T(0, 0)
        b = f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{1.5*k:.1f}" ry="{k:.1f}" fill="{fill}" {st}/>'
    elif p == "semi":
        (ax, ay), (bx, by) = T(-1, 0), T(1, 0)
        b = f'<path d="M{ax:.1f},{ay:.1f} A{k:.1f},{k:.1f} 0 0 1 {bx:.1f},{by:.1f} Z" fill="{fill}" {st}/>'
    else:
        P = [T(x, y) for x, y in p]
        b = f'<polygon points="{_pp(P)}" fill="{fill}" {st}/>'
        if it.get("rings"):
            cx = sum(q[0] for q in P) / len(P); cy = sum(q[1] for q in P) / len(P)
            R = it["rings"]
            for i, (x, y) in enumerate(P, 1):
                if isinstance(R, (list, tuple)) and i - 1 not in R:
                    continue
                b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="none" stroke="{RED}" stroke-width="3.5"/>'
                if R == "num":
                    dx, dy = x - cx, y - cy
                    L = math.hypot(dx, dy) or 1
                    b += (f'<text x="{x+dx/L*30:.1f}" y="{y+dy/L*30+8:.1f}" {_F} font-size="23" font-weight="700" '
                          f'fill="{RED}" text-anchor="middle">{i}</text>')
        if it.get("mo"):   # Mo's method: an orange dot on each vertex
            for x, y in P:
                b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{ORANGE}" stroke="{INK}" stroke-width="1.5"/>'
    for (dx, dy, col) in it.get("dots", ()):
        x, y = T(dx, dy)
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{max(8, k*0.13):.1f}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
    if it.get("vline") is not None:
        vx = it["vline"]
        x, ya = T(vx, y0)
        _, yb = T(vx, y1)
        e = 0.14 * (yb - ya) + 8
        if vext is not None:                   # the caller's room above/below the size box (pics: 6 px, not past the cell)
            e = min(e, (size - (yb - ya)) / 2 + vext)
        b += (f'<line x1="{x:.1f}" y1="{ya-e:.1f}" x2="{x:.1f}" y2="{yb+e:.1f}" stroke="{RED}" stroke-width="4.5" '
              f'stroke-dasharray="11 8" stroke-linecap="round"/>')
    return b


def pic(it, size=180, fill=None, write=True, pad=None, **kw):
    """one big shape. it = points (or 'circle' / 'oval' / 'semi') or an item dict."""
    it = dict(_item(it))
    if fill:
        it["fill"] = fill
    it.update(kw)
    x0, y0, x1, y1 = _bounds(it["p"])
    w, h = x1 - x0, y1 - y0
    k = size / max(w, h)
    pd = pad if pad is not None else (44 if it.get("rings") == "num" else 30 if it.get("vline") is not None else 18)
    if it.get("vline") is not None:            # room for the fold line past the shape (0.14 h + 8, see _body)
        pd = max(pd, 0.14 * h * k + 12)
    W, H = w * k + 2 * pd, h * k + 2 * pd
    s = svg._svg(round(W), round(H), _body(it, pd - (size - w * k) / 2, pd - (size - h * k) / 2, size))
    return _w(s) if write else s


def pics(items, size=120, per=4, letters=True, box=None, gap=34, sw=3.8, write=True):
    """shapes in a grid, each with a letter. box: None, 'under' (box under the shape) or 'side' (letter + box)."""
    items = [_item(i) for i in items]
    lab = 32 if (letters and box != "side") else 0
    bx = 52 if box else (34 if box is None and letters == "under" else 0)
    cw, ch = size + gap, size + lab + bx + 18
    rows = (len(items) + per - 1) // per
    body = ""
    for n, it in enumerate(items):
        c, r = n % per, n // per
        x0, y0 = c * cw + gap / 2, r * ch + 8
        body += _body(it, x0, y0 + lab, size, sw, vext=6)
        if letters and box != "side":
            body += f'<text x="{x0+size/2:.1f}" y="{y0+24:.1f}" {_F} font-size="25" font-weight="700" text-anchor="middle">{chr(65+n)}</text>'
        if box == "under":
            body += f'<rect x="{x0+size/2-22:.1f}" y="{y0+lab+size+12:.1f}" width="44" height="44" rx="5" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        elif box == "side":
            body += (f'<text x="{x0+size/2-14:.1f}" y="{y0+size+46:.1f}" {_F} font-size="28" font-weight="700" text-anchor="end">{chr(65+n)}</text>'
                     f'<rect x="{x0+size/2-4:.1f}" y="{y0+size+14:.1f}" width="42" height="42" rx="5" fill="white" stroke="{INK}" stroke-width="2.4"/>')
    s = svg._svg(round(min(per, len(items)) * cw), round(rows * ch + 8), body)
    return _w(s) if write and box else s


# ---------------------------------------------------------------- drawing grids
def paper(cols=10, rows=7, cell=30, kind="square", draw=(), start=None, vline=None, write=True, minh=None):
    """squared (kind='square') or dotty (kind='dot') paper to draw on.
    draw: list of dicts in grid units: dict(p=[(gx, gy), ...], fill='blue', closed=True, wobble=False, dash=False)
          or dict(blob=(gx, gy, r)) for a paint splat. start = (gx, gy) green start dot. vline = gx of a red dashed line."""
    m = 12
    X = lambda g: m + g * cell
    body = ""
    if kind == "square":
        for i in range(cols + 1):
            body += f'<line x1="{X(i)}" y1="{m}" x2="{X(i)}" y2="{X(rows) - m + m}" stroke="{GRIDC}" stroke-width="1.4"/>'.replace(
                f'y2="{X(rows) - m + m}"', f'y2="{m + rows*cell}"')
        for j in range(rows + 1):
            body += f'<line x1="{m}" y1="{X(j)}" x2="{m + cols*cell}" y2="{X(j)}" stroke="{GRIDC}" stroke-width="1.4"/>'
    else:
        for i in range(cols + 1):
            for j in range(rows + 1):
                body += f'<circle cx="{X(i)}" cy="{X(j)}" r="3.4" fill="#56616c"/>'
    for d in draw:
        if "blob" in d:
            gx, gy, r = d["blob"]
            cx, cy, R = X(gx), X(gy), r * cell
            for a in range(0, 360, 45):
                bx, by = cx + 0.62 * R * math.cos(math.radians(a)), cy + 0.62 * R * math.sin(math.radians(a))
                body += f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{0.45*R:.1f}" fill="#2fa84f"/>'
            body += f'<circle cx="{cx}" cy="{cy}" r="{0.75*R:.1f}" fill="#2fa84f"/>'
            continue
        P = [(X(x), X(y)) for x, y in d["p"]]
        fill = FILLS.get(d.get("fill", "blue"), d.get("fill", "blue")) if d.get("closed", True) else "none"
        dash = ' stroke-dasharray="9 7"' if d.get("dash") else ""
        if d.get("wobble"):
            path = f"M{P[0][0]:.1f},{P[0][1]:.1f} "
            Q = P + [P[0]]
            for (ax, ay), (bx, by) in zip(Q, Q[1:]):
                mx, my = (ax + bx) / 2, (ay + by) / 2
                L = math.hypot(bx - ax, by - ay) or 1
                nx, ny = -(by - ay) / L, (bx - ax) / L
                path += f"Q{mx+nx*cell*0.55:.1f},{my+ny*cell*0.55:.1f} {bx:.1f},{by:.1f} "
            body += f'<path d="{path}Z" fill="{fill}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
        elif d.get("closed", True):
            body += f'<polygon points="{_pp(P)}" fill="{fill}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"{dash}/>'
        else:
            body += f'<polyline points="{_pp(P)}" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"{dash}/>'
    if vline is not None:
        body += (f'<line x1="{X(vline)}" y1="{m-6}" x2="{X(vline)}" y2="{m+rows*cell+6}" stroke="{RED}" stroke-width="4.5" '
                 f'stroke-dasharray="11 8" stroke-linecap="round"/>')
    if start:
        body += f'<circle cx="{X(start[0])}" cy="{X(start[1])}" r="8" fill="#2a9d3a" stroke="{INK}" stroke-width="2"/>'
    s = svg._svg(cols * cell + 2 * m, rows * cell + 2 * m, body)
    if minh:   # keep the grid big on the sheet (min-height beats the sheet's picture cap)
        s = s.replace('<svg ', f'<svg style="min-height:{minh}mm" ', 1)
    return _w(s) if write else s


# ---------------------------------------------------------------- sorting hoops
def hoops(labels, groups=None, w=260, h=200, gap=28, size=58, per=2, write=None):
    """two (or more) labeled sorting hoops. labels: text or None (a blank label to write on).
    groups: one list of shape items per hoop (or None for empty hoops to write or draw in)."""
    pad, top = 8, 26
    body = ""
    for n, lab in enumerate(labels):
        cx = pad + w / 2 + n * (w + gap)
        cy = top + h / 2 + 6
        body += f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{w/2:.1f}" ry="{h/2:.1f}" fill="white" stroke="{INK}" stroke-width="3"/>'
        tw = max(110, 15 * len(lab or "") + 30)
        body += f'<rect x="{cx-tw/2:.1f}" y="{top-18:.1f}" width="{tw}" height="40" rx="10" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        if lab:
            body += f'<text x="{cx:.1f}" y="{top+10:.1f}" {_F} font-size="23" font-weight="700" text-anchor="middle">{lab}</text>'
        if groups and groups[n]:
            g = [_item(i) for i in groups[n]]
            rows = (len(g) + per - 1) // per
            cs = size + 16
            for i, it in enumerate(g):
                c, r = i % per, i // per
                inrow = min(per, len(g) - r * per)
                gx = cx - inrow * cs / 2 + c * cs + 8
                gy = cy - rows * cs / 2 + r * cs + 20
                body += _body(it, gx, gy, size, 3)
    W = pad * 2 + len(labels) * w + (len(labels) - 1) * gap
    s = svg._svg(round(W), round(top + h + 16), body)
    if write is None:
        write = not groups or any(l is None for l in labels)
    return _w(s) if write else s


def letters_in_hoops():
    return '<p class="frame" style="font-size:12pt">Write the letters in the hoops.</p>'


# ---------------------------------------------------------------- 3D solids
SOLID_COL = dict(blue="#4f97dd", green="#5cb85c", yellow="#f2c418", purple="#9473d0", orange="#f28c28",
                 pink="#e8609a", red="#dd4b45", teal="#2bb3a6")


def _mix(c, t, to=(255, 255, 255)):
    r, g, b = int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16)
    return "#%02x%02x%02x" % tuple(round(a + (z - a) * t) for a, z in zip((r, g, b), to))


def _shade(c, f):
    """f in 0..1: 0 dark side, 1 lit top."""
    return _mix(c, 0.32 - 0.32 * f, (0, 0, 0)) if f < 0.5 else _mix(c, (f - 0.5) * 1.0)


def _poly(kind):
    if kind in ("cube", "cuboid", "tall"):
        sx, sy, sz = dict(cube=(1, 1, 1), cuboid=(1.7, 0.8, 0.95), tall=(0.75, 1.6, 0.75))[kind]
        V = [(x * sx, y * sy, z * sz) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
        idx = lambda x, y, z: (x > 0) * 4 + (y > 0) * 2 + (z > 0)
        F = []
        for ax in range(3):
            for sgn in (-1, 1):
                f = [v for v in range(8) if (V[v][ax] > 0) == (sgn > 0)]
                # order the 4 corners round the face
                c = [sum(V[v][i] for v in f) / 4 for i in range(3)]
                o = [i for i in range(3) if i != ax]
                f.sort(key=lambda v: math.atan2(V[v][o[1]] - c[o[1]], V[v][o[0]] - c[o[0]]))
                F.append(f)
        return V, F
    if kind == "pyramid":
        V = [(-1, -1, -1), (1, -1, -1), (1, -1, 1), (-1, -1, 1), (0, 1.05, 0)]
        return V, [[0, 1, 2, 3], [0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]]
    if kind == "tetra":
        V = [(-1.05, -0.9, 0.6), (1.05, -0.9, 0.6), (0, -0.9, -1.2), (0, 1.0, 0)]
        return V, [[0, 1, 2], [0, 1, 3], [1, 2, 3], [2, 0, 3]]
    if kind == "prism":   # triangular prism lying down, triangle at the front
        t = [(-1, -0.8), (1, -0.8), (0, 0.85)]
        V = [(x, y, 1.25) for x, y in t] + [(x, y, -1.25) for x, y in t]
        return V, [[0, 1, 2], [3, 4, 5], [0, 1, 4, 3], [1, 2, 5, 4], [2, 0, 3, 5]]
    raise ValueError(kind)


def _proj(v, yaw, pitch):
    a, b = math.radians(yaw), math.radians(pitch)
    x, y, z = v
    x1 = x * math.cos(a) + z * math.sin(a)
    z1 = -x * math.sin(a) + z * math.cos(a)
    y2 = y * math.cos(b) - z1 * math.sin(b)
    z2 = y * math.sin(b) + z1 * math.cos(b)
    return x1, y2, z2


VIEW = dict(cube=(-32, 22), cuboid=(-28, 22), tall=(-32, 18), pyramid=(-22, 16), tetra=(-35, 18), prism=(-40, 30))


def solid(kind, size=150, color="blue", nums=False, hidden=True, write=False, yaw=None, pitch=None, pad=14):
    """a clean 3D solid. kind: cube, cuboid, tall (upright cuboid), pyramid (square based), tetra (triangular based),
    prism (triangular), cylinder, cone, sphere. Visible faces shaded by the light; hidden edges dashed.
    nums=True numbers the faces you can see."""
    base = SOLID_COL.get(color, color)
    if kind in ("cylinder", "cone", "sphere"):
        return _curved(kind, size, base, write, pad)
    yaw = VIEW[kind][0] if yaw is None else yaw
    pitch = VIEW[kind][1] if pitch is None else pitch
    V, F = _poly(kind)
    cen = [sum(v[i] for v in V) / len(V) for i in range(3)]
    P = [_proj(v, yaw, pitch) for v in V]
    xs, ys = [p[0] for p in P], [p[1] for p in P]
    k = size / max(max(xs) - min(xs), max(ys) - min(ys))
    S = [(pad + (p[0] - min(xs)) * k, pad + (max(ys) - p[1]) * k) for p in P]
    L = (-0.35, 0.8, 0.5)
    Ln = math.sqrt(sum(c * c for c in L)); L = [c / Ln for c in L]
    vis, light = [], []
    for f in F:
        a, b, c = (P[i] for i in f[:3])
        u = [b[i] - a[i] for i in range(3)]; w = [c[i] - a[i] for i in range(3)]
        n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]
        # outward: compare with the face centre minus the solid centre (projected)
        fc = [sum(P[i][j] for i in f) / len(f) for j in range(3)]
        pc = _proj(cen, yaw, pitch)
        if sum(n[j] * (fc[j] - pc[j]) for j in range(3)) < 0:
            n = [-q for q in n]
        nl = math.sqrt(sum(q * q for q in n)) or 1
        n = [q / nl for q in n]
        vis.append(n[2] > 1e-6)
        light.append(max(0.0, sum(n[j] * L[j] for j in range(3))))
    body, hid = "", ""
    if hidden:
        edges = {}
        for fi, f in enumerate(F):
            for i in range(len(f)):
                e = tuple(sorted((f[i], f[(i + 1) % len(f)])))
                edges.setdefault(e, []).append(fi)
        for (a, b), fs in edges.items():
            if not any(vis[fi] for fi in fs):
                hid += (f'<line x1="{S[a][0]:.1f}" y1="{S[a][1]:.1f}" x2="{S[b][0]:.1f}" y2="{S[b][1]:.1f}" '
                        f'stroke="#1d2a36" stroke-opacity="0.55" stroke-width="2.4" stroke-dasharray="7 6"/>')
    order = sorted([i for i in range(len(F)) if vis[i]], key=lambda i: light[i])
    tones = {1: [0.85], 2: [0.35, 0.85], 3: [0.22, 0.55, 0.9]}.get(len(order)) or [0.2 + 0.7 * j / (len(order) - 1) for j in range(len(order))]
    num = 0
    for i, t in zip(order, tones):
        f = F[i]
        body += f'<polygon points="{_pp([S[j] for j in f])}" fill="{_shade(base, t)}" stroke="{INK}" stroke-width="3.2" stroke-linejoin="round"/>'
    if nums:
        for i in sorted([i for i in range(len(F)) if vis[i]], key=lambda i: (sum(S[j][1] for j in F[i]), sum(S[j][0] for j in F[i]))):
            num += 1
            cx = sum(S[j][0] for j in F[i]) / len(F[i]); cy = sum(S[j][1] for j in F[i]) / len(F[i])
            body += (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="15" fill="white" stroke="{INK}" stroke-width="2"/>'
                     f'<text x="{cx:.1f}" y="{cy+7:.1f}" {_F} font-size="20" font-weight="700" text-anchor="middle">{num}</text>')
    body += hid
    W = (max(xs) - min(xs)) * k + 2 * pad
    H = (max(ys) - min(ys)) * k + 2 * pad
    s = svg._svg(round(W), round(H), body)
    return _w(s) if write else s


def _curved(kind, size, base, write, pad):
    st = f'stroke="{INK}" stroke-width="3.2" stroke-linejoin="round"'
    dash = 'stroke="#7d8790" stroke-width="2.4" stroke-dasharray="7 6" fill="none"'
    body = ""
    if kind == "sphere":
        r = size / 2
        cx = cy = pad + r
        body += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{base}" {st}/>'
        body += f'<path d="M{cx-r*0.93:.1f},{cy+r*0.2:.1f} A{r:.1f},{r:.1f} 0 0 0 {cx+r*0.2:.1f},{cy+r*0.95:.1f} A{r*1.1:.1f},{r*1.1:.1f} 0 0 1 {cx-r*0.93:.1f},{cy+r*0.2:.1f} Z" fill="{_shade(base, 0.05)}" opacity="0.6"/>'
        body += f'<ellipse cx="{cx-r*0.35:.1f}" cy="{cy-r*0.38:.1f}" rx="{r*0.28:.1f}" ry="{r*0.2:.1f}" fill="{_mix(base, 0.6)}" transform="rotate(-35 {cx-r*0.35:.1f} {cy-r*0.38:.1f})"/>'
        body += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" {st}/>'
        W = H = size + 2 * pad
    elif kind == "cylinder":
        rx = size * 0.36; ry = rx * 0.34; hgt = size * 0.82
        cx = pad + rx; top = pad + ry; bot = top + hgt
        body += f'<path d="M{cx-rx:.1f},{bot:.1f} A{rx:.1f},{ry:.1f} 0 0 1 {cx+rx:.1f},{bot:.1f}" {dash}/>'
        body += (f'<path d="M{cx-rx:.1f},{top:.1f} L{cx-rx:.1f},{bot:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {cx+rx:.1f},{bot:.1f} '
                 f'L{cx+rx:.1f},{top:.1f} Z" fill="{base}"/>')
        body += (f'<path d="M{cx+rx*0.45:.1f},{top+ry*0.9:.1f} L{cx+rx*0.45:.1f},{bot+ry*0.9:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {cx+rx:.1f},{bot:.1f} '
                 f'L{cx+rx:.1f},{top:.1f} Z" fill="{_shade(base, 0.08)}" opacity="0.75"/>')
        body += f'<rect x="{cx-rx*0.7:.1f}" y="{top+ry:.1f}" width="{rx*0.22:.1f}" height="{hgt-ry*0.4:.1f}" fill="{_mix(base, 0.35)}"/>'
        body += (f'<path d="M{cx-rx:.1f},{top:.1f} L{cx-rx:.1f},{bot:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {cx+rx:.1f},{bot:.1f} '
                 f'L{cx+rx:.1f},{top:.1f}" fill="none" {st}/>')
        body += f'<ellipse cx="{cx:.1f}" cy="{top:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{_mix(base, 0.45)}" {st}/>'
        W, H = 2 * rx + 2 * pad, hgt + 2 * ry + 2 * pad
    else:   # cone
        rx = size * 0.42; ry = rx * 0.32; hgt = size * 0.85
        cx = pad + rx; apex = pad; bot = pad + hgt
        body += f'<path d="M{cx-rx:.1f},{bot:.1f} A{rx:.1f},{ry:.1f} 0 0 1 {cx+rx:.1f},{bot:.1f}" {dash}/>'
        body += f'<path d="M{cx:.1f},{apex:.1f} L{cx-rx:.1f},{bot:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {cx+rx:.1f},{bot:.1f} Z" fill="{base}"/>'
        body += f'<path d="M{cx:.1f},{apex:.1f} L{cx+rx*0.35:.1f},{bot+ry*0.94:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {cx+rx:.1f},{bot:.1f} Z" fill="{_shade(base, 0.08)}" opacity="0.75"/>'
        body += f'<path d="M{cx:.1f},{apex+6:.1f} L{cx-rx*0.62:.1f},{bot+ry*0.6:.1f} L{cx-rx*0.42:.1f},{bot+ry*0.8:.1f} Z" fill="{_mix(base, 0.35)}"/>'
        body += f'<path d="M{cx:.1f},{apex:.1f} L{cx-rx:.1f},{bot:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {cx+rx:.1f},{bot:.1f} Z" fill="none" {st}/>'
        W, H = 2 * rx + 2 * pad, hgt + ry + 2 * pad
    s = svg._svg(round(W), round(H), body)
    return _w(s) if write else s


def solids(kinds, size=110, colors=None, letters=True, box=None, gap=36, write=None, label_text=None):
    """several solids in a row on a shared baseline, each with a letter (and optional box under it)."""
    import re
    colors = colors or ["blue", "orange", "green", "purple", "yellow", "pink"]
    parts = [solid(k, size, colors[i % len(colors)]) for i, k in enumerate(kinds)]
    dims = [(float(re.search(r'width="([\d.]+)"', p).group(1)), float(re.search(r'height="([\d.]+)"', p).group(1))) for p in parts]
    Hm = max(h for _, h in dims)
    lab = 34 if letters else 0
    bx = 58 if box else 0
    x, body = gap / 2, ""
    cw = max(w for w, _ in dims)
    for i, (p, (w, h)) in enumerate(zip(parts, dims)):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', p)
        ox = x + (cw - w) / 2
        body += f'<svg x="{ox:.1f}" y="{lab + Hm - h:.1f}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>'
        if letters:
            body += f'<text x="{x+cw/2:.1f}" y="26" {_F} font-size="25" font-weight="700" text-anchor="middle">{chr(65+i)}</text>'
        if box:
            body += f'<rect x="{x+cw/2-22:.1f}" y="{lab+Hm+10:.1f}" width="44" height="44" rx="5" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        if label_text:
            body += f'<text x="{x+cw/2:.1f}" y="{lab+Hm+bx+28:.1f}" {_F} font-size="23" text-anchor="middle">{label_text[i]}</text>'
        x += cw + gap
    s = svg._svg(round(x - gap / 2), round(lab + Hm + bx + (30 if label_text else 0) + 6), body)
    if write is None:
        write = bool(box)
    return _w(s) if write else s


def net_cube(cell=56, color="blue", nums=True, kind="cube"):
    """the net of a cube (cross) or a cuboid (long rectangles), faces numbered 1 to 6."""
    base = SOLID_COL.get(color, color)
    if kind == "cube":
        R = [(1, 0, 1, 1), (0, 1, 1, 1), (1, 1, 1, 1), (2, 1, 1, 1), (3, 1, 1, 1), (1, 2, 1, 1)]
    else:   # cuboid: 4 long faces in a column-like strip + 2 small ends
        R = [(0.6, 0, 1.6, 0.8), (0, 0.8, 0.6, 1.0), (0.6, 0.8, 1.6, 1.0), (2.2, 0.8, 0.6, 1.0), (0.6, 1.8, 1.6, 0.8), (0.6, 2.6, 1.6, 1.0)]
    m = 6
    body = ""
    for i, (x, y, w, h) in enumerate(R, 1):
        X, Y, Wd, Ht = m + x * cell, m + y * cell, w * cell, h * cell
        body += f'<rect x="{X:.1f}" y="{Y:.1f}" width="{Wd:.1f}" height="{Ht:.1f}" fill="{_mix(base, 0.45)}" stroke="{INK}" stroke-width="3"/>'
        if nums:
            body += f'<text x="{X+Wd/2:.1f}" y="{Y+Ht/2+9:.1f}" {_F} font-size="26" font-weight="700" text-anchor="middle">{i}</text>'
    W = max(x + w for x, y, w, h in R) * cell + 2 * m
    H = max(y + h for x, y, w, h in R) * cell + 2 * m
    return svg._svg(round(W), round(H), body)


def net_pyramid(cell=60, color="orange", nums=True):
    """net of a square-based pyramid: a square with a triangle on each side."""
    base = SOLID_COL.get(color, color)
    m = 6
    c = cell
    o = m + c                     # square from (o, o) to (o + c, o + c)
    sq = [(o, o), (o + c, o), (o + c, o + c), (o, o + c)]
    tris = [[(o, o), (o + c, o), (o + c / 2, o - c * 0.95)], [(o + c, o), (o + c, o + c), (o + c + c * 0.95, o + c / 2)],
            [(o + c, o + c), (o, o + c), (o + c / 2, o + c + c * 0.95)], [(o, o + c), (o, o), (o - c * 0.95, o + c / 2)]]
    body = f'<polygon points="{_pp(sq)}" fill="{_mix(base, 0.25)}" stroke="{INK}" stroke-width="3"/>'
    for t in tris:
        body += f'<polygon points="{_pp(t)}" fill="{_mix(base, 0.5)}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    if nums:
        cs = [((o + c / 2), (o + c / 2))] + [(sum(p[0] for p in t) / 3, sum(p[1] for p in t) / 3) for t in tris]
        for i, (x, y) in enumerate(cs, 1):
            body += f'<text x="{x:.1f}" y="{y+9:.1f}" {_F} font-size="24" font-weight="700" text-anchor="middle">{i}</text>'
    return svg._svg(round(2 * o + c), round(2 * o + c), body)


def speech(name, text, w=300):
    """a speech bubble in the house style (wraps on |)."""
    return svg.speech(name, text, w)


def frame(s):
    return f'<p class="frame">{s}</p>'
