"""The data types' params (lessons/regen/strands/data2.js), read from the lesson problem's own picture and words.

    wording(type, text, svg) -> params ({} when the problem is not one the type makes: the match is then left out)
    ok(type, text, svg)      -> does this problem belong to this type?

The picture gives the scene, S: a table (its rows, columns and totals), a line graph (its scale, its x labels, its lines), or
a chart read by charts_params (bars, blocks, a picture graph, tally marks). The words give the question as a template: {a}
{b} {c} stand for rows (or x labels), {s} {t} for columns (or lines), {n} for a number to replace, and `ask` says what to
work out. So the new problem keeps the lesson's own look and words, with new numbers.
"""
import html
import re
import xml.etree.ElementTree as ET

import charts_params as cp

NUM = re.compile(r"^\d[\d,]*$")
HEAD = "#dcebfa"
FULL = cp.FULL


def _n(s):
    return int(str(s).replace(",", ""))


def _split(text):
    """(question, work): the words before and after the bar; a Check box has only the second part"""
    q, _, w = (" " + text + " ").partition(" | ")
    q, w = q.strip(), w.strip()
    if not q:
        q, w = w, ""
        m = re.match(r"(.*?[.?])\s*(?:\[PIC\])?\s*([a-z ]*)$", q)
        if m and "[PIC]" in q:
            q, w = m.group(1).strip(), m.group(2).strip()
    q = re.sub(r"\s*\[PIC\]\s*", " ", q).strip()
    return q, re.sub(r"\s*\[PIC\]\s*", " ", w).strip()


# ---------------------------------------------------------------- the picture, flat
def _tree(svg):
    s = re.sub(r"\sxmlns(:\w+)?=\"[^\"]*\"", "", svg or "")
    s = re.sub(r"&(?!amp;|lt;|gt;|quot;|apos;|#)", "&amp;", s)
    try:
        return ET.fromstring("<r>" + s + "</r>")
    except ET.ParseError:
        return None


def _f(v, d=0.0):
    try:
        return float(v)
    except (TypeError, ValueError):
        return d


def flat(svg):
    """every shape and text with its place on the whole picture (inside pictures and moved groups worked out)"""
    root, out = _tree(svg), []
    if root is None:
        return out

    def walk(e, dx, dy, k, top, depth):
        tag = e.tag
        if tag == "g":
            m = re.search(r"translate\(([-\d.]+)[ ,]+([-\d.]+)\)", e.get("transform", ""))
            if m:
                dx, dy = dx + k * float(m.group(1)), dy + k * float(m.group(2))
        if tag == "svg":
            depth += 1
            if depth > 1:
                dx, dy = dx + k * _f(e.get("x")), dy + k * _f(e.get("y"))
                vb = [float(x) for x in (e.get("viewBox") or "").split()]
                if len(vb) == 4 and vb[2]:
                    k2 = _f(e.get("width"), vb[2]) / vb[2]
                    dx, dy, k = dx - k * k2 * vb[0], dy - k * k2 * vb[1], k * k2
        if e.get("opacity") == "0" or e.get("fill-opacity") == "0":
            return
        a = dict(e.attrib)
        X = lambda v: dx + k * _f(v)
        Y = lambda v: dy + k * _f(v)
        o = dict(t=tag, fill=(a.get("fill") or "").lower(), stroke=(a.get("stroke") or "").lower(), sw=_f(a.get("stroke-width"), 1), depth=depth, a=a)
        if tag == "rect":
            o.update(x=X(a.get("x")), y=Y(a.get("y")), w=k * _f(a.get("width")), h=k * _f(a.get("height")))
            out.append(o)
        elif tag == "text":
            w = re.sub(r"\s+", " ", "".join(e.itertext())).strip()
            o.update(x=X(a.get("x")), y=Y(a.get("y")), fs=k * _f(a.get("font-size"), 20), fw=a.get("font-weight", "400"), an=a.get("text-anchor", "start"),
                     rot="rotate" in a.get("transform", ""), w=w)
            out.append(o)
        elif tag == "line":
            o.update(x1=X(a.get("x1")), y1=Y(a.get("y1")), x2=X(a.get("x2")), y2=Y(a.get("y2")))
            out.append(o)
        elif tag in ("polyline", "path"):
            p = [float(v) for v in re.findall(r"-?[\d.]+", a.get("points") or a.get("d") or "")]
            o["pts"] = [(X(p[i]), Y(p[i + 1])) for i in range(0, len(p) - 1, 2)]
            out.append(o)
        elif tag == "circle":
            o.update(x=X(a.get("cx")), y=Y(a.get("cy")), r=k * _f(a.get("r")))
            out.append(o)
        elif tag == "polygon":
            out.append(o)
        for c in e:
            walk(c, dx, dy, k, top, depth)
    for e in root:
        walk(e, 0, 0, 1, None, 0)
    return out


def inner(svg):
    """the pictures inside a picture (a table beside a chart), each as its own svg text"""
    root = _tree(svg)
    if root is None:
        return []
    out = []
    for e in root.iter("svg"):
        kids = [c for c in e if c.tag == "svg"]
        if not kids:
            out.append(re.sub(r" />", "/>", ET.tostring(e, encoding="unicode")))
    return out


# ---------------------------------------------------------------- tables
def grids(F):
    """the tables in a picture: rows of cells {w: the words, n: tally lines, fill, dash}"""
    R = [o for o in F if o["t"] == "rect" and o["stroke"] in ("#222", "#222222", "black") and o["w"] >= 44 and 28 <= o["h"] <= 130]
    rows = {}
    for r in R:
        rows.setdefault(round(r["y"] / 3), []).append(r)
    rows = [sorted({(round(c["x"]), round(c["w"])): c for c in v}.values(), key=lambda c: c["x"]) for k, v in sorted(rows.items())]
    tabs = []
    for row in rows:
        # cut a row where the cells do not touch (two tables side by side)
        cur = [row[0]]
        parts = [cur]
        for c in row[1:]:
            if abs(c["x"] - (cur[-1]["x"] + cur[-1]["w"])) > 5:
                cur = [c]
                parts.append(cur)
            else:
                cur.append(c)
        for p in parts:
            if len(p) < 2:
                continue
            for T in tabs:
                l = T[-1]
                if len(l) == len(p) and abs(l[0]["x"] - p[0]["x"]) < 4 and abs(l[0]["y"] + l[0]["h"] - p[0]["y"]) < 5:
                    T.append(p)
                    break
            else:
                tabs.append([p])
    texts = [o for o in F if o["t"] == "text"]
    lines = [o for o in F if o["t"] == "line" and "round" in o["a"].get("stroke-linecap", "")]
    out = []
    for T in tabs:
        if len(T) < 2:
            continue
        g = []
        for row in T:
            cells = []
            for c in row:
                inn = lambda x, y: c["x"] < x < c["x"] + c["w"] and c["y"] < y < c["y"] + c["h"] + 2
                w = [t for t in texts if inn(t["x"], t["y"] - t["fs"] * 0.3)]
                cells.append(dict(w=" ".join(t["w"] for t in w), fs=w[0]["fs"] if w else 0, col=w[0]["fill"] if w else "", fill=c["fill"],
                                  n=sum(1 for l in lines if inn((l["x1"] + l["x2"]) / 2, (l["y1"] + l["y2"]) / 2)), x=c["x"], y=c["y"], cw=c["w"], h=c["h"]))
            g.append(cells)
        out.append(g)
    return out


