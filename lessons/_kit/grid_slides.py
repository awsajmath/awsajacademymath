"""Coordinate grids on the lesson problem slides (Tim, 4 Dec; mockup handoff/mockups/coord-grid/C-question-left.png).

The same layout as the paper player's grid cards (lessons/paper/paper.js, chartSvg): the question and its answer boxes on
the left, the grid big on the right at the full height; the x axis blue, the y axis red (the Grid map tool's colours), the
axis numbers bold and at least the answer digits' size (never so big that neighbours touch), the plotted points bigger;
"( [ ] , [ ] )" boxes blue and red with "x across" and "y up" under them.

A grid: 2 long dark axes and 6 or more light grid lines. Not charts or graphs (no false hits on place value charts).
Four-quadrant grids (G5: grid lines #b9c6d3, the axes in the middle, negative numbers with a "−" sign) are found too:
their axis numbers are told apart by the row (x) and the column (y) they sit on, not by their side of the axes.

Hook for render_html.py (the owner adds it; 2 places), in the problem slides' body:
    import grid_slides as GS
    side = GS.side(prompt_div, body_html)     # None when the body has no coordinate grid
    inner = side if side else prompt_div + body_html
"""
import re

GX, GY = "#1565C0", "#D32F2F"
GRID_H = 700            # the grid's height on the slide, px (the slide is 1600 x 900; the fill area under the bar ~760)
GRID_DIGIT = 46         # the axis numbers' height on the slide, px (about the answer digits')


def _a(tag, k):
    m = re.search(r'\s' + k + r'="(-?[0-9.]+)"', tag)
    return float(m.group(1)) if m else None


def _set(tag, k, v):
    if re.search(r'\s' + k + '="', tag):
        return re.sub(r'(\s' + k + r'=")[^"]*"', lambda m: m.group(1) + str(v) + '"', tag, count=1)
    return re.sub(r'\s*/?>$', lambda m: f' {k}="{v}"' + m.group(0), tag, count=1)


def _xy(t):
    return [_a(t, k) for k in ("x1", "y1", "x2", "y2")]


MARK, MARK_FILL = "#333333", "#9e9e9e"   # Tim, 5 Dec evening: points and shapes neutral dark on the blue x / red y grid


def _redblue(c):
    c = (c or "").lower()
    if c in (GX.lower(), GY.lower()):
        return False
    m = re.fullmatch(r"#([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})", c)
    if not m:
        return c in ("red", "blue")
    r, g, b = (int(x, 16) for x in m.groups())
    return (r > 150 and g < 110 and b < 110) or (b > 150 and r < 110 and g < 170)


def marks(out):
    """points (dots, crosses), shapes, solid lines and point letters drawn red or blue take a neutral dark colour, so
    nothing on the grid clashes with the blue x and red y axes (Tim, 5 Dec evening). The (x, y) answer boxes and hops
    (rect, path) and dashed guides keep their axis colours; mirror lines are green dashed at the source."""
    def col(t, k, v):
        m = re.search(r"\s" + k + r'="([^"]*)"', t)
        return _set(t, k, v) if m and _redblue(m.group(1)) else t

    def el(m):
        t = m.group(0)
        if t.startswith("<line"):
            return t if "dasharray" in t else col(t, "stroke", MARK)
        if t.startswith("<circle"):
            return col(col(t, "fill", MARK), "stroke", MARK)
        if t.startswith("<polygon"):
            return col(col(t, "stroke", MARK), "fill", MARK_FILL)
        return t
    out = re.sub(r"<(?:line|circle|polygon)\b[^>]*>", el, out)

    def tx(m):
        if not re.fullmatch(r"[A-Z][\u2032']*\d?", m.group(2).strip()):
            return m.group(0)
        return col(m.group(1), "fill", MARK) + m.group(2) + "</text>"
    return re.sub(r"(<text\b[^>]*>)([^<]*)</text>", tx, out)


