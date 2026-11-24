"""Shared drawings for the G1 week 14 3D shape lessons (WRM Y2 Autumn Block 3, Steps 9 to 11):
count edges, count vertices, sort 3D shapes.
poly(): any prism or pyramid (n-sided) drawn from real 3D points like defs/_g1_shapes.solid (visible faces shaded,
hidden edges dashed), with optional marks: edges in color groups, vertex rings (hidden ones dashed), face crosses,
lettered pointers. row(): several solids (any kind) on one baseline with letters. hoops3d(): sorting hoops holding solids."""
import math
import re
import svg
from defs._g1_shapes import (solid, SOLID_COL, _shade, _pp, _proj, _poly, VIEW, _w, INK, RED, _F)

BLUE = "#1f5fbf"
GREEN = "#1d8a3a"


def _shape(kind):
    """V, F, yaw, pitch for a kind: the _g1_shapes kinds plus 'prism5', 'prism6', 'pyr5', 'pyr6'."""
    if kind in VIEW:
        V, F = _poly(kind)
        return V, F, VIEW[kind][0], VIEW[kind][1]
    if kind.startswith("prism"):           # upright prism: n-gon top and bottom
        n = int(kind[5:])
        b = [(math.cos(2 * math.pi * i / n + math.pi / 2 / n * (n % 2 == 0) - math.pi / 2), math.sin(2 * math.pi * i / n + math.pi / 2 / n * (n % 2 == 0) - math.pi / 2)) for i in range(n)]
        V = [(x, -1.15, z) for x, z in b] + [(x, 1.15, z) for x, z in b]
        F = [list(range(n)), list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)]
        return V, F, -14, 24
    if kind.startswith("pyr"):              # n-gon base, apex on top
        n = int(kind[3:])
        b = [(math.cos(2 * math.pi * i / n + 0.35), math.sin(2 * math.pi * i / n + 0.35)) for i in range(n)]
        V = [(1.15 * x, -0.9, 1.15 * z) for x, z in b] + [(0, 1.1, 0)]
        F = [list(range(n))] + [[i, (i + 1) % n, n] for i in range(n)]
        return V, F, -20, 18
    raise ValueError(kind)


