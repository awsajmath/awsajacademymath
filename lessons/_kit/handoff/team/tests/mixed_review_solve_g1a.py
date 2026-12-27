"""Grade 1 mixed review, days 1 to 19: works out each answer again from the words and the picture on the slide only.
Used by mixed_review_check.py. Where the words and the picture both give the numbers, they must agree (chk)."""
import re
from collections import Counter
from fractions import Fraction as Fr
from mixed_review_check import at, near
DAYS = {"g1": range(1, 20)}
SHADE = "#9ecbe8"
WORDS = dict(zip("one two three four five six seven eight nine".split(), range(1, 10)), twenty=20, thirty=30, forty=40, fifty=50, sixty=60, seventy=70, eighty=80, ninety=90)


def chk(a, b):
    assert a == b, f"words say {a}, picture says {b}"; return a


def nums(t): return [int(x) for x in re.findall(r"\d+", t)]
def els(svg, tag): return re.findall(rf"<{tag}\b[^>]*>", svg)
def fill(e): return (re.search(r'fill="([^"]+)"', e) or [0, ""])[1]
def texts(svg): return [(at(x, "x"), at(x, "y"), re.sub("<[^>]+>", "", x)) for x in re.findall(r"<text.*?</text>", svg)]
def pts(e): return [tuple(map(float, p.split(","))) for p in re.search(r'points="([^"]+)"', e)[1].split()]
def dots(svg, *cols): return sum(fill(e) in cols for e in els(svg, "circle"))


def rods(svg):
    """base ten blocks: (tens, ones)"""
    R = els(svg, "rect"); t = [e for e in R if fill(e) == "#f2c300" and near(at(e, "height"), 10 * at(e, "width"), .5)]
    return len(t), sum(fill(e) == "#e04a3a" and near(at(e, "width"), at(e, "height"), .1) for e in R)


def tens_ones(svg): t, o = rods(svg); return 10 * t + o


def lettered(svg):
    """a row of pictures with a letter under each: {letter: that picture}"""
    P = re.split(r'<rect[^>]*fill="#fff"[^>]*/><text[^>]*>([A-D])</text>', svg); return {P[i + 1]: P[i] for i in range(0, len(P) - 1, 2)}


def only(D, f):
    k = [a for a, s in D.items() if f(s)]; assert len(k) == 1, k; return k[0]


def corners(svg): p, = els(svg, "polygon"); return len(pts(p))


def solid(svg):
    """a solid with flat faces: (vertices, edges, faces), from the lines of the drawing"""
    E = set()
    for e in els(svg, "polygon"):
        P = [(round(x), round(y)) for x, y in pts(e)]; E |= {frozenset((P[i - 1], P[i])) for i in range(len(P))}
    E |= {frozenset(((round(at(e, "x1")), round(at(e, "y1"))), (round(at(e, "x2")), round(at(e, "y2"))))) for e in els(svg, "line")}
    V = set().union(*E); return len(V), len(E), len(E) - len(V) + 2


def curved(svg): return "<path" in svg
def parts(svg): return [s for s in re.findall(r"<svg x=.*?</svg>", svg, re.S)]


def fraction(svg):
    """a shape in parts: the colored part of it, by size; None when the parts are not equal"""
    R = [e for e in els(svg, "rect")]
    if R: A = [(round(at(e, "width") * at(e, "height")), fill(e) == SHADE) for e in R]
    else:
        import math
        A = []
        for e in els(svg, "path"):
            (cx, cy), (x1, y1), (x2, y2) = [tuple(map(float, p)) for p in (re.search(r"M([\d.]+),([\d.]+)", e).groups(), re.search(r"L([\d.]+),([\d.]+)", e).groups(), re.search(r"0 [01] [01] ([\d.]+),([\d.]+)", e).groups())]
            A.append((round((math.degrees(math.atan2(y2 - cy, x2 - cx) - math.atan2(y1 - cy, x1 - cx))) % 360), fill(e) == SHADE))
    return (sum(s for _, s in A), len(A)) if max(a for a, _ in A) - min(a for a, _ in A) <= max(a for a, _ in A) * .03 else None


def pick(body, f):
    n = [x for x in re.findall(r"\b\d+/\d+\b", body)]; return Fr(*map(int, next(x for x in n if tuple(map(int, x.split("/"))) == f).split("/")))