def grid_svg(sv):
    """the slide's copy of a coordinate grid drawing, or None when sv is not one"""
    if not sv or not sv.lstrip().startswith("<svg"):
        return None
    vb = re.search(r'viewBox="\s*([-0-9.]+)[ ,]+([-0-9.]+)[ ,]+([0-9.]+)[ ,]+([0-9.]+)\s*"', sv)
    if not vb:
        return None
    lines = re.findall(r"<line\b[^>]*>", sv)
    dark = [t for t in lines if re.search(r'stroke="#(222|000|111|333)', t, re.I)
            and (_a(t, "stroke-width") or 1) >= 1.8 and None not in _xy(t)]
    hx = [t for t in dark if abs(_xy(t)[1] - _xy(t)[3]) < .5 and abs(_xy(t)[2] - _xy(t)[0]) > 60]
    vy = [t for t in dark if abs(_xy(t)[0] - _xy(t)[2]) < .5 and abs(_xy(t)[3] - _xy(t)[1]) > 60]
    light = [t for t in lines if re.search(r'stroke="(#c9d3de|#ccc|#ddd|#d0d7e1)"', t, re.I)]
    if len(light) < 6:                          # #b9c6d3 is also the bar charts' and line graphs' grid colour: a grid in
        lb = [t for t in lines if re.search(r'stroke="#b9c6d3"', t, re.I) and None not in _xy(t)]   # it counts only with
        nv = sum(abs(_xy(t)[0] - _xy(t)[2]) < .5 for t in lb)        # lines both ways and no word labels ("Time (hours)")
        if nv >= 3 and len(lb) - nv >= 3 and not re.search(r"<text\b[^>]*>[^<]*[A-Za-z]{2}", sv):
            light = lb
    if not hx or not vy or len(light) < 6:
        return None
    ln = lambda t: abs(_xy(t)[2] - _xy(t)[0]) + abs(_xy(t)[3] - _xy(t)[1])
    hx = [t for t in hx if ln(t) >= .9 * max(map(ln, hx))]     # the axes are the longest dark lines (not a shape's edge)
    vy = [t for t in vy if ln(t) >= .9 * max(map(ln, vy))]
    X = max(hx, key=lambda t: _xy(t)[1])        # the lowest long horizontal line
    Y = min(vy, key=lambda t: _xy(t)[0])        # the leftmost long vertical line
    ax, ay = _xy(X)[1], _xy(Y)[0]
    hx0, hx1 = sorted((_xy(X)[0], _xy(X)[2])); vy0, vy1 = sorted((_xy(Y)[1], _xy(Y)[3]))
    mid = hx0 + .2 * (hx1 - hx0) < ay < hx1 - .2 * (hx1 - hx0) and vy0 + .2 * (vy1 - vy0) < ax < vy1 - .2 * (vy1 - vy0)
    xR, yT = max(_xy(X)[0], _xy(X)[2]), min(_xy(Y)[1], _xy(Y)[3])
    out = sv.replace(X, _set(_set(X, "stroke", GX), "stroke-width", max(3.5, (_a(X, "stroke-width") or 2) * 1.4)), 1)
    out = out.replace(Y, _set(_set(Y, "stroke", GY), "stroke-width", max(3.5, (_a(Y, "stroke-width") or 2) * 1.4)), 1)

    def poly(m):                                # arrowheads take their axis's colour
        t = m.group(0)
        pm = re.search(r'points="([^"]*)"', t)
        pts = [float(v) for v in re.findall(r"-?[0-9.]+", pm.group(1))] if pm else []
        if len(pts) < 4:
            return t
        if all(abs(v - ax) < 9 for v in pts[1::2]):
            return _set(t, "fill", GX)
        if all(abs(v - ay) < 9 for v in pts[0::2]):
            return _set(t, "fill", GY)
        return t
    out = re.sub(r"<polygon\b[^>]*>", poly, out)
    out = marks(out)

    TX = r"(<text\b[^>]*>)([^<]*)</text>"
    texts = list(re.finditer(TX, out))
    isnum = lambda w: bool(re.fullmatch(r"[-\u2212]?[\d.,]+", w))
    if mid:                                     # four quadrants: the x numbers share one row under the x axis, the y
        nums = [m for m in texts if isnum(m.group(2).strip()) and m.group(2).strip() != "0"]   # numbers one column
        rows, cols = {}, {}                     # left of the y axis; the 0 at the corner stays as it is
        for m in nums:
            rows.setdefault(round(_a(m.group(1), "y") or 0), []).append(m.start())
            cols.setdefault(round(_a(m.group(1), "x") or 0), []).append(m.start())
        ry = max((k for k in rows if k > ax), key=lambda k: len(rows[k]), default=None)
        cx = max((k for k in cols if k < ay), key=lambda k: len(cols[k]), default=None)
        xl = set(rows.get(ry, [])); yl = set(cols.get(cx, [])) - xl
    else:
        xl = {m.start() for m in texts if isnum(m.group(2).strip()) and (_a(m.group(1), "y") or 0) > ax + 2 and (_a(m.group(1), "x") or 0) >= ay - 2}
        yl = {m.start() for m in texts if isnum(m.group(2).strip()) and m.start() not in xl and (_a(m.group(1), "x") or 0) < ay - 2}

    def gap(starts, k):
        v = sorted(_a(m.group(1), k) or 0 for m in texts if m.start() in starts)
        d = [b - a for a, b in zip(v, v[1:]) if b - a > 1]
        return min(d) if d else 1e9
    want = GRID_DIGIT * float(vb.group(4)) / GRID_H
    wx = max([len(m.group(2).strip()) for m in texts if m.start() in xl] or [1])
    fx = min(want, .85 * gap(xl, "x") / max(1, wx * .6))
    fy = min(want, .85 * gap(yl, "y"))
    if mid:                                     # four quadrants: the numbers sit in the cells next to the origin, so
        fx = fy = min(fx, fy, .6 * min(gap(xl, "x"), gap(yl, "y")))   # one size, small enough that x "−1" never
        hl = sorted(_a(t, "y1") for t in light if abs(_xy(t)[1] - _xy(t)[3]) < .5)   # touches y "−1" or the 0
    boxes = []                                  # the labels' ink, for the new viewBox

    def lab(m):
        t, w = m.group(1), m.group(2).strip()
        x, y, f0 = _a(t, "x") or 0, _a(t, "y") or 0, _a(t, "font-size") or 16
        if m.start() in xl or w == "x":
            c, f = GX, (fx if mid else max(f0, fx))
            if mid and w != "x": y = ax + 2 + .75 * f                  # the x row just under the x axis
        elif m.start() in yl or w == "y":
            c, f = GY, (fy if mid else max(f0, fy))
            if mid and w != "y" and hl:                               # centred on its grid line, left of the y axis
                y = min(hl, key=lambda v: abs(v - (y - .35 * f0))) + .36 * f
                x = ay - 6; t = _set(t, "text-anchor", "end")
        elif mid and w == "0":                  # the origin's 0: in the corner under the x axis, left of the y axis
            x, y = ay - 6, ax + 2 + .75 * fx
            t = _set(_set(_set(_set(_set(t, "text-anchor", "end"), "font-size", round(.8 * fx, 1)), "x", round(x, 1)), "y", round(y, 1)), "font-weight", "700")
            return t + m.group(2) + "</text>"
        else:
            return m.group(0)
        if w == "x":                            # the axis letters at the axes' ends, clear of the bigger numbers
            x, y = xR + 14, ax
            t = _set(_set(t, "text-anchor", "start"), "dominant-baseline", "central")
        if w == "y":
            x, y = ay, yT - 12.5 - .25 * f           # its tail clear of the arrow tip
            t = _set(t, "text-anchor", "middle")
        for k, v in (("fill", c), ("font-weight", "700"), ("font-size", round(f, 1)), ("x", round(x, 1)), ("y", round(y, 1)), ("class", "gaxl")):
            t = _set(t, k, v)
        an = (re.search(r'text-anchor="(\w+)"', t) or [None, "start"])[1]
        wd = .62 * f * len(w)
        x0 = x - wd if an == "end" else x - wd / 2 if an == "middle" else x
        y0 = y - f / 2 if "central" in t else y - .8 * f
        boxes.append((x0, y0, x0 + wd, y0 + f))
        return t + m.group(2) + "</text>"
    out = re.sub(TX, lab, out)

    def dot(m):                                 # the plotted points bigger
        t = m.group(0)
        r = _a(t, "r") or 0
        fm = re.search(r'fill="([^"]*)"', t)
        f = fm.group(1).lower() if fm else ""
        return _set(t, "r", round(r * 1.8, 1)) if 0 < r < 12 and f and f != "none" and not f.startswith(("#fff", "white")) else t
    out = re.sub(r"<circle\b[^>]*>", dot, out)

    x0, y0, w0, h0 = (float(vb.group(i)) for i in (1, 2, 3, 4))
    bx = [(x0, y0, x0 + w0, y0 + h0)] + boxes
    a, b = min(v[0] for v in bx) - 4, min(v[1] for v in bx) - 4
    c, d = max(v[2] for v in bx) + 4, max(v[3] for v in bx) + 4
    out = re.sub(r'viewBox="[^"]*"', f'viewBox="{a:.1f} {b:.1f} {c - a:.1f} {d - b:.1f}"', out, count=1)
    head = re.match(r"<svg\b[^>]*>", out).group(0)
    out = re.sub(r'\s(width|height)="[^"]*"', "", head) + out[len(head):]
    return out