def read_table(svg):
    """S (rows, columns, the totals row and column), the values ({(r, c): v}), the blank cells and the lettered cells"""
    F = flat(svg)
    G = grids(F)
    if len(G) == 2 and all(len(g) == len(G[0]) and len(g[0]) == 2 for g in G) and [r[0]["w"] for r in G[0]] == [r[0]["w"] for r in G[1]]:
        # two small tables with the same rows: one table of 2 columns, headed by the words above each
        tops = [[t for t in F if t["t"] == "text" and g[0][0]["x"] < t["x"] < g[0][1]["x"] + g[0][1]["cw"] and t["y"] < g[0][0]["y"]] for g in G]
        if all(tops):
            g = [[a[0], a[1], b[1]] for a, b in zip(*G)]
            g[0] = [g[0][0]] + [dict(c, w=t[0]["w"]) for c, t in zip(g[0][1:], tops)]
            G = [g]
    G = [g for g in G if g[0][0]["fill"] == HEAD or g[0][1]["fill"] == HEAD]
    if len(G) != 1:
        return None
    g = G[0]
    if len(g) < 2 or not 2 <= len(g[0]) <= 5:
        return None
    if any(c["n"] for row in g for c in row):
        return None                                    # tally marks: a tally chart
    head, body = [c["w"] for c in g[0]], g[1:]
    rows = [r[0]["w"] for r in body]
    if len(rows) > 7 or not all(rows) or not all(head[1:]):
        return None
    tr = 1 if len(rows) > 1 and rows[-1] == "Total" else 0
    tc = 1 if len(head) > 2 and head[-1] == "Total" else 0
    V, bl, let = {}, [], {}
    for i, r in enumerate(body):
        for j, c in enumerate(r[1:]):
            if NUM.match(c["w"]):
                V[(i, j)] = _n(c["w"])
            elif c["w"] in ("", "?"):
                bl.append([i, j])
            elif c["w"] in ("a", "b"):
                bl.append([i, j])
                let["%d,%d" % (i, j)] = c["w"]
            else:
                return None
    if not V:
        return None
    S = dict(k="table", hd=head[0], rows=rows[:-1] if tr else rows, cols=head[1:-1] if tc else head[1:], tr=tr, tc=tc,
             rf=body[0][0]["fill"] or "white", fs=round(max(c["fs"] for r in g for c in r)))
    if any(NUM.match(x) for x in S["rows"]):
        S["num"] = 1
    return S, V, bl, let


def solve(S, V):
    """every cell of the table with its totals, worked out from the numbers it shows"""
    n, m = len(S["rows"]), len(S["cols"])
    W = dict(V)
    for _ in range(12):
        for i in range(n + 1):
            for line in ([(i, j) for j in range(m + 1)], ) if (i < n or S["tr"]) and S["tc"] else ():
                miss = [p for p in line if p not in W]
                if len(miss) == 1:
                    p = miss[0]
                    W[p] = sum(W[q] for q in line[:-1]) if p == line[-1] else W[line[-1]] - sum(W[q] for q in line[:-1] if q != p)
        for j in range(m + 1):
            for line in ([(i, j) for i in range(n + 1)], ) if (j < m or S["tc"]) and S["tr"] else ():
                miss = [p for p in line if p not in W]
                if len(miss) == 1:
                    p = miss[0]
                    W[p] = sum(W[q] for q in line[:-1]) if p == line[-1] else W[line[-1]] - sum(W[q] for q in line[:-1] if q != p)
    return W


