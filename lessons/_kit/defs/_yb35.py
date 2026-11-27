"""Shared helpers for year batch yb35 (G4 W16: multiply a unit fraction by an integer; G5 W16: multi-step fraction
problems, multiply fractions by integers, multiply fractions by fractions; K W17: make doubles, finding the difference,
equal groups by sharing, find / recognise a half of a quantity, recognise a quarter of a quantity).
Not a lesson (the leading underscore keeps it from auto-loading).
- fin(): attach the notes (Guide D fields), then teacher wording in words (no slash fractions, "3 eighths") and all
  student text (q, prompt, work, slide, a) with stacked fractions; multi-step problems (work=True) are never calc.
- K pictures: objects in rings (halves / quarters), plates to share into, two lined-up rows (difference), a bar split
  into equal parts with counters in each part.
- G4/G5 pictures come from shared helpers (xeq, barsm, fnl, area_rect); sf() / mx() write stacked fractions in text.
Every picture uses svg._svg (width, height, viewBox)."""
import re
import svg
from lessons import BOX, SBOX, _gd  # noqa: F401
from defs._cc_b2 import finish as _finish, sheet_guide, warm_guide  # noqa: F401
from defs._cc_b5 import guide, learn_guide, N, area_rect  # noqa: F401
from defs._yb24 import fwords
from defs._yb22 import tf_rows, mc  # noqa: F401
from defs._yb01 import (vis, big, fr, frs, choices, TF, w4, domino, dbl_frame, hands, two_rows, group, W, wide3,  # noqa: F401
                        wcount, wpics, wshape, wcmp, wtrack, tens_ones, plain_row)
from defs._cc_b1 import obj

_F = 'font-family="Andika, sans-serif"'
INK = "#222"
RED, BLU, YEL, GRN = "#e04a3a", "#3b7dd8", "#f2c300", "#3f9b3a"
RING = "#d12f2f"
def frac_html(n, d, whole=None):
    w = f'<span class="mixw">{whole}</span>' if whole else ""
    return f'{w}<span class="sfrac"><span class="fn">{n}</span><span class="fd">{d}</span></span>'


_FRE = re.compile(r"(?<![\w/.:])(?:(\d+)\s+)?(\d+)/(\d+)(?![\w/])")


def stack_fracs(html):
    """every n/d and w n/d in the visible text becomes a stacked fraction (tags and svg pictures are left alone)."""
    if not html or "/" not in html: return html
    out, i = [], 0
    for m in re.finditer(r"<(svg|style|script)\b.*?</\1>|<[^>]+>", html, re.S):
        out.append(_FRE.sub(lambda x: frac_html(x.group(2), x.group(3), x.group(1)), html[i:m.start()])); out.append(m.group(0)); i = m.end()
    out.append(_FRE.sub(lambda x: frac_html(x.group(2), x.group(3), x.group(1)), html[i:]))
    return "".join(out)


SFB = f'<span class="sfrac fbox"><span class="fn">{BOX}</span><span class="fd">{BOX}</span></span>'   # stacked answer box


def sf(n, d):
    return frac_html(n, d)


def mx(w, n, d):
    return frac_html(n, d, w)


def calc(q):
    """a bare calculation for an option A grid cell (the answer goes on the grid)."""
    return f'<p class="big">{q}</p>'


def bigs(t):
    return f'<p class="big">{t}</p>'


# ---------------------------------------------------------------- finishing
_STU = ("q", "prompt", "work")   # slide and answer text stay a/b: the slide renderer escapes HTML there and stacks a/b itself


