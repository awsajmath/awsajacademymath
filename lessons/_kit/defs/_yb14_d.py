"""Edge drawings for G1 Count edges on 3D shapes (WRM Y2 Autumn Block 3 Step 9).
Builds on defs/_g1_shapes.solid(): the same solid, with its edges marked on top
(one edge traced, all edges traced, edges colored by group: top / bottom / sides, numbered stickers,
vertex rings or face crosses). Hidden edges stay dashed in every mode, so every edge can be seen and counted."""
import math
import re
import svg
from defs._g1_shapes import solid, _poly, _proj, VIEW, SOLID_COL, _F, INK

RED = "#d62828"
BLUE = "#1f5fbf"
GREEN = "#1d8a3a"
STICK = "#ffd23f"
PALE = "#e4ecf4"   # light solid so colored edges stand out


def _geom(kind, size, yaw=None, pitch=None, pad=14):
    """screen points, edges [(a, b, visible, group)] exactly as solid() lays them out."""
    yaw = VIEW[kind][0] if yaw is None else yaw
    pitch = VIEW[kind][1] if pitch is None else pitch
    V, F = _poly(kind)
    cen = [sum(v[i] for v in V) / len(V) for i in range(3)]
    P = [_proj(v, yaw, pitch) for v in V]
    xs, ys = [p[0] for p in P], [p[1] for p in P]
    k = size / max(max(xs) - min(xs), max(ys) - min(ys))
    S = [(pad + (p[0] - min(xs)) * k, pad + (max(ys) - p[1]) * k) for p in P]
    pc = _proj(cen, yaw, pitch)
    vis = []
    for f in F:
        a, b, c = (P[i] for i in f[:3])
        u = [b[i] - a[i] for i in range(3)]; w = [c[i] - a[i] for i in range(3)]
        n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]
        fc = [sum(P[i][j] for i in f) / len(f) for j in range(3)]
        if sum(n[j] * (fc[j] - pc[j]) for j in range(3)) < 0:
            n = [-q for q in n]
        nl = math.sqrt(sum(q * q for q in n)) or 1
        vis.append(n[2] / nl > 1e-6)
    E = {}
    for fi, f in enumerate(F):
        for i in range(len(f)):
            E.setdefault(tuple(sorted((f[i], f[(i + 1) % len(f)]))), []).append(fi)
    edges = []
    for (a, b), fs in E.items():
        ya, yb = V[a][1], V[b][1]
        if kind == "prism":
            za, zb = V[a][2], V[b][2]
            g = 0 if za > 0 and zb > 0 else 1 if za < 0 and zb < 0 else 2
        elif kind in ("pyramid", "tetra"):
            g = 1 if ya < 0 and yb < 0 else 2
        else:
            g = 0 if ya > 0 and yb > 0 else 1 if ya < 0 and yb < 0 else 2
        edges.append((a, b, any(vis[fi] for fi in fs), g))
    edges.sort(key=lambda e: (e[3], not e[2], -(S[e[0]][0] + S[e[1]][0])))
    return S, edges, F, vis


def _faces_of(F, a, b):
    return [fi for fi, f in enumerate(F) if a in f and b in f and abs(f.index(a) - f.index(b)) in (1, len(f) - 1)]


def _line(p, q, col, vis, w=6):
    d = "" if vis else ' stroke-dasharray="9 7"'
    return (f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{col}" '
            f'stroke-width="{w if vis else w - 2}" stroke-linecap="round"{d}/>')


def _sticker(x, y, n, faint=False):
    op = ' opacity="0.8"' if faint else ""
    t = (f'<text x="{x:.1f}" y="{y+6:.1f}" {_F} font-size="17" font-weight="700" text-anchor="middle">{n}</text>'
         if n else "")
    return f'<g{op}><circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="{STICK}" stroke="{INK}" stroke-width="2"/>{t}</g>'


def _add(s, extra, write=False):
    s = s.replace("</svg>", extra + "</svg>")
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