# ---------------------------------------------------------------- line graphs
def read_line(svg):
    F = flat(svg)
    T = [o for o in F if o["t"] == "text"]
    end = [t for t in T if t["an"] == "end" and NUM.match(t["w"]) and not t["rot"]]
    if len(end) < 4:
        return None
    end.sort(key=lambda t: _n(t["w"]))
    v = [_n(t["w"]) for t in end]
    step = v[1] - v[0]
    if step <= 0 or any(b - a != step for a, b in zip(v, v[1:])) or v[0] != 0:
        return None
    mid = lambda t: t["y"] - t["fs"] * 0.36
    y0, yt = mid(end[0]), mid(end[-1])
    per = (y0 - yt) / v[-1]
    below = [t for t in T if t["y"] > y0 + 6 and not t["rot"] and t["an"] == "middle"]
    if not below:
        return None
    ty = min(t["y"] for t in below)
    xt = sorted([t for t in below if abs(t["y"] - ty) < 4], key=lambda t: t["x"])
    if not 4 <= len(xt) <= 13:
        return None
    ser = []
    for o in F:
        if o["t"] not in ("polyline", "path") or len(o.get("pts") or []) < 4 or o["fill"] not in ("none", ""):
            continue
        if o["t"] == "path" and re.search(r"[VHACQZ]", o["a"].get("d", "")):
            continue
        ser.append(o)
    if not 1 <= len(ser) <= 2:
        return None
    V, S2, hole = [], [], []
    for o in ser:
        row = []
        for i, t in enumerate(xt):
            p = [q for q in o["pts"] if abs(q[0] - t["x"]) < 5]
            v0 = (y0 - p[0][1]) / per if p else None
            if v0 is not None:                         # a point drawn on a line, half or a quarter of the way: its own number
                near = round(v0 / step * 4) / 4 * step
                v0 = near if abs(v0 - near) < 0.06 * step else round(v0, 1)
                v0 = int(v0) if float(v0).is_integer() else v0
            row.append(v0)
        V.append(row)
        S2.append(dict(c=o["stroke"]))
    if any(sum(x is not None for x in r) < 4 for r in V):
        return None
    for i in range(len(xt)):
        if all(r[i] is None for r in V):
            hole.append(i)
    if any(x is None for r in V for i, x in enumerate(r) if i not in hole):
        return None
    xs = [t["w"] for t in xt]
    title = [t for t in T if t["y"] < yt + 2 and t["an"] == "middle" and not t["rot"] and t["fw"] == "700"]
    names = [t for t in T if t["an"] == "start" or (t["fill"] in [s["c"] for s in S2] and not t["rot"] and t["y"] < ty)]
    if len(ser) == 2:
        for s in S2:
            w = [t for t in names if t["fill"] == s["c"] and re.fullmatch(r"[A-Z][a-z]+", t["w"])]
            if not w:
                w = [t for t in names if re.fullmatch(r"[A-Z][a-z]+", t["w"])]
                w = w[len([z for z in S2 if "n" in z]):][:1]
            if not w:
                return None
            s["n"] = w[0]["w"]
    xl = [t for t in below if t["y"] > ty + 8]
    yl = [t for t in T if t["rot"]]
    vert = {round(o["x1"]) for o in F if o["t"] == "line" and abs(o["x1"] - o["x2"]) < 0.5 and o["stroke"].startswith("#b9c")}
    hor = {round(o["y1"], 0) for o in F if o["t"] == "line" and abs(o["y1"] - o["y2"]) < 0.5 and o["stroke"].startswith("#b9c")}
    S = dict(k="line", rows=xs, step=step, top=v[-1], ser=S2, cols=[s.get("n", "") for s in S2], mk="dot" if any(o["t"] == "circle" for o in F) else "x",
             minor=1 if len(hor) > len(v) + 2 else 0, w=round(max(t["x"] for t in xt) - min(t["x"] for t in xt)), h=round(y0 - yt), fs=round(end[0]["fs"]))
    if title:
        S["title"] = title[0]["w"]
    if xl:
        S["xl"], S["xc"] = xl[0]["w"], xl[0]["fill"] or "#222"
    if yl:
        S["yl"], S["yc"] = yl[0]["w"], yl[0]["fill"] or "#222"
    ok = [[x for x in r if x is not None] for r in V]
    S["dir"] = 1 if all(b >= a for r in ok for a, b in zip(r, r[1:])) else -1 if all(b <= a for r in ok for a, b in zip(r, r[1:])) else 0
    if re.search(r"height", S.get("yl", "").lower()):
        S["dir"] = 1                                   # a plant or a tree does not shrink
    if len(ok) == 2 and all(a >= b for a, b in zip(*ok)):
        S["over"] = 1
    if any(r[0] == 0 for r in ok):
        S["z"] = 1
    return S, V, hole


# ---------------------------------------------------------------- the words
def _low(own, word):
    return "low" if word[:1].islower() and own[:1].isupper() else "cap" if word[:1].isupper() and own[:1].islower() else ""


def names(q, S):
    """(template, rows named, columns named) or None when it names too many"""
    spans = []

    def add(s, e, kind, i, own, word):
        if not any(not (e <= a or s >= b) for a, b, *_ in spans):
            spans.append((s, e, kind, i, _low(own, word)))
    line = S["k"] == "line"
    numeric = all(NUM.match(x) for x in S["rows"])
    cols = S["cols"] if len(S["cols"]) > 1 else []
    for kind, L in (("s", cols), ("a", S["rows"])):
        for own in sorted(L, key=len, reverse=True):
            i = L.index(own)
            if kind == "a" and numeric:
                if not line:
                    continue
                pats = [r"(?<=\b(?:day|week|year) )" + own + r"\b", r"(?<=\bminute )" + own + r"\b", r"(?<=\d to )" + own + r"\b",
                        r"\b" + own + r"(?= (?:o'clock|o’clock|and a half|hours?\b|weeks?\b|minutes?\b))"]
            else:
                f = FULL.get(own.lower().rstrip("."))
                pats = [r"(?<![\w-])" + re.escape(x) + r"(?=s?(?![\w-]))" for x in ([f] if f else []) + [own]]
                if own.lower().endswith("s") and len(own) > 4:
                    pats.append(r"(?<![\w-])" + re.escape(own[:-1]) + r"(?![\w-])")
            for p in pats:
                try:
                    it = list(re.finditer(p, q, flags=re.I))
                except re.error:
                    it = []
                    for m in re.finditer(own, q):
                        if re.search(r"(?:day|week|year|minute|\d to) $", q[:m.start()]):
                            it.append(m)
                for m in it:
                    if m.group(0) == "Circle" and (m.start() == 0 or q[m.start() - 2] in ".?!"):
                        continue
                    add(m.start(), m.end(), kind, i, own, m.group(0))
    spans.sort()
    rs, cs, res, last = [], [], "", 0
    for s, e, kind, i, case in spans:
        L, keys = (rs, "abcd") if kind == "a" else (cs, "stuv")
        if i not in L:
            L.append(i)
        if len(L) > 3:
            return None
        res += q[last:s] + "{" + keys[L.index(i)] + case + "}"
        last = e
    return res + q[last:], rs, cs


MORE = r"how many more|how much (?:warmer|taller|more|higher|longer)|difference|more [\w ]+ than"
LESS = r"how many fewer|how much (?:colder|shorter|less)|fewer [\w ]+ than"


def ask_of(tq, rs, cs, S):
    """what a question (or a claim) works out: (op) or None"""
    q = re.sub(r"\{\w+\}", "X", tq).lower()
    two = len(S["cols"]) > 1
    a, s = len(rs), len(cs)
    if re.search(r"\{a\w*\} (?:o.clock |hours? |weeks? )?to (?:week |day |minute |year )?\{b", tq):
        if two and s != 1:
            return None
        if re.search(r"fall|fell|down|lose|lost", q):
            return "fall"
        return "rise" if re.search(r"gr[eo]w|up|taller|rise", q) else None
    if re.search(r"estimate|and a half", q):
        return "est" if a == 1 and not two else None
    if re.search(LESS, q) or re.search(MORE, q) or re.search(r"\bmore \w+ chose x|x has x more", q):
        less = bool(re.search(LESS, q))
        if a == 2 and s == 0 and not two:
            return "less" if less else "more"
        if a == 2 and s == 0 and two:
            return None if less else "moreT"
        if a == 2 and s == 1:
            return None if less else "more"
        if s == 2 and a == 1:
            return "lessS" if less else "moreS"
        if s == 2 and a == 0 and S["k"] == "table":
            return "moreC"
        return None
    if re.search(r"more than|above|exact|both|most|least|fewest|greatest", q):
        return None
    if re.search(r"in all|altogether|\btotal\b|in the table|in the class", q):
        if a == 0 and s == 0 and not two:
            return "total"
        if a == 0 and s == 1:
            return "totC"
        if a == 0 and s == 0 and two:
            return "grand"
        if a == 1 and s == 0 and two:
            return "totR"
        if a == 2 and not two:
            return "sum"
        return None
    if a == 1 and (s == 1 or not two):
        return "one"
    if a == 1 and two and s == 0 and S["k"] == "table":
        return "totR"
    if a == 2 and not two and re.search(r"x (?:and|or) x", q):
        return "sum"
    if a == 0 and s == 1 and re.search(r"how many", q) and S["k"] == "table":
        return "totC"
    return None


