"""The lesson's own chart, as params for the chart types (lessons/regen/strands/charts.js): chart_bar, chart_pict, chart_tally.

Tim, 12 Dec: a regenerated chart COPIES THE LESSON'S OWN CHART (its colors, bars standing up or lying down, scale steps,
title and labels; a picture graph keeps its icon and key; a tally chart keeps its tally look). So the params carry the
lesson's chart style, read here from the lesson problem's own SVG (the picture the lesson's Python helper drew), and the
lesson's own question as a template ({a}, {b}, {c} stand for the categories it names).

    wording(type, text, svg, answer) -> params (empty when the picture cannot be read: the match is then left out)

Called by coverage_strands.params_for (the SVG comes with the row's picture numbers, rows' "pic" field).
"""
import html
import re

NUM = re.compile(r"^\d[\d,]*$")
WHITE = {"white", "#fff", "#ffffff", "none", "#dcebfa"}


def _attrs(tag):
    return {k: v for k, v in re.findall(r'([\w:-]+)="([^"]*)"', tag)}


def _f(v, d=0.0):
    try:
        return float(v)
    except (TypeError, ValueError):
        return d


def _texts(svg):
    """every <text>: x, y (with any parent translate), size, weight, anchor, rotated, the words"""
    out = []
    # parent translate of a <g transform="translate(x,y)"> (one level, as the lessons' helpers draw)
    pos = 0
    stack = []
    for m in re.finditer(r"<g\b[^>]*>|</g>|<text\b[^>]*>(.*?)</text>", svg, flags=re.S):
        s = m.group(0)
        if s.startswith("<g"):
            t = re.search(r"translate\(([-\d.]+)[ ,]+([-\d.]+)\)", s)
            stack.append((float(t.group(1)), float(t.group(2))) if t else (0.0, 0.0))
            continue
        if s == "</g>":
            if stack:
                stack.pop()
            continue
        a = _attrs(s[:s.index(">") + 1])
        dx = sum(t[0] for t in stack)
        dy = sum(t[1] for t in stack)
        words = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", m.group(1)))).strip()
        out.append(dict(x=_f(a.get("x")) + dx, y=_f(a.get("y")) + dy, fs=_f(a.get("font-size"), 20), fw=a.get("font-weight", "400"),
                        anchor=a.get("text-anchor", "start"), rot="rotate" in a.get("transform", ""), w=words))
    return out


def _rects(svg):
    out = []
    for m in re.finditer(r"<rect\b[^>]*>", svg):
        a = _attrs(m.group(0))
        if a.get("opacity") == "0" or a.get("fill-opacity") == "0":
            continue
        out.append(dict(x=_f(a.get("x")), y=_f(a.get("y")), w=_f(a.get("width")), h=_f(a.get("height")), fill=a.get("fill", "black").lower(),
                        stroke=a.get("stroke", ""), sw=_f(a.get("stroke-width"), 1)))
    return out


def _box(svg):
    m = re.search(r'viewBox="[-\d.]+ [-\d.]+ ([\d.]+) ([\d.]+)"', svg)
    return (float(m.group(1)), float(m.group(2))) if m else (0, 0)


def _num(s):
    return float(s.replace(",", ""))


