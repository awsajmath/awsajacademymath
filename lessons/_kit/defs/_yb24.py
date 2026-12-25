"""Shared helpers for year batch yb24 (G2 W08: subtract a 2-digit number from a 3-digit number, compare and order
unit and non-unit fractions, break apart the whole; G3 W08: number lines with mixed numbers, break apart a mixed number,
add two 4-digit numbers with one and with more than one exchange, subtract two 4-digit numbers with one exchange,
tenths as decimals). Not a lesson (the leading underscore keeps it from auto-loading).
- fwords() / finish(): teacher wording never shows a slash fraction: "3/7" becomes "3 sevenths", "2 1/4" becomes
  "2 and 1 quarter" in every guide note and slide note (Tim, 24 Nov). Multi-step problems (work=True) get calc=False.
- colm(): the written column method on a Th H T O grid (any number of columns): small carried digits under the
  answer (addition), crossed digits with the new digit above (subtraction), empty boxes to write in.
- pvc(): a Thousands / Hundreds / Tens / Ones chart with labeled place value counters, rows of 5, a dashed ring for
  an exchange and dashed crossed-out ghosts for pieces exchanged away.
Every picture uses svg._svg (width, height, viewBox)."""
from model_colors import PV as _PV, PV_TINT as _PVT, DEC as _DEC, DEC_TINT as _DECT  # one scheme with the tools
import re
import svg
from lessons import BOX, SBOX  # noqa: F401
from defs._yb18 import gd, upgrade, calc, Wm, wq, big, fr, pick, TF, choices, nc, W, vis  # noqa: F401

F = 'font-family="Andika, sans-serif"'
INK, BLUE = "#222", "#1f5fbf"
PVK = ["th", "h", "t", "o"]
HEAD = {"th": _PVT["Th"], "h": _PVT["H"], "t": _PVT["T"], "o": _PVT["O"]}
CCOL = {"th": _PV["Th"], "h": _PV["H"], "t": _PV["T"], "o": _PV["O"]}
CVAL = {"th": "1,000", "h": "100", "t": "10", "o": "1"}
NAME = {"th": "Thousands", "h": "Hundreds", "t": "Tens", "o": "Ones"}
SHORT = {"th": "Th", "h": "H", "t": "T", "o": "O"}

# ---------------------------------------------------------------- fractions in words (teacher wording)
_ORD = {2: ("half", "halves"), 3: ("third", "thirds"), 4: ("quarter", "quarters"), 5: ("fifth", "fifths"),
        6: ("sixth", "sixths"), 7: ("seventh", "sevenths"), 8: ("eighth", "eighths"), 9: ("ninth", "ninths"),
        10: ("tenth", "tenths"), 11: ("eleventh", "elevenths"), 12: ("twelfth", "twelfths"), 13: ("thirteenth", "thirteenths"),
        100: ("hundredth", "hundredths")}
_FR = re.compile(r"(?<![\w/.])(?:(\d+)\s+)?(\d+)\s*/\s*(\d+)(?![\w/])")


def fword(n, d, w=None):
    n, d = int(n), int(d)
    if d in _ORD:
        f = f"{n} {_ORD[d][0 if n == 1 else 1]}"
    else:
        f = f"{n} over {d}"
    return f"{w} and {f}" if w else f


def _words_text(t):
    return _FR.sub(lambda m: fword(m.group(2), m.group(3), m.group(1)), t)


def fwords(html):
    """every a/b (and w a/b) in the visible text of html becomes words; tags and attributes are left alone."""
    if not html or "/" not in html:
        return html
    out, i = [], 0
    for m in re.finditer(r"<[^>]+>", html):
        out.append(_words_text(html[i:m.start()])); out.append(m.group(0)); i = m.end()
    out.append(_words_text(html[i:]))
    res = "".join(out)
    if hasattr(html, "kw"):            # keep a remembered note (defs._yb18.G) upgradeable
        g = type(html)(res); g.kw = html.kw; return g
    return res


def finish(L):
    """last pass over a lesson: teacher wording in words (no slash fractions); work=True problems are never calc."""
    for sec in ("prereq", "ido", "wedo", "youdo", "exit"):
        for p in L[sec]:
            if p.get("guide"): p["guide"] = fwords(p["guide"])
            if p.get("notes"): p["notes"] = fwords(p["notes"])
            if p.get("work") is True: p["calc"] = False; p.setdefault("multistep", True)
    for k in ("warm_guide", "learn_guide"):
        if L.get(k): L[k] = fwords(L[k])
    if L.get("guide"):
        L["guide"] = {k: fwords(v) for k, v in L["guide"].items()}
    return L