UNIT = r"[A-Za-z°][\w°-]*(?: [a-z][\w-]*)?"


def unit_of(w, S):
    """the printed words after the box (never a row's own name)"""
    if w and re.fullmatch(UNIT, w) and w.lower() not in [r.lower() for r in S["rows"]] and w not in ("True False", "Yes No"):
        return w
    return ""


def choice_look(w, S):
    """the names to circle, as the lesson shows them: circle (side by side) or list (A, B, C)"""
    if re.search(r"\ba\) ", w):
        return "list"
    return "circle"


def _claim(q, w, S, V):
    """one statement of a claim: {q: its template with {n}, o: what it says}"""
    got = names(q, S)
    if not got:
        return None
    tq, rs, cs = got
    ql = re.sub(r"\{\w+\}", "X", tq).lower()
    if re.fullmatch(r"X is (?:warmer|taller|bigger) than X in X\.?", re.sub(r"\{\w+\}", "X", tq)) and len(cs) == 2 and len(rs) == 1:
        return dict(q=tq, o="cmpS", nm=1, ns=2)
    if re.search(r"the most|the tallest", ql) and len(rs) == 1 and not re.search(r"\d", tq) and not cs and len(S["cols"]) < 2:
        return dict(q=tq, o="isMost", nm=1, ns=0)
    m = re.fullmatch(r"(1 \w+ stands for )\d+ \w+\.", tq)
    if m and S["k"] == "pict":
        return dict(q=m.group(1) + "{n} {unit}.", o="key", nm=0, ns=0)
    nums = [m for m in re.finditer(r"(?<![\w{])\d[\d,]*(?![\w}])", tq)]
    if len(nums) != 1:
        return None
    o = ask_of(tq, rs, cs, S) if not re.search(r"(?<!than )\bexactly\b", ql) else None
    if re.search(r"^\d+ children came on X", ql) and len(rs) == 1 and len(S["cols"]) < 2:
        o = "one"
    if re.search(r"\b\d+ (?:people|children) came on X|^(?:the )?\d", ql) and len(rs) == 1 and len(S["cols"]) > 1 and not cs:
        o = "totR"
    if re.search(r"^the \{s\w*\} total is", tq, flags=re.I):
        o = "totC"
    if o not in ("one", "more", "total", "totR", "totC", "grand", "moreS", "moreT", "rise", "sum"):
        if not o and re.search(r"x has \d+ more \w+ than x|x more than x", ql):
            o = "more"
        else:
            return None
    m = nums[0]
    return dict(q=tq[:m.start()] + "{n}" + tq[m.end():], o=o, nm=len(rs), ns=len(cs))


SAY = re.compile(r"^((?:[A-Z][a-z]+) (?:says|said):?) “(.+?)” ?(.*)$")


def rows_of(q, S):
    n = names(q, S)
    return n[1] if n else []


def _chart(S, kind):
    """a chart's style as a scene: its rows, its colors (cs), a picture graph's key (kk)"""
    S = dict(S)
    if S.get("cols"):
        S["cs"] = S["cols"]
    if kind == "pict":
        S["kk"] = S["k"]
    S.update(k=kind, rows=S.pop("cats"))
    S["cols"] = [""]
    return S


def scene(svg):
    """(S, V as rows x columns with None where nothing is shown, extra) for any data picture"""
    if not svg or not svg.strip():
        return None
    got = read_line(svg)
    if got:
        S, V, hole = got
        return S, [[V[j][i] for j in range(len(V))] for i in range(len(S["rows"]))], dict(hole=hole)
    got = read_table(svg)
    if got:
        S, V, bl, let = got
        W = solve(S, V)
        n, m = len(S["rows"]), len(S["cols"])
        return S, [[W.get((i, j)) for j in range(m)] for i in range(n)], dict(bl=bl, let=let, shown=V)
    if cp.read_dbar(svg):
        S, V = cp.read_dbar(svg)
        if not S.get("keys"):
            return None
        S = _chart(S, "dbar")
        S["cols"] = S.pop("keys")
        return S, [[V[j][i] for j in range(2)] for i in range(len(S["rows"]))], {}
    ins = inner(svg)
    one = ins[0] if len(ins) == 1 else svg
    for kind, f in (("pict", cp.read_pict), ("bar", cp.read_bar)):
        try:
            got = f(one)
        except Exception:
            got = None
        if got and got[0].get("cats"):
            S, V = got
            S = _chart(S, kind)
            return S, [[v] for v in V], {}
    if len(ins) <= 1:
        got = cp.read_tally(svg)
        if got and got[0].get("cats"):
            S, V = got
            return dict(_chart(S, "tally"), cols=[""]), [[v] for v in V], {}
    return None


def _value(o, V, rs, cs):
    """what the lesson's own numbers give (the check of a match, and the size of its numbers)"""
    c = cs[0] if cs else 0
    v = lambda i, j=None: V[i][c if j is None else j]
    if o == "one":
        return v(rs[0])
    if o in ("more", "fall"):
        return v(rs[0]) - v(rs[1])
    if o in ("less", "rise"):
        return v(rs[1]) - v(rs[0])
    if o == "moreT":
        return sum(V[rs[0]]) - sum(V[rs[1]])
    if o == "moreS":
        return V[rs[0]][cs[0]] - V[rs[0]][cs[1]]
    if o == "lessS":
        return V[rs[0]][cs[1]] - V[rs[0]][cs[0]]
    if o == "moreC":
        return sum(r[cs[0]] for r in V) - sum(r[cs[1]] for r in V)
    if o == "totR":
        return sum(V[rs[0]])
    if o in ("totC", "total"):
        return sum(r[c] for r in V)
    if o == "grand":
        return sum(map(sum, V))
    if o == "sum":
        return sum(v(i) for i in rs)
    return None


def _halfway(S, V, rs=None):
    st = S.get("step") or S.get("kk")
    if not st or S.get("f") == "k":
        return 0
    return 1 if any(x is not None and abs(x / st - round(x / st)) > 1e-6 for i, r in enumerate(V) for x in r if rs is None or not rs or i in rs) else 0


def base(S, V):
    xs = [x for r in V for x in r if x is not None]
    P = dict(S=S, M=int(max(xs)) if xs else 0)
    return P