def rows_of(svg):
    """a table: {first cell: rest of the row as text}, by the y of the words"""
    out = {}
    for x, y, t in sorted(texts(svg), key=lambda t: (round(t[1]), t[0])): out.setdefault(round(y), []).append(t)
    return {r[0]: r[1:] for r in out.values()}


def symbols(svg, col="#f2c300"):
    """a picture graph: {row: circles in it}"""
    L = {round(y): t for x, y, t in texts(svg) if x < 80 and t.isalpha()}
    C = Counter(min(L, key=lambda y: abs(y - 9 - at(e, "cy"))) for e in els(svg, "circle") if fill(e) == col and at(e, "cy") > 60)
    return {t: C[y] for y, t in L.items() if y > 100}


def tally_rows(svg):
    P = re.split(r"<text[^>]*>(\w+)</text>", svg); return {P[i]: len(els(P[i + 1], "line")) for i in range(1, len(P) - 1, 2)}


def columns(svg):
    """a block graph: {name: colored blocks}"""
    N = [(x, t) for x, y, t in texts(svg) if t.isalpha()]
    C = Counter(min(N, key=lambda n: abs(n[0] - at(e, "x") - at(e, "width") / 2))[1] for e in els(svg, "rect") if fill(e) != "white" and near(at(e, "height"), 27)); return C


def arrow(svg):
    """a number line: the number at the arrow"""
    T = [(x, int(t)) for x, y, t in texts(svg) if t.isdigit()]; (a, na), (b, nb) = min(T), max(T)
    tip = max(pts([e for e in els(svg, "polygon") if fill(e) == "#e07b00"][0]), key=lambda p: p[1])[0]; return round(na + (tip - a) / (b - a) * (nb - na), 1)


def cubes_under(svg):
    """things over a row of cubes: the cubes in each row, top to bottom"""
    C = Counter(round(at(e, "y")) for e in els(svg, "rect") if fill(e) == "#7cc16b"); return [C[y] for y in sorted(C)]


def clocks(svg):
    """the hands of each clock: (hour, minutes). The hour hand is the short one."""
    import math
    out = []
    for c in re.split(r'<circle[^>]*r="94"[^>]*>', svg)[1:]:
        H = [e for e in els(c, "line") if near(at(e, "x1"), 100, 1) and near(at(e, "y1"), 100, 1)]; assert len(H) == 2, len(H)
        L = sorted((math.hypot(at(e, "x2") - 100, at(e, "y2") - 100), math.degrees(math.atan2(at(e, "x2") - 100, 100 - at(e, "y2"))) % 360) for e in H)
        m = round(L[1][1] / 6) % 60; h = (L[0][1] - m / 2) / 30; assert near(h, round(h), .05); out.append((round(h) % 12 or 12, m))
    return out
def turned(svg): return [int(a) % 360 for a in re.findall(r"rotate\((-?\d+)\)", svg)]
def sign(a, b): return "<" if a < b else ">" if a > b else "="


def model(svg):
    """a bar model with 1 bar for the whole and 2 bars for the parts: the number that is not there. The bars must be to scale."""
    B = [e for e in els(svg, "rect") if fill(e) in ("#fff8e1", "#d6ecd0")]; T = texts(svg); v = {}
    for e in B:
        t = next(t for x, y, t in T if at(e, "x") < x < at(e, "x") + at(e, "width") and at(e, "y") < y < at(e, "y") + at(e, "height"))
        n = 60 if t == "1 hour" else int(nums(t)[0]) if nums(t) else None; v.setdefault(fill(e), []).append((n, at(e, "width")))
    (w, _), P = v["#fff8e1"][0], v["#d6ecd0"]; p = [n for n, _ in P]
    if w is None: r = sum(p); full = p
    else: r = w - sum(n for n in p if n is not None); full = [r if n is None else n for n in p]
    order = (full[0] > full[1]) == (P[0][1] > P[1][1]); assert order or full[0] == full[1], "bars not to scale"
    return r


def ring(svg):
    """3 circles: the whole on top, 2 parts under it"""
    T = sorted(texts(svg), key=lambda t: t[1]); w, p = T[0][2], [t[2] for t in sorted(T[1:])]; return (int(w) if w.isdigit() else None), [int(x) if x.isdigit() else None for x in p]


def lengths(svg):
    """3 things from the same start, each with its letter: {letter: length}"""
    out = {}
    S = re.split(r"<text[^>]*>([A-C])\s+\w+</text>", svg)
    for i in range(1, len(S), 2):
        s = S[i + 1]
        out[S[i]] = at(els(s, "rect")[0], "width") if "<rect" in s else float(re.search(r"H([\d.]+)", s)[1]) - float(re.search(r"M([\d.]+)", s)[1])
    return out


