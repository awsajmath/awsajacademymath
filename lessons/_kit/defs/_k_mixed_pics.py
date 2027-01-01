"""The pictures and the tool set-ups of the Kindergarten mixed review days (defs/_k_mixed.py, Tim 27 Dec 2026).
Every picture knows the place of each thing in it (Pic.at), so the written Steps can put rings, crosses and numbers on the
same picture. Each thing has its name on it (data-it), so the solver can count it in the finished page."""
import re
import svg
from defs._mixed_review import OWN
from defs._k_w09 import bundles
from defs._k_picfix import nc
from defs._yb38 import thing
from defs._yb14_b import _sol
from defs._cc_b1 import obj

RED, YEL, BLU, GRN, ORG, PUR = "#d62828", "#f2c300", "#2f6fd1", "#3f9b3a", "#f28c28", "#8e5cc4"
COLS = {"red": RED, "yellow": YEL, "blue": BLU, "green": GRN, "orange": ORG, "purple": PUR}
INK, F = "#222", 'font-family="Andika, sans-serif"'
M = "−"


def T(x, y, t, fs=34, fill=INK, w=700): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" font-weight="{w}" text-anchor="middle" {F} fill="{fill}">{t}</text>'


class Pic(str):
    """a picture (svg text) that knows where its things are: at = [(x, y, size), ...]"""
    at = ()


def pic(w, h, body, at=()):
    p = Pic(svg._svg(round(w), round(h), body)); p.at = list(at); return p


def vb(s): return [float(v) for v in re.search(r'viewBox="([^"]+)"', s).group(1).split()]
def h_of(s): return vb(s)[3]


def inner(s, x, y, k=1.0):
    """another picture put at (x, y), k times as big; gives (svg text, width, height)"""
    v = vb(s); b = s[s.index(">", s.index("<svg")) + 1:s.rindex("</svg>")]; box = re.search(r'viewBox="([^"]+)"', s).group(1)
    return f'<svg x="{x:.1f}" y="{y:.1f}" width="{v[2] * k:.1f}" height="{v[3] * k:.1f}" viewBox="{box}">{b}</svg>', v[2] * k, v[3] * k


def tour(p, idx):
    """the things the Steps count, in order: the gold ring of the player (tk/motion.js) goes round these only"""
    n, o = [-1], {j: i for i, j in enumerate(idx)}
    def f(m): n[0] += 1; return m[0] + (f' data-tour="{o[n[0]]}"' if n[0] in o else '')
    q = Pic(re.sub(r'<g data-it="[^"]+"', f, p)); q.at = p.at; return q


THINGS = ("cup", "book", "melon", "pencil")
WORDS = {"child": ("child", "children"), "sheep": ("sheep", "sheep"), "melon": ("watermelon", "watermelons")}
one = lambda k: WORDS.get(k, (k, k + "s"))[0]
many = lambda k: WORDS.get(k, (k, k + "s"))[1]
num = lambda n, k: f"{n} {one(k) if n == 1 else many(k)}"


def art(kind, cx, cy, s=60, col=None):
    """1 thing with its name and color on it, so it can be counted in the finished page"""
    if kind == "cube": g = f'<rect x="{cx - s * .43:.1f}" y="{cy - s * .43:.1f}" width="{s * .86:.1f}" height="{s * .86:.1f}" fill="{COLS[col or "red"]}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
    elif kind == "counter": g = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{s * .42:.1f}" fill="{COLS[col or "red"]}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
    elif kind in THINGS: g = thing(kind, cx, cy + s * .42, s)
    else: g = obj(kind, cx, cy, s * .95, COLS[col]) if col else obj(kind, cx, cy, s * .95)
    return f'<g data-it="{kind}" data-col="{col or ""}">{nc(g)}</g>'