def fin(L, notes):
    _finish(L, notes)
    for sec in ("prereq", "ido", "wedo", "youdo", "exit"):
        for p in L[sec]:
            if p.get("work") is True: p["calc"] = False; p["multistep"] = True   # renderer drops work=True before its multi-step test
            for k in ("guide", "notes"):
                if p.get(k): p[k] = fwords(p[k])
            w = p.get("work")
            if p.get("svg") == "" and isinstance(w, str) and w.startswith('<div class="vis">') and w.endswith("</div>") and w.count("<svg") == w.count("</svg>") and w[17:].startswith("<svg") and w[17:-6].endswith("</svg>"):
                p["svg"], p["work"] = w[17:-6], ""        # an equation alone: the picture (slides show svg, not work)
            for k in _STU:
                if isinstance(p.get(k), str): p[k] = stack_fracs(p[k])
    for w in L.get("warm4", []):
        for k in _STU:
            if isinstance(w.get(k), str): w[k] = stack_fracs(w[k])
    for r in L.get("warm", []):
        for sd in ("low", "high"):
            for k in _STU:
                if isinstance(r.get(sd, {}).get(k), str): r[sd][k] = stack_fracs(r[sd][k])
    for k in ("warm_guide", "learn_guide"):
        if L.get(k): L[k] = fwords(L[k])
    if L.get("guide"):
        L["guide"] = {k: fwords(v) for k, v in L["guide"].items()}
    return L


# ---------------------------------------------------------------- K pictures
def _o(kind, cx, cy, s, col=None):
    if kind == "counter":
        return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{s*0.42:.1f}" fill="{col or RED}" stroke="{INK}" stroke-width="2.2"/>'
    return obj(kind, cx, cy, s * 0.9, col)


def ringed(sizes, kind="counter", s=50, gap=10, col=None, cols=None, write=False, only=None):
    """one row of objects; a red ring round each group (sizes = the group sizes, left to right).
    sizes with one number = no rings (a plain row). cols = a color per group."""
    pad, sep = 10, 18
    x, body = pad, ""
    for gi, n in enumerate(sizes):
        x0 = x
        for i in range(n):
            body += _o(kind, x + s / 2, pad + 6 + s / 2, s, (cols[gi] if cols else col))
            x += s + gap
        x -= gap
        if len(sizes) > 1 and (only is None or gi in only):
            body += (f'<rect x="{x0-6:.1f}" y="{pad-2}" width="{x-x0+12:.1f}" height="{s+16}" rx="{(s+16)/2:.1f}" '
                     f'fill="none" stroke="{RING}" stroke-width="3.4"/>')
        x += sep + gap
    out = svg._svg(x - sep - gap + pad, s + 2 * pad + 14, body)
    return W(out) if write else out