# ---------------------------------------------------------------- bar charts (the lessons' bar_chart helpers, block diagrams)
def read_bar(svg, empty=False, least=2):
    """empty: also a chart with no bars drawn yet (data2_params: "Draw the bars.")"""
    T = _texts(svg)
    W, Hh = _box(svg)
    nums = [t for t in T if NUM.match(t["w"]) and not t["rot"]]
    if len(nums) < 3:
        return None
    # the scale: numbers in one column (bars standing up) or one row (bars lying down)
    col = {}
    for t in nums:
        col.setdefault(round(t["x"]), []).append(t)
    row = {}
    for t in nums:
        row.setdefault(round(t["y"]), []).append(t)
    vx = max(col.values(), key=len)
    hy = max(row.values(), key=len)
    o = "v" if len(vx) >= len(hy) else "h"
    ticks = sorted(vx if o == "v" else hy, key=lambda t: _num(t["w"]))
    vals = [_num(t["w"]) for t in ticks]
    if vals[0] != 0 or len(vals) < 3:
        return None
    step = vals[1] - vals[0]
    if step <= 0 or any(abs((b - a) - step) > 1e-6 for a, b in zip(vals, vals[1:])):
        return None
    pos0 = ticks[0]["y"] if o == "v" else ticks[0]["x"]
    posT = ticks[-1]["y"] if o == "v" else ticks[-1]["x"]
    per = (posT - pos0) / vals[-1]          # svg units per 1 on the scale (negative when standing up)
    R = _rects(svg)
    words = [t for t in T if not NUM.match(t["w"])]
    # the categories: the bold labels along the bottom (standing up) or the left side (lying down)
    if o == "v":
        base = max(t["y"] for t in ticks)
        cats = sorted([t for t in words if t["y"] > base and not t["rot"] and t["anchor"] == "middle"], key=lambda t: t["x"])
        cy = {}
        for t in cats:
            cy.setdefault(round(t["y"]), []).append(t)
        cats = sorted(max(cy.values(), key=len), key=lambda t: t["x"]) if cy else []
    else:
        cats = sorted([t for t in words if t["anchor"] == "end"], key=lambda t: t["y"])
    if not least <= len(cats) <= 6:
        return None
    block = sum(1 for r in R if r["stroke"] == "#9a9a9a") >= 3
    bars = [r for r in R if r["fill"] not in WHITE and r["stroke"] == "#222" and r["w"] > 6 and r["h"] > 2]
    legend = [t for t in words if t["y"] < min(t2["y"] for t2 in ticks) and t["anchor"] == "start"]
    if legend:
        return None  # a dual bar chart (a legend of 2 series): not drawn yet
    # each category's bar(s): the rects in its slot
    cvals, cols = [], []
    for c in cats:
        mine = [r for r in bars if (r["x"] <= c["x"] <= r["x"] + r["w"] if o == "v" else r["y"] - 4 <= c["y"] - c["fs"] * 0.36 <= r["y"] + r["h"] + 4)]
        if block:
            v = len(mine) * (1 if not mine else abs(mine[0]["h"] / per))
            v = round(sum(abs(r["h"] / per) for r in mine), 2)
        elif mine:
            r = mine[0]
            v = round(abs(r["h"] / per) if o == "v" else abs(r["w"] / per), 2)
        else:
            v = 0
        cvals.append(v)
        cols.append(mine[0]["fill"] if mine else None)
    if any(c is None for c in cols):
        known = [c for c in cols if c]
        if not known and not empty:
            return None
        cols = [c or (known or ["#2f6fd1"])[0] for c in cols]
    title = [t for t in words if not t["rot"] and t["anchor"] == "middle" and t["y"] < min(t2["y"] for t2 in ticks) - 4]
    ylab = [t for t in words if t["rot"]]
    xlab = [t for t in words if o == "h" and t["anchor"] == "middle" and t["y"] > max(t2["y"] for t2 in ticks)]
    if o == "v" and not ylab:
        ylab = []
    S = dict(f="k" if block else ("a" if re.search(r'<path d="M[\d.]+,[\d.]+ V', svg) else "b"), o=o, w=round(W), h=round(Hh),
             fs=round(ticks[0]["fs"]), tw=ticks[0]["fw"], cfs=round(cats[0]["fs"]), cw=cats[0]["fw"],
             step=step if step != int(step) else int(step), top=int(vals[-1]),
             cols=cols if len(set(cols)) > 1 else cols[:1],
             cats=[c["w"] for c in cats])
    if title:
        S["title"] = title[0]["w"]
        S["tfs"] = round(title[0]["fs"])
    if ylab:
        S["ylab"] = ylab[0]["w"]
        S["yfs"] = round(ylab[0]["fs"])
    if xlab:
        S["xlab"] = xlab[0]["w"]
    if 'stroke-dasharray="5 5"' in svg:
        S["half"] = 1
    if block:
        S["cell"] = 1
    return S, [int(v) if float(v).is_integer() else v for v in cvals]