def rows(items, per=5, s=66, gap=10, x0=8, y0=8):
    """things in rows of per: items = [(kind, color), ...]. Gives (body, places, width, height)."""
    b, at, n = "", [], len(items)
    for i, (k, c) in enumerate(items):
        x, y = x0 + s / 2 + (i % per) * (s + gap), y0 + s / 2 + (i // per) * (s + gap)
        b += art(k, x, y, s, c); at.append((x, y, s))
    return b, at, min(n, per) * (s + gap) - gap, ((n + per - 1) // per) * (s + gap) - gap


def mixed(items, per=5, s=66):
    b, at, w, h = rows(items, per, s); return pic(w + 16, h + 16, b, at)


def lot(kind, n, col=None, per=5, s=66): return mixed([(kind, col)] * n, per, s)


def card(x, y, w, h, dash=False): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="14" fill="{"#fffef5" if dash else "#f6f9fd"}" stroke="#8fa3b8" stroke-width="2.6"{" stroke-dasharray=" + chr(34) + "9 7" + chr(34) if dash else ""} data-cell="0"/>'


def two(a, b, sign="+", per=4, s=58):
    """2 groups side by side, each on a light card, with a sign between: a, b = (kind, n, color)"""
    A, B = [(a[0], a[2])] * a[1], [(b[0], b[2])] * b[1]; pa, pb = min(per, a[1]), min(per, b[1])
    rh = max((a[1] + pa - 1) // pa, (b[1] + pb - 1) // pb) * (s + 10) - 10; mid = 56 if sign else 14
    g1, at1, w1, h1 = rows(A, pa, s, x0=18, y0=0); x2 = 18 + w1 + 14 + mid + 14; g2, at2, w2, h2 = rows(B, pb, s, x0=x2, y0=0); d1, d2 = 18 + (rh - h1) / 2, 18 + (rh - h2) / 2
    g = card(4, 4, w1 + 28, rh + 28) + card(x2 - 14, 4, w2 + 28, rh + 28) + f'<g transform="translate(0 {d1:.1f})">{g1}</g><g transform="translate(0 {d2:.1f})">{g2}</g>' + (T(18 + w1 + 14 + 28, 18 + rh / 2 + 15, sign, 44) if sign else "")
    return pic(x2 + w2 + 18, rh + 36, g, [(x, y + d1, q) for x, y, q in at1] + [(x, y + d2, q) for x, y, q in at2])


def named(rows_, s=56):
    """rows of things with a name in front: rows_ = [(name, kind, n, color), ...]"""
    lw = 24 + max(len(r[0]) for r in rows_) * 19; b, at = "", []
    for j, (nm, k, n, c) in enumerate(rows_):
        y = 6 + s / 2 + j * (s + 26); b += T(lw / 2, y + 11, nm, 32)
        for i in range(n): x = lw + 10 + s / 2 + i * (s + 8); b += art(k, x, y, s, c); at.append((x, y, s))
    return pic(lw + 20 + max(r[2] for r in rows_) * (s + 8), len(rows_) * (s + 26) - 12, b, at)


def cross(x, y, r): return f'<path data-x="1" d="M{x - r:.1f} {y - r:.1f}L{x + r:.1f} {y + r:.1f}M{x + r:.1f} {y - r:.1f}L{x - r:.1f} {y + r:.1f}" stroke="#123f8f" stroke-width="5" stroke-linecap="round" fill="none"/>'


def crossed_lot(kind, n, take, col=None, per=5, s=66):
    b, at, w, h = rows([(kind, col)] * n, per, s); return pic(w + 16, h + 16, b + "".join(cross(x, y, s * .4) for x, y, _ in at[n - take:]), at)


def frame(n, x0, y0, c, a=None):
    """1 ten frame with n counters: the first a are red, the others yellow. Gives (body, places)."""
    s = "".join(f'<rect x="{x0 + (i % 5) * c:.1f}" y="{y0 + (i // 5) * c:.1f}" width="{c}" height="{c}" fill="#fffffe" stroke="{INK}" stroke-width="2.4" data-cell="0"/>' for i in range(10)); at = []
    for i in range(n): x, y = x0 + (i % 5 + .5) * c, y0 + (i // 5 + .5) * c; s += art("counter", x, y, c * .92, "red" if a is None or i < a else "yellow"); at.append((x, y, c * .8))
    return s, at


def tf(n, c=50, frames=None):
    """1 or 2 ten frames side by side; the counters of the second frame are yellow"""
    k = frames or (2 if n > 10 else 1); s, at = "", []
    for f in range(k): g, a = frame(max(0, min(10, n - 10 * f)), 5 + f * (5 * c + 26), 5, c, 0 if f else None); s += f'<g data-frame="{f}">{g}</g>'; at += a
    return pic(k * (5 * c + 26) - 16, 2 * c + 10, s, at)


def stack(n, x0, c):
    """1 or 2 ten frames, one under the other"""
    s = ""
    for f in range(2 if n > 10 else 1): s += frame(min(10, n - 10 * f), x0, 5 + f * (2 * c + 12), c, 0 if f else None)[0]
    return s


def letters(pics, gap=44, k=1.0, fs=36):
    """pictures side by side with A, B, C over them"""
    b, x, H = "", 6, max(h_of(p) for p in pics) * k
    for i, p in enumerate(pics): g, w, h = inner(p, x, 50 + (H - h_of(p) * k), k); b += T(x + w / 2, 36, "ABCD"[i], fs) + f'<g data-opt="{"ABCD"[i]}">{g}</g>'; x += w + gap
    return pic(x - gap + 6, 56 + H, b)


def boxr(x, y, w, h): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="5" fill="white" stroke="{INK}" stroke-width="2.6"/>'


def track(vals, hide=(), c=70):
    """a number track; the numbers in hide are empty boxes to write in"""
    b, at = "", []
    for i, v in enumerate(vals):
        x = 4 + i * c; at.append((x + c / 2, 4 + c / 2, c)); cell = f'<rect x="{x}" y="4" width="{c}" height="{c}" fill="#fff6d8" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        b += cell + (boxr(x + 6, 10, c - 12, c - 12) if v in hide else T(x + c / 2, 4 + c / 2 + 12, v, 34))
    return pic(8 + len(vals) * c, c + 8, b, at)


def line(lo, hi, step=1, hide=(), arrows=None, labels=None, W=640, room=0):
    """a number line. hide: empty boxes in place of numbers. labels: only these numbers. arrows: {letter or "": number}"""
    V = list(range(lo, hi + 1, step)); top = (112 if any(arrows) else 80) if arrows else 20 + room; u = (W - 70) / (hi - lo); X = lambda v: 35 + (v - lo) * u
    fs = min(30, u * step * .6) if labels is None else 32; bw = min(u * step - 4, 52); at = []
    b = f'<line x1="14" y1="{top}" x2="{W - 14}" y2="{top}" stroke="{INK}" stroke-width="4"/>'
    for v in V:
        big = labels is None or v in labels or v in hide; t = 12 if big else 8; at.append((X(v), top + 36, 40))
        b += f'<line x1="{X(v):.1f}" y1="{top - t}" x2="{X(v):.1f}" y2="{top + t}" stroke="{INK}" stroke-width="3" data-tick="1"/>'
        if v in hide: b += boxr(X(v) - bw / 2, top + 17, bw, 42)
        elif big: b += T(X(v), top + 46, v, round(fs, 1))
    for a, v in (arrows or {}).items(): x = X(v); b += f'<path data-arrow="{a or "1"}" data-x0="{x:.1f}" d="M{x - 4:.1f} {top - 62}h8v28h9l-13 18l-13 -18h9z" fill="{RED}"/>' + (T(x, top - 74, a, 34) if a else "")
    return pic(W, top + 64, b, at)


def pwm(whole, a, b, r=48):
    """a part-whole model: the whole on top. None: an empty box to write in."""
    pts = [(150, 56, whole), (62, 190, a), (238, 190, b)]
    s = "".join(f'<line x1="150" y1="56" x2="{x}" y2="{y}" stroke="{INK}" stroke-width="4"/>' for x, y, _ in pts[1:])
    for x, y, v in pts: s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#eef5ff" stroke="{INK}" stroke-width="3.4" data-cell="0"/>' + (boxr(x - 28, y - 26, 56, 52) if v is None else T(x, y + 15, v, 42))
    return pic(300, 246, s, [(x, y, 96) for x, y, _ in pts])


def sign_circle(x, y): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="30" fill="white" stroke="{INK}" stroke-width="3"/>'


def signpair(a, b, kind="cube"):
    """2 groups with an empty circle between them for < > or =: a, b = (n, color): cube towers, or things on 2 cards"""
    if kind == "cube":
        s = 38 if max(a[0], b[0]) <= 6 else 30; H = max(a[0], b[0]) * s; g = ""
        for x, (n, c) in ((60, a), (280, b)): g += "".join(art("cube", x, 6 + H - (i + .5) * s, s * 1.16, c) for i in range(n)) + T(x, H + 48, n, 40)
        return pic(340, H + 70, g + sign_circle(170, H + 34))
    s = 54; w = 3 * (s + 6) + 14; R = lambda n: (n + 2) // 3 * (s + 6) - 6; H = max(R(a[0]), R(b[0])) + 28; x2 = w + 106; g = card(6, 4, w, H) + card(x2, 4, w, H)
    for x, (n, c) in ((14, a), (x2 + 8, b)): g += rows([(kind, c)] * n, 3, s, 6, x, 18 + (H - 28 - R(n)) / 2)[0] + T(x - 8 + w / 2, H + 48, n, 40)
    return pic(x2 + w + 6, H + 70, g + sign_circle((6 + w + x2) / 2, H + 34))


SHAPES = {"circle": None, "triangle": [(50, 6), (96, 90), (4, 90)], "square": [(8, 8), (92, 8), (92, 92), (8, 92)], "rectangle": [(0, 24), (100, 24), (100, 76), (0, 76)],
          "tall rectangle": [(26, 0), (74, 0), (74, 100), (26, 100)], "hexagon": [(27, 10), (73, 10), (96, 50), (73, 90), (27, 90), (4, 50)], "right triangle": [(8, 6), (8, 92), (94, 92)],
          "pentagon": [(50, 4), (96, 38), (78, 92), (22, 92), (4, 38)], "long triangle": [(0, 70), (100, 88), (40, 20)]}


def shp(kind, x, y, s=100, col="blue"):
    """a flat shape in the square s by s that starts at (x, y)"""
    k = s / 100
    if kind == "circle": g = f'<circle cx="{x + s / 2}" cy="{y + s / 2}" r="{s * .45}" fill="{COLS[col]}" stroke="{INK}" stroke-width="3.4" data-cell="0"/>'
    else: g = f'<polygon points="{" ".join(f"{x + a * k:.1f},{y + b * k:.1f}" for a, b in SHAPES[kind])}" fill="{COLS[col]}" stroke="{INK}" stroke-width="3.4" stroke-linejoin="round"/>'
    return f'<g data-it="{kind}" data-col="{col}">{g}</g>'


def shapes(items, s=100, gap=34, abc=True):
    """flat shapes in a row, with A, B, C over them"""
    t = 50 if abc else 6; b = "".join((T(8 + i * (s + gap) + s / 2, 36, "ABCD"[i], 36) if abc else "") + shp(k, 8 + i * (s + gap), t, s, c) for i, (k, c) in enumerate(items))
    return pic(16 + len(items) * (s + gap) - gap, t + s + 8, b, [(8 + i * (s + gap) + s / 2, t + s / 2, s) for i in range(len(items))])


def solids(items, abc=True, size=112, gap=46):
    """3D shapes in a row"""
    b, at, t = "", [], 50 if abc else 6
    for i, (k, c) in enumerate(items):
        q = nc(_sol(k, 110)); v = vb(q); z = size / max(v[2], v[3]); x = 10 + i * (size + gap); g = inner(q, x + (size - v[2] * z) / 2, t + size - v[3] * z, z)[0]
        b += (T(x + size / 2, 36, "ABCD"[i], 36) if abc else "") + f'<g data-it="{k}">{g}</g>'; at.append((x + size / 2, t + size / 2, size))
    return pic(20 + len(items) * (size + gap) - gap, t + size + 8, b, at)


def sticks10(t, o, s=1.15):
    """bundles of 10 sticks and single sticks"""
    q = nc(bundles(t, o, s=s, per=5)); v = vb(q); return pic(v[2], v[3], f'<g data-tens="{t}" data-ones="{o}">{inner(q, 0, 0)[0]}</g>')


ORD = ["1st", "2nd", "3rd", "4th", "5th", "6th", "7th"]


def lineup(kinds):
    b = f'<path d="M22 118V20l44 18l-44 18" fill="{GRN}" stroke="{INK}" stroke-width="3" data-flag="1"/>' + T(46, 152, "front", 28); at = []
    for i, k in enumerate(kinds): x = 140 + i * 104; b += art(k, x, 74, 86); at.append((x, 74, 86))
    return pic(140 + len(kinds) * 104 - 50, 162, b, at)


def two_c(a, b, c1="red", c2="yellow", s=56):
    """a train of a cubes and b cubes, 2 colors"""
    g = "".join(art("cube", 8 + (i + .5) * s, 8 + s / 2, s * 1.16, c1 if i < a else c2) for i in range(a + b)); return pic(16 + (a + b) * s, s + 16, g, [(8 + (i + .5) * s, 8 + s / 2, s * .9) for i in range(a + b)])


DOTS = {2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)]}


def domino(a, b):
    g = f'<rect x="4" y="4" width="380" height="180" rx="18" fill="#fffef5" stroke="{INK}" stroke-width="4" data-cell="0"/><line x1="194" y1="10" x2="194" y2="178" stroke="{INK}" stroke-width="4"/>'
    at = [(99 + j * 190 + x * 52, 94 + y * 52, 40) for j, n in enumerate((a, b)) for x, y in DOTS[n]]; return pic(388, 188, g + "".join(art("counter", x, y, 46, "blue") for x, y, s in at), at)


# ------------------------------------------------------------ marks of the written Steps
def num_on(at, start=1, size=30): return [["t", x, y, str(start + i), "r", size] for i, (x, y, s) in enumerate(at)]


def ring_on(at, col="y", pad=6):
    x0, x1 = min(x - s / 2 for x, y, s in at) - pad, max(x + s / 2 for x, y, s in at) + pad; y0, y1 = min(y - s / 2 for x, y, s in at) - pad, max(y + s / 2 for x, y, s in at) + pad
    return [["ring", max(1, x0), max(1, y0), x1 - max(1, x0), y1 - max(1, y0), col]]


def x_on(at): return [["x", x - s * .36, y - s * .36, s * .72, s * .72] for x, y, s in at]
def mk(*marks): return dict(OWN, marks=[[round(v, 1) if isinstance(v, float) else v for v in q] for g in marks for q in g])
def eq(*r, h=230): return [dict(OWN, h=h), {"k": "eq", "rows": list(r)}]
def EQ(marks, *r, h=230): return [dict(mk(marks), h=h), {"k": "eq", "rows": list(r)}]
def gk(*p): return {"k": "gk", "p": [list(x) for x in p]}


# ------------------------------------------------------------ the tools, set up with the problem's own numbers
def TF(n): return {"k": "tenframe", "count": n} if n <= 10 else {"k": "tenframe", "count": 10, "count2": n - 10, "frames": 2}
def TF2(a, b): return {"k": "tenframe", "count": a, "count2": b}
def CTR(n): return {"k": "counters", "n": n, "rows": 5}
def OBJ(k, n): return {"k": "objects", "kind": k, "n": n}
def TRK(lo, hi, hide=(), m=None): return {"k": "numbertrack", "from": lo, "to": hi, **({"hide": list(hide)} if hide else {}), **({"marker": m} if m is not None else {})}
def CARDS(lo, hi, hide=()): return {"k": "numcards", "from": lo, "to": hi, **({"hide": list(hide)} if hide else {})}
def NLK(lo, hi, marks=(), jumps=(), step=1, labels="all"): return {"k": "numberline", "from": lo, "to": hi, "step": step, "labels": labels, "marks": list(marks), "jumps": [list(j) for j in jumps]}
def HOP(a, b): return [[v, v + 1, ""] for v in range(a, b)] if b > a else [[v, v - 1, ""] for v in range(a, b, -1)]
def ASKAT(*v): return [{"at": x, "show": "?", "answer": x} for x in v]
def WHOLE(a, b): return {"k": "partwhole", "whole": "?", "parts": [a, b], "answer": a + b}
def PART(w, a): return {"k": "partwhole", "whole": w, "parts": [a, "?"], "answer": w - a}
def BARW(a, b): return {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [a, b], "answer": a + b}
def BARP(w, a): return {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": [a, "?"], "answer": w - a}
def DOT(a, b, lay="frame"): return {"k": "dotcards", "n": a + b, "layout": lay, "parts": [a, b]}
def BEAD(n): return {"k": "rekenrek", "beads": 20, "show": n}
def BUN(t, o): return {"k": "bundles", "tens": t, "ones": o}
def PVC(n): return {"k": "pvchart", "cols": ["T", "O"], "digits": str(n)}
def TOW(*n): return {"k": "cube", "towers": list(n)}
def CMPK(a, b): return {"k": "compare", "a": a, "b": b}
def BAL(a, b): return {"k": "scale", "mode": "balance", "left": a, "right": b}
def HUN(lo, hi, hide=()): return {"k": "hundred", "end": 100, "window": [lo, hi], **({"hide": list(hide)} if hide else {})}


def KS(items, boxes, ask, fin, why, echo, eq_, hot=0):
    """cards that go in 2 boxes, with a reason for each one. items: [[card, box, reason], ...]"""
    return {"k": "sorter", "items": [x[0].replace("word ", "") for x in items], "groups": boxes, "answers": [x[1] for x in items],
            "work": {"do": "boxes", "items": items, "boxes": boxes, "ask": ask, "fin": fin, "why": why, "echo": echo, "eq": eq_, "hot": hot, "ans": eq_[-1]}}


def KP(opts, i, ask, no, yes, wh, res=None):
    """pick 1 card of 2, 3 or 4: opts = the words, i = the right one, no / yes = a reason for each card"""
    w = opts[i] if res is None else res
    return {"k": "matchline", "a": 1, "b": len(opts), "kind_a": "counter", "kind_b": "counter", "work": {"do": "find", "one": "word ?", "of": ["word " + o for o in opts], "i": i, "names": list(opts), "ask": ask, "no": no, "yes": yes, "fin": f"Circle [{w}]", "wh": wh, "echo": f"The answer is <b>{w}</b>.", "eq": "The answer:", "res": w}}


def KT(head, rows_, say, why, echo, ans, hl=None):
    """a table that fills in, 1 row in each step ("x@2" comes in step 2)"""
    say = ["Fill in the table, 1 row at a time."] + say[:-1] + [f"{say[-1]} // {why} // {echo}"]
    return {"k": "datatable", "cols": head[1:], "rows": [r[0] for r in rows_], "data": [["?" if "@" in x else x for x in r[1:]] for r in rows_], "corner": head[0] or "Thing",
            "work": {"do": "table", "head": [head[0] or "Thing"] + head[1:], "rows": rows_, "hl": [-1] + (hl or list(range(len(say) - 1))), "say": say, "eq": ["Answer:", ans]}}