def edged(kind, size=150, color="blue", mode="all", which=None, nums=True, write=False):
    """a solid with its edges marked.
    mode: 'all' (every edge traced red, hidden ones dashed), 'one' (one front edge traced red),
          'groups' (top red, bottom blue, sides green; pyramid: bottom blue, slant green),
          'stickers' (a yellow sticker on every edge, numbered if nums), 'vertices' (red rings), 'faces' (red X on faces you see)."""
    if kind in ("cylinder", "cone", "sphere"):
        return _curved_edges(kind, size, color, mode, write)
    col = PALE if color == "pale" else color
    base = solid(kind, size, col)
    S, edges, F, vis = _geom(kind, size)
    out = ""
    if mode == "all":
        for a, b, v, g in edges:
            out += _line(S[a], S[b], RED, v)
    elif mode == "one":
        both = [e for e in edges if sum(vis[fi] for fi in _faces_of(F, e[0], e[1])) == 2]
        cand = [e for e in both if e[3] == 2] or both or [e for e in edges if e[2]]
        a, b, v, g = cand[0] if which is None else cand[which]
        out += _line(S[a], S[b], RED, True, 8)
    elif mode == "groups":
        cols = {0: RED, 1: BLUE, 2: GREEN}
        for a, b, v, g in edges:
            out += _line(S[a], S[b], cols[g], v)
    elif mode == "stickers":
        n = 0
        for a, b, v, g in edges:
            n += 1
            mx, my = (S[a][0] + S[b][0]) / 2, (S[a][1] + S[b][1]) / 2
            out += _sticker(mx, my, n if nums else "", not v)
    elif mode == "vertices":
        for x, y in S:
            out += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="none" stroke="{RED}" stroke-width="4"/>'
    elif mode == "faces":
        for fi, f in enumerate(F):
            if vis[fi]:
                cx = sum(S[j][0] for j in f) / len(f); cy = sum(S[j][1] for j in f) / len(f)
                h = 11
                out += (f'<path d="M{cx-h:.1f},{cy-h:.1f} L{cx+h:.1f},{cy+h:.1f} M{cx+h:.1f},{cy-h:.1f} L{cx-h:.1f},{cy+h:.1f}" '
                        f'stroke="{RED}" stroke-width="5" stroke-linecap="round"/>')
    return _add(base, out, write)


def _curved_edges(kind, size, color, mode, write, pad=14):
    """cylinder: 2 curved edges (top and bottom circles); cone: 1 curved edge; sphere: none."""
    base = solid(kind, size, color)
    out = ""
    if mode in ("all", "groups") and kind != "sphere":
        if kind == "cylinder":
            rx = size * 0.36; ry = rx * 0.34; hgt = size * 0.82
            cx = pad + rx; top = pad + ry; bot = top + hgt
            out += f'<ellipse cx="{cx:.1f}" cy="{top:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="none" stroke="{RED}" stroke-width="6"/>'
            ys = [bot]
        else:
            rx = size * 0.42; ry = rx * 0.32; hgt = size * 0.85
            cx = pad + rx; ys = [pad + hgt]
        for y in ys:
            out += (f'<path d="M{cx-rx:.1f},{y:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {cx+rx:.1f},{y:.1f}" fill="none" stroke="{RED}" stroke-width="6"/>'
                    f'<path d="M{cx-rx:.1f},{y:.1f} A{rx:.1f},{ry:.1f} 0 0 1 {cx+rx:.1f},{y:.1f}" fill="none" stroke="{RED}" '
                    f'stroke-width="4" stroke-dasharray="9 7"/>')
    return _add(base, out, write)


def key3(labels=("top", "bottom", "sides"), cols=(RED, BLUE, GREEN), box=True):
    """a color key: a colored line, a word and a box for the count, one row each, then a total row."""
    body, y = "", 8
    for lab, c in zip(labels, cols):
        body += (f'<line x1="8" y1="{y+24}" x2="58" y2="{y+24}" stroke="{c}" stroke-width="7" stroke-linecap="round"/>'
                 f'<text x="70" y="{y+33}" {_F} font-size="26">{lab}</text>')
        if box:
            body += f'<rect x="190" y="{y}" width="84" height="50" rx="6" fill="white" stroke="{INK}" stroke-width="2.6"/>'
        y += 62
    if box:
        body += (f'<text x="178" y="{y+33}" {_F} font-size="26" font-weight="700" text-anchor="end">total</text>'
                 f'<rect x="190" y="{y}" width="84" height="50" rx="6" fill="white" stroke="{INK}" stroke-width="3.2"/>')
        y += 62
    s = svg._svg(284, y + 2, body)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if box else s


def row_pics(parts, gap=36, letters=True, box=False, labels=None):
    """several finished svgs in one row on a shared baseline, each with a letter (and a box under it)."""
    dims = [(float(re.search(r'width="([\d.]+)"', p).group(1)), float(re.search(r'height="([\d.]+)"', p).group(1))) for p in parts]
    Hm = max(h for _, h in dims)
    cw = max(w for w, _ in dims)
    lab = 34 if letters else 0
    bx = 60 if box else 0
    x, body = gap / 2, ""
    for i, (p, (w, h)) in enumerate(zip(parts, dims)):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', p)
        body += f'<svg x="{x+(cw-w)/2:.1f}" y="{lab+Hm-h:.1f}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>'
        if letters:
            body += f'<text x="{x+cw/2:.1f}" y="26" {_F} font-size="25" font-weight="700" text-anchor="middle">{chr(65+i)}</text>'
        if box:
            body += f'<rect x="{x+cw/2-24:.1f}" y="{lab+Hm+10:.1f}" width="48" height="46" rx="5" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        if labels:
            body += f'<text x="{x+cw/2:.1f}" y="{lab+Hm+bx+28:.1f}" {_F} font-size="23" text-anchor="middle">{labels[i]}</text>'
        x += cw + gap
    s = svg._svg(round(x - gap / 2), round(lab + Hm + bx + (30 if labels else 0) + 6), body)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if box else s