# ---------------------------------------------------------------- double bar charts (G5 Dual bar charts: _yb56.dbar)
def read_dbar(svg):
    """the lesson's double bar graph (_yb56.dbar: its bars and key squares carry data-cell="0", plain scale numbers on the
    left, plain labels under each pair, the key on top): S (f "d", the key's names and colors, the scale, its light lines,
    the sizes) and the values [[series 1], [series 2]] (one list for a chart of 1 series, the lesson's Check problem)"""
    if 'data-cell="0"' not in svg:
        return None
    T = _texts(svg)
    ticks = sorted([t for t in T if NUM.match(t["w"]) and not t["rot"] and t["anchor"] == "end"], key=lambda t: _num(t["w"]))
    if len(ticks) < 3 or len({round(t["x"]) for t in ticks}) != 1:
        return None
    vals = [_num(t["w"]) for t in ticks]
    step = vals[1] - vals[0]
    if vals[0] != 0 or step <= 0 or step % 2 or any(abs((b - a) - step) > 1e-6 for a, b in zip(vals, vals[1:])):
        return None
    kf = ticks[0]["fs"]
    y0 = ticks[0]["y"] - kf * 0.36
    yt = ticks[-1]["y"] - kf * 0.36
    ph = y0 - yt
    words = [t for t in T if not NUM.match(t["w"])]
    keys = sorted([t for t in words if t["anchor"] == "start" and t["y"] < yt], key=lambda t: t["x"])
    cats = sorted([t for t in words if t["anchor"] == "middle" and not t["rot"] and t["y"] > y0 and t["fw"] == "400"], key=lambda t: t["x"])
    if not 2 <= len(cats) <= 6 or len(keys) not in (0, 2):
        return None
    R = _rects(svg)
    krects = sorted([r for r in R if abs(r["w"] - 26) < 0.5 and abs(r["h"] - 20) < 0.5 and r["y"] < yt], key=lambda r: r["x"])
    bars = [r for r in R if r not in krects and r["stroke"] == "#222" and r["fill"] not in WHITE and r["w"] > 6 and r["h"] > 1]
    if not bars or len(krects) != len(keys):
        return None
    cw = cats[1]["x"] - cats[0]["x"]
    cols = [r["fill"] for r in krects] if keys else [bars[0]["fill"]]
    V = [[0] * len(cats) for _ in cols]
    for i, c in enumerate(cats):
        for r in bars:
            if abs(r["x"] + r["w"] / 2 - c["x"]) < cw / 2:
                if r["fill"] not in cols:
                    return None
                V[cols.index(r["fill"])][i] = round(r["h"] / ph * vals[-1], 2)
    nminor = len(re.findall(r'<line\b[^>]*stroke="#e3e8ef"', svg))
    ylab = [t for t in words if t["rot"]]
    S = dict(f="d", cats=[c["w"] for c in cats], step=int(step), top=int(vals[-1]), fs=round(kf + 2), ph=round(ph), cw=round(cw), cols=cols)
    if keys:
        S["keys"] = [k["w"] for k in keys]
    if nminor > 1:
        S["minor"] = int(vals[-1] / (nminor - 1))
    if ylab:
        S["ylab"] = ylab[0]["w"]
    return S, [[int(v) if float(v).is_integer() else v for v in row] for row in V]


def _key_spans(tq, keys):
    """the series names in a question ("Grade 5", "home lunch") as {s}, {t} (in the order it names them; low / cap when
    the question writes them in another case): (template, [series index ...]) or (None, None) when a name repeats"""
    spans = []
    for j, k in enumerate(keys):
        for m in re.finditer(r"(?<![\w-])" + re.escape(k) + r"(?![\w-])", tq, flags=re.I):
            if not any(not (m.end() <= a or m.start() >= b) for a, b, _ in spans):
                spans.append((m.start(), m.end(), j))
    spans.sort()
    if len(spans) > 2 or len({j for _, _, j in spans}) != len(spans):
        return None, None
    out, last, ser = "", 0, []
    for i, (a, b, j) in enumerate(spans):
        word, own = tq[a:b], keys[j]
        case = "low" if word[:1].islower() and own[:1].isupper() else "cap" if word[:1].isupper() and own[:1].islower() else ""
        out += tq[last:a] + "{" + "st"[i] + case + "}"
        last = b
        ser.append(j)
    return out + tq[last:], ser


def _choice_look(work, cats):
    """the lesson's own answer look for a category question: the category names to circle (circle), a) b) c) d) (list)"""
    lst = re.findall(r"\b[a-f]\) ([A-Za-z]+)", work)
    if lst:
        return "list" if [x.lower() for x in lst] == [c.lower() for c in cats] else None
    words = work.split()
    return "circle" if not words or [x.lower() for x in words] == [c.lower() for c in cats] else None


