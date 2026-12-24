"""Drawings of 3D shapes and nets for Mastery Practice (qc_ lessons). Every solid is worked out from its corners: the edges at the back
are dashed, the faces have their real shape. solid(kind, cx, cy, size) draws one; F, E, V = how many faces, edges and vertices."""
import math
from draw import *

BOX = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (3, 0, 4, 7)]
def box(a, b, c): return [(-a, -b, -c), (a, -b, -c), (a, -b, c), (-a, -b, c), (-a, b, -c), (a, b, -c), (a, b, c), (-a, b, c)], BOX
def prism(n, r, h, a0=0):
    P = [(r * math.cos(a0 + 2 * math.pi * i / n), r * math.sin(a0 + 2 * math.pi * i / n)) for i in range(n)]
    return [(x, -h, z) for x, z in P] + [(x, h, z) for x, z in P], [tuple(range(n)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
def tent(w, h, d): return [(-w, -h, -d), (w, -h, -d), (0, h, -d), (-w, -h, d), (w, -h, d), (0, h, d)], [(0, 1, 2), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)]
def pyr(n, r, h, a0): P = [(r * math.cos(a0 + 2 * math.pi * i / n), -h, r * math.sin(a0 + 2 * math.pi * i / n)) for i in range(n)]; return P + [(0, h, 0)], [tuple(range(n))] + [(i, (i + 1) % n, n) for i in range(n)]
MESH = {'cube': box(1, 1, 1), 'cuboid': box(1.6, .85, .9), 'triangular prism': tent(.95, .85, 1.45), 'square pyramid': pyr(4, 1.5, 1.05, math.pi / 4), 'triangular pyramid': pyr(3, 1.4, 1.05, math.pi / 6), 'hexagonal prism': prism(6, 1.15, 1.1)}
YAW = {'triangular prism': 58, 'triangular pyramid': 40, 'hexagonal prism': 12, 'square pyramid': 24, 'cuboid': 26}
ROUND = ('sphere', 'cylinder', 'cone')
FEV = {k: (len(f), len({frozenset(e) for p in f for e in zip(p, p[1:] + p[:1])}), len(v)) for k, (v, f) in MESH.items()}
FEV.update(sphere=(0, 0, 0), cylinder=(2, 2, 0), cone=(1, 1, 1))       # flat faces; the curved edges; the point of a cone
KINDS = list(MESH) + list(ROUND)
sub = lambda a, b: tuple(x - y for x, y in zip(a, b)); dt = lambda a, b: sum(x * y for x, y in zip(a, b)); cr = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])

def turn(k, yaw=None, pitch=20):
    """its corners on the page and, for each face, if we see it"""
    V, Fc = MESH[k]; t, f = math.radians(YAW.get(k, 30) if yaw is None else yaw), math.radians(pitch); c, s, d, e = math.cos(t), math.sin(t), math.cos(f), math.sin(f)
    R = [(x * c + z * s, y * d - (-x * s + z * c) * e, y * e + (-x * s + z * c) * d) for x, y, z in V]; O = tuple(sum(q) / len(R) for q in zip(*R)); see, shade = [], []
    for p in Fc:
        n = cr(sub(R[p[1]], R[p[0]]), sub(R[p[2]], R[p[1]])); m = tuple(sum(R[i][j] for i in p) / len(p) for j in range(3)); n = n if dt(n, sub(m, O)) > 0 else tuple(-v for v in n); L = math.sqrt(dt(n, n)); see.append(n[2] / L > 1e-6); shade.append((n[1] / L, n[0] / L))
    return R, Fc, see, shade
def edges(k):
    out = []
    for p in MESH[k][1]:
        for e in zip(p, p[1:] + p[:1]):
            if frozenset(e) not in out: out.append(frozenset(e))
    return out