def read(text, svg):
    r = _read(text, svg)
    if r and r[0] == "data_key" and r[1]["k"] == 1:
        return None                                    # 1 circle = 1: the answer stands in the question
    if r and r[1].get("S", {}).get("k") == "dbar" and r[0] != "data_read":
        return None
    return r


def _read(text, svg):
    """(type, params) of a data problem, or None"""
    q, w = _split(text)
    q = re.sub(r"^(?:Write the totals|Check the scale)\. ", "", q)
    sc = scene(svg)
    if re.match(r"Read the bar\.(?: ?\[PIC\])?$", q) and not sc:
        g = cp.read_bar(svg, False, 1)
        if g:
            S = _chart(g[0], "bar")
            return "data_read", dict(S=S, M=max(g[1]), h=1 if max(g[1]) % S["step"] else 0, q="Read the bar.", asks=[dict(o="one")], nn=1)
    d = draw(q, w, svg)
    if d:
        return d
    if not sc:
        return groups(q, w, svg) or keymath(q, w, svg)
    # ---- circle all with more than a number: a drawing on the chart, checked by the teacher
    m = re.match(r"(Circle all the \w+ (?:chosen by|with) more than )(\d+)( \w+\.)$", q)
    if m and sc[0]["k"] in ("bar", "pict") and len(sc[0]["cols"]) == 1:
        P = base(sc[0], sc[1])
        return "data_pick", dict(P, q=m.group(1) + "{n}" + m.group(3), ask="all", h=_halfway(sc[0], sc[1]))
    if DRAW.match(q) and not (q == "Complete the table." and sc[0]["k"] == "table"):
        return None
    S, V, x = sc
    if any(v is None for i, r in enumerate(V) for v in r) and not x.get("hole") and not (x.get("bl") and re.search(r"^\{?T?|", q)):
        return None
    P = base(S, V)
    # ---- a table with empty (or lettered) cells to fill
    if S["k"] == "table" and x["bl"]:
        shown = x["shown"]
        cells = [tuple(b) for b in x["bl"]]
        W = solve(S, shown)
        if all(c in W for c in cells) and (S["tr"] or S["tc"]):
            if x["let"]:
                if re.match(r"Find (?:the missing (?:number|total) [ab]|a and b)\.$", q):
                    ls = [l for l in ("a", "b") if re.search(r"\b" + l + r"\b", q)]
                    return "data_fill", dict(P, q=q, bl=x["bl"], let=x["let"], ask=ls)
            elif re.match(r"(?:Find|Complete|1\. Write|Fill)", q) and not re.search(r"2 ways|\b2\.", q):
                n = names(q, S)
                if n and len(n[1]) == 1 and len(cells) == 1 and cells[0] == (n[1][0], len(S["cols"])):
                    return "data_fill", dict(P, q=n[0], bl=x["bl"], nm=n[1])
                if n and not n[1]:
                    return "data_fill", dict(P, q=q, bl=x["bl"])
            return None
        # one missing row, its total told in the words
        m = re.match(r"(.*?)(\d[\d,]*)( .*? from .*? to .*?\. Find .*)$", q)
        if m and len(cells) == 1 and len(S["cols"]) == 1:
            n = names(re.sub(r"from \w+ to \w+", lambda k: k.group(0).upper(), q), S)
            tail = re.search(r"Find .*$", q).group(0)
            nt = names(tail, S)
            if nt and nt[1] == [cells[0][0]]:
                return "data_read", dict(P, q=q[:m.start(2)] + "{n}" + q[m.end(2):], asks=[dict(o="miss", u=unit_of(w, S))], bl=x["bl"], fix=[cells[0][0]])
        m = re.match(r"(\d[\d,]*) (.*?) \((\w+) and (\w+)\)\. Find .*$", q)
        if m and len(cells) == 1 and len(S["cols"]) == 1 and m.group(3) in S["rows"] and m.group(4) in S["rows"]:
            two = [S["rows"].index(m.group(3)), S["rows"].index(m.group(4))]
            if cells[0][0] in two:
                o = [i for i in two if i != cells[0][0]][0]
                return "data_read", dict(P, q="{n}" + q[m.end(1):], asks=[dict(o="miss2", u=unit_of(w, S))], bl=x["bl"], fix=[cells[0][0], o])
        # any other question reads the cells that are there: the empty one stays empty
        if len(S["cols"]) > 1 or len(cells) > 1:
            return None
        P["bl"] = x["bl"]
        P["M"] = max(shown.values())
        V = [[0 if v is None else v for v in r] for r in V]
    P["h"] = _halfway(S, V)
    # ---- claims: Tiny says ..., True or False, for one line or for each
    q = re.sub(r"^(Tiny says) (\d+ \w+ came on \w+\.) Is Tiny right\?", r"\1: “\2” Is Tiny right?", q)
    m = SAY.match(q)
    tf = "True" if re.search(r"\bTrue False\b", w) or re.search(r"\bTrue or False\b", q) else "Yes" if re.search(r"\bYes No\b", w) else ""
    if m and tf:
        c = _claim(m.group(2), w, S, V)
        if c:
            lead = re.sub(r" ?(?:Explain why\.|Explain\.|Complete the sentence\.|Write the winner\.)", "", m.group(3)).strip()
            P["h"] = _halfway(S, V, rows_of(m.group(2), S))
            return "data_claim", dict(P, who=m.group(1).split()[0], cl=[c], tf=tf, tail=lead or ("Circle %s." % ("True or False" if tf == "True" else "Yes or No")))
        return None
    if tf == "True" and re.search(r"for each|each one", q):
        cl = [_claim(y.strip(), "", S, V) for y in w.split("True False") if y.strip()]
        cl = [c for c in cl if c]
        if len(cl) >= 2:
            return "data_claim", dict(P, cl=cl, tf=tf, q=q)
        return None
    if tf == "True":
        st = re.sub(r"\s*(?:Circle True or False[.:]?|True or false\?|Explain\.)\s*", " ", q).strip()
        c = _claim(st, w, S, V)
        if c:
            return "data_claim", dict(P, cl=[c], tf=tf, tail="Circle True or False.")
        m2 = names(st, S)
        if m2 and len(m2[1]) == 3 and re.search(r"more .* on \{a\w*\} and \{b\w*\} together than on \{c\w*\}\.", m2[0], flags=re.I):
            return "data_claim", dict(P, cl=[dict(q=m2[0], o="sumgt", nm=3, ns=0)], tf=tf, tail="Circle True or False.")
        return None
    if re.search(r"\b(?:why|explain|ways|pairs|sentences|draw|shade|color|all the)\b", q, flags=re.I):
        return None
    # ---- two questions: 1. ... 2. ... (or two sentences that ask)
    qs = [y.strip() for y in re.split(r"(?<!\w)[12]\. ", q) if y.strip()] if re.search(r"(?:^|\s)1\. .* 2\. ", q) else None
    if not qs and len(re.findall(r"\?", q)) == 2:
        qs = [y.strip() + "?" for y in q.split("?") if y.strip()]
    if not qs and S["k"] in ("pict", "bar") and re.match(r"Find how many (\w+) are \w+ and how many are \w+\.$", q):
        m = names(q, S)
        if m and len(m[1]) == 2:
            u = re.findall(r"\b\w+: (\w+)", w)
            return "data_read", dict(P, q=m[0], asks=[dict(o="one", a=[0], pre="{a}:", u=u[0] if u else ""), dict(o="one", a=[1], pre="{b}:", u=u[-1] if u else "")], nn=2)
    if qs:
        lead = ""
        if len(qs) == 3 and not re.search(r"how many|find", qs[0], flags=re.I):
            lead = qs.pop(0)
        if len(qs) != 2:
            return None
        us = [y.strip() for y in re.split(r"[12]\. ", w) if y.strip()] if "2. " in w else re.findall(r"more in all|more children|children|more|in all", w)
        if us == ["more in all"]:
            us = ["more", "in all"]
        whole = names(" @@ ".join(qs), S)
        if not whole or whole[2]:
            return None
        asks, out, nn = [], whole[0].split(" @@ "), len(whole[1])
        for i, tq in enumerate(out):
            k = ["abc".index(z) for z in re.findall(r"\{([abc])(?:cap|low)?\}", tq)]
            o = ask_of("{a} {b}" if False else re.sub(r"\{([abc])", lambda g: "{" + "abc"[k.index("abc".index(g.group(1)))], tq), [whole[1][z] for z in k], [], S)
            if re.search(r"the 2 \w+ in all", tq) and nn == 2:
                o, k = "sum", [0, 1]
            if not o and re.search(r"how many (?:children|people|\w+) (?:voted|in all)", tq, flags=re.I) and not k:
                o = "total"
            if not o:
                return None
            asks.append(dict(o=o, a=k, u=us[i] if i < len(us) and len(us) == 2 else ""))
        return "data_read", dict(P, q=(lead + "\n" if lead else "") + "1. " + out[0] + "\n2. " + out[1], asks=asks, nn=nn)
    n = names(q, S)
    if not n:
        return None
    tq, rs, cs = n
    ql = re.sub(r"\{\w+\}", "X", tq).lower()
    # ---- the sign between two bars; the pair with a total
    if re.fullmatch(r"Compare \{a\w*\} and \{b\w*\}\. Circle\.", tq) and w.endswith("> < ="):
        return "data_pick", dict(P, q=tq, ask="sign", ch="circle")
    m = re.match(r"(Which 2 \w+ make )(\d+)( together\? Circle\.)$", tq)
    if m and re.search(r"a\) \w+ and \w+ b\)", w):
        return "data_pick", dict(P, q=m.group(1) + "{n}" + m.group(3), ask="pair", ch="list", h=0)
    # ---- which one: circle it
    st = "list" if re.search(r"\ba\) ", w) else "circle"
    if re.search(r"\bcircle\b|^which|^when|^in which", ql) and not re.search(r"\ball\b|how many", ql):
        one = len(S["cols"]) < 2 or len(cs) == 1
        val = re.findall(r"(?<![\w{])\d[\d,]*(?![\w}])", tq)
        if S["k"] == "table" and re.search(r"winner|won the", ql):
            return "data_pick", dict(P, q=tq, ask="least", ch=st, race=1)
        if not rs and not val and re.search(r"\bmost\b|hottest|greatest|tallest|biggest", ql):
            if one or (S["k"] == "table" and re.search(r"both|all", q)):
                return "data_pick", dict(P, q=tq, ask="most", ch=st, ns=len(cs))
        if not rs and not val and re.search(r"\bleast\b|fewest|coldest|shortest", ql) and one:
            return "data_pick", dict(P, q=tq, ask="least", ch=st, ns=len(cs))
        if not rs and len(val) == 1 and one and S["k"] in ("line", "table", "bar", "pict") and re.search(r"when|which", ql):
            P["h"] = 1 if S["k"] != "table" and _n(val[0]) % (S.get("step") or S.get("kk") or 1) else 0
            t2 = re.sub(r"(?<![\w{])" + val[0] + r"(?![\w}])", "{n}", tq)
            if re.fullmatch(r"(?:year|day|week)", w) and all(NUM.match(y) for y in S["rows"]):
                return "data_read", dict(P, q=t2, asks=[dict(o="when", pre=w)], ns=len(cs))
            if S["k"] == "line":
                t2 = re.sub(r" ?Go across to the line, then down\.", "", t2)
            if "ircle" not in t2:
                t2 += " Circle it."
            return "data_pick", dict(P, q=t2, ask="when", ch=st, ns=len(cs))
        lst = re.findall(r"\b[a-d]\) (\S+)", w)
        if lst and all(NUM.match(y) for y in lst):
            o = ask_of(re.sub(r" ?Circle\.$", "", tq), rs, cs, S)
            if o:
                return "data_read", dict(P, q=re.sub(r" ?Circle\.$", "", tq), asks=[dict(o=o, u="")], nn=len(rs), ns=len(cs), abc=1)
        return None
    m = re.match(r"Count the (\w+) when (.*) above (\d+)", tq)
    if m and S["k"] == "line" and len(cs) == 1:
        return "data_read", dict(P, q=tq.replace(m.group(3), "{n}", 1), asks=[dict(o="above", u=unit_of(w, S))], ns=1)
    if re.search(r"more than \d", ql) and S["k"] == "table":
        return None
    # ---- a number to find
    q0 = re.sub(r" ?(?:Go up to the line, then across\.|Use the same table\.|Write the number\.)", "", tq).strip()
    o = ask_of(q0, rs, cs, S)
    if not o or (o in ("less", "lessS") and False):
        return None
    a = dict(o=o)
    if o == "est":
        P["hole"] = x.get("hole") or []
        a["pre"] = "about"
        a["u"] = re.sub(r"^about ?", "", w)
        P["h"] = 0
    elif re.fullmatch(r"[−-] =(?: \S+)?", w):
        a["fr"] = "s"
        a["u"] = re.sub(r"^[−-] = ?", "", w)
    else:
        a["u"] = unit_of(w, S)
    if S["k"] in ("line", "bar", "pict", "dbar") and o in ("one", "more", "less", "rise", "fall", "moreS", "lessS"):
        P["h"] = _halfway(S, V, rs)
    if x.get("hole") and o != "est":
        P["hole"] = x["hole"]
    if a.get("u") and len(S["cols"]) > 1:
        a["u"] = names(a["u"], S)[0] if len(names(a["u"], S)[2]) == 1 and names(a["u"], S)[2][0] in cs else a["u"]
    if re.search(r"children \{a\w*\} to\b|\bby \{a", q0):
        P["fix"] = rs
    return "data_read", dict(P, q=q0, asks=[a], nn=len(rs), ns=len(cs))