def _dbar_more(q, work, S, V):
    """the double bar questions round 3 adds (L4 round 3, the 6 left): which label has the most of one series (dmost),
    which label has a difference of g between the series (dgap), how many more on one label than another using both
    series (both), Mo's claim explained with 3 boxes (mo), drawing the missing series (draw). None: not one of these."""
    keys, cats = S.get("keys") or [], S["cats"]
    if len(keys) != 2:
        return None
    ql = q.lower()
    full = [FULL.get(c.lower().rstrip("."), c) for c in cats]
    S2 = dict(S, full=full) if full != cats else S
    # draw the bars of one series: "Draw the Class B bars. Class B: Blue 6, Yellow 9, Green 10, Red 7."
    m = re.fullmatch(r"Draw the (.+?) bars\. (.+?): ((?:[A-Za-z]+ \d+, )*[A-Za-z]+ \d+)\.", q)
    if m:
        if m.group(1) != m.group(2) or m.group(1) not in keys:
            return {}
        j = keys.index(m.group(1))
        pairs = [p.rsplit(" ", 1) for p in m.group(3).split(", ")]
        if [p[0].lower() for p in pairs] != [c.lower() for c in cats] or any(V[j]) or not all(V[1 - j]):
            return {}
        vals = [int(p[1]) for p in pairs]
        if any(v <= 0 or v > S["top"] or v % (S["step"] / 2) for v in vals):
            return {}
        return dict(S=S, ask="draw", ser=[j], q="Draw the {s} bars. {s}: {list}.", af="draw", given=vals,
                    hl=1 if any(v % S["step"] for v in vals) else 0)
    tq, named = template(q, full)
    if tq is None:
        return {}
    # Mo's claim: "Mo says: “More Grade 5 students chose swimming than Grade 4.” Explain why Mo is wrong." (Grade 4: [] ...)
    m = re.fullmatch(r"([A-Z][a-z]+) says: “More (.+?) ([a-z]+) chose ([a-z]+) than (.+?)\.” Explain why \1 is wrong\.", q)
    if m:
        out, ser = _key_spans(tq, keys)
        kn = [re.fullmatch(r"(.*?) ?(\d+)", k) for k in keys]
        if out is None or len(ser) != 2 or len(named) != 1 or not all(kn) or kn[0].group(1) != kn[1].group(1):
            return {}
        if re.sub(r"\s+", " ", work).strip() != keys[0] + ": " + keys[1] + ": " + kn[0].group(1) + " has more.":
            return {}
        return dict(S=S2, ask="mo", ser=ser, q=out, nm=named, noun=m.group(3), af="box", hl=0)
    if re.search(r"\b(?:tiny|true|false|draw|fewest|least)\b", ql):
        return {}
    # which label has the most of one series: "Which sport did the most Grade 5 students choose? Circle one."
    if re.match(r"(?:on )?which [a-z]+ ", ql) and re.search(r"\bthe most\b", ql) and "how many" not in ql and not named:
        out, ser = _key_spans(tq, keys)
        look = _choice_look(work, cats)
        if out is None or len(ser) != 1 or not look:
            return {}
        return dict(S=S2, ask="dmost", ser=ser, q=out, ch=look, af="pick", hl=0)
    # which label has a difference of g: "Which sport has a difference of 3 between the grades? Circle one."
    m = re.search(r"\ba difference of (\d+) between the [a-z]+\b", q)
    if m and re.match(r"which [a-z]+ ", ql) and not named:
        out, ser = _key_spans(tq, keys)
        look = _choice_look(work, cats)
        if out is None or ser or not look:
            return {}
        g = int(m.group(1))
        return dict(S=S2, ask="dgap", q=out[:m.start(1)] + "{g}" + out[m.end(1):], g=g, ch=look, af="pick",
                    hl=1 if g % S["step"] else 0)
    # how many more on one label than another, both series: "How many more students chose football than swimming? Use both grades."
    m = re.fullmatch(r"How many more ([a-z]+) [a-z]+ \{a\w*\} than \{b\w*\}\? Use both [a-z]+\.", tq)
    if m and len(named) == 2 and not work:
        out, ser = _key_spans(tq, keys)
        if out is None or ser:
            return {}
        return dict(S=S2, ask="both", q=tq, nm=named, unit="more " + m.group(1), af="box", hl=0)
    return None


