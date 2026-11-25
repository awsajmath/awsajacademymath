"""Helpers for yb61 builder B (K Add ones using number bonds; G1 Use a place value chart). Not a lesson.
Big plain pictures: picture + picture rows, part-whole models with big circles, tens rods and ones cubes, place value
charts (tens and ones) with counters or base 10 inside, numbers written in the chart. Every picture uses svg._svg."""
import re
import lessons  # noqa: F401
import svg

F = 'font-family="Andika, sans-serif"'
INK = "#222"
ROD, ONE = "#f2c300", "#e04a3a"
HEAD = {"T": "#fdeebd", "O": "#f8cfca"}
HEADW = {"T": "Tens", "O": "Ones"}


def _dims(s):
    w = float(re.search(r'width="([\d.]+)"', s).group(1))
    h = float(re.search(r'height="([\d.]+)"', s).group(1))
    return w, h


def _inner(s, x, y):
    w, h = _dims(s)
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
    return f'<svg x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'


def plus(a, b, op="+", fs=56, gap=22):
    """two pictures with a big + (or other sign) between them, bottoms lined up in the middle."""
    (wa, ha), (wb, hb) = _dims(a), _dims(b)
    H = max(ha, hb)
    ow = fs * 0.75
    body = _inner(a, 0, (H - ha) / 2) + _inner(b, wa + 2 * gap + ow, (H - hb) / 2)
    body += f'<text x="{wa + gap + ow / 2:.1f}" y="{H / 2 + fs * 0.35:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{op}</text>'
    return svg._svg(round(wa + 2 * gap + ow + wb), round(H), body)