def rows_of(n, per, kind="counter", s=48, gap=12, col=None, write=False):
    """n objects in rows of `per` (to circle half of, or to share)."""
    body = ""
    for i in range(n):
        body += _o(kind, 8 + s / 2 + (i % per) * (s + gap), 8 + s / 2 + (i // per) * (s + gap), s, col)
    rows = (n + per - 1) // per
    out = svg._svg(16 + min(n, per) * (s + gap) - gap, 16 + rows * (s + gap) - gap, body)
    return W(out) if write else out


def plates(contents, kind="counter", s=34, r=None, col=None, names=None, per=None):
    """plates side by side; contents[i] objects on plate i (None or 0 = an empty plate to draw on).
    names = a word under each plate (Plate A ...)."""
    k = len(contents)
    mx_ = max([c or 0 for c in contents] + [1])
    per = per or (2 if mx_ <= 4 else 3)
    rows = (mx_ + per - 1) // per
    r = r or max(56, (max(per, rows) * (s + 6)) / 2 + 18)
    gap = 18
    H = 2 * r + 12 + (34 if names else 0)
    body, write = "", False
    for i, c in enumerate(contents):
        cx, cy = 6 + r + i * (2 * r + gap), 6 + r
        body += (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#fafafa" stroke="{INK}" stroke-width="3"/>'
                 f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*0.8:.1f}" fill="none" stroke="#bbb" stroke-width="1.6"/>')
        if not c:
            write = True
            continue
        nr = (c + per - 1) // per
        for j in range(c):
            rr, cc = j // per, j % per
            inrow = min(per, c - rr * per)
            ox = cx + (cc - (inrow - 1) / 2) * (s + 6)
            oy = cy + (rr - (nr - 1) / 2) * (s + 6)
            body += _o(kind, ox, oy, s, col)
        if names:
            body += f'<text x="{cx:.1f}" y="{2*r+38:.1f}" {_F} font-size="24" font-weight="700" text-anchor="middle">{names[i]}</text>'
    if names and write:
        for i, c in enumerate(contents):
            if not c:
                cx = 6 + r + i * (2 * r + gap)
                body += f'<text x="{cx:.1f}" y="{2*r+38:.1f}" {_F} font-size="24" font-weight="700" text-anchor="middle">{names[i]}</text>'
    out = svg._svg(12 + k * 2 * r + (k - 1) * gap, H, body)
    return W(out) if write else out


def share(n, k, kind="counter", s=46, per=None, pl_s=30):
    """the things to share on top (a row), k empty plates below to draw into (Share n into k groups)."""
    top = rows_of(n, per or min(n, 10), kind, s=s)
    return W(svg.stack(top, plates([0] * k, kind, s=pl_s, r=58 if k <= 3 else 50), gap=16))


def diff_rows(a, b, kind="counter", names=("A", "B"), s=50, gap=10, cols=(RED, BLU), mark=False, write=False):
    """two rows lined up from the left (one to one), a name on the left of each row.
    mark=True: a dashed blue box round the extra ones in the longer row (the difference)."""
    lw = round(max(16 + max(len(names[0]), len(names[1])) * 15, 12 + 6 + max(svg.text_w(nm, 27) for nm in names)))  # names fit
    body = ""
    for ri, (n, nm) in enumerate(((a, names[0]), (b, names[1]))):
        cy = 8 + s / 2 + ri * (s + 22)
        body += f'<text x="{lw-12}" y="{cy+9:.1f}" {_F} font-size="27" font-weight="700" text-anchor="end">{nm}</text>'
        for i in range(n):
            body += _o(kind, lw + s / 2 + i * (s + gap), cy, s, cols[ri])
    if mark and a != b:
        lo, hi = min(a, b), max(a, b)
        ri = 0 if a > b else 1
        x0 = lw + lo * (s + gap) - gap / 2
        y0 = 8 + ri * (s + 22) - 6
        body += (f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{(hi-lo)*(s+gap):.1f}" height="{s+12}" rx="10" fill="none" '
                 f'stroke="{BLU}" stroke-width="3" stroke-dasharray="8 6"/>')
    w = lw + max(a, b) * (s + gap) - gap + 10
    out = svg._svg(w, 16 + 2 * s + 22, body)
    return W(out) if write else out


def towers(a, b, s=30, names=None, cols=(RED, BLU)):
    """two cube towers side by side on the same base line (compare: the difference is the extra cubes)."""
    h = max(a, b)
    body = ""
    for ti, n in enumerate((a, b)):
        x = 30 + ti * (s + 70)
        for i in range(n):
            y = 8 + (h - 1 - i) * s
            body += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{cols[ti]}" stroke="{INK}" stroke-width="2"/>'
        body += f'<text x="{x+s/2}" y="{8+h*s+30}" {_F} font-size="26" font-weight="700" text-anchor="middle">{(names or ("", ""))[ti] or n}</text>'
    return svg._svg(60 + 2 * s + 70, 8 + h * s + 40, body)


def bar_split(total, k, kind="counter", s=30, top=True, show=True, write=False, cell=None):
    """a bar with `total` written over it, cut into k equal parts with total/k counters in each part (WRM bar model).
    show=False leaves the parts empty (students draw)."""
    each = total // k
    per = 2 if each <= 4 else 3
    rows = (each + per - 1) // per
    cw = cell or max(per * (s + 8) + 16, 90)
    ch = rows * (s + 8) + 18
    y0 = 46 if top else 6
    body = ""
    if top:
        X1 = 8 + k * cw
        body += (f'<path d="M10,{y0-6} L10,{y0-18} L{X1-2},{y0-18} L{X1-2},{y0-6}" fill="none" stroke="{INK}" stroke-width="2.4"/>'
                 f'<text x="{8+k*cw/2}" y="{y0-24}" {_F} font-size="28" font-weight="700" text-anchor="middle">{total}</text>')
    for i in range(k):
        x = 8 + i * cw
        body += f'<rect x="{x}" y="{y0}" width="{cw}" height="{ch}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
        if show:
            for j in range(each):
                cx = x + cw / 2 + ((j % per) - (min(per, each - (j // per) * per) - 1) / 2) * (s + 8)
                cy = y0 + 9 + s / 2 + (j // per) * (s + 8)
                body += _o(kind, cx, cy, s)
    out = svg._svg(16 + k * cw, y0 + ch + 6, body)
    return W(out) if write else out


def kids(n, s=64, gap=18, names=None):
    """n children in a row (who share), optional names under them."""
    body = ""
    for i in range(n):
        cx = 8 + s / 2 + i * (s + gap)
        body += obj("child", cx, 8 + s / 2, s * 0.95)
        if names:
            body += f'<text x="{cx}" y="{s+38}" {_F} font-size="22" font-weight="700" text-anchor="middle">{names[i]}</text>'
    return svg._svg(16 + n * (s + gap) - gap, s + (46 if names else 16), body)


def stack(*pics, gap=14):
    return svg.stack(*pics, gap=gap)


def side(*pics, gap=40):
    return svg.side_by_side(*pics, gap=gap)


# ---------------------------------------------------------------- tools
CNT = lambda n, rows=None: {"k": "counters", "n": n, **({"rows": rows} if rows else {})}
TF10 = lambda n: {"k": "tenframe", "count": n}
EQG = lambda groups, each, item="counters": {"k": "equalgroups", "groups": groups, "each": each, "total": groups * each, "item": item}
SHARE = lambda total, groups, unit="": {"k": "barmodel", "mode": "share", "total": total, "groups": groups, "each": "?", **({"unit": unit} if unit else {})}
CMP = lambda a, la, b, lb: {"k": "barmodel", "mode": "compare", "bars": [{"label": la, "value": a}, {"label": lb, "value": b}], "diff": "?"}
FB = lambda den, shaded, bars=None: {"k": "fractionbar", "den": den, "shaded": shaded, **({"bars": bars} if bars else {})}
MIXT = lambda num, den: {"k": "mixedfrac", "num": num, "den": den}
NL = lambda to, den, jumps: {"k": "numberline", "from": 0, "to": to, "step": f"1/{den}", "labels": "ends", "jumps": jumps}
GRIDT = lambda cols, rows: {"k": "grid", "cols": cols, "rows": rows}


def cstack(*pics, gap=14):
    """pictures one under another, each centered."""
    ws = [float(re.search(r'width="([\d.]+)"', p).group(1)) for p in pics]
    hs = [float(re.search(r'height="([\d.]+)"', p).group(1)) for p in pics]
    Wd, y, body = max(ws), 0, ""
    write = any('data-write' in p[:200] for p in pics)
    for p, w, h in zip(pics, ws, hs):
        vb = re.search(r'viewBox="([^"]+)"', p).group(1)
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', p)
        body += f'<svg x="{(Wd-w)/2:.1f}" y="{y:.1f}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'
        y += h + gap
    out = svg._svg(Wd, y - gap, body)
    return W(out) if write else out


def match(left, right, w=190, h=58, gap=16, mid=170, fs=28):
    """matching cards: left column and right column, a dot on the inside edge of each card to draw lines between."""
    n = max(len(left), len(right))
    body = ""
    for ci, items in enumerate((left, right)):
        x = 6 + ci * (w + mid)
        fill = "#dff2ee" if ci == 0 else "#e4e6f8"
        for i, t in enumerate(items):
            y = 6 + i * (h + gap)
            body += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{INK}" stroke-width="2.4"/>'
                     f'<text x="{x+w/2}" y="{y+h/2+fs*0.36:.1f}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{t}</text>')
            dx = x + w + 12 if ci == 0 else x - 12
            body += f'<circle cx="{dx}" cy="{y+h/2}" r="6" fill="{INK}"/>'
    return W(svg._svg(12 + 2 * w + mid, 12 + n * (h + gap) - gap, body))


def arrow_pair(a, b, gap=30):
    """picture a, a right arrow, picture b (WRM 'make the same again' layout)."""
    ar = svg._svg(70, 40, f'<line x1="6" y1="20" x2="52" y2="20" stroke="{INK}" stroke-width="4"/><path d="M64,20 l-16,-10 l0,20 Z" fill="{INK}"/>')
    ha, hb = (float(re.search(r'height="([\d.]+)"', p).group(1)) for p in (a, b))
    H = max(ha, hb)
    def mid(p, h):
        return cstack(svg._svg(1, (H - h) / 2 + 0.01, ""), p, gap=0) if h < H else p
    return side(mid(a, ha), cstack(svg._svg(1, (H - 40) / 2 + 0.01, ""), ar, gap=0), mid(b, hb), gap=18)


def die(n, s=40):
    """one die face with n pips (1 to 6)."""
    P = {1: [(1, 1)], 2: [(0, 0), (2, 2)], 3: [(0, 0), (1, 1), (2, 2)], 4: [(0, 0), (2, 0), (0, 2), (2, 2)],
         5: [(0, 0), (2, 0), (1, 1), (0, 2), (2, 2)], 6: [(0, 0), (2, 0), (0, 1), (2, 1), (0, 2), (2, 2)]}
    side_ = 3 * s
    body = f'<rect x="4" y="4" width="{side_}" height="{side_}" rx="16" fill="white" stroke="{INK}" stroke-width="3"/>'
    for (c, r) in P[n]:
        body += f'<circle cx="{4+s/2+c*s}" cy="{4+s/2+r*s}" r="{s*0.3}" fill="{RED}"/>'
    return svg._svg(side_ + 8, side_ + 8, body)


def dice(*ns, s=36, gap=16):
    return side(*[die(n, s) for n in ns], gap=gap)


def share_h(n, k, kind="counter", s=34, per=None, r=48):
    """the things to share (in rows) on the left, an arrow, k empty plates on the right: a wide, short picture."""
    per = per or (n if n <= 5 else (n + 1) // 2)
    return W(arrow_pair(rows_of(n, per, kind, s=s, gap=6), plates([0] * k, kind, r=r)))


def abc(*pics, gap=16, fs=34):
    """pictures one under another, each with a big letter (A, B, C) on its left (choose one)."""
    rows = []
    for i, p in enumerate(pics):
        lab = svg._svg(50, 50, f'<text x="22" y="38" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{"ABCD"[i]}</text>')
        rows.append(arrow_pair(lab, p).replace('<line x1="6" y1="20" x2="52" y2="20"', '<line x1="6" y1="20" x2="6" y2="20"').replace('<path d="M64,20 l-16,-10 l0,20 Z"', '<path d="M0,0"'))
    ws = [float(re.search(r'width="([\d.]+)"', r).group(1)) for r in rows]
    Wd, y, body = max(ws), 0, ""
    for r in rows:
        h = float(re.search(r'height="([\d.]+)"', r).group(1))
        vb = re.search(r'viewBox="([^"]+)"', r).group(1)
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', r)
        body += f'<svg x="0" y="{y:.1f}" width="{re.search(r'width="([\d.]+)"', r).group(1)}" height="{h}" viewBox="{vb}">{inner}</svg>'
        y += h + gap
    return svg._svg(Wd, y - gap, body)


def story(*lines, fs=28):
    """a word problem drawn as lines of text with stacked fractions (each line a list of xeq tokens:
    str text, (n, d) fraction, ('m', w, n, d) mixed number). Keeps fractions out of the one-line prompt."""
    from defs._g4_fractions_b import xeq
    rows = [xeq(list(l), fs=fs, write=False, gap=8) for l in lines]
    ws = [float(re.search(r'width="([\d.]+)"', r).group(1)) for r in rows]
    Wd, y, body = max(ws), 0, ""
    for r in rows:
        h = float(re.search(r'height="([\d.]+)"', r).group(1))
        vb = re.search(r'viewBox="([^"]+)"', r).group(1)
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', r)
        body += f'<svg x="0" y="{y:.1f}" width="{re.search(r"width=.([0-9.]+)", r).group(1)}" height="{h}" viewBox="{vb}">{inner}</svg>'
        y += h - fs * 0.2
    return svg._svg(Wd, y + fs * 0.2, body)
