"""Works out the answers of the Grade 2 mixed review days 19 to 37 again, from the words and the picture on the slide
only (used by mixed_review_check.py). It never reads defs/_g2b_mixed.py."""
import math, re
from mixed_review_check import at, near
DAYS = {"g2": range(19, 38)}
WORDS = dict(zip("two three four five six seven eight nine twenty thirty forty fifty sixty seventy eighty ninety hundred".split(), [2, 3, 4, 5, 6, 7, 8, 9, 20, 30, 40, 50, 60, 70, 80, 90, 100]), one=1)
GREEN, YELLOW, RED = ("#8cc63f", "#3f9b3a"), ("#f2c300", "#f2b705"), ("#d62828", "#e04a3a")

tags = lambda s, t: re.findall(rf"<{t}\b[^>]*>", s)
fill = lambda e: (re.search(r'fill="([^"]+)"', e) or [0, "none"])[1].lower()
words = lambda s: [(at(x, "x"), at(x, "y"), re.sub("<[^>]+>", "", x).strip()) for x in re.findall(r"<text.*?</text>", s, re.S) if re.search(r'\bx="', x)]
ints = lambda s: [int(x) for x in re.findall(r"\d+", s)]


def blocks(s):
    """the number that the base 10 blocks or the counters show"""
    C = [e for e in tags(s, "circle") if at(e, "r") in (14, 15)]
    if C: return sum((100 if fill(e) in GREEN else 10 if fill(e) in YELLOW else 1) for e in C)
    n = 0
    for e in tags(s, "rect"):
        w, h = at(e, "width"), at(e, "height"); f = fill(e)
        if f in GREEN and near(w, h, .1): n += 100
        elif f in YELLOW: n += 10 if h > 5 * w else 1
        elif f in RED and near(w, h, .1): n += 1
    return n


def arrow(s):
    """the number under the arrow of a number line"""
    X = sorted(at(e, "x1") for e in tags(s, "line") if near(at(e, "x1"), at(e, "x2"), .01) and fill(e) == "none" and 'stroke="#222"' in e)
    lab = sorted((x, int(t)) for x, y, t in words(s) if t.isdigit()); (x0, a), (x1, b) = lab[0], lab[-1]; p = ints(re.search(r'<polygon points="([^"]+)"', s).group(1).split(" ")[2].replace(".", " ."))
    tip = float(re.search(r'<polygon points="([^"]+)"', s).group(1).split()[2].split(",")[0]); k = min(range(len(X)), key=lambda i: abs(X[i] - tip))
    assert near(X[k], tip) and near(X[0], x0) and near(X[-1], x1); return a + (b - a) * k // (len(X) - 1), a, b


def clock(s):
    L = [e for e in tags(s, "line") if near(at(e, "x1"), 100, .01) and near(at(e, "y1"), 100, .01)]
    turn = lambda e: math.degrees(math.atan2(at(e, "x2") - 100, 100 - at(e, "y2"))) % 360; size = lambda e: math.hypot(at(e, "x2") - 100, at(e, "y2") - 100)
    short, long = sorted(L, key=size); m = round(turn(long) / 6) % 60; h = turn(short) / 30; assert near((h % 1) * 60, m, 1.5); return int(h) or 12, m


def lengths(s):
    """each ruler: where the thing starts and ends, read from the 2 dotted lines"""
    out = []
    dots = [at(e, "x1") for e in tags(s, "line") if "dasharray" in e]; N = [(x, int(t)) for x, y, t in words(s) if t.isdigit()]
    zero = next(x for x, n in N if n == 0); one = next(x for x, n in N if n == 1) - zero
    return [((a - zero) / one, (b - zero) / one) for a, b in zip(dots[::2], dots[1::2])]


def tally(s):
    """a tally table: {name: number of marks}"""
    names = [t for x, y, t in words(s)][2:]; T = [len(tags(g, "line")) for g in re.findall(r"<g transform.*?</g>", s, re.S)]; return dict(zip(names, T))


def bars(s):
    """a bar graph: {name: value}, read from the scale and the tops of the bars"""
    L = [(at(x, "x"), at(x, "y"), re.sub("<[^>]+>", "", x).strip()) for x in re.findall(r"<text.*?</text>", s, re.S) if re.search(r'\bx="', x)]; F = {int(t): y for x, y, t in L if t.isdigit()}
    big = max(F); per = (F[0] - F[big]) / big; B = [e for e in tags(s, "rect") if "data-cell" in e]; foot = max(at(e, "y") + at(e, "height") for e in B)
    return {t: round((foot - at(e, "y")) / per, 1) for e in B for x, y, t in L if not t.isdigit() and y > foot and near(x, at(e, "x") + at(e, "width") / 2, 5)}