def fit(k, z):
    R = turn(k)[0]; xs, ys = [p[0] for p in R], [p[1] for p in R]; return z / max(max(xs) - min(xs), max(ys) - min(ys)), (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
def spots(k, cx, cy, z):
    s, mx_, my = fit(k, z); return [(cx + (p[0] - mx_) * s, cy - (p[1] - my) * s) for p in turn(k)[0]]

def solid(k, cx=75, cy=75, z=110, hide=True, miss=(), col=None, ec=None, dots=None, light=False, w=2.6, line='#111', shade=True):
    """hide = dash the edges at the back (False: leave them out); miss = edges (numbers) that are not drawn; col = {face: color}; ec = {edge: color};
    dots = {vertex: color}; light = thin gray lines, to draw over"""
    col, ec, dots = col or {}, ec or {}, dots or {}
    if light: line, w, shade = '#999', 1.8, False
    if k in ROUND: return rnd(k, cx, cy, z, hide, col, w, line, shade)
    R, Fc, see, sh = turn(k); P = spots(k, cx, cy, z); pt = lambda i: f'{P[i][0]:.1f} {P[i][1]:.1f}'; o = ''
    for i, p in enumerate(Fc):
        if see[i]: f = col.get(i, ('#fff' if sh[i][0] > .5 else '#f1f1f1' if sh[i][1] < 0 else '#e2e2e2') if shade and not miss else 'none'); o += f'<path d="M{"L".join(pt(j) for j in p)}Z" fill="{f}"/>'
    for i, e in enumerate(edges(k)):
        if i in miss: continue
        a, b = sorted(e); back = not any(see[j] for j, p in enumerate(Fc) if a in p and b in p); c = ec.get(i, line)
        if back and not hide: continue
        o += f'<path d="M{pt(a)}L{pt(b)}" stroke="{c}" stroke-width="{w + 1.6 if i in ec else w}" stroke-linecap="round"' + (f' stroke-dasharray="{"7 6" if i in ec else "5 5"}"' if back else '') + '/>'
    return o + ''.join(f'<circle cx="{P[i][0]:.1f}" cy="{P[i][1]:.1f}" r="{max(4.4, z / 22):.1f}" fill="{c}"/>' for i, c in dots.items())
def rnd(k, cx, cy, z, hide, col, w, line, shade):
    st = f'stroke="{line}" stroke-width="{w}" fill="none"'; side = col.get('side', '#eee' if shade else 'none'); flat = col.get('flat', '#fff' if shade else 'none')
    if k == 'sphere': r = z * .46; return f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="{side}"/><circle cx="{cx}" cy="{cy}" r="{r:.1f}" {st}/><path d="M{cx - r:.1f} {cy}a{r:.1f} {r * .28:.1f} 0 0 0 {2 * r:.1f} 0" {st}/>' + (f'<path d="M{cx - r:.1f} {cy}a{r:.1f} {r * .28:.1f} 0 0 1 {2 * r:.1f} 0" {st} stroke-dasharray="5 5"/>' if hide else '')
    r, h = z * .34, z * .74; e = r * .32; t, b = cy - h / 2, cy + h / 2; back = f'<path d="M{cx - r:.1f} {b:.1f}a{r:.1f} {e:.1f} 0 0 1 {2 * r:.1f} 0" {st} stroke-dasharray="5 5"/>' if hide else ''
    if k == 'cylinder': return f'<path d="M{cx - r:.1f} {t:.1f}V{b:.1f}a{r:.1f} {e:.1f} 0 0 0 {2 * r:.1f} 0V{t:.1f}" fill="{side}"/><ellipse cx="{cx}" cy="{t:.1f}" rx="{r:.1f}" ry="{e:.1f}" fill="{flat}"/><path d="M{cx - r:.1f} {t:.1f}V{b:.1f}a{r:.1f} {e:.1f} 0 0 0 {2 * r:.1f} 0V{t:.1f}" {st}/><ellipse cx="{cx}" cy="{t:.1f}" rx="{r:.1f}" ry="{e:.1f}" {st}/>{back}'
    r *= 1.12; e = r * .3; back = f'<path d="M{cx - r:.1f} {b:.1f}a{r:.1f} {e:.1f} 0 0 1 {2 * r:.1f} 0" {st} stroke-dasharray="5 5"/>' if hide else ''; q = f'M{cx} {t - e / 2:.1f}L{cx - r:.1f} {b:.1f}a{r:.1f} {e:.1f} 0 0 0 {2 * r:.1f} 0Z'
    return f'<path d="{q}" fill="{side}"/><path d="{q}" {st} stroke-linejoin="round"/>{back}'

# ---------------------------------------------------------------- flat shapes
def flat(k, cx, cy, z, f='#fff', c='#111', w=2.6):
    r = z / 2
    if k == 'circle': return f'<circle cx="{cx:g}" cy="{cy:g}" r="{r * .92:.1f}" fill="{f}" stroke="{c}" stroke-width="{w}"/>'
    n, a0, sx, sy = {'triangle': (3, 0, 1, 1), 'square': (4, 45, 1.2, 1.2), 'rectangle': (4, 45, 1.42, .8), 'pentagon': (5, 0, 1, 1), 'hexagon': (6, 30, 1, 1), 'star': (10, 0, 1, 1), 'long rectangle': (4, 45, 1.42, .55)}[k]
    P = [(cx + sx * r * (.42 if k == 'star' and i % 2 else 1) * math.sin(math.radians(a0 + 360 * i / n)), cy - sy * r * (.42 if k == 'star' and i % 2 else 1) * math.cos(math.radians(a0 + 360 * i / n)) + (r * .2 if k == 'triangle' else 0)) for i in range(n)]
    return f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in P)}Z" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
