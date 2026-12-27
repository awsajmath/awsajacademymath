"""Works out the 136 problems of Grade 1 mixed review days 20 to 36 from the words and the picture on the slide only
(the counters, blocks, clock hands and shapes are read from the drawing). Used by mixed_review_check.py."""
import math, re
import xml.etree.ElementTree as ET
DAYS = {"g1": range(20, 37)}
WORDS = dict(zip("one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety".split(), [*range(1, 21), *range(30, 100, 10)]))
INK = "#222"


def number(w): return sum(WORDS[x] for x in w.split("-"))
def ints(t): return [int(x) for x in re.findall(r"\d+", t)]
def value(t): return sum(int(x) for x in re.findall(r"[+-]?\d+", t.replace("−", "-").replace(" ", "")))
def sign(a, b): return "<" if a < b else ">" if a > b else "="


class E:
    """1 drawn thing, with its place on the whole picture (x, y: the left top corner or the center), its size and its turn"""
    def __init__(s, tag, a, t, dx, dy, rot, words):
        s.tag, s.a, s.rot, s.words = tag, a, rot, words; g = lambda k: float(re.sub(r"[^\d.-]", "", a.get(k, "0")) or 0)
        s.fill = a.get("fill", "").lower(); s.cls = a.get("class", ""); s.pts = []
        if tag == "polygon": s.pts = [tuple(map(float, p.split(","))) for p in a["points"].split()]
        if tag == "path": s.pts = [tuple(map(float, p)) for p in re.findall(r"[ML]\s*(-?[\d.]+)[ ,]+(-?[\d.]+)", a["d"])]
        s.w, s.h, s.r = g("width"), g("height"), g("r")
        x, y = (g("cx"), g("cy")) if tag in ("circle", "ellipse") else (g("x1"), g("y1")) if tag == "line" else (g("x"), g("y"))
        if s.pts: x, y = sum(p[0] for p in s.pts) / len(s.pts), sum(p[1] for p in s.pts) / len(s.pts)
        s.x, s.y = x + dx, y + dy; s.x2, s.y2 = g("x2") + dx, g("y2") + dy; s.len = math.hypot(s.x2 - s.x, s.y2 - s.y)
        s.mid = s.x + s.w / 2 if tag == "rect" else (s.x + s.x2) / 2 if tag == "line" else s.x


def read(svg):
    out = []
    def walk(n, dx, dy, rot):
        tag = n.tag.split("}")[-1]; tr = n.get("transform", "")
        for x, y in re.findall(r"translate\(\s*(-?[\d.]+)[ ,]+(-?[\d.]+)", tr): dx += float(x); dy += float(y)
        for r in re.findall(r"rotate\(\s*(-?[\d.]+)", tr): rot += float(r)
        if tag == "svg" and n.get("x"): dx += float(n.get("x")); dy += float(n.get("y", 0))
        if tag in ("rect", "circle", "ellipse", "line", "polygon", "path", "text"): out.append(E(tag, dict(n.attrib), None, dx, dy, rot, "".join(n.itertext()).strip()))
        for c in n: walk(c, dx, dy, rot)
    svg = f"<svg>{svg.replace('&nbsp;', ' ')}"; stack = []           # a picture in a picture comes without its last end tags
    for end, tag, alone in re.findall(r"<(/?)([a-z]+)[^>]*?(/?)>", svg):
        if end: stack.pop()
        elif not alone: stack.append(tag)
    walk(ET.fromstring(svg + "".join(f"</{t}>" for t in reversed(stack))), 0, 0, 0)
    return out


def groups(P, letters):
    """the things that belong to each letter: the nearest letter, side by side (or 1 under the other)"""
    T = [e for e in P if e.tag == "text" and e.words in letters]; rows = max(t.y for t in T) - min(t.y for t in T) > 30
    G = {l: [] for l in letters}
    for e in P:
        if e.tag != "text": G[min(T, key=lambda t: abs(e.y + e.h / 2 - t.y) if rows else abs(e.mid - t.x)).words].append(e)
    return G


def blocks(P):
    """(tens, ones) of each group of rods and cubes, from left to right"""
    R = sorted([e for e in P if e.tag == "rect" and e.w < 25 and e.w > 8], key=lambda e: e.x); out = []; last = None
    for e in R:
        rod = e.h > 4 * e.w
        if last is None or e.x - last > 60 or (rod and out[-1][1]): out.append([0, 0])
        out[-1][0 if rod else 1] += 1; last = e.x + e.w
    return out