# ---------------------------------------------------------------- drawing: the source (a table, tally marks, the words) and the empty chart
DRAW = re.compile(r"^(?:The scale goes up in \ds\. )?(?:Draw (?:the|a) (?:bars?|picture graph)|Shade|Complete the (?:pictogram|picture graph|tally chart|table)|Count the (?:shapes|animals|pictures|tally marks)\. "
                  r"|Draw \d+ \w+\.|\d+ children chose \w+\. Draw the circles|Draw tally marks|Show \d+ with tally)")
SHAPES = {"square", "triangle", "circle", "star"}


def _source(svg):
    """the numbers told beside an empty chart: ("table" | "tally" | "count", heading, names, numbers)"""
    for g in grids(flat(svg)):
        if g[0][0]["fill"] != HEAD or len(g[0]) < 2:
            continue
        head = [c["w"] for c in g[0]]
        col = [r[1] for r in g[1:]]
        names_ = [r[0]["w"] for r in g[1:]]
        if not all(names_):
            continue
        if any(c["n"] for c in col) or "Tally" in head:
            return "tally", head, names_, [c["n"] for c in col], g
        if all(NUM.match(c["w"]) for c in col):
            return "table", head, names_, [_n(c["w"]) for c in col], g
        return "", head, names_, [], g
    return None