# ---------------------------------------------------------------- column method (Th H T O)
def _xline(x1, y1, x2, y2, w=2.8):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{BLUE}" stroke-width="{w}" stroke-linecap="round"/>'


def colm(top, bot, op="+", ans=None, carry=None, exch=None, gets=(), n=4, cw=54, rh=56, heads=True, fs=36):
    """Column method on an n-column grid (n=4: Th H T O; n=3: H T O). top / bot / ans are strings right-aligned into
    the columns: a digit, ' ' (no digit) or '?' (an empty box for a missing digit). ans None = empty boxes.
    carry = {col: '1'}: small carried digit under the answer (col 0 = the left column).
    exch = {col: 'new digit'}: cross out the top digit and write the new digit small above it (subtraction).
    gets = cols whose top digit gets a small 1 in front (it now has 10 more).
    A calculation to work out (ans None) keeps a strip above the top digits (subtraction) or a carry row under the
    answer (addition) for the student's own marks."""
    keys = PVK[4 - n:]
    room = ans is None
    pad = lambda s: (" " * n + s)[-n:]
    top, bot = pad(top), pad(bot)
    ans = "?" * n if ans is None else pad(ans)
    carry, exch = carry or {}, exch or {}
    lx = 42
    body, y = "", 3
    ex_h = 28 if (exch or gets) else (32 if room and op != "+" else 0)
    crow = 26 if carry else (32 if room and op == "+" else 0)
    if heads:
        for c, k in enumerate(keys):
            body += (f'<rect x="{lx+c*cw}" y="{y}" width="{cw}" height="32" fill="{HEAD[k]}" stroke="{INK}" stroke-width="2"/>'
                     f'<text x="{lx+c*cw+cw/2}" y="{y+23}" {F} font-size="20" font-weight="700" text-anchor="middle">{SHORT[k]}</text>')
        y += 32
    y_top = y
    hgt = ex_h + rh
    write = False

    def cell(x, yy, h, ch):
        nonlocal write
        if ch == "?":
            write = True
            return f'<rect x="{x+7}" y="{yy+(h-rh)+7}" width="{cw-14}" height="{rh-14}" rx="4" fill="white" stroke="#555" stroke-width="1.8"/>'
        if ch.strip():
            return f'<text x="{x+cw/2}" y="{yy+(h-rh)+rh/2+fs*0.36:.1f}" {F} font-size="{fs}" text-anchor="middle">{ch}</text>'
        return ""

    for h in (hgt, rh, rh + crow):
        for c in range(n):
            body += f'<rect x="{lx+c*cw}" y="{y}" width="{cw}" height="{h}" fill="#fefefe" stroke="#9aa3ad" stroke-width="1.2"/>'
        y += h
    y = y_top
    for c in range(n):
        x = lx + c * cw
        body += cell(x, y, hgt, top[c])
        if c in exch:
            body += _xline(x + cw / 2 - 13, y + hgt - 12, x + cw / 2 + 13, y + ex_h + 10, 3)
            body += f'<text x="{x+cw/2+2}" y="{y+22}" {F} font-size="22" fill="{BLUE}" font-weight="700" text-anchor="middle">{exch[c]}</text>'
        if c in gets:
            body += f'<text x="{x+cw/2-17}" y="{y+ex_h+22}" {F} font-size="20" fill="{BLUE}" font-weight="700" text-anchor="middle">1</text>'
    y += hgt
    for c in range(n):
        body += cell(lx + c * cw, y, rh, bot[c])
    body += f'<text x="{lx/2+2}" y="{y+rh/2+12}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{op}</text>'
    y += rh
    body += f'<line x1="{lx-6}" y1="{y}" x2="{lx+n*cw+4}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for c in range(n):
        body += cell(lx + c * cw, y, rh, ans[c])
    y += rh
    for c, d in carry.items():
        body += f'<text x="{lx+c*cw+cw/2}" y="{y+20}" {F} font-size="21" fill="{BLUE}" font-weight="700" text-anchor="middle">{d}</text>'
    y += crow
    body += f'<line x1="{lx-6}" y1="{y}" x2="{lx+n*cw+4}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    out = svg._svg(2 * lx + n * cw - 22, y + 4, body)      # the ink (sign to last column) sits centered
    return W(out) if write else out