CSS = ("<style>.gside{display:grid;grid-template-columns:minmax(0,40%) minmax(0,1fr);column-gap:40px;height:" + str(GRID_H) + "px;"
       "align-items:center;width:100%}.gside .gq{display:flex;flex-direction:column;justify-content:center;gap:50px}"
       ".gside .prompt{text-align:left;margin:0;min-height:0;font-size:52px}"
       ".gside .frame{text-align:left;margin:0;font-size:56px;white-space:nowrap;line-height:1.3}"
       ".gside .frame:has(.gpair+.gpair),.gside .frame:has(.gpair~.gpair){white-space:normal;font-size:44px;line-height:1.1}"
       ".gpair{display:inline-block;white-space:nowrap;margin:0 .5em .25em 0}"
       ".gside .gfig{height:" + str(GRID_H) + "px;align-self:stretch;display:flex;align-items:center;justify-content:center;min-width:0}"
       ".gside .gfig svg{height:" + str(GRID_H) + "px;width:100%;max-width:none;max-height:none}"
       ".gside .gfig .gspace{display:none}"
       ".gxy{display:inline-flex;flex-direction:column;align-items:center;vertical-align:top;line-height:1}"
       ".gxy small{font:700 30px Lexend,sans-serif;margin-top:6px}"
       ".gx .jbox,.gx .sbox{border-color:" + GX + "!important}.gx small{color:" + GX + "}"
       ".gy .jbox,.gy .sbox{border-color:" + GY + "!important}.gy small{color:" + GY + "}</style>")