def dots(n, r=18, per=5, col=ONE, gap=8):
    """loose counters in rows of `per`."""
    body = ""
    for i in range(n):
        cx = 4 + r + (i % per) * (2 * r + gap)
        cy = 4 + r + (i // per) * (2 * r + gap)
        body += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
    cols, rows = min(n, per), (n + per - 1) // per
    return svg._svg(8 + cols * 2 * r + (cols - 1) * gap, 8 + rows * 2 * r + (rows - 1) * gap, body)


def pw(whole, parts, r=46, fs=38):
    """a big part-whole model (whole on top). None = an empty circle to write in."""
    n = len(parts)
    gap = 60
    Wd = n * 2 * r + (n - 1) * gap + 8
    wx, wy = Wd / 2, 4 + r
    py = wy + 2.5 * r
    body = ""
    for i in range(n):
        px = 4 + r + i * (2 * r + gap)
        body += f'<line x1="{wx}" y1="{wy}" x2="{px}" y2="{py}" stroke="{INK}" stroke-width="3"/>'

    def c(cx, cy, v, fill):
        t = f'<text x="{cx}" y="{cy + fs * 0.36:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{v}</text>' if v is not None else ""
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="3"/>' + t
    body += c(wx, wy, whole, "#fff8e1")
    for i, p in enumerate(parts):
        body += c(4 + r + i * (2 * r + gap), py, p, "white")
    s = svg._svg(round(Wd), round(py + r + 4), body)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if None in [whole, *parts] else s


def rods(tens, ones, s=20, add=0, gap=8):
    """base 10: tens rods (vertical, 10 squares) and ones cubes in a column of pairs; `add` extra ones drawn yellow."""
    body, x = "", 4
    for _ in range(tens):
        body += f'<rect x="{x}" y="4" width="{s}" height="{10 * s}" fill="{ROD}" stroke="{INK}" stroke-width="1.8" data-cell="0"/>'
        body += "".join(f'<line x1="{x}" y1="{4 + i * s}" x2="{x + s}" y2="{4 + i * s}" stroke="#8a6d00" stroke-width="1"/>' for i in range(1, 10))
        x += s + gap
    if tens:
        x += 10
    for i in range(ones + add):
        cx = x + (i % 2) * (s + 5)
        cy = 4 + 10 * s - (i // 2 + 1) * (s + 5) + 5
        fill = "#ffe680" if i >= ones else ONE
        body += f'<rect x="{cx}" y="{cy}" width="{s}" height="{s}" fill="{fill}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
    w = x + (2 * (s + 5) if ones + add else -gap - 10 + 4)
    return svg._svg(round(w + 4), 10 * s + 10, body)


def pvc(tens=None, ones=None, kind="counters", digits=None, write=False, cw=190, body_h=170, fs=30, r=17):
    """a tens and ones place value chart. kind: 'counters' (place value counters "10" / "1"), 'base10' (rods and
    cubes), or None (empty). digits = (t, o) written in a bottom row; a value of None there is an empty box to write in.
    write=True adds an empty digits row."""
    hh = 50
    rowd = 70 if (digits is not None or write) else 0
    H = hh + body_h + rowd
    body = ""
    for i, col in enumerate("TO"):
        x = 4 + i * cw
        body += f'<rect x="{x}" y="4" width="{cw}" height="{hh}" fill="{HEAD[col]}" stroke="{INK}" stroke-width="2.4"/>'
        body += f'<text x="{x + cw / 2}" y="{4 + hh / 2 + fs * 0.36:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{HEADW[col]}</text>'
        if body_h:
            body += f'<rect x="{x}" y="{4 + hh}" width="{cw}" height="{body_h}" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        if rowd:
            body += f'<rect x="{x}" y="{4 + hh + body_h}" width="{cw}" height="{rowd}" fill="white" stroke="{INK}" stroke-width="2.4"/>'
            v = digits[i] if digits is not None else None
            if v is not None:
                body += f'<text x="{x + cw / 2}" y="{4 + hh + body_h + rowd / 2 + 18}" {F} font-size="50" font-weight="700" text-anchor="middle">{v}</text>'
    n = (tens or 0, ones or 0)
    if kind == "counters":
        for i, (k, lab, fill) in enumerate(((n[0], "10", "#fdeebd"), (n[1], "1", "#f8cfca"))):
            x0 = 4 + i * cw
            per = 5
            sp = (cw - 2 * r * per) / (per + 1)
            for j in range(k):
                cx = x0 + sp + r + (j % per) * (2 * r + sp)
                cy = 4 + hh + 26 + r + (j // per) * (2 * r + 14)
                body += (f'<circle cx="{cx:.1f}" cy="{cy}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
                         f'<text x="{cx:.1f}" y="{cy + 7}" {F} font-size="{19 if lab == "10" else 21}" font-weight="700" text-anchor="middle">{lab}</text>')
    elif kind == "base10":
        s = 14
        t = n[0]
        x = 4 + (cw - (t * (s + 7) - 7)) / 2
        for _ in range(t):
            body += f'<rect x="{x:.1f}" y="{4 + hh + 12}" width="{s}" height="{10 * s}" fill="{ROD}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
            body += "".join(f'<line x1="{x:.1f}" y1="{4 + hh + 12 + i * s}" x2="{x + s:.1f}" y2="{4 + hh + 12 + i * s}" stroke="#8a6d00" stroke-width="0.8"/>' for i in range(1, 10))
            x += s + 7
        o = n[1]
        cs = 22
        per = 3
        x0 = 4 + cw + (cw - (min(o, per) * (cs + 8) - 8)) / 2
        for j in range(o):
            cx = x0 + (j % per) * (cs + 8)
            cy = 4 + hh + 16 + (j // per) * (cs + 8)
            body += f'<rect x="{cx:.1f}" y="{cy}" width="{cs}" height="{cs}" fill="{ONE}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
    s = svg._svg(8 + 2 * cw, round(H + 8), body)
    drawn = kind is None and digits is None
    return s.replace('<svg ', '<svg data-write="1" ', 1) if (write or drawn or (digits is not None and None in digits)) else s


def hrods(tens, ones, s=26, add=0, gap=10):
    """base 10 laid flat: tens rods across (10 squares wide), then ones cubes in a row; `add` extra ones yellow."""
    body, y = "", 4
    for _ in range(tens):
        body += f'<rect x="4" y="{y}" width="{10 * s}" height="{s}" fill="{ROD}" stroke="{INK}" stroke-width="1.8" data-cell="0"/>'
        body += "".join(f'<line x1="{4 + i * s}" y1="{y}" x2="{4 + i * s}" y2="{y + s}" stroke="#8a6d00" stroke-width="1"/>' for i in range(1, 10))
        y += s + gap
    x, yb = 4, y + 6
    for i in range(ones + add):
        fill = "#ffe680" if i >= ones else ONE
        body += f'<rect x="{x + i * (s + 6) + (14 if i >= ones else 0)}" y="{yb}" width="{s}" height="{s}" fill="{fill}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
    w = max(4 + 10 * s, x + (ones + add) * (s + 6) + 14)
    return svg._svg(round(w + 4), round(yb + s + 4), body)