# ---------------------------------------------------------------- place value chart with counters
def _counter(cx, cy, r, k, ghost=False):
    if ghost:
        return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="white" stroke="#888" stroke-width="1.8" stroke-dasharray="4,3"/>'
                + _xline(cx - r, cy + r, cx + r, cy - r, 2.2))
    fs = r * {"th": 0.55, "h": 0.78, "t": 0.95, "o": 0.95}[k]
    tc = "#222" if k == "t" else "white"
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{CCOL[k]}" stroke="{INK}" stroke-width="1.4"/>'
            f'<text x="{cx}" y="{cy+fs*0.36:.1f}" {F} font-weight="700" font-size="{fs:.1f}" fill="{tc}" text-anchor="middle">{CVAL[k]}</text>')


def pvc(rows, n=4, sign="+", ring=(), cross=None, ghost=None, cw=150, r=13, heads=True, labels=None, big=True):
    """Th | H | T | O chart (n=4) with one row per number. rows = [(th, h, t, o), ...].
    ring = [(row, col)]: a dashed ring around the first 10 counters of that cell (an exchange).
    cross = {row: (..)}: cross out the last k counters of each cell (taken away).
    ghost = {row: (..)}: k extra dashed, crossed-out counters at the end of the cell (exchanged away).
    labels = text left of each row (default: '' then sign)."""
    keys = PVK[4 - n:]
    cross, ghost = cross or {}, ghost or {}
    lx = 36
    px = 2 * r + 4
    per = 5
    body, y = "", 3
    if heads:
        for c, k in enumerate(keys):
            x = lx + c * cw
            body += (f'<rect x="{x}" y="{y}" width="{cw}" height="32" fill="{HEAD[k]}" stroke="{INK}" stroke-width="2"/>'
                     f'<text x="{x+cw/2}" y="{y+22}" {F} font-size="19" font-weight="700" text-anchor="middle">{NAME[k]}</text>')
        y += 32
    for ri, row in enumerate(rows):
        g = ghost.get(ri, (0,) * n)
        tot = [row[c] + g[c] for c in range(n)]
        nr = max(1, max(-(-t // per) for t in tot))
        h = nr * px + 14
        for c, k in enumerate(keys):
            x = lx + c * cw
            body += f'<rect x="{x}" y="{y}" width="{cw}" height="{h}" fill="#fefefe" stroke="{INK}" stroke-width="2"{' data-cell="1"' if big else ''}/>'
            m = min(per, tot[c])
            gx = x + (cw - (m - 1) * px) / 2 if m else x
            cr = cross.get(ri, (0,) * n)[c]
            for i in range(tot[c]):
                cx, cy = gx + (i % per) * px, y + 7 + r + (i // per) * px
                gh = i >= row[c]
                body += _counter(cx, cy, r, k, gh)
                if not gh and i >= row[c] - cr:
                    body += _xline(cx - r - 1, cy + r + 1, cx + r + 1, cy - r - 1)
            if (ri, c) in ring and row[c] >= 10:
                body += (f'<rect x="{gx-r-4:.1f}" y="{y+3}" width="{4*px+2*r+8:.1f}" height="{px+2*r+8}" rx="9" fill="none" '
                         f'stroke="{BLUE}" stroke-width="2.8" stroke-dasharray="7,4"/>')
        lab = labels[ri] if labels else (sign if ri == 1 else "")
        if lab:
            body += f'<text x="{lx/2}" y="{y+h/2+11}" {F} font-size="32" font-weight="700" text-anchor="middle">{lab}</text>'
        y += h
    out = svg._svg(lx + n * cw + 3, y + 3, body)
    return W(out) if big else nc(out)          # big: the place cells set the size, so the chart fills its cell


def side(*pics, gap=30):
    out = svg.side_by_side(*pics, gap=gap)
    return W(out) if any('data-write' in p[:200] for p in pics) else out


# ---------------------------------------------------------------- tools
PVT = lambda v, cols=("Th", "H", "T", "O"): {"k": "pvchart", "cols": list(cols), "digits": v}
COLT = lambda a, b, op="+": {"k": "column", "a": a, "b": b, "op": op}


# ---------------------------------------------------------------- fraction bars (G2 compare and break apart lessons)
from defs._w09_g3g4 import cmp as fcmp, xeq, fbars, R, cards2, order_row, row, col, C1, C2, C3, C4  # noqa: E402,F401
FILLS = [C1, C2, C3, C4]


def bars(fr, unit=360, h=48, write=False, fs=30, label=True, big=False):
    """same-length bars stacked, one per fraction (n, d): d equal parts, n shaded, the stacked fraction at the left.
    write=True: nothing shaded (students shade)."""
    out = fbars([R(d, 0 if write else n, lab=(n, d), fill=FILLS[i % 4]) for i, (n, d) in enumerate(fr)],
                unit=unit, h=h, gap=12, fs=fs, write=write, label=label)
    if big: return W(out)                      # alone in its cell: the parts size the picture (it fills the cell)
    return out if write else nc(out)            # parts to look at, not write-in cells: the sheet sizes it as a picture


def cmpc(a, b, fs=44):
    """a ○ b where the circle is the one write-in cell (so the sheet scales the picture by it)."""
    return fcmp(a, b, fs=fs).replace('<circle ', '<circle data-cell="1" ', 1)


def pair(a, b, unit=230, write=False):
    """two same-length bars and a < > circle under them (the circle sets the size; shading bars stay write-in)."""
    return vstack(bars([a, b], unit=unit, h=44, write=write), cmpc(a, b), gap=8, write=True)


def ordr(fr, asc=True, fs=28):
    """fraction cards and an order row to write them in (smallest to greatest, or greatest to smallest)."""
    from defs._g4_fractions_b import caption
    items = []
    for i in range(len(fr)):
        items += [(None, None)] + ([("<" if asc else ">")] if i < len(fr) - 1 else [])
    cap = caption("smallest  →  greatest" if asc else "greatest  →  smallest", fs=26)
    return vstack(cards2(fr, fs=fs, write=False, ch=fs * 2.4), cap, xeq(items, fs=40, write=True, gap=10), gap=8)


def segbar(d, segs, unit=380, h=56, lab=None, fs=30, nb=None):
    """one bar of d equal parts shaded in colored runs: segs = [count, count, ...] (one color each)."""
    return fbars([R(d, sum(segs), segs=[(k, FILLS[i % 4]) for i, k in enumerate(segs)], lab=lab, nb=nb)], unit=unit, h=h, fs=fs, label=lab is not None)


FBT = lambda d, n=1: {"k": "fractionbar", "den": d, "shaded": n}
FLT = lambda *dens: {"k": "fractionlines", "dens": list(dens)}
CMPT = lambda a, b: {"k": "compare", "a": a, "b": b}


def _size(s):
    m = re.search(r'viewBox="[-0-9. ]*?([0-9.]+)[ ,]+([0-9.]+)"', s[:s.index('>') + 1])
    return float(m.group(1)), float(m.group(2))


def _inner(s):
    s = s.strip()
    return s[s.index('>') + 1:s.rindex('</svg>')]


def vstack(*svgs, gap=10, write=None):
    """pictures one above the other, centered, as ONE flat svg (no nested <svg>, so the sheet can see the write-in
    cells inside and scale the whole picture)."""
    svgs = [x for x in svgs if x]
    sz = [_size(x) for x in svgs]
    Wd = max(w for w, _ in sz)
    body, y = "", 0
    for x, (w, h) in zip(svgs, sz):
        body += f'<g transform="translate({(Wd - w) / 2:.1f},{y:.1f})">{_inner(x)}</g>'
        y += h + gap
    out = svg._svg(round(Wd), round(y - gap), body)
    if write is None:
        write = any('data-write' in x[:200] for x in svgs)
    return W(out) if write else out


def hstack(*svgs, gap=30, write=None):
    """pictures side by side, bottoms lined up, as ONE flat svg."""
    svgs = [x for x in svgs if x]
    sz = [_size(x) for x in svgs]
    Hh = max(h for _, h in sz)
    body, x0 = "", 0
    for x, (w, h) in zip(svgs, sz):
        body += f'<g transform="translate({x0:.1f},{(Hh - h) / 2:.1f})">{_inner(x)}</g>'
        x0 += w + gap
    out = svg._svg(round(x0 - gap), round(Hh), body)
    if write is None:
        write = any('data-write' in x[:200] for x in svgs)
    return W(out) if write else out