_BOX = (r"(⟦[^⟧]*⟧|_{3,}"                  # box markers, ___, or a box already drawn (a published slide: jbox / sbox)
        r'|<span class="(?:jbox|sbox)[^"]*"[^>]*>(?:<span[^>]*>(?:<span[^>]*>[^<]*</span>|[^<]*)</span>)*</span>)')


def grid_xy(html):
    """( [ ] , [ ] ): the first box blue with "x across" under it, the second red with "y up" (box markers or ___)"""
    return re.sub(r"\(\s*" + _BOX + r"\s*,\s*" + _BOX + r"\s*\)",
                  lambda m: f'<span class="gpair">( <span class="gxy gx"> {m.group(1)} <small>x across</small></span> , '
                            f'<span class="gxy gy"> {m.group(2)} <small>y up</small></span> )</span>', html)
    # (each pair stays whole; a frame with 2 or more pairs wraps between them, so it never runs into the grid)


def side(prompt_div, body):
    """the problem slide's prompt and body side by side when the body's picture is a coordinate grid, else None.
    body: render_html's pbody output (a .pvis picture, then an optional .frame with the answer lines)."""
    more = "".join(re.findall(r"<aw-more\b.*?</aw-more>", body, re.S))   # an answer line drawn as a picture: under the question
    if more:
        body = re.sub(r"<aw-more\b.*?</aw-more>", "", body, flags=re.S)
        more = f'<div class="gmore" style="zoom:1.6">{more.replace(" side", "")}</div>'
    m = re.search(r"<svg\b.*?</svg>", body, re.S)
    if not m:
        return None
    g = grid_svg(m.group(0))
    if not g:
        return None
    rest = re.sub(r'<div class="pvis">.*?</svg>\s*</div>', "", body, count=1, flags=re.S)
    if rest == body:                            # the picture is not in its own .pvis block: leave the slide as it is
        return None
    return CSS + f'<div class="gside"><div class="gq">{prompt_div}{more}{grid_xy(rest)}</div><div class="gfig">{g}</div></div>'


def _div_end(h, i):
    """the index just after the </div> closing the <div ...> that starts at h[i]"""
    d = 0
    for m in re.finditer(r"<div\b|</div>", h[i:]):
        d += 1 if m.group(0) == "<div" else -1
        if d == 0:
            return i + m.end()
    return -1


def apply_page(page):
    """a published lesson deck (lessons/<slug>/index.html) with the grid layout on its problem slides, in place: the same
    change render_html.py now makes when it builds a deck, without building the deck again (a full render drifts the
    lesson's teacher wording, notes and tool data). Returns (page, slides changed)."""
    n = 0

    def sec(m):
        nonlocal n
        s = m.group(0)
        if 'class="gside"' in s or 'class="pvis"' not in s:
            return s
        b = re.search(r'<b class="badge pb">[^<]*</b>(?=<div class="prompt">)', s)
        if not b:
            return s
        p0 = b.end(); p1 = _div_end(s, p0)
        if p1 < 0:
            return s
        e = s.find('<div class="answer"', p1)
        e = e if e >= 0 else s.rfind("</section>")
        g = side(s[p0:p1], s[p1:e])
        if not g:
            return s
        n += 1
        return s[:p0] + g + s[e:]
    page = re.sub(r'<section data-sec="[^"]*">.*?</section>', sec, page, flags=re.S)
    return page, n


if __name__ == "__main__":
    # python3 lessons/_kit/grid_slides.py [--dry] lessons/<slug>/index.html ...
    import sys
    a = sys.argv[1:]; dry = "--dry" in a
    for f in [x for x in a if x != "--dry"]:
        h = open(f, encoding="utf-8").read()
        h2, k = apply_page(h)
        print(f, k, "slides")
        if k and not dry:
            open(f, "w", encoding="utf-8").write(h2)