SIDES = dict(circle=0, triangle=3, square=4, rectangle=4, pentagon=5, hexagon=6)

# ---------------------------------------------------------------- nets: lists of (name of the face, its corners), in units, y down
def sq_(x, y, a=1, b=None, n=None): b = b or a; return (n or ('square' if a == b else 'rectangle'), [(x, y), (x + a, y), (x + a, y + b), (x, y + b)])
def tri(p, q, h):
    """a triangle on the side p to q, h tall, to the left of the way p to q"""
    m = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2; L = math.dist(p, q); return ('triangle', [p, q, (m[0] + (q[1] - p[1]) / L * h, m[1] - (q[0] - p[0]) / L * h)])
CUBE = [[(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)], [(0, 0), (0, 1), (1, 1), (2, 1), (3, 1), (3, 2)], [(2, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)], [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)], [(0, 0), (0, 1), (1, 1), (2, 1), (3, 1), (0, 2)]]
NOT = [[(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)], [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0)], [(1, 0), (2, 0), (0, 1), (1, 1), (2, 1), (3, 1)], [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (1, 1)]]
def folds(C):
    """6 squares make a cube when, rolled over the net, each square lands on its own face of the cube"""
    C = set(C); st = next(iter(sorted(C))); seen = {st: ('D', 'U', 'N', 'S', 'E', 'W')}; todo = [st]
    while todo:
        x, y = todo.pop(); d, u, n, s, e, w = seen[x, y]
        for q, o in (((x + 1, y), (e, w, n, s, u, d)), ((x - 1, y), (w, e, n, s, d, u)), ((x, y - 1), (n, s, u, d, e, w)), ((x, y + 1), (s, n, d, u, e, w))):
            if q in C and q not in seen: seen[q] = o; todo.append(q)
    return len(C) == 6 and len(seen) == 6 and len({o[0] for o in seen.values()}) == 6
assert all(map(folds, CUBE)) and not any(map(folds, NOT))
H3 = math.sqrt(3) / 2
def net(k):
    if k == 'cube': return [sq_(*p) for p in CUBE[0]]
    if k == 'cuboid': a, b = 1, 1.8; return [sq_(i * a, 1, a, b) for i in range(4)] + [sq_(1, 0), sq_(1, 1 + b)]
    if k == 'triangular prism': b = 1.8; return [sq_(i, H3, 1, b) for i in range(3)] + [tri((1, H3), (2, H3), H3), tri((2, H3 + b), (1, H3 + b), H3)]
    if k == 'square pyramid': h = 1.15; return [sq_(h, h), tri((h, h), (h + 1, h), h), tri((h + 1, h), (h + 1, h + 1), h), tri((h + 1, h + 1), (h, h + 1), h), tri((h, h + 1), (h, h), h)]
    if k == 'hexagonal prism':
        b, h = 1.8, 2 * H3; hx = lambda x, y, s: ('hexagon', [(x, y), (x + 1, y), (x + 1.5, y + s * H3), (x + 1, y + s * h), (x, y + s * h), (x - .5, y + s * H3)]); return [sq_(i, h, 1, b) for i in range(6)] + [hx(2, h, -1), hx(2, h + b, 1)]
    if k == 'triangular pyramid': A, B, C = (0, 2 * H3), (2, 2 * H3), (1, 0); a, b, c = (1, 2 * H3), (1.5, H3), (.5, H3); return [('triangle', [c, b, a]), ('triangle', [A, a, c]), ('triangle', [a, B, b]), ('triangle', [c, b, C])]
def drawnet(N, cx, cy, W, H, cols=None, miss=(), nums=False, w=2.4):
    X = [p[0] for _, q in N for p in q]; Y = [p[1] for _, q in N for p in q]; s = min(W / (max(X) - min(X)), H / (max(Y) - min(Y))); f = lambda p: (cx + (p[0] - (max(X) + min(X)) / 2) * s, cy + (p[1] - (max(Y) + min(Y)) / 2) * s); o = ''
    for i, (n, q) in enumerate(N):
        if i in miss: continue
        P = [f(p) for p in q]; o += f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in P)}Z" fill="{(cols or {}).get(i, "#fff")}" stroke="#111" stroke-width="{w}" stroke-linejoin="round"/>'
        if nums: o += tx(round(sum(p[0] for p in P) / len(P), 1), round(sum(p[1] for p in P) / len(P) + 6, 1), str(nums[i]), 16)
    return o
def netgrid(N, cx, cy, W, H):
    X = [p[0] for _, q in N for p in q]; Y = [p[1] for _, q in N for p in q]; return min(W / (max(X) - min(X)), H / (max(Y) - min(Y)))

def lessons(): return {}          # drawings only
