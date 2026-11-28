"""Shared drawings and frames for the Kindergarten W10 lessons (WRM Y1 Aut B2 Steps 1 and 2):
introduce parts and wholes, part-whole model.
Not a lesson (name starts with _). Big, simple, uncluttered pictures for SPED/ELL Kindergarten."""
import svg
import pictures
from lessons import BOX, SBOX
from defs._k_w13 import pic, RED, YEL, GRN, BLU, BRN, ORG, K, _w  # noqa: F401

_F = 'font-family="Andika, sans-serif"'
HOOP = "#2e8b3a"
PNK = "#e85d9a"


def kpic(kind, cx, cy, s=40, col=None):
    """pic() plus a few pictures for these lessons: bee, ant, bean bag, cube, counter."""
    _p = pictures.draw(kind, cx, cy, s, col)        # a clearer picture from assets/pictures, if there is one
    if _p:
        return _p
    h = s / 2
    if kind == "bee":
        return (f'<ellipse cx="{cx-h*0.25}" cy="{cy-h*0.55}" rx="{h*0.32}" ry="{h*0.22}" fill="#dff2ff" {K}/>'
                f'<ellipse cx="{cx+h*0.2}" cy="{cy-h*0.6}" rx="{h*0.32}" ry="{h*0.22}" fill="#dff2ff" {K}/>'
                f'<ellipse cx="{cx}" cy="{cy}" rx="{h*0.8}" ry="{h*0.52}" fill="{YEL}" {K}/>'
                f'<rect x="{cx-h*0.25}" y="{cy-h*0.5}" width="{h*0.2}" height="{h}" fill="#222"/>'
                f'<rect x="{cx+h*0.15}" y="{cy-h*0.48}" width="{h*0.2}" height="{h*0.96}" fill="#222"/>'
                f'<circle cx="{cx-h*0.55}" cy="{cy-h*0.08}" r="{h*0.09}" fill="#222"/>')
    if kind == "ant":
        legs = "".join(f'<line x1="{cx+dx*h}" y1="{cy}" x2="{cx+dx*h+ex*h}" y2="{cy+h*0.6}" stroke="#222" stroke-width="2"/>'
                       for dx, ex in ((-0.2, -0.25), (0, 0), (0.2, 0.25)))
        return (legs + f'<circle cx="{cx-h*0.6}" cy="{cy-h*0.05}" r="{h*0.25}" fill="#333" {K}/>'
                f'<circle cx="{cx}" cy="{cy}" r="{h*0.28}" fill="#333" {K}/>'
                f'<ellipse cx="{cx+h*0.6}" cy="{cy+h*0.02}" rx="{h*0.38}" ry="{h*0.3}" fill="#333" {K}/>'
                f'<line x1="{cx-h*0.7}" y1="{cy-h*0.25}" x2="{cx-h*0.95}" y2="{cy-h*0.6}" stroke="#222" stroke-width="2"/>')
    if kind == "beanbag":
        c = col or BLU
        return (f'<rect x="{cx-h*0.75}" y="{cy-h*0.6}" width="{h*1.5}" height="{h*1.2}" rx="{h*0.35}" fill="{c}" {K}/>'
                f'<rect x="{cx-h*0.55}" y="{cy-h*0.4}" width="{h*1.1}" height="{h*0.8}" rx="{h*0.25}" fill="none" stroke="white" stroke-width="1.5" stroke-dasharray="3 3"/>')
    if kind == "cube":
        c = col or RED
        return f'<rect x="{cx-h*0.8}" y="{cy-h*0.8}" width="{h*1.6}" height="{h*1.6}" rx="3" fill="{c}" {K}/>'
    if kind == "counter":
        c = col or RED
        return f'<circle cx="{cx}" cy="{cy}" r="{h*0.78}" fill="{c}" {K}/>'
    return pic(kind, cx, cy, s, col)


def many(kind, n, col=None):
    return [(kind, col)] * n