def xmarks(s):
    """a line plot: {length: number of X marks}"""
    X = {x: int(t) for x, y, t in words(s) if t.isdigit()}; out = dict.fromkeys(X.values(), 0)
    for x, y, t in words(s): 
        if t == "X": out[X[min(X, key=lambda k: abs(k - x))]] += 1
    return out


def table(s):
    """a table: {row name: [numbers]}, and the names of the columns"""
    rows = {}
    for x, y, t in words(s): rows.setdefault(y, []).append((x, t))
    R = [[t for x, t in sorted(r)] for y, r in sorted(rows.items())]; return {r[0]: [int(x) for x in r[1:]] for r in R[1:]}, R[0][1:]


def circles(s):
    """a picture graph: {name: number of circles in its row}; the key is above the table"""
    N = [(y, t) for x, y, t in words(s) if x < 70 and y > 130 and not t.startswith("Key")]; C = [at(e, "cy") for e in tags(s, "circle") if at(e, "cy") > 100]
    assert "= 1 child" in s; return {t: sum(near(y - 9, c, 8) for c in C) for y, t in N}


def groups(s):
    """things in equal groups: (how many groups, how many in each)"""
    big = [(at(e, "cx") - at(e, "r"), at(e, "cx") + at(e, "r")) for e in tags(s, "circle") if fill(e) == "#fff8e1"] + [(at(e, "x"), at(e, "x") + at(e, "width")) for e in tags(s, "rect") if fill(e) == "#fff8e1"]
    big += [(min(X), max(X)) for d in re.findall(r'<path d="([^"]+)" fill="#e8f2fb"', s) for X in [[float(p.split(",")[0]) for p in re.findall(r"[\d.]+,[\d.]+", d)]]]
    dots = [at(e, "cx") for e in tags(s, "circle") if fill(e) != "#fff8e1"]; n = [sum(a < x < b for x in dots) for a, b in big]; assert len(set(n)) == 1 and sum(n) == len(dots); return len(n), n[0]


def square_corners(P):
    n = 0
    for i, b in enumerate(P):
        a, c = P[i - 1], P[(i + 1) % len(P)]; n += abs((a[0] - b[0]) * (c[0] - b[0]) + (a[1] - b[1]) * (c[1] - b[1])) < 1
    return n