def poly(kind, size=150, color="blue", mark=None, pad=16, write=False, ptr=None, extra=None):
    """a clean prism or pyramid. mark: None | 'edges' (every visible edge thick red) | 'groups' (edges colored by
    top / bottom / going up) | 'vertices' (a red ring on every vertex, hidden ones dashed) | 'faces' (a red X on each
    visible face) | 'vis_vertices' (rings only on the vertices you can see).
    ptr: letters pointing at parts, e.g. {'A': ('v', 0), 'B': ('e', (0, 1)), 'C': ('f', 2)}."""
    if kind in ("cylinder", "cone", "sphere"):
        return solid(kind, size, color, write=write, pad=pad)
    base = SOLID_COL.get(color, color)
    V, F, yaw, pitch = _shape(kind)
    cen = [sum(v[i] for v in V) / len(V) for i in range(3)]
    P = [_proj(v, yaw, pitch) for v in V]
    xs, ys = [p[0] for p in P], [p[1] for p in P]
    k = size / max(max(xs) - min(xs), max(ys) - min(ys))
    extra = (34 if ptr else 0) if extra is None else extra
    S = [(pad + extra + (p[0] - min(xs)) * k, pad + extra + (max(ys) - p[1]) * k) for p in P]
    L = (-0.35, 0.8, 0.5)
    Ln = math.sqrt(sum(c * c for c in L)); L = [c / Ln for c in L]
    pc = _proj(cen, yaw, pitch)
    vis, light = [], []
    for f in F:
        a, b, c = (P[i] for i in f[:3])
        u = [b[i] - a[i] for i in range(3)]; w = [c[i] - a[i] for i in range(3)]
        n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]
        fc = [sum(P[i][j] for i in f) / len(f) for j in range(3)]
        if sum(n[j] * (fc[j] - pc[j]) for j in range(3)) < 0:
            n = [-q for q in n]
        nl = math.sqrt(sum(q * q for q in n)) or 1
        n = [q / nl for q in n]
        vis.append(n[2] > 1e-6)
        light.append(max(0.0, sum(n[j] * L[j] for j in range(3))))
    edges = {}
    for fi, f in enumerate(F):
        for i in range(len(f)):
            e = tuple(sorted((f[i], f[(i + 1) % len(f)])))
            edges.setdefault(e, []).append(fi)
    vis_v = set(v for (a, b), fs in edges.items() if any(vis[fi] for fi in fs) for v in (a, b))
    body, top = "", ""
    order = sorted([i for i in range(len(F)) if vis[i]], key=lambda i: light[i])
    tones = {1: [0.85], 2: [0.35, 0.85], 3: [0.22, 0.55, 0.9]}.get(len(order)) or [0.2 + 0.7 * j / (len(order) - 1) for j in range(len(order))]
    for i, t in zip(order, tones):
        body += f'<polygon points="{_pp([S[j] for j in F[i]])}" fill="{_shade(base, t)}" stroke="{INK}" stroke-width="3.2" stroke-linejoin="round"/>'
    ymid = sum(v[1] for v in V) / len(V)
    for (a, b), fs in edges.items():
        hidden = not any(vis[fi] for fi in fs)
        line = lambda col, sw, dash="": (f'<line x1="{S[a][0]:.1f}" y1="{S[a][1]:.1f}" x2="{S[b][0]:.1f}" y2="{S[b][1]:.1f}" '
                                         f'stroke="{col}" stroke-width="{sw}" stroke-linecap="round"{dash}/>')
        if mark == "groups":
            ya, yb = V[a][1], V[b][1]
            col = RED if (ya > ymid and yb > ymid) else BLUE if (ya < ymid and yb < ymid) else GREEN
            top += line(col, 6 if not hidden else 4.5, ' stroke-dasharray="9 7"' if hidden else "")
        elif mark == "edges":
            top += line(RED, 7 if not hidden else 4.5, ' stroke-dasharray="9 7"' if hidden else "")
        elif hidden:
            top += line("#1d2a36", 2.4, ' stroke-dasharray="7 6" stroke-opacity="0.55"')
    if mark in ("vertices", "vis_vertices"):
        for i, (x, y) in enumerate(S):
            if i in vis_v:
                top += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="white" fill-opacity="0.35" stroke="{RED}" stroke-width="4"/>'
            elif mark == "vertices":
                top += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="5 4"/>'
    if mark == "faces":
        for i in order:
            cx = sum(S[j][0] for j in F[i]) / len(F[i]); cy = sum(S[j][1] for j in F[i]) / len(F[i])
            top += (f'<path d="M{cx-12:.1f},{cy-12:.1f} L{cx+12:.1f},{cy+12:.1f} M{cx+12:.1f},{cy-12:.1f} L{cx-12:.1f},{cy+12:.1f}" '
                    f'stroke="{RED}" stroke-width="6" stroke-linecap="round"/>')
    W = (max(xs) - min(xs)) * k + 2 * pad + 2 * extra
    H = (max(ys) - min(ys)) * k + 2 * pad + 2 * extra
    if ptr:
        for lab, (what, which, ox, oy) in ptr.items():
            if what == "v":
                x, y = S[which]
                top += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="{INK}"/>'
            elif what == "e":
                (ax, ay), (bx, by) = S[which[0]], S[which[1]]
                x, y = (ax + bx) / 2, (ay + by) / 2
                top += f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
            else:
                f = F[which]
                x, y = sum(S[j][0] for j in f) / len(f), sum(S[j][1] for j in f) / len(f)
                top += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{INK}"/>'
            lx, ly = min(max(x + ox, 22), W - 22), min(max(y + oy, 22), H - 22)
            top += (f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{lx:.1f}" y2="{ly:.1f}" stroke="{INK}" stroke-width="2.4"/>'
                    f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="19" fill="white" stroke="{INK}" stroke-width="2.4"/>'
                    f'<text x="{lx:.1f}" y="{ly+9:.1f}" {_F} font-size="25" font-weight="700" text-anchor="middle">{lab}</text>')
    s = svg._svg(round(W), round(H), body + top)
    return _w(s) if write else s


def _dims(p):
    return float(re.search(r'width="([\d.]+)"', p).group(1)), float(re.search(r'height="([\d.]+)"', p).group(1))


def _inner(p):
    return re.sub(r'^<svg[^>]*>|</svg>$', '', p)


def row(items, size=110, letters=True, box=False, gap=36, label_text=None, write=None, box_word=None, per=None):
    """several solids on one baseline. items: (kind, color) or (kind, color, mark). Letters A, B, C over them.
    per: wrap into lines of this many (letters run on: A B C / D E F)."""
    if per and len(items) > per:
        lines = [row(items[i:i + per], size, letters, box, gap, write=False) for i in range(0, len(items), per)]
        if letters:   # re-letter the later lines
            for j in range(1, len(lines)):
                for k in range(per):
                    lines[j] = lines[j].replace(f'font-weight="700" text-anchor="middle">{chr(65+k)}</text>',
                                                f'font-weight="700" text-anchor="middle">#{chr(65+j*per+k)}</text>')
                lines[j] = lines[j].replace('>#', '>')
        return vstack(*lines, gap=10, write=bool(write))
    parts = [poly(it[0], size, it[1], it[2] if len(it) > 2 else None) for it in items]
    dims = [_dims(p) for p in parts]
    Hm = max(h for _, h in dims)
    cw = max(w for w, _ in dims)
    lab = 34 if letters else 0
    bx = 58 if box else 0
    x, body = gap / 2, ""
    for i, (p, (w, h)) in enumerate(zip(parts, dims)):
        body += f'<svg x="{x+(cw-w)/2:.1f}" y="{lab+Hm-h:.1f}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{_inner(p)}</svg>'
        if letters:
            body += f'<text x="{x+cw/2:.1f}" y="26" {_F} font-size="26" font-weight="700" text-anchor="middle">{chr(65+i)}</text>'
        if box and box_word:
            body += (f'<rect x="{x+cw/2-84:.1f}" y="{lab+Hm+10:.1f}" width="76" height="48" rx="5" fill="white" stroke="{INK}" stroke-width="2.4"/>'
                     f'<text x="{x+cw/2+6:.1f}" y="{lab+Hm+44:.1f}" {_F} font-size="28" text-anchor="start">{box_word}</text>')
        elif box:
            body += f'<rect x="{x+cw/2-24:.1f}" y="{lab+Hm+10:.1f}" width="48" height="48" rx="5" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        if label_text:
            body += f'<text x="{x+cw/2:.1f}" y="{lab+Hm+bx+28:.1f}" {_F} font-size="23" text-anchor="middle">{label_text[i]}</text>'
        x += cw + gap
    s = svg._svg(round(x - gap / 2), round(lab + Hm + bx + (32 if label_text else 0) + 6), body)
    if write is None:
        write = box
    return _w(s) if write else s