def sides_of(path):
    """(number of corners, closed?) of a drawing made with 1 line"""
    d = re.search(r' d="([^"]+)"', path)[1]; return len(re.findall(r"[ML]", d)), d.endswith("Z")


def solve(q, svg, body):
    n = nums(q); has = lambda *w: all(x in q for x in w)
    # tens and ones
    if q in ("How many cubes are there?", "How many counters are there?"):
        t, o = rods(svg) if "cubes" in q else divmod(dots(svg, "#d62828"), 10); return [t, o, 10 * t + o]
    if has("bundles of 10 straws"):
        t = sum(fill(e) == "#d62828" for e in els(svg, "rect")); s = sum(fill(e) == "#f6d55c" for e in els(svg, "rect")); chk((n[0], n[2], n[0] * 10 + n[2]), (t, s - 10 * t, s)); return [t, s - 10 * t, s]
    if has("in the chart"): return tens_ones(svg)
    if has("tens and the ones"): t, o = rods(svg); chk(n[0], 10 * t + o); return [10 * t, o]
    if re.search(r"has (\d) ones and (\d) tens", q): return chk(n[1] * 10 + n[0], sum(int(a) * (10 if b == "ten" else 1) for a, b in re.findall(r"(\d) (one|ten)s", " ".join(t for *_, t in texts(svg)))))
    if q == "Write the number." and "+" in body: a, b = nums(body)[1:3]; return chk(a + b, tens_ones(svg))
    if q.startswith("Write the number.") or has("Write it with digits"): return sum(WORDS[w] for w in texts(svg)[0][2].split("-"))
    if has("Each full row has 10"):
        R = Counter(at(e, "y") for e in els(svg, "rect")); assert sorted(R.values())[1:] == [10] * (len(R) - 1); return sum(R.values())
    if has("Each bag has 10"): return chk(10 * len([t for *_, t in texts(svg) if t == "10"]) + n[1], 10 * len(texts(svg)) + dots(svg, "#d62828"))
    if q == "What number is it?": return dots(svg, "#d62828")
    if has("pack of 10 pencils"): return chk(n[0] * n[1] + n[2], len(els(svg, "polygon")))
    if has("Each hand has 5"): return chk(n[0] * n[1], 5 * len(els(svg, "g")))
    if has("on each plate"): return chk(n[0] * n[1], len(els(svg, "line")))
    # counting and order
    if has("Write the missing numbers"):
        T = {x: int(t) for x, y, t in texts(svg)}; X = [at(e, "x") + at(e, "width") / 2 for e in els(svg, "rect")]; K = [next((v for x, v in T.items() if near(x, c)), None) for c in X]
        i, j = [i for i, k in enumerate(K) if k is not None][:2]; st = (K[j] - K[i]) // (j - i); full = [K[i] + (a - i) * st for a in range(len(K))]
        assert all(k in (None, f) for k, f in zip(K, full)); assert st == (n[0] if n else 1); return [f for k, f in zip(K, full) if k is None]
    if has("numbers in order"): return sorted((int(t) for *_, t in texts(svg)), reverse="greatest" in q)
    if has("at the arrow"):
        a = arrow(svg)
        if "Which" not in q: assert a == int(a); return int(a)
        c = nums(body)[1:]; return min(c, key=lambda v: abs(v - a))
    if has("10 more than"): return chk(n[1], tens_ones(svg)) + 10
    if has("10 less than"): return chk(n[1], tens_ones(svg)) - 10
    # comparing
    if q.startswith("Write <"):
        e = re.search(r"or =\.\s+(\d+(?: \+ \d+)?)\s+(?:[<>=]\s+)?(\d+(?: \+ \d+)?)(?!\d)", body); L, R = [sum(nums(x)) for x in e.groups()]
        if any(x in body for x in ("+",)) and "#f2c300" not in svg:
            w = Counter()
            for x in els(svg, "rect"): w[at(x, "y")] += at(x, "width")
            y1, y2 = sorted(w); assert sign(round(w[y1]), round(w[y2])) == sign(L, R)
        else: chk(L + R, tens_ones(svg))
        return sign(L, R)
    if has("group has"):
        D = {k: sum(near(at(e, "width"), 17) for e in els(s, "rect")) for k, s in lettered(svg).items()}; return (max if "more" in q else min)(D, key=D.get)
    if has("than the string"):
        D = lengths(svg); s = next(t for *_, t in texts(svg) if "string" in t)[0]; k = [a for a, v in D.items() if a != s and (v > D[s] if "longer" in q else v < D[s])]; assert len(k) == 1; return k[0]
    # facts
    if has("Write the 2 subtraction facts"): a, b, w = n[:3]; chk((w, [a, b]), ring(svg)); return [w, a, w - a, w, b, w - b]
    if has("Find the 2 missing numbers"): e = nums(body)[2:]; a, w = e[:2]; chk(e[2:], [w, a]); return [w - a, w - a]
    if re.search(r"^(\d+|\?) [+−] (\d+|\?) = (\d+|\?)\. Find", q):
        a, o, b, c = re.search(r"^(\d+|\?) ([+−]) (\d+|\?) = (\d+)\.", q).groups(); c = int(c)
        r = c - int(a) if o == "+" else c + int(b) if a == "?" else int(a) - c; return chk(r, model(svg))
    if re.search(r"^\d+ \+ \d+ = \d+ \+ \?", q): return n[0] + n[1] - n[2]
    if q.startswith("Find the missing number."): a, w = nums(body)[1:3]; return chk(w - a, model(svg))
    if q == "Find the missing part.": w, p = ring(svg); return w - next(x for x in p if x is not None)
    if q == "Write the 2 parts.": w, p = ring(svg); chk(w, sum(p)); return p
    if q == "Which number is the whole?": T = sorted(int(t) for *_, t in texts(svg)); assert T[0] + T[1] == T[2]; return T[2]
    if re.search(r"How many more make \d+", q):
        a, w = nums(body)[2:4]; chk(w, n[0]); chk(a, tens_ones(svg) if w > 10 else dots(svg, "#d62828")); return w - a
    m = re.search(r"(\d+(?: [+−] \d+)+) =", re.sub(r"^.*?(?:add|subtract)\. ", "", body))
    if m and re.match(r"(Add|Subtract|\d+ [+−] \d+ = \d+\. Use it)", q):
        v = nums(m[1]); r = v[0] + sum(b if o == "+" else -b for o, b in zip(re.findall("[+−]", m[1]), v[1:])); t, o = rods(svg)
        if t: chk((v[0] if "−" in m[1] else v[0] + v[1]), 10 * t + o + dots(svg, "#f5c518"))
        elif "text" not in svg: chk(sum(v) if "−" not in m[1] else v[0], dots(svg, "#d62828", "#f2c300", "#f5c518", "#2f6fd1"))
        return r
    # stories
    if has("1 hour and 5 minutes"): return chk(60 + n[1], model(svg))
    if has("1 hour. 55 minutes"): return chk(60 - n[1], model(svg))
    if has("cars are in 10 spaces"): return chk(n[1] - n[0], sum(near(at(e, "width"), 92) for e in els(svg, "rect")) - sum(fill(e) == "#d62828" for e in els(svg, "rect")) // 2)
    if re.search(r"One half is \d|1 fourth of the eggs is", q):
        c = [e for e in els(svg, "rect")]; return chk(2 if "half" in q else 4, len(c)) * n[-1]
    if has("one half of") or has("One half of") or has("1 fourth of"):
        w = [x for x in n if x != 1][0]; k = len(els(svg, "line")) or dots(svg, "#d62828") or dots(svg, "#333") // 2; chk(w, k); d = 4 if "fourth" in q else 2; assert w % d == 0; return w // d
    if has("bees than ants"): return n[0] - n[1]
    if has("more cars than Omar"): return n[0] + n[1]
    if has("The rest are blue") or has("How many more did Khalid") or has("balloons pop") or has("more stamps") or has("A bike is"):
        return chk(sum(n) if has("more stamps") else abs(n[0] - n[1]), model(svg))
    if has("He wants"): chk(n[0], tens_ones(svg)); return n[1] - n[0]
    if re.search(r"fly away|jump away|jump off|gives away|are taken|are lost", q):
        k = tens_ones(svg) or dots(svg, "#2f6fd1") or len(els(svg, "line")) or sum(fill(e) == "#3f9b3a" for e in els(svg, "ellipse")); return chk(n[0], k) - n[1]
    if re.search(r"red balls and|more children come|cats and|dogs and|more birds come|red, 7 yellow", q):
        k = dots(svg, "#d62828", "#2f6fd1", "#f5c518", "#f2c9a0", "#c98b4a", "#9a9a9a"); return chk(sum(n), k)
    # time
    if q == "What time is it?":
        (h, m), = clocks(svg); assert m == (30 if "half past" in body else 0); return h
    if has("o’clock", "hours"): (a, _), (b, _) = clocks(svg); chk([a, b], [x for x in n]); return (b - a) % 12
    # graphs and charts
    if has("tally marks"): return len(els(svg, "line"))
    if has("chart shows shirts"): r = tally_rows(svg); return r["blue"] - r["red"]
    if "Children" in svg and "Key:" not in svg:
        r = {k: int(v[0]) for k, v in rows_of(svg).items() if v[0].isdigit()}; return r["milk"] - r["juice"] if "more" in q else sum(r.values())
    if "circles do we draw" in q:
        r = {k: int(v[0]) for k, v in rows_of(svg).items() if v and v[0].isdigit()}; c = symbols(svg); k = next(w for w in r if w in q); assert all(c[a] == r[a] for a in r if a != k); return r[k] - c[k]
    if "Key:" in svg:
        c = symbols(svg); m = re.search(r"like (\w+) (or|than) (\w+)", q); a, b = [next(v for k, v in c.items() if w.startswith(k)) for w in (m[1], m[3])]; return a + b if m[2] == "or" else a - b
    if re.search(r"children (like dogs|chose)", q): c = columns(svg); return sum(v for k, v in c.items() if k in q)
    # measuring
    if has("paper clips"): return svg.count("data-clip")
    if has("taller is the red"): C = Counter(fill(e) for e in els(svg, "rect")); return C["#e5484d"] - C["#3b7dd8"]
    if has("cubes tall") or has("cubes long"): return sum(cubes_under(svg)) if "long" in q else sum(fill(e) == "#7cc16b" for e in els(svg, "rect"))
    if has("Order the ribbons"): return sorted(cubes_under(svg))
    if has("Which is longer, A or B") or has("Which is the longest"): c = cubes_under(svg); return "ABC"[c.index(max(c))]
    # shapes
    if has("pentagon", "more sides"): return 5 - len(els(svg, "line"))
    if has("Which drawing is a triangle"): return only(lettered(svg), lambda s: sides_of(s) == (3, True))
    if has("this box have") or has("on each face"): return solid(svg)[2]
    if has("edges"): return solid(svg)[1]
    if has("vertices does") and "<line" in svg: return solid(svg)[0]
    if re.search(r"How many (sides|vertices) does", q): return corners(svg)
    if has("Which shape has 3 sides"): return only(lettered(svg), lambda s: corners(s) == 3)
    if has("Which shape has 5 vertices"): return only(lettered(svg), lambda s: corners(s) == 5)
    if has("not a triangle"): return only(lettered(svg), lambda s: corners(s) != 3)
    if has("have 4 sides"): return sum(len(pts(e)) == 4 for e in els(svg, "polygon"))
    if has("are 3D"): return sum(len(els(s, "polygon")) != 1 for s in parts(svg))
    if has("only flat faces"): return sum(not curved(s) for s in parts(svg))
    if has("is a cylinder"): return only(lettered(svg), lambda s: curved(s) and "<ellipse" in s and "<circle" not in s)
    if has("can roll"): return only(lettered(svg), curved)
    if has("triangles make"): return sum(len(pts(e)) == 3 for e in els(svg, "polygon"))
    if has("squares make"): return len(els(svg, "polygon"))
    if has("arrow comes next"):
        P = re.split(r'<svg x="0" y="1', svg); row, ans = turned(P[0]), dict(zip("ABC", turned(P[1]))); s = {(b - a) % 360 for a, b in zip(row, row[1:])}; assert len(s) == 1; nx = (row[-1] + s.pop()) % 360; return next(k for k, v in ans.items() if v == nx)
    # fractions
    if has("has equal parts"): return only(lettered(svg), fraction)
    if has("cut into equal parts"): f = fraction(svg); assert f; return f[1]
    if has("shows one half"): return only(lettered(svg), lambda s: fraction(s) == (1, 2))
    if has("shows 1 fourth"): return only(lettered(svg), lambda s: fraction(s) == (1, 4))
    if has("shows 3 fourths"): return only(lettered(svg), lambda s: fraction(s) == (3, 4))
    if has("What fraction is colored"): return pick(body, fraction(svg))
    raise ValueError("no way to solve: " + q)