def _grid(items, x0, y0, per, s, gap=8):
    out = ""
    for j, (k, c) in enumerate(items):
        out += kpic(k, x0 + s / 2 + (j % per) * (s + gap), y0 + s / 2 + (j // per) * (s + gap), s * 0.92, c)
    return out


def hoops(left, right, labels=("", ""), s=42, per=None, write=False, rows=None):
    """two green hoops side by side with pictures inside (left, right = lists of (kind, color)).
    labels are written under the hoops. Empty lists = empty hoops to draw in."""
    n = max(len(left), len(right), 1)
    per = per or (2 if n <= 4 else 3 if n <= 6 else 4)
    rws = rows or max(2, (n + per - 1) // per)
    iw, ih = per * (s + 8) - 8, rws * (s + 8) - 8
    w, h = iw + 50, ih + 44
    lab = 34 if any(labels) else 0
    body = ""
    for i, (items, l) in enumerate(zip((left, right), labels)):
        x = 4 + i * (w + 30)
        body += f'<ellipse cx="{x+w/2}" cy="{4+h/2}" rx="{w/2}" ry="{h/2}" fill="white" stroke="{HOOP}" stroke-width="6"/>'
        m = len(items)
        pr = min(per, m) if m else 1
        r_ = (m + pr - 1) // pr if m else 0
        gx = x + w / 2 - (pr * (s + 8) - 8) / 2
        gy = 4 + h / 2 - (r_ * (s + 8) - 8) / 2
        body += _grid(items, gx, gy, pr, s)
        if l:
            body += f'<text x="{x+w/2}" y="{h+34}" {_F} font-size="26" font-weight="bold" text-anchor="middle">{l}</text>'
    out = svg._svg(2 * w + 38, h + 8 + lab, body)
    return _w(out) if write else out


def hoop_throw(inn, out, kind="beanbag", col=BLU, s=44):
    """one hoop on the floor: `inn` things inside it, `out` things outside it (to the right)."""
    per = 3
    rws = max(1, (inn + per - 1) // per)
    w, h = per * (s + 8) + 50, rws * (s + 8) + 40
    body = f'<ellipse cx="{4+w/2}" cy="{4+h/2}" rx="{w/2}" ry="{h/2}" fill="white" stroke="{HOOP}" stroke-width="6"/>'
    pr = min(per, inn) if inn else 1
    rr = (inn + pr - 1) // pr if inn else 0
    body += _grid(many(kind, inn, col), 4 + w / 2 - (pr * (s + 8) - 8) / 2, 4 + h / 2 - (rr * (s + 8) - 8) / 2, pr, s)
    x0 = w + 40
    body += _grid(many(kind, out, col), x0, 4 + h / 2 - (s + 8 if out > 3 else s / 2), 3, s, gap=14)
    W = x0 + min(out, 3) * (s + 14) + 4 if out else w + 8
    return svg._svg(W, h + 8, body)


def kids(names, s=56, cols=None):
    """children in a row, each with a name card underneath."""
    cols = cols or [BLU, RED, GRN, ORG, PNK, YEL]
    gap = 96
    body = ""
    for i, n in enumerate(names):
        cx = 4 + gap / 2 + i * gap
        body += kpic("child", cx, 4 + s / 2 + 4, s, cols[i % len(cols)])
        body += (f'<rect x="{cx-40}" y="{s+16}" width="80" height="34" rx="8" fill="white" stroke="{RED}" stroke-width="2"/>'
                 f'<text x="{cx}" y="{s+40}" {_F} font-size="22" text-anchor="middle">{n}</text>')
    return svg._svg(8 + len(names) * gap, s + 56, body)


def big_circles(n=2, r=70, gap=40):
    """n big empty circles to draw or write in."""
    body = "".join(f'<circle cx="{4+r+i*(2*r+gap)}" cy="{4+r}" r="{r}" fill="white" stroke="{RED}" stroke-width="3"/>' for i in range(n))
    return _w(svg._svg(8 + n * 2 * r + (n - 1) * gap, 2 * r + 8, body))


def draw_box(w=420, h=130):
    body = f'<rect x="3" y="3" width="{w}" height="{h}" rx="14" fill="white" stroke="{RED}" stroke-width="3"/>'
    return _w(svg._svg(w + 6, h + 6, body))


def _fill(cx, cy, r, v, fs):
    """contents of one circle: int/str = number, ('c', n, col) = counters, list = pictures, None = empty."""
    if v is None:
        return ""
    if isinstance(v, tuple) and v[0] == "c":
        n, col = v[1], (v[2] if len(v) > 2 else RED)
        items = many("counter", n, col)
    elif isinstance(v, list):
        items = v
    else:
        return f'<text x="{cx}" y="{cy+fs*0.36}" {_F} font-size="{fs}" text-anchor="middle">{v}</text>'
    m = len(items)
    if m == 0:
        return ""
    rows = [m] if m <= 2 else ([(m + 1) // 2, m // 2] if m <= 6 else [3, 3, m - 6] if m <= 9 else [4, 3, m - 7])
    s = r * (0.62 if m <= 2 else 0.5 if m <= 6 else 0.4)
    out, k = "", 0
    for ri, cnt in enumerate(rows):
        for j in range(cnt):
            x = cx + (j - (cnt - 1) / 2) * (s + 4)
            y = cy + (ri - (len(rows) - 1) / 2) * (s + 4)
            out += kpic(items[k][0], x, y, s, items[k][1]); k += 1
    return out


def pwm(whole, a, b, orient="down", r=46, fs=36, labels=False, hl=False, write=True):
    """part-whole model in any direction. orient: down (whole on top), up (whole at the bottom),
    left (whole on the left), right (whole on the right). Each value: number, ('c', n[, color]) counters,
    list of (kind, color) pictures, or None (empty circle to write or draw in).
    labels=True writes the words whole / part instead of values. hl=True rings the whole in blue."""
    d = 2.15 * r
    if orient in ("down", "up"):
        W = 4 * r + 0.8 * r + 8
        wx = W / 2
        top, bot = 4 + r, 4 + r + d
        if orient == "down":
            wpos, ppos = (wx, top), [(4 + r, bot), (W - 4 - r, bot)]
        else:
            wpos, ppos = (wx, bot), [(4 + r, top), (W - 4 - r, top)]
        H = bot + r + 4
    else:
        H = 4 * r + 0.8 * r + 8
        wy = H / 2
        L, R = 4 + r, 4 + r + d
        if orient == "left":
            wpos, ppos = (L, wy), [(R, 4 + r), (R, H - 4 - r)]
        else:
            wpos, ppos = (R, wy), [(L, 4 + r), (L, H - 4 - r)]
        W = R + r + 4
    body = "".join(f'<line x1="{wpos[0]}" y1="{wpos[1]}" x2="{x}" y2="{y}" stroke="#222" stroke-width="2.5"/>' for x, y in ppos)
    body += f'<circle cx="{wpos[0]}" cy="{wpos[1]}" r="{r}" fill="#fff8e1" stroke="{"#1f5fbf" if hl else "#222"}" stroke-width="{4 if hl else 2.5}"/>'
    body += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="white" stroke="#222" stroke-width="2.5"/>' for x, y in ppos)
    if labels:
        body += f'<text x="{wpos[0]}" y="{wpos[1]+9}" {_F} font-size="26" text-anchor="middle">whole</text>'
        body += "".join(f'<text x="{x}" y="{y+9}" {_F} font-size="26" text-anchor="middle">part</text>' for x, y in ppos)
    else:
        body += _fill(wpos[0], wpos[1], r, whole, fs)
        body += "".join(_fill(x, y, r, v, fs) for (x, y), v in zip(ppos, (a, b)))
    out = svg._svg(W, H, body)
    return _w(out) if write else out


def tower(a, b, s=44, gap=0, c1=RED, c2=YEL):
    """a row of a cubes then b cubes (gap > 0 splits the 2 parts)."""
    body = ""
    for i in range(a + b):
        x = 4 + i * s + (gap if i >= a else 0)
        body += f'<rect x="{x}" y="4" width="{s}" height="{s}" fill="{c1 if i < a else c2}" stroke="#222" stroke-width="2"/>'
    return svg._svg(8 + (a + b) * s + gap, s + 8, body)


# ---------- sentence frames ----------
def pps(a=None, b=None, w=None, bx=BOX):
    """___ is a part. ___ is a part. The whole is ___. (one line each)."""
    v = lambda x: bx if x is None else str(x)
    return (f'<p class="frame">{v(a)} is a part. &nbsp;{v(b)} is a part.</p>'
            f'<p class="frame">The whole is {v(w)}.</p>')


def wps(w=None, a=None, b=None, bx=BOX):
    """whole first: ___ is the whole. ___ is a part. ___ is a part."""
    v = lambda x: bx if x is None else str(x)
    return (f'<p class="frame">{v(w)} is the whole.</p>'
            f'<p class="frame">{v(a)} is a part. &nbsp;{v(b)} is a part.</p>')


def pps1(bx=SBOX):
    """the stem, compact (small boxes)."""
    return pps(bx=bx)


def there_are(*rows):
    """'There are ___ birds in the sky.' lines; rows = text with {B} for the box."""
    return "".join(f'<p class="frame">{t.replace("{B}", BOX)}</p>' for t in rows)