def _pict(svg):
    """an empty picture graph: its key, its icon, its rows"""
    F = flat(svg)
    T = [o for o in F if o["t"] == "text"]
    k = [t for t in T if re.match(r"^= \d+ \S", t["w"])]
    if len(k) != 1:
        return None
    m = re.match(r"^= (\d+) (.+)$", k[0]["w"])
    ky = k[0]["y"] - k[0]["fs"] * 0.36
    for one in [svg] + inner(svg):
        ic = [i for i in cp._icon_shapes(one)]
        if ic:
            break
    else:
        return None
    ic = ic[-1] if len(ic) else None
    near = [o for o in F if o["t"] in ("circle", "rect", "polygon") and o["fill"] not in cp.WHITE and o["fill"]]
    S = dict(kk=int(m.group(1)), unit=m.group(2), sym=ic[0] if ic[0] != "pie" else "circle", col=ic[4], fs=26, s=36)
    return S if near else None


def draw(q, w, svg):
    if not DRAW.match(q) or re.search(r"\bways\b|twice|\bvotes in all|more votes|fewer|more than|has \d+ more|most popular|best key", q):
        return None
    # tally marks for a number
    m = re.match(r"(Draw tally marks for |Show )(\d+)(\.| with tally marks\.)$", q)
    if m:
        return "data_draw", dict(q=m.group(1) + "{n}" + m.group(3), to="tally", src="words", M=int(m.group(2)), S=dict(k="tally", rows=[""], f="m"))
    src = _source(svg)
    # totals of tally marks, or of pictures counted: the boxes stand in the table
    if src and re.match(r"Count the (?:tally marks|shapes|animals|pictures)\. (?:Write the totals|Complete the table)\.$|Complete the tally chart\.$", q):
        kind, head, nm, v, g = src
        if head[-1] != "Total" and head[-1] != "Children":
            return None
        if kind == "tally" and len(head) == 3 and any(v):
            xs = [x or 6 for x in v]
            return "data_fill", dict(q="Count the tally marks. Write the totals.", kind="tally", S=dict(k="tally", hd=head[0], rows=nm, th=head[-1]), M=max(xs))
        if kind == "" and len(head) == 2:
            return "data_fill", dict(q=q, kind="count", S=dict(k="count", hd=head[0], rows=nm, th=head[-1]), M=7)
        return None
    if src and q == "Count the shapes. Complete the tally chart.":
        return "data_draw", dict(q=q, to="tally", src="count", S=dict(k="tally", hd=src[1][0], rows=src[2]), M=7)
    k = _pict(svg)
    if k:
        t = re.sub(r"(1 \w+ (?:=|stands for) )\d+ [^.]+\.", r"\1{k} {unit}.", q)
        t = re.sub(r"^(1 \w+ (?:=|stands for) \{k\} \{unit\}\.) (.*)$", r"\1 \2", t)
        if src and src[0] in ("table", "tally"):
            rows, v = src[2], src[3]
            S = dict(k, k="pict", rows=rows, hd=src[1][:2], h3=src[1][2] if len(src[1]) > 2 else ("Pictogram" if "ictogram" in q else "Picture graph"))
            m = re.match(r"Draw (\d+) (\w+)\. ", t)
            if m and len(rows) == 1 and rows[0].lower() == m.group(2):
                t = "Draw {n} " + t[m.end(1) + 1:]
            elif re.search(r"\d", re.sub(r"\{\w+\}|\b1 \w+ (?:=|stands)", "", t)):
                return None
            return "data_draw", dict(q=t, to="pict", src=src[0], S=S, M=max(v), h=1 if any(x % k["kk"] for x in v) else 0)
        if src and src[0] == "":
            S = dict(k, k="pict", rows=src[2], hd=src[1][:1] + [src[1][1]], h3="")
            m = re.match(r"(\d+)( children chose )(\w+)(\. Draw the circles\.)$", q)
            if m and len(src[2]) == 1:
                return "data_draw", dict(q="{n}" + m.group(2) + "{a}" + m.group(4), to="pict", src="words", S=S, M=int(m.group(1)), h=0)
            if re.match(r"Count the \w+\. Complete the pictogram\.$", q):
                return "data_draw", dict(q=q, to="pict", src="count", S=S, M=6, h=0)
        return None
    # bars or blocks (no picture: a plain chart in 2s, like the lesson's own answer key)
    m = re.match(r"(Draw the bars: )([A-Z]\w+ \d+(?:, [A-Z]\w+ \d+)+)\.$", q)
    if m and "<svg" not in (svg or ""):
        rows = [x.split()[0] for x in m.group(2).split(", ")]
        v = [int(x.split()[1]) for x in m.group(2).split(", ")]
        return "data_draw", dict(q=m.group(1) + "{list}.", to="bar", src="words", M=max(v), h=1 if any(x % 2 for x in v) else 0,
                                 S=dict(k="bar", f="a", o="v", w=520, h=380, fs=24, cfs=24, step=2, top=14, rows=rows))
    for one in list(reversed(inner(svg))) or [svg]:
        try:
            got = cp.read_bar(one, True, 1)
        except Exception:
            got = None
        if got:
            break
    if not got:
        return None
    S, V = got
    S = _chart(S, "bar")
    q = re.sub(r"^(Shade the block diagram\.) How many more .*$", r"\1 Use the table.", q)
    P = dict(S=S, to="bar")
    step = S["step"]
    P["h"] = 0
    t = re.sub(r"(The scale (?:counts|goes up) in )%d(s\.)" % step, r"\1{k}\2", q)
    m = re.match(r"(Draw the bars: )[A-Z]\w+ \d+(?:, [A-Z]\w+ \d+)+\.$", q)
    if m:
        v = [int(x) for x in re.findall(r"\d+", q)]
        return "data_draw", dict(P, q=m.group(1) + "{list}.", src="words", M=max(v), h=1 if any(x % step for x in v) else 0)
    n = names(t, S)
    if not n:
        return None
    if src and src[0] in ("table", "tally") and re.search(r"(?:bars|block diagram)\b", q):
        if [x.lower() for x in src[2]] != [x.lower() for x in S["rows"]]:
            return None
        P.update(src=src[0], S=dict(S, hd=src[1][:2]), M=max(src[3]), h=1 if any(x % step for x in src[3]) and S.get("f") != "k" else 0)
        if n[1]:
            if any(V):
                return "data_draw", dict(P, q=n[0], only=len(n[1]))
            if len(n[1]) != len(S["rows"]):
                return None
            return "data_draw", dict(P, q=re.sub(r"\{a\w*\} and \{b\w*\}", "{both}", n[0]))
        return "data_draw", dict(P, q=t)
    tq, rs, cs = n
    v = re.findall(r"(?<![\w{])\d+(?![\w}])", re.sub(r"\{k\}s", "", tq))
    if len(rs) == 1 and len(v) == 1:
        return "data_draw", dict(P, q=re.sub(r"(?<![\w{])" + v[0] + r"(?![\w}])", "{n}", tq), src="words", only=1, M=int(v[0]), given=1 if any(x for i, x in enumerate(V) if i != rs[0]) else 0,
                                 h=1 if int(v[0]) % step and S.get("f") != "k" else 0)
    return None