def hoops3d(labels, groups=None, w=270, h=210, gap=30, size=62, per=2, write=None):
    """labeled sorting hoops. groups: one list of (kind, color) per hoop (None or [] = empty hoop to write in)."""
    pad, top = 8, 30
    body = ""
    for n, lab in enumerate(labels):
        cx = pad + w / 2 + n * (w + gap)
        cy = top + h / 2 + 8
        body += f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{w/2:.1f}" ry="{h/2:.1f}" fill="white" stroke="{INK}" stroke-width="3"/>'
        tw = min(w + gap - 6, max(120, 14.5 * len(lab or "") + 30))
        body += f'<rect x="{cx-tw/2:.1f}" y="{top-20:.1f}" width="{tw:.0f}" height="44" rx="10" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        if lab:
            body += f'<text x="{cx:.1f}" y="{top+10:.1f}" {_F} font-size="25" font-weight="700" text-anchor="middle">{lab}</text>'
        g = (groups or [None] * len(labels))[n]
        if g:
            parts = [poly(it[0], size, it[1]) for it in g]
            rows = (len(parts) + per - 1) // per
            cs = size + 34
            for i, p in enumerate(parts):
                pw, ph = _dims(p)
                c, r = i % per, i // per
                inrow = min(per, len(parts) - r * per)
                gx = cx - inrow * cs / 2 + c * cs + (cs - pw) / 2
                gy = cy - rows * cs / 2 + r * cs + 14 + (cs - ph) / 2
                body += f'<svg x="{gx:.1f}" y="{gy:.1f}" width="{pw}" height="{ph}" viewBox="0 0 {pw} {ph}">{_inner(p)}</svg>'
    W = pad * 2 + len(labels) * w + (len(labels) - 1) * gap
    s = svg._svg(round(W), round(top + h + 20), body)
    if write is None:
        write = not any(groups or [])
    return _w(s) if write else s


def mh(s, mm):
    """keep a picture at least mm tall on the sheet."""
    return s.replace('<svg ', f'<svg style="min-height:{mm}mm" ', 1)


def frame(s):
    return f'<p class="frame">{s}</p>'


GAP = '<span style="display:inline-block;min-width:34mm;border-bottom:1.5px solid #222"></span>'
TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
S3 = lambda *n, **kw: dict({"k": "shapes3d", "shapes": list(n)}, **kw)


def AR(*terms):
    """Arabic key words from the word bank: 'Arabic: edge حرف (harf), face وجه (wajh).'"""
    import wordbank as W
    return "Arabic: " + ", ".join(f"{t} {W.ar(t)} ({W.translit(t)})" for t in terms) + "."


def learn5(words, point, say, student, tier2, watch):
    """the Learn note (as _cc_b5.learn_note) with Arabic key words from the word bank."""
    from lessons import _gd
    return _gd(intro=f"In this part we learn 3 words: {', '.join(words)}.", point=point,
               steps=["Say each word. Students repeat it.", "Point to the picture for each word.", "Read the rule together.",
                      "Say the stem: choral, partner, alone."],
               say=say, student=student, ell="Say each word. Students repeat. Point to the picture. " + AR(*words), tier2=tier2, watch=watch)


def vstack(*parts, gap=14, write=True):
    """pictures one above the other, centered (e.g. shapes to sort above empty hoops)."""
    dims = [_dims(p) for p in parts]
    W = max(w for w, _ in dims)
    y, body = 0, ""
    for p, (w, h) in zip(parts, dims):
        body += f'<svg x="{(W-w)/2:.1f}" y="{y:.1f}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{_inner(p)}</svg>'
        y += h + gap
    s = svg._svg(round(W), round(y - gap), body)
    return _w(s) if write else s