def tally(P, y0=-1e9, y1=1e9): return sum(1 for e in P if e.tag == "line" and y0 < (e.y + e.y2) / 2 < y1)
def white(e): return e.fill in ("white", "#fff", "#ffffff", "none")


def solid(es):
    """the name of a drawn solid"""
    n = sum(e.tag == "polygon" for e in es)
    if any(e.tag == "circle" for e in es): return "sphere"
    if n == 1: return "flat"
    if n == 2: return "pyramid"
    if n == 3: return "box"
    return "cylinder" if any(e.tag == "rect" for e in es) else "cone"


FACES = {"sphere": 0, "cylinder": 2, "cone": 1, "box": 6, "pyramid": 5}
VERTS = {"sphere": 0, "cylinder": 0, "box": 8, "pyramid": 5}


def solids(P, n=3):
    """n solids side by side, in columns"""
    P = [e for e in P if e.tag != "text"]; polys = [e.x for e in P]; lo, hi = min(polys), max(polys)
    c = [lo + (hi - lo) * i / (n - 1) for i in range(n)]; G = [[] for _ in c]
    for e in P: G[min(range(n), key=lambda i: abs(e.mid - c[i]))].append(e)
    return {"ABC"[i]: solid(g) for i, g in enumerate(G)}


def clock(L, cx, cy):
    """(hour hand, minute hand) in minutes around the dial: the 2 lines from the center"""
    H = sorted([e for e in L if e.tag == "line" and abs(e.x - cx) < 1 and abs(e.y - cy) < 1], key=lambda e: e.len)
    ang = lambda e: math.degrees(math.atan2(e.x2 - e.x, e.y - e.y2)) % 360
    return ang(H[0]), round(ang(H[-1]) / 6) % 60


def number_line(P):
    """the value of a place on a number line with 2 or more numbers on it"""
    T = sorted([(e.x, int(e.words)) for e in P if e.tag == "text" and e.words.isdigit()]); (a, u), (b, v) = T[0], T[-1]
    return lambda x: round(u + (x - a) / (b - a) * (v - u))