def solve(q, s, body):
    N = ints(re.sub(r"\d+s\b", "", q) if q.startswith("Estimate") else q.replace("Make 10", "") if "Make 10" in q else re.sub(r"(\d),(\d{3})", r"\1\2", q)); has = lambda *w: all(re.search(x, q, re.I) for x in w); W = [t for x, y, t in words(s)]; T = [int(t) for t in W if t.isdigit()]
    if has(r"^What number is shown"): n = blocks(s); return [n // 10, n % 10, n] if "tens and" in body else n
    if has(r"^Write < or >"): a, b = T[-2:]; assert blocks(s) == a + b; return "<" if a < b else ">"
    if has(r"expanded form"): n = N[0]; assert blocks(s) == n; return [n, n // 100 * 100, n // 10 % 10 * 10, n % 10]
    if has(r"^Read the words"): w = " ".join(W).split(); return sum(WORDS[x] for x in w[w.index("hundred") + 1:]) + 100 * WORDS[w[0]]
    if has(r"(\d+) (more|less) than (\d+)"): a, b = N; assert blocks(s) == b; return b + a if has("more") else b - a
    if has(r"^Find the missing part"): n, *k = ints(body[body.index("part"):]); assert blocks(s) == n; return n - sum(k)
    if has(r"value of the"): d, n = N; assert blocks(s) == n; return d * 10 ** (len(str(n)) - 1 - str(n).index(str(d)))
    if has(r"^Order the numbers"): D = T; V = [D[i] * 100 + D[i + 1] * 10 + D[i + 2] for i in range(0, 9, 3)]; assert W[:3] == ["H", "T", "O"]; return sorted(V, reverse=has("from greatest"))
    if has(r"^Count in \d+s"):
        w = [at(e, "width") for e in tags(s, "rect")][0]; X0 = min(at(e, "x") for e in tags(s, "rect")); at_ = {round((x - X0) // w): int(t) for x, y, t in words(s)}; n = len(tags(s, "rect")); i, a = min(at_.items())
        assert all(a + (k - i) * N[0] == v for k, v in at_.items()); return [a + (k - i) * N[0] for k in range(n) if k not in at_]
    if has(r"Break apart (\d+) into tens"): assert blocks(s) == 10 * sum(fill(e) in YELLOW for e in tags(s, "rect")) // 10 + sum(fill(e) in RED for e in tags(s, "rect")) == N[0]; return [N[0], N[0] // 10 * 10, N[0] % 10]
    if has(r"in a different way"): n, t = ints(body[body.index("picture"):])[:2]; assert sum(fill(e) in YELLOW for e in tags(s, "rect")) == t; return [n, t, sum(fill(e) in RED for e in tags(s, "rect"))]
    if has(r"makes 100 with"): return 100 - N[-1]
    if has(r"arrow closer"): v, a, b = arrow(s); assert {a, b} == set(N); return a if v - a < b - v else b
    if has(r"arrow at"): return arrow(s)[0]
    if has(r"odd or even"): n = len(tags(s, "circle")); assert n == N[-1]; return f"{n // 2} {'odd' if n % 2 else 'even'}"
    if has(r"^Estimate"): a, b = [(x + 5) // 10 * 10 for x in N]; return [a, b, a + b if "+" in q else a - b]
    if has(r"packs"): assert T == [50] * N[1]; return sum(T)
    if has(r"Make 10 first"): a, b = max(N), min(N); C = [fill(e) for e in tags(s, "circle")]; assert [C.count(c) for c in dict.fromkeys(C)] == [a, b]; return [a, 10 - a, b - 10 + a, a + b]
    if has(r"Use a double"): m = min(N); assert len(tags(s, "circle")) == sum(N); return [m, m, max(N) - m, sum(N)]
    if has(r"Think: \d+ \+ \?"): a, b, c, d = N; assert T == [a, b] == [d, c]; return a - b
    if has(r"^Use \d"): a, b, _ = N; f = (lambda x, y: x + y) if "+" in q else (lambda x, y: x - y); return [f(10 * a, 10 * b), f(100 * a, 100 * b)]
    if has(r"^(Work out|Find) \d+ [+−]"):
        if len(N) > 2: t = sum(x // 10 * 10 for x in N); o = sum(x % 10 for x in N); assert t + o == sum(fill(e) in YELLOW + RED for e in tags(s, "rect")); return [t, o, t + o]
        if "Use the jumps" in q: J = [int(t.replace("−", "-")) for t in W if t[0] in "+−-"]; assert abs(sum(J)) == N[1]; return N[0] + sum(J)
        if s and tags(s, "circle"): assert blocks(s) == N[0]
        elif s: assert int("".join(map(str, T[:len(str(N[0]))]))) == N[0] and int("".join(map(str, T[len(str(N[0])):]))) == N[1]
        return N[0] + N[1] if "+" in q else N[0] - N[1]
    # length, money and time
    if has(r"What time is it"): h, m = clock(s); assert ("past" in body) == (m <= 30); return f"{m} minutes past {h}" if m <= 30 else f"{60 - m} minutes to {h % 12 + 1}"
    if has(r"digital clock"): h, m = clock(s); return f"{h}:{m:02d}"
    if has(r"nearest (inch|centimeter)"): (a, b), = lengths(s); return round(b - a)
    if has(r"How tall is the plant"):
        y = next(at(e, "y1") for e in tags(s, "line") if "dasharray" in e); m0 = next(v for x, v, t in words(s) if t == "0"); m1 = next(v for x, v, t in words(s) if t == "1 m"); cm = round((m0 - 8.5 - y) / (m0 - m1) * 100 / 5) * 5; return [cm // 100, cm % 100]
    if has(r"longer is the (pencil|straw) than"): (a, b), (c, d) = lengths(s); return round(b - a) - round(d - c)
    if has(r"^How long is the (pencil|paintbrush)|does not start at 0"): (a, b), = lengths(s); assert near(a, round(a), .02) and near(b, round(b), .02); return round(b) - round(a)
    if has(r"^How much money"):
        n = [int(t[3:]) for t in W if re.fullmatch(r"QR \d+", t)]; c = [int(a) for a, b in zip(W, W[1:]) if b == "dh"]; return [sum(n), sum(c)] if n else sum(c)
    if has(r"^QR \d+ and \d+ dh\. How many dirhams"): return N[0] * 100 + N[1]
    if has(r"^\d+ dh\. How many riyals"): assert blocks(s) == N[0]; return [N[0] // 100, N[0] % 100]
    if has(r"QR \d+ and"): a, b, c, d = N; x = -1 if has("spends") else 1; return [a + x * c, b + x * d]
    if has(r"You pay"): return N[1] - N[0]
    if has(r"^1 (foot|yard) is"): assert sum(ints(t)[0] for t in W if ints(t)) == N[1] * N[2]; return N[1] * N[2]
    if has(r"in 2 weeks"): assert W.count("1 week") == N[0]; return 7 * N[0]
    for big, k in (("year", 12), ("day", 24), ("minute", 60)):
        if has(rf"\d+ {big}s? and \d+"): return N[0] * k + N[1]
    # groups, graphs and shapes
    if has(r"in the array"): C = [(at(e, "cx"), at(e, "cy")) for e in tags(s, "circle")]; r = len({y for x, y in C}); return [r, len(C) // r, len(C)]
    if has(r"Count all the squares"): R = [e for e in tags(s, "rect") if fill(e) == "white"]; r = len({at(e, "y") for e in R}); return [r, len(R) // r, len(R)]
    if has(r"^Each (bag|plate)"): g, e = groups(s); return [g, e, g * e]
    if has(r"Each (box|nest) has"): g, e = groups(s); assert [g, e] == N; return [e] * g + [g * e]
    if has(r"equal groups"): assert len(tags(s, "circle")) == N[0]; return N[0] // N[1]
    if has(r"crayons are 6 inches"): return xmarks(s)[6]
    if has(r"How many ribbons are there"): return sum(xmarks(s).values())
    if has(r"longer is the brush"): t, _ = table(s); return t["brush"][0] - t["pen"][0]
    if has(r"pencils are 8 inches"): t, _ = table(s); return sum(v == [8] for v in t.values())
    if has(r"have a dog than a fish"): c = circles(s); return c["Dog"] - c["Fish"]
    if has(r"chose apple or pear"): c = circles(s); return c["Apple"] + c["Pear"]
    if has(r"How many counters do we draw for (\w+)"):
        w = re.search(r"draw for (\w+)", q)[1]; c = circles(s) if "Tally" not in s else {}
        if "Tally" in s: return len(tags(re.search(r"<g transform.*?</g>", s, re.S)[0], "line"))
        given = {t: int(n) for t, n in zip(W, W[1:]) if n.isdigit()}; assert c.pop(w) == 0 and all(given[k] == v for k, v in c.items()); return given[w]
    if has(r"swim than jump"): b = bars(s); return round(b["Swim"] - b["Jump"])
    if has(r"books did they read"): return round(sum(v for k, v in bars(s).items()))
    if has(r"Where does the bar for (\w+)"): w = re.search(r"bar for (\w+)", q)[1]; return int(W[W.index(w) + 1])
    if has(r"children chose blue"): return tally(s)["Blue"]
    if has(r"children are there in all"): return sum(tally(s).values())
    if has(r"children swim"): t, _ = table(s); return [*t["Swim"], sum(t["Swim"])]
    if has(r"in Class B"): t, c = table(s); V = [r[c.index("Class B")] for r in t.values()]; return [*V, sum(V)]
    if has(r"more fourths"): R = tags(s, "rect"); assert len(R) == 4; return sum(fill(e) == "white" for e in R)
    if has(r"thirds are shaded"):
        assert len(tags(s, "line")) == 3; big = re.search(r"A 96 96 0 (\d) 1", s)[1]; return 2 if big == "1" else 1
    if has(r"Circle all the right angles"):
        out = []
        L = tags(s, "line")
        for l, e, f in zip("ABCD", L[::2], L[1::2]):
            u, v = [(at(x, "x2") - at(x, "x1"), at(x, "y2") - at(x, "y1")) for x in (e, f)]
            if abs(u[0] * v[0] + u[1] * v[1]) < 60: out.append(l)
        return out
    if has(r"right angles does"): return square_corners([tuple(map(float, p.split(","))) for p in re.search(r'points="([^"]+)"', s)[1].split()])
    if has(r"Count the sides"): n = len(re.search(r'points="([^"]+)"', s)[1].split()); return f"{n} {dict(zip((3, 4, 5, 6), ('triangle', 'square', 'pentagon', 'hexagon')))[n]}"
    # stories: what happens to the numbers
    if has(r"sells \d+ pens"): a, b, c = N; return [a, b, a - b, a - b, c, a - b + c]
    if has(r"cups break"): a, b, c = N; return [a, b, a + b, a + b, c, a + b - c]
    if has(r"Now (she|he) has"): return N[1] - N[0]
    if has(r"much longer|much shorter"): return max(N) - min(N)
    if has(r"cm longer"): return N[0] + N[1]
    if has(r"cm shorter"): return N[0] - N[1]
    if has(r"left|cut off|take away"): return N[0] - N[1]
    if has(r"together|are there\?|more\. How"): return N[0] + N[1]
    raise ValueError("no way to solve: " + q)