def _dbar_params(q, work, raw, S, V):
    """a double bar chart's question: the label it names ({a}) and the series it names ({s}, {t}, in its order)"""
    more = _dbar_more(q, work, S, V)
    if more is not None:
        return more
    cats = S["cats"]
    full = [FULL.get(c.lower().rstrip("."), c) for c in cats]
    if full == cats:
        full = None
    tq, named = template(q, full or cats)
    if tq is None or len(named) != 1:
        return {}
    keys = S.get("keys") or []
    spans = []
    for j, k in enumerate(keys):
        for m in re.finditer(r"(?<![\w-])" + re.escape(k) + r"(?![\w-])", tq, flags=re.I):
            if not any(not (m.end() <= a or m.start() >= b) for a, b, _ in spans):
                spans.append((m.start(), m.end(), j))
    spans.sort()
    if len(spans) > 2 or len({j for _, _, j in spans}) != len(spans):
        return {}
    out, last, ser = "", 0, []
    for i, (a, b, j) in enumerate(spans):
        word, own = tq[a:b], keys[j]
        case = "low" if word[:1].islower() and own[:1].isupper() else "cap" if word[:1].isupper() and own[:1].islower() else ""
        out += tq[last:a] + "{" + "st"[i] + case + "}"
        last = b
        ser.append(j)
    out += tq[last:]
    ql = q.lower()
    if re.search(r"\b(?:most|least|fewest|why|explain|tiny|true|false|both|draw)\b", ql):
        return {}
    if re.search(r"how many (?:more|fewer)", ql) and len(ser) == 2:
        ask = "fewer" if "fewer" in ql else "more"
    elif re.search(r"\bdifference between\b", ql) and len(ser) == 2:
        ask = "diff"
    elif re.search(r"\bin all\b|\baltogether\b|\bin total\b", ql) and not ser and keys:
        ask = "total"
    elif re.search(r"^(?:how many|read the bar)\b", ql) and len(ser) == (1 if keys else 0) and not re.search(r"\b(?:more|fewer|and|or|in all)\b", ql):
        ask = "one"
    else:
        return {}
    if full:
        S = dict(S, full=full)
    P = dict(S=S, ask=ask, q=out, nm=named, af="box")
    if ask in ("more", "fewer", "diff"):
        P["ser"] = ser
    fr = work or (re.search(r"\[PIC\] ([a-z]+(?: [a-z]+)?)$", raw) or [None, ""])[1]
    if fr and re.fullmatch(r"(?:more |fewer )?[a-zA-Z-]+(?: [a-zA-Z-]+)?", fr) and not any(c.lower() == fr.lower() for c in cats):
        if ask == "one" and ser and fr.lower() == keys[ser[0]].lower():
            fr = "{s" + ("low" if fr[:1].islower() and keys[ser[0]][:1].isupper() else "") + "}"  # "[ ] children": the series itself
        P["unit"] = fr
    asked = [V[ser[0] if ser else 0][named[0]]] if ask == "one" else [row[named[0]] for row in V]
    P["hl"] = 1 if any(v % S["step"] for v in asked) else 0
    return P