def solve(q, svg, body):
    P = read(svg); T = [e.words for e in P if e.tag == "text"]; w = body[len(q):] if body.startswith(q) else body; m = None
    rest = body.split(q)[-1]; L = [t for t in T if re.fullmatch("[A-D]", t)]
    has = lambda *k: all(x in q for x in k); C = [e for e in P if e.tag == "circle"]; R = [e for e in P if e.tag == "rect"]; find = lambda rx, t=q: re.search(rx, t)
    # ---- shapes
    if find(r"Circle|Which|What comes next") and not find(r"in words|number"):
        A = lambda ok, G: [l for l in sorted(G) if ok(G[l])]
        if m := find(r"with (\d) sides|has (\d) sides|has (\d) vertices"):
            if L: return A(lambda g: len([e for e in g if e.tag == "polygon"][0].pts) == int(next(x for x in m.groups() if x)), groups(P, L))
            S = solids(P); return [l for l in S if VERTS[S[l]] == int(m[3])]
        if has("curved surface") or has("rolls"): S = solids(P); return [l for l in S if S[l] in ("sphere", "cylinder", "cone")]
        if has("0 flat faces"): S = solids(P); return [l for l in S if FACES[S[l]] == 0]
        if has("cone") or has("2D"): G = groups(P, L); return [l for l in L if solid(G[l]) == ("cone" if has("cone") else "flat")]
        if has("straws"):
            G = groups(P, L); n = {l: sum(e.fill == "#f2c300" for e in g) for l, g in G.items()}; return [max(n, key=n.get)]
        if has("longest"):
            G = groups(P, L); end = {l: max([e.x + e.w for e in g if e.tag == "rect" and e.fill != "none"] + [max(p[0] for p in e.pts) + e.x - sum(p[0] for p in e.pts) / len(e.pts) for e in g if e.pts]) for l, g in G.items()}; return [max(end, key=end.get)]
        if has("ribbon"):
            B = sorted([e for e in R if e.w > 100], key=lambda e: e.y); s = [e for e in P if e.tag == "path"][0]; n = 44 * s.a["d"].count("q11 -14")
            return [l for l, e in zip("AB", B) if (e.w > n if has("longer") else e.w < n)]
        if has("What comes next"):
            S = sorted([e for e in P if e.tag == "polygon"], key=lambda e: e.x); top = min(e.y for e in S); up = [e.rot % 360 for e in S if e.y < top + 40]; dn = [e.rot % 360 for e in S if e.y >= top + 40]
            return ["ABC"[dn.index((up[-1] + up[1] - up[0]) % 360)]]
        # equal parts of a shape: the pieces and the shaded pieces
        G = groups(P, L); par = {l: ({(round(e.w), round(e.h)) for e in g if e.tag == "rect"}, sum(e.tag == "rect" for e in g), sum(e.tag == "rect" and not white(e) for e in g)) for l, g in G.items()}
        eq = {l: v for l, v in par.items() if len(v[0]) == 1}
        if has("equal parts"): return sorted(eq)
        if has("fourths"): return [l for l, v in eq.items() if v[1] == 4]
        n = (1, 2) if has("one half") else tuple(ints(re.search(r"\d/\d", q)[0])); return [l for l, v in eq.items() if (v[2], v[1]) == n]
    if has("How much is shaded"): S = [e for e in P if e.tag in ("path", "rect")]; return [sum(not white(e) for e in S), len(S)]
    if has("Color", "How many parts"): n, d = ints(re.search(r"\d/\d", q)[0]); assert len(R) == d; return n
    if has("How many equal parts"): return sum(e.tag == "path" for e in P)
    if m := find(r"How many (sides|vertices) does this shape"): return len([e for e in P if e.tag == "polygon"][0].pts)
    if m := find(r"How many (faces|vertices) does this"): assert solid(P) == "box"; return (FACES if m[1] == "faces" else VERTS)["box"]
    if has("How many triangles make"): return sum(e.tag == "polygon" for e in P)
    if has("How many squares make"): return len(R)
    # ---- time
    if has("What time"):
        h, mi = clock(P, *[(e.x, e.y) for e in C if e.r > 50][0]); assert mi == (30 if "half past" in rest else 0); hr = round((h - mi / 2) / 30) % 12 or 12; return hr
    if has("minutes are in"):
        D = sorted([(e.x, e.y) for e in C if e.r > 50]); (h1, m1), (h2, m2) = [clock(P, *d) for d in D]; return round(((h2 - h1) % 360) * 2)
    if m := find(r"1 day is 24 hours\. (\d+) hours are gone"): return 24 - int(m[1])
    if has("1 day is 24 hours", "2 days"): return 24 * 2
    # ---- length
    if m := find(r"How many (paper clips|cubes) long is"):
        U = [e for e in R if (e.cls == "clip" if m[1] == "paper clips" else e.fill == "#8fbce6")]; D = sorted(e.x for e in P if e.tag == "line" and e.a.get("stroke-dasharray")); return sum(D[0] - 1 < e.mid < D[1] + 1 for e in U)
    if has("How many cubes taller"): return sum(e.cls == "tA" for e in R) - sum(e.cls == "tB" for e in R)
    if has("lengths from"): return sorted([int(t) for t in T if t.isdigit()], reverse=has("longest to"))
    # ---- tables and graphs
    if has("tally marks"): return tally(P)
    if m := find(r"How many more circles do we draw for (\w+)|How many circles do we draw for (\w+)"):
        k = m[1] or m[2]; e = next(e for e in P if e.tag == "text" and e.words == k); n = next(int(t.words) for t in P if t.tag == "text" and t.words.isdigit() and abs(t.y - e.y) < 4)
        return n - sum(abs(c.y - e.y) < 25 for c in C)
    if m := find(r"How many (more )?children (?:like|chose) (\w+)(?: (than|or) (\w+))?\?"):
        def val(k):
            e = next(e for e in P if e.tag == "text" and e.words == k); near = [t for t in P if t.tag == "text" and t.words.isdigit() and abs(t.y - e.y) < 4 and t.x > e.x]
            if "0" in T: return sum(not white(r) and abs(r.mid - e.x) < 20 for r in R)                    # blocks over the word
            if near: return int(near[0].words)
            return sum(abs(c.y - e.y) < 25 and c.x > e.x for c in C) if C else sum(l.tag == "line" and abs((l.y + l.y2) / 2 - e.y) < 26 and l.x > e.x for l in P)
        a = val(m[2]); return a if not m[4] else a - val(m[4]) if m[3] == "than" else a + val(m[4])
    # ---- numbers in a row, on a line, in order
    if m := find(r"Write the numbers from (\w+)"): return sorted([int(t) for t in T], reverse=m[1] == "greatest")
    if has("What number is the arrow"):
        at = number_line(P); a = [e for e in P if e.tag == "polygon"][0].x; k = sorted(e.x for e in P if e.tag == "line" and abs(e.x - e.x2) < .1 and e.a.get("stroke") == INK); assert min(abs(a - x) for x in k) < 1; return at(a)
    if has("missing", "number") and "?" in T and "=" not in rest or has("numbers come next"):
        v = [None if t == "?" else int(t) for t in T]; st = v[1] - v[0]; assert all(x in (None, v[0] + i * st) for i, x in enumerate(v)); r = [v[0] + i * st for i, x in enumerate(v) if x is None]; return r if len(r) > 1 else r[0]
    # ---- blocks, counters, straws
    if has("Write <"):
        if "8 + 4" in T or "16 − 4" in T: return sign(value(T[-2]), value(T[-1]))
        (a, b), (c, d) = blocks(P); a, c = 10 * a + b, 10 * c + d; assert not T[0].isdigit() or T == [str(a), str(c)]; return sign(a, c)
    if m := find(r"How many tens and ones are in (\d+)"): assert blocks(P) == [[int(m[1]) // 10, int(m[1]) % 10]]; return [int(m[1]) // 10, int(m[1]) % 10]
    if has("Count the", "What is the number"): (t, o) = blocks(P)[0] if not C else divmod(len(C), 10); return [t, o, 10 * t + o]
    if has("chart show"): return sum(int(t) for t in T if t.isdigit())
    if has("How many straws"): return sum(e.fill == "#f2c300" for e in R)
    if has("How many stars"): return sum(e.tag == "polygon" for e in P)
    if has("How many counters"): return len(C)
    if m := find(r"What is 10 (more|less) than (\d+)"): (t, o), n = blocks(P)[0], int(m[2]); assert 10 * t + o == n; return n + (10 if m[1] == "more" else -10)
    if m := find(r"Write (\d+) in expanded"): return [int(m[1]) // 10 * 10, int(m[1]) % 10]
    if m := find(r"Write the number ([a-z-]+)"): return number(m[1])
    if m := find(r"Write (\d+) in words"): return next(x for x in rest.split() if x in WORDS and number(x) == int(m[1]))
    # ---- a half, a quarter, double
    if m := find(r"(?:What is|One) (half|one fourth) of (\d+)"): d = 2 if m[1] == "half" else 4; assert len(C) == int(m[2]); return int(m[2]) // d
    if m := find(r"(Half|One fourth) of a number is (\d+)"): assert len(R) == (2 if m[1] == "Half" else 4); return int(m[2]) * len(R)
    if m := find(r"(\d+) friends share (\d+) dates"): assert len(C) == int(m[2]); return int(m[2]) // int(m[1])
    if m := find(r"Double (\d+)"): assert len(C) == 2 * int(m[1]); return 2 * int(m[1])
    # ---- stories
    n = ints(q)
    if m := find(r"more (?:birds )?come|in all\?"): assert ints(" ".join(T)) == n; return sum(n)
    if find(r"are left\?|The rest are"): assert ints(" ".join(T)) == n; return n[0] - n[1]
    if m := find(r"(\d+) more pens than"): return n[0] + int(m[1])
    if has("How many more dates"): return max(n) - min(n)
    # ---- number sentences
    if m := find(r"Find (\d+) ([+−]) (\d+)\. (Make|Get to|Jump to) (\d+)"):
        a, b, t = int(m[1]), int(m[3]), int(m[5]); p = abs(t - a); r = a + b if m[2] == "+" else a - b; return [p, b - p, r]
    if m := find(r"Find ([\d +−]+)\."): return value(m[1])
    if m := re.search(r"(\d+) \+ (\d+) = (\d+) − (\d+) =", body): return [int(m[1]) + int(m[2]), int(m[3]) - int(m[4])]
    if m := re.search(r"(\d+) \+ (\d+) = \+ (\d+)|(\d+) \+ (\d+) = (\d+) \+", rest): g = [int(x) for x in m.groups() if x]; return g[0] + g[1] - g[2]
    if m := re.search(r"(\d+) = (\d+) \+", rest): (t, o), = blocks(P); assert 10 * t + o == int(m[1]); return int(m[1]) - int(m[2])
    if m := re.search(r"(\d+) \+ = (\d+)", rest): return int(m[2]) - int(m[1])
    if m := re.search(r"− (\d+) = (\d+)", rest):
        k = re.search(r"(\d+) − (\d+) =\s*(?:<|$)", rest); return int(m[1]) + int(m[2]) if not k else int(k[1]) - int(k[2])
    if m := re.search(r"(\d+) ([+−]) (\d+) =", rest): return value(m[0][:-1])
    raise ValueError("no way to work it out")