# ---------------------------------------------------------------- groups to count (K), things to circle (PK)
def groups(q, w, svg):
    hoops = len(re.findall(r"<ellipse\b[^>]*fill=\"white\"", svg or ""))
    if re.match(r"(?:Color the .*? )?Count each (?:group|color)\.(?: Find the total\.)?$", q):
        n = 2
        g = grids(flat(svg))
        if g and any(r[0]["w"] == "Total" for r in g[-1]):
            n = len(g[-1]) - 2
        return "data_groups", dict(q="Count each group. Find the total.", ask="count", gs=3 if n == 3 or hoops == 3 else 2)
    m = re.match(r"Count each group\. Circle the group with (fewer|more)\.$", q)
    if m:
        return "data_groups", dict(q=q, ask=m.group(1), gs=2)
    if q == "Circle the one in the wrong group.":
        return "data_groups", dict(q=q, ask="wrong", gs=2)
    if re.match(r"Circle the one that is not an? \w+\.(?: ?\[PIC\])*$", q):
        return "data_groups", dict(q="Circle the one that is not {a}.", ask="not", gs=2)
    if re.match(r"Circle all the [\w ]+\.$", q) and "<svg" in (svg or "") and not re.search(r"chosen|than|with|times", q):
        return "data_groups", dict(q="Circle all the {things}.", ask="all", gs=1)
    return None


# ---------------------------------------------------------------- the key of a picture graph
def keymath(q, w, svg):
    m = re.match(r"The data is \d+(?:, \d+)* and \d+\. Which key is best\? Circle\.$", q)
    if m and re.match(r"1 circle = \d+ 1 circle = \d+ 1 circle = \d+$", w):
        return "data_key", dict(ask="best", k=5, gs=5)
    m = re.match(r"([A-Z]\w+) has \d+ (\w+)\. What does 1 circle stand for\? Circle\.$", q)
    if m and "= ? " in (svg or ""):
        rows = [y["w"] for y in flat(svg) if isinstance(y.get("w"), str) and re.fullmatch(r"[A-Z][a-z]+", y["w"])]
        return "data_key", dict(ask="stand", rows=[y for y in rows if y != "Key"][:3], unit=m.group(2), k=10, gs=3)
    m = re.match(r"1 circle stands for (\d+) (\w+)\. How many \2\? ?(?:\[PIC\])?$", q)
    if m and "<svg" in (svg or ""):
        rows = [y["w"] for y in flat(svg) if isinstance(y.get("w"), str) and re.fullmatch(r"[A-Z][a-z]+", y["w"])]
        return "data_key", dict(ask="amount", rows=rows[:1], unit=m.group(2), k=int(m.group(1)), gs=3)
    m = re.match(r"(?:In a picture graph, )?1 circle (?:=|stands for) (\d+)(?: (\w+))?\. (.*)$", q)
    if not m:
        return None
    k, unit, rest = int(m.group(1)), m.group(2) or "", m.group(3)
    lead = q[:m.start(3)]
    n = [int(x) for x in re.findall(r"\d+", rest)]
    if len(n) != 1 or n[0] % k or re.search(r"2 ways|twice", rest):
        return None
    if re.search(r"how many circles", rest, flags=re.I) or re.match(r"Draw the circles for \d+ \w+\.$", rest):
        rest = re.sub(r"Draw the circles for (\d+) (\w+)\.", r"How many circles show \1 \2?", rest)
        lead = re.sub(r"\d+ \w+\. $", "{k} {unit}. ", lead) if unit else re.sub(r"= \d+\. $", "= {k}. ", lead)
        return "data_key", dict(q=lead + re.sub(r"\d+", "{n}", rest), k=k, gs=n[0] // k, unit=unit)
    return None


_MEMO = {}


def got(text, svg):
    k = (text, svg)
    if k not in _MEMO:
        try:
            _MEMO[k] = read(text, svg)
        except (KeyError, IndexError, ValueError, ZeroDivisionError, TypeError):
            _MEMO[k] = None
    return _MEMO[k]


def ok(t, text, svg):
    r = got(text, svg)
    return bool(r) and r[0] == t


def wording(t, text, svg, answer=""):
    r = got(text, svg)
    return {k: v for k, v in r[1].items() if v not in ("", None)} if r and r[0] == t else {}