# ---------------------------------------------------------------- picture graphs
def _icon_shapes(svg):
    """the icons: (kind, cx, cy, size, fill, area) for squares, circles, stars, triangles and their parts"""
    out = []
    for m in re.finditer(r"<(rect|circle|polygon|path)\b[^>]*>", svg):
        a = _attrs(m.group(0))
        kind, fill = m.group(1), a.get("fill", "").lower()
        if fill in WHITE or a.get("stroke") not in ("#222",):
            continue
        if kind == "rect":
            w, h = _f(a.get("width")), _f(a.get("height"))
            if not (14 <= h <= 60 and w <= h + 1):
                continue
            out.append(("square", _f(a.get("x")) + w / 2, _f(a.get("y")) + h / 2, h, fill, w * h))
        elif kind == "circle":
            r = _f(a.get("r"))
            out.append(("circle", _f(a.get("cx")), _f(a.get("cy")), 2 * r, fill, 3.14159 * r * r))
        elif kind == "polygon":
            pts = [tuple(map(float, p.split(","))) for p in a.get("points", "").split()]
            if len(pts) < 3:
                continue
            xs, ys = [p[0] for p in pts], [p[1] for p in pts]
            area = abs(sum(pts[i][0] * pts[i - 1][1] - pts[i - 1][0] * pts[i][1] for i in range(len(pts)))) / 2
            k = "star" if len(pts) >= 8 else "triangle" if len(pts) == 3 else "square" if len(pts) == 4 else "star"
            out.append((k, (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, max(ys) - min(ys), fill, area))
        else:
            d = a.get("d", "")
            nums = [float(x) for x in re.findall(r"-?[\d.]+", d)]
            if "A" in d and len(nums) >= 4:
                out.append(("pie", nums[0], nums[1], 2 * _f(re.search(r"A([\d.]+)", d).group(1)), fill, None))
    return out


def read_pict(svg):
    T = _texts(svg)
    W, Hh = _box(svg)
    keyw = [t for t in T if t["w"] == "Key:"]
    keyt = [t for t in T if re.match(r"^= \d+ \S", t["w"])]
    if not keyw or not keyt:
        return None
    m = re.match(r"^= (\d+) (.+)$", keyt[0]["w"])
    k, unit = int(m.group(1)), m.group(2)
    icons = _icon_shapes(svg)
    if not icons:
        return None
    ky = keyt[0]["y"] - keyt[0]["fs"] * 0.36
    key_icon = min(icons, key=lambda i: abs(i[2] - ky) + abs(i[1] - keyt[0]["x"]) * 0.2)
    sym = key_icon[0] if key_icon[0] != "pie" else "circle"
    full = key_icon[5]
    head = [t for t in T if t["fw"] == "700" and t["anchor"] == "middle"]
    table = 'fill="#dcebfa"' in svg
    # the row labels: bold, centred, in the first column
    labs = [t for t in T if t["anchor"] == "middle" and not NUM.match(t["w"]) and t is not keyw[0]]
    if not labs:
        return None
    x0 = min(t["x"] for t in labs)
    labs = sorted([t for t in labs if abs(t["x"] - x0) < 2], key=lambda t: t["y"])
    hdr = None
    if table:
        hdr = [t for t in T if t["anchor"] == "middle" and abs(t["y"] - labs[0]["y"]) < 2]
        hdr = sorted(hdr, key=lambda t: t["x"])
        labs = labs[1:]
    if not 2 <= len(labs) <= 6:
        return None
    rows, cols = [], []
    for t in labs:
        cy = t["y"] - t["fs"] * 0.36
        mine = [i for i in icons if abs(i[2] - cy) < 22 and i is not key_icon and i[1] > t["x"] + 30]
        v = 0.0
        for i in mine:
            v += i[5] / full if i[5] else _pie_frac(svg, i)
        rows.append(round(v * 4) / 4 * k)
        cols.append(mine[0][4] if mine else None)
    known = [c for c in cols if c]
    S = dict(f="t" if table else "r", w=round(W), h=round(Hh), sym=sym, k=k, unit=unit, fs=round(keyt[0]["fs"]), s=round(key_icon[3]),
             col=key_icon[4], cats=[t["w"] for t in labs])
    if known and len(set(known)) > 1:
        S["cols"] = [c or key_icon[4] for c in cols]
    if hdr and len(hdr) >= 2:
        S["head"] = [hdr[0]["w"], hdr[1]["w"]]
    S["kpos"] = "top" if keyt[0]["y"] < labs[0]["y"] else "bottom"
    parts = [i for i in icons if (i[5] and i[5] / full < 0.9) or i[0] == "pie"]
    S["parts"] = 4 if any(abs(v / k * 4 - round(v / k * 4)) < 1e-6 and (v / k * 4) % 2 for v in rows) else 2 if parts or any(
        (v / k * 2) % 2 for v in rows) else 1
    if k == 1:
        S["parts"] = 1
    return S, [int(v) if float(v).is_integer() else v for v in rows]


def _pie_frac(svg, icon):
    """the share of a circle a pie piece shows (the lessons draw a quarter, a half and three quarters this way)"""
    cx, cy = icon[1], icon[2]
    for m in re.finditer(r'<path d="M([-\d.]+),([-\d.]+) L([-\d.]+),([-\d.]+) A([\d.]+),[\d.]+ 0 (\d) 1 ([-\d.]+),([-\d.]+) Z"', svg):
        x0, y0, sx, sy, r, large, ex, ey = (float(v) for v in m.groups())
        if abs(x0 - cx) < 0.5 and abs(y0 - cy) < 0.5:
            import math
            a1, a2 = math.atan2(sy - y0, sx - x0), math.atan2(ey - y0, ex - x0)
            ang = (a2 - a1) % (2 * math.pi)
            return round(ang / (2 * math.pi) * 4) / 4
    return 0


# ---------------------------------------------------------------- tally marks and tally charts
def read_tally(svg):
    T = _texts(svg)
    W, Hh = _box(svg)
    lines = re.findall(r'<line\b[^>]*stroke-linecap="round"[^>]*>', svg)
    if not lines:
        return None
    if not T:
        return dict(f="m", w=round(W), h=round(Hh)), [len(lines)]
    hd = [t for t in T if t["w"] == "Tally"]
    if not hd:
        return None
    hy = hd[0]["y"]
    head = sorted([t for t in T if abs(t["y"] - hy) < 2], key=lambda t: t["x"])
    labs = sorted([t for t in T if t["x"] < hd[0]["x"] and t["y"] > hy + 4 and not NUM.match(t["w"])], key=lambda t: t["y"])
    if not 2 <= len(labs) <= 5:
        return None
    # each row's marks: the lines in its <g transform="translate(x,y)"> group
    groups = re.findall(r'<g transform="translate\([-\d.]+,([-\d.]+)\)">(.*?)</g>', svg, flags=re.S)
    vals = []
    for t in labs:
        cy = t["y"] - t["fs"] * 0.36
        g = [b for y, b in groups if abs(float(y) + 16 - cy) < 20]
        vals.append(len(re.findall(r"<line\b", g[0])) if g else 0)
    S = dict(f="t", w=round(W), h=round(Hh), fs=round(head[0]["fs"]), head=[head[0]["w"], "Tally"], cats=[t["w"] for t in labs])
    return S, vals


# ---------------------------------------------------------------- the question
# short day and month names on a chart, and the full names its question uses
FULL = dict(zip("mon tue wed thu fri sat sun".split(), "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split()))
FULL.update(zip("jan feb mar apr jun jul aug sep oct nov dec".split(),
                "January February March April June July August September October November December".split()))
FULL.update(tues="Tuesday", thur="Thursday", thurs="Thursday", sept="September")

def template(q, cats):
    """the lesson's question with its categories as {a}, {b}, {c} (in the order it names them); None when a category word
    is ambiguous"""
    names = []
    out = q
    order = sorted(cats, key=len, reverse=True)
    spans = []
    for c in order:
        for m in re.finditer(r"(?<![\w-])" + re.escape(c) + r"(?=s?(?![\w-]))", q, flags=re.I):
            if q[m.start():m.end()] == "Circle" and re.match(r"(?:\.| the | all )", q[m.end():]) and (m.start() == 0 or q[m.start() - 2] in ".?!"):
                continue  # the instruction "Circle." / "Circle the ...", not the category circle
            if any(not (m.end() <= s or m.start() >= e) for s, e, _ in spans):
                continue
            spans.append((m.start(), m.end(), c))
    spans.sort()
    keys = "abc"
    res, last = "", 0
    for i, (s, e, c) in enumerate(spans):
        if i >= 3:
            return None, []
        word = q[s:e]
        own = cats[[x.lower() for x in cats].index(c.lower())]
        case = "cap" if word[:1].isupper() and not own[:1].isupper() else "low" if word[:1].islower() and own[:1].isupper() and own[1:2].islower() else ""
        res += q[last:s] + "{" + keys[i] + case + "}"
        last = e
        names.append(cats.index(c))
    res += q[last:]
    return res, names


def wording(t, text, svg, answer=""):
    """params for a chart type from the lesson problem's own words and picture"""
    text = re.sub(r"\s*\|\s*$", "", re.sub(r"^\s*\|\s*", "| ", text))  # "| Count the tally marks. [PIC]", "Count ... |"
    raw = text
    text = re.sub(r"\[PIC\].*?(?= \| |$)", "[PIC]", text)  # the picture's own labels after [PIC] are not words of the question
    q, _, work = (" " + text).partition(" | ")
    q, work = q.strip(), work.strip()
    if not q and work:  # a Check box: "| Count the tally marks. [PIC]"
        q, work = work, ""
    q = re.sub(r"\s*\[PIC\]\s*", " ", q).strip()
    work = re.sub(r"\s*\[PIC\]\s*", " ", work).strip()
    if t == "chart_bar" and read_dbar(svg or ""):
        S, vals = read_dbar(svg or "")
        return _dbar_params(q, work, raw, S, vals)
    if t == "chart_bar":
        got = read_bar(svg or "")
    elif t == "chart_pict":
        got = read_pict(svg or "")
    else:
        got = read_tally(svg or "") if svg and svg.strip() else (dict(f="m"), [])
    if not got:
        return {}
    S, vals = got
    P = dict(S=S)
    if t == "chart_tally" and S["f"] == "m":
        P.update(ask="count", q=q, af="box", hl=1 if (vals and vals[0] > 10) or re.search(r"1[1-9]|2\d", answer or "") else 0)
        return P
    cats = S["cats"]
    full = [FULL.get(c.lower().rstrip("."), c) for c in cats]
    if full == cats or any(c.lower() in q.lower().split() for c in cats if c not in full):
        full = None
    tq, named = template(q, full or cats)
    if tq is None or re.search(r"children \{a\w*\} to\b", tq):  # "How many children walk to school?": a category as a verb
        return {}
    ql = q.lower()
    if re.search(r"^(?:are there|is there|did) more \{a\w*\}s? or \{b\w*\}s?", tq.lower()) and len(named) == 2:
        ask = "more2"
    elif re.search(r"how many more|how many fewer", ql):
        ask = "fewer" if "fewer" in ql else "more"
        if len(named) != 2:
            return {}
    elif re.search(r"\bmost\b|\bbiggest\b|\btallest\b|\bgreatest\b", ql) and not re.search(r"how many", ql):
        ask = "most"
    elif re.search(r"\bleast\b|\bfewest\b|\bsmallest\b", ql) and not re.search(r"how many", ql):
        ask = "least"
    elif re.search(r"in all|altogether|in total|in the class|voted\b|total\b", ql):
        ask = "sum" if len(named) >= 2 else "total"
        if len(named) == 1:
            return {}
    elif 2 <= len(named) <= 3 and re.search(r"\b(?:or|and)\b", ql) and re.search(r"how many", ql):
        ask = "sum"
    elif len(named) == 1:
        ask = "one"
    elif not named and t == "chart_pict" and len(cats) == 1:
        ask = "one"
    else:
        return {}
    P.update(ask=ask, q=tq, nm=named)
    if full:
        S["full"] = full
    # the answer form: Same is the lesson's own (number boxes and their printed words, or the category names to circle)
    if ask in ("most", "least", "more2"):
        lst = re.findall(r"\b([a-d])\) ", work)
        P["ch"] = "list" if lst else "circle"
        if lst:
            P["nch"] = len(lst)
        P["af"] = "pick1"
        P["hl"] = 1 if _half(S, vals) else 0
        return P
    P["af"] = "box"
    fr = re.sub(r"^(?:[A-Za-z]+:)\s*", "", work)
    if re.fullmatch(r"[−-] =", work):
        P["fr"] = "sentence"
    elif fr and re.fullmatch(r"(?:more |fewer )?[a-zA-Z-]+(?: [a-zA-Z-]+)?", fr) and not any(c.lower() == fr.lower() for c in cats):
        P["unit"] = fr
    P["hl"] = 1 if _half(S, vals, named) else 0
    return P


def _half(S, vals, named=None):
    """does the lesson problem read a value between the scale's marks (a bar between the lines, a part of an icon)?"""
    pick = [vals[i] for i in named] if named else vals
    if "step" in S and S.get("f") != "k":
        return any(abs(v / S["step"] - round(v / S["step"])) > 1e-6 for v in pick)
    if "k" in S:
        return any(abs(v / S["k"] - round(v / S["k"])) > 1e-6 for v in pick)
    return False
