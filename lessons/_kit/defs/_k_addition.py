"""Shared drawings for the Kindergarten addition lessons (add together, add more).
Not a lesson (name starts with _). Big, simple, uncluttered pictures for SPED/ELL Kindergarten."""
import svg
import pictures
from defs.k_number_bonds_to_10 import tf2, pw, square, RED, YEL, GRN  # noqa: F401
from lessons import BOX, SBOX

_F = 'font-family="Andika, sans-serif"'
BLU, BRN, ORG = "#2f6fd1", "#8a5a2b", "#f28c28"
K = 'stroke="#222" stroke-width="1.8"'


def icon(kind, cx, cy, s=34, col=None):
    """one simple picture, centered at (cx, cy), about s wide."""
    _p = pictures.draw(kind, cx, cy, s, col)        # a clearer picture from assets/pictures, if there is one
    if _p:
        return _p
    h = s / 2
    if kind == "bear":
        c = col or BRN
        return (f'<circle cx="{cx-h*0.62}" cy="{cy-h*0.6}" r="{h*0.32}" fill="{c}" {K}/>'
                f'<circle cx="{cx+h*0.62}" cy="{cy-h*0.6}" r="{h*0.32}" fill="{c}" {K}/>'
                f'<circle cx="{cx}" cy="{cy+h*0.08}" r="{h*0.82}" fill="{c}" {K}/>'
                f'<circle cx="{cx-h*0.3}" cy="{cy-h*0.08}" r="{h*0.1}" fill="#222"/>'
                f'<circle cx="{cx+h*0.3}" cy="{cy-h*0.08}" r="{h*0.1}" fill="#222"/>'
                f'<ellipse cx="{cx}" cy="{cy+h*0.35}" rx="{h*0.22}" ry="{h*0.15}" fill="#222"/>')
    if kind in ("apple", "pear", "orange"):
        c = col or {"apple": RED, "pear": "#9ccc3c", "orange": ORG}[kind]
        body = (f'<ellipse cx="{cx}" cy="{cy+h*0.15}" rx="{h*0.62}" ry="{h*0.75}" fill="{c}" {K}/>'
                f'<circle cx="{cx}" cy="{cy-h*0.35}" r="{h*0.42}" fill="{c}" {K}/>'
                f'<ellipse cx="{cx}" cy="{cy+h*0.15}" rx="{h*0.6}" ry="{h*0.72}" fill="{c}"/>') if kind == "pear" else \
               f'<circle cx="{cx}" cy="{cy+h*0.1}" r="{h*0.78}" fill="{c}" {K}/>'
        return body + (f'<line x1="{cx}" y1="{cy-h*0.6}" x2="{cx+h*0.1}" y2="{cy-h*0.95}" stroke="#5a3b1a" stroke-width="2.5"/>'
                       f'<ellipse cx="{cx+h*0.32}" cy="{cy-h*0.82}" rx="{h*0.25}" ry="{h*0.12}" fill="{GRN}"/>')
    if kind == "car":
        c = col or RED
        return (f'<rect x="{cx-h*0.5}" y="{cy-h*0.6}" width="{h}" height="{h*0.5}" rx="{h*0.15}" fill="{c}" {K}/>'
                f'<rect x="{cx-h*0.95}" y="{cy-h*0.15}" width="{s*0.95}" height="{h*0.6}" rx="{h*0.15}" fill="{c}" {K}/>'
                f'<circle cx="{cx-h*0.5}" cy="{cy+h*0.5}" r="{h*0.25}" fill="#333"/>'
                f'<circle cx="{cx+h*0.5}" cy="{cy+h*0.5}" r="{h*0.25}" fill="#333"/>')
    if kind == "ball":
        c = col or YEL
        return (f'<circle cx="{cx}" cy="{cy}" r="{h*0.8}" fill="{c}" {K}/>'
                f'<path d="M{cx-h*0.8},{cy} Q{cx},{cy-h*0.5} {cx+h*0.8},{cy}" fill="none" stroke="#222" stroke-width="1.5"/>')
    if kind == "frog":
        c = col or GRN
        return (f'<ellipse cx="{cx}" cy="{cy+h*0.2}" rx="{h*0.85}" ry="{h*0.6}" fill="{c}" {K}/>'
                f'<circle cx="{cx-h*0.4}" cy="{cy-h*0.4}" r="{h*0.28}" fill="white" {K}/>'
                f'<circle cx="{cx+h*0.4}" cy="{cy-h*0.4}" r="{h*0.28}" fill="white" {K}/>'
                f'<circle cx="{cx-h*0.4}" cy="{cy-h*0.4}" r="{h*0.12}" fill="#222"/>'
                f'<circle cx="{cx+h*0.4}" cy="{cy-h*0.4}" r="{h*0.12}" fill="#222"/>'
                f'<path d="M{cx-h*0.35},{cy+h*0.3} Q{cx},{cy+h*0.55} {cx+h*0.35},{cy+h*0.3}" fill="none" stroke="#222" stroke-width="1.8"/>')
    if kind == "bird":
        c = col or BLU
        return (f'<ellipse cx="{cx}" cy="{cy+h*0.1}" rx="{h*0.8}" ry="{h*0.55}" fill="{c}" {K}/>'
                f'<circle cx="{cx+h*0.55}" cy="{cy-h*0.35}" r="{h*0.35}" fill="{c}" {K}/>'
                f'<polygon points="{cx+h*0.85},{cy-h*0.45} {cx+h*1.1},{cy-h*0.3} {cx+h*0.85},{cy-h*0.2}" fill="{ORG}" stroke="#222" stroke-width="1"/>'
                f'<circle cx="{cx+h*0.62}" cy="{cy-h*0.42}" r="{h*0.08}" fill="#222"/>')
    if kind == "child":
        c = col or BLU
        return (f'<path d="M{cx-h*0.7},{cy+h} L{cx-h*0.5},{cy+h*0.05} Q{cx},{cy-h*0.15} {cx+h*0.5},{cy+h*0.05} L{cx+h*0.7},{cy+h} Z" fill="{c}" {K}/>'
                f'<circle cx="{cx}" cy="{cy-h*0.45}" r="{h*0.45}" fill="#f2c9a0" {K}/>'
                f'<circle cx="{cx-h*0.15}" cy="{cy-h*0.5}" r="{h*0.06}" fill="#222"/>'
                f'<circle cx="{cx+h*0.15}" cy="{cy-h*0.5}" r="{h*0.06}" fill="#222"/>')
    if kind == "coin":
        return (f'<circle cx="{cx}" cy="{cy}" r="{h*0.85}" fill="#d9a441" {K}/>'
                f'<circle cx="{cx}" cy="{cy}" r="{h*0.62}" fill="none" stroke="#8a6420" stroke-width="1.2"/>'
                f'<text x="{cx}" y="{cy+h*0.3}" {_F} font-size="{h*0.85}" text-anchor="middle">1</text>')
    if kind == "sweet":
        c = col or "#e85d9a"
        return (f'<polygon points="{cx-h*0.5},{cy} {cx-h},{cy-h*0.4} {cx-h},{cy+h*0.4}" fill="{c}" {K}/>'
                f'<polygon points="{cx+h*0.5},{cy} {cx+h},{cy-h*0.4} {cx+h},{cy+h*0.4}" fill="{c}" {K}/>'
                f'<ellipse cx="{cx}" cy="{cy}" rx="{h*0.62}" ry="{h*0.45}" fill="{c}" {K}/>')
    if kind == "dog":
        c = col or "#c98b4a"
        return (f'<circle cx="{cx}" cy="{cy}" r="{h*0.75}" fill="{c}" {K}/>'
                f'<ellipse cx="{cx-h*0.72}" cy="{cy+h*0.05}" rx="{h*0.22}" ry="{h*0.45}" fill="#6b4421" {K}/>'
                f'<ellipse cx="{cx+h*0.72}" cy="{cy+h*0.05}" rx="{h*0.22}" ry="{h*0.45}" fill="#6b4421" {K}/>'
                f'<circle cx="{cx-h*0.25}" cy="{cy-h*0.15}" r="{h*0.09}" fill="#222"/>'
                f'<circle cx="{cx+h*0.25}" cy="{cy-h*0.15}" r="{h*0.09}" fill="#222"/>'
                f'<ellipse cx="{cx}" cy="{cy+h*0.25}" rx="{h*0.18}" ry="{h*0.12}" fill="#222"/>')
    if kind == "cat":
        c = col or "#9a9a9a"
        return (f'<polygon points="{cx-h*0.7},{cy-h*0.25} {cx-h*0.55},{cy-h*0.95} {cx-h*0.15},{cy-h*0.6}" fill="{c}" {K}/>'
                f'<polygon points="{cx+h*0.7},{cy-h*0.25} {cx+h*0.55},{cy-h*0.95} {cx+h*0.15},{cy-h*0.6}" fill="{c}" {K}/>'
                f'<circle cx="{cx}" cy="{cy+h*0.05}" r="{h*0.72}" fill="{c}" {K}/>'
                f'<circle cx="{cx-h*0.25}" cy="{cy-h*0.05}" r="{h*0.09}" fill="#222"/>'
                f'<circle cx="{cx+h*0.25}" cy="{cy-h*0.05}" r="{h*0.09}" fill="#222"/>'
                f'<polygon points="{cx-h*0.1},{cy+h*0.2} {cx+h*0.1},{cy+h*0.2} {cx},{cy+h*0.32}" fill="#e85d9a"/>')
    if kind == "counter":
        return f'<circle cx="{cx}" cy="{cy}" r="{h*0.8}" fill="{col or RED}" {K}/>'
    raise ValueError(kind)


def icon_frame(items, cell=46, write=False):
    """ten frame holding pictures: items = list of (kind, color or None), filled in order."""
    body = ""
    for i in range(10):
        c, r = i % 5, i // 5
        x, y = 4 + c * cell, 4 + r * cell
        body += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="#222" stroke-width="2.5"/>'
        if i < len(items):
            k, col = items[i]
            body += icon(k, x + cell / 2, y + cell / 2, cell * 0.78, col)
    s = svg._svg(8 + 5 * cell, 8 + 2 * cell, body)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


def tower(a, b, s=30, c2=GRN):
    """cube tower lying flat: a red cubes, then b cubes of color c2."""
    body = "".join(f'<rect x="{4+i*s}" y="4" width="{s}" height="{s}" fill="{RED if i < a else c2}" stroke="#222" stroke-width="2"/>'
                   for i in range(a + b))
    return svg._svg(8 + (a + b) * s, s + 8, body)


def group(kind, n, col=None, s=40, per=5):
    """n pictures in rows of `per`."""
    rows = max(1, (n + per - 1) // per)
    body = "".join(icon(kind, 6 + s / 2 + (i % per) * (s + 6), 6 + s / 2 + (i // per) * (s + 6), s * 0.9, col) for i in range(n))
    return svg._svg(12 + min(n, per) * (s + 6) - 6 if n else 60, 12 + rows * (s + 6) - 6, body)


def _panel(label, inner, w, h, fill="#fbfbfb"):
    import re
    iw = float(re.search(r'width="([\d.]+)"', inner).group(1)); ih = float(re.search(r'height="([\d.]+)"', inner).group(1))
    vb = re.search(r'viewBox="([^"]+)"', inner).group(1)
    body = re.sub(r'^<svg[^>]*>|</svg>$', '', inner)
    sc = min(1, (w - 16) / iw, (h - 46) / ih) if iw and ih else 1
    pw_, ph_ = iw * sc, ih * sc
    return (f'<rect x="2" y="2" width="{w-4}" height="{h-4}" rx="10" fill="{fill}" stroke="#222" stroke-width="2.5"/>'
            f'<text x="{w/2}" y="30" {_F} font-size="24" font-weight="bold" text-anchor="middle">{label}</text>'
            f'<svg x="{(w-pw_)/2}" y="{40+(h-46-ph_)/2}" width="{pw_}" height="{ph_}" viewBox="{vb}">{body}</svg>')


def ftn(kind, first, more, now=True, col=None, col2=None, w=230, h=170, write=False, labels=("First", "Then", "Now")):
    """First / Then / Now story boxes. First: `first` pictures. Then: the `more` new pictures arriving
    (shown with a + ). Now: all of them (or an empty box to write in when now=False)."""
    col2 = col2 or col
    p1 = group(kind, first, col)
    p2 = group(kind, more, col2) if more else svg._svg(60, 40, f'<text x="30" y="30" {_F} font-size="26" text-anchor="middle">0</text>')
    if now is True:
        n = first + more
        body = "".join(icon(kind, 6 + 20 + (i % 5) * 46, 6 + 20 + (i // 5) * 46, 36, col if i < first else col2) for i in range(n))
        p3 = svg._svg(12 + min(n, 5) * 46 - 6, 12 + ((n + 4) // 5) * 46 - 6, body)
    else:
        p3 = svg._svg(80, 60, f'<text x="40" y="44" {_F} font-size="40" text-anchor="middle" fill="#888">?</text>')
    gap = 34
    parts = ""
    for i, (lab, inner) in enumerate(zip(labels, [p1, p2, p3])):
        x = i * (w + gap)
        parts += f'<svg x="{x}" y="0" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{_panel(lab, inner, w, h, "#fff8e1" if i == 2 else "#fbfbfb")}</svg>'
        if i < 2:
            parts += (f'<line x1="{x+w+4}" y1="{h/2}" x2="{x+w+gap-6}" y2="{h/2}" stroke="#222" stroke-width="3"/>'
                      f'<polygon points="{x+w+gap-2},{h/2} {x+w+gap-12},{h/2-7} {x+w+gap-12},{h/2+7}" fill="#222"/>')
    s = svg._svg(3 * w + 2 * gap, h, parts)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


def nline(start=None, jumps=0, circles=(), lo=0, hi=10, unit=50, blanks=(), write=False, fs=26):
    """big 0-10 number line. Jumps of 1 drawn as arcs from `start`; numbers in `circles` ringed;
    numbers in `blanks` left as empty boxes to write in."""
    n = hi - lo
    x0, y0 = 22, (92 if (start is not None and jumps) or write else 30)
    W = 2 * x0 + n * unit
    body = f'<line x1="{x0-10}" y1="{y0}" x2="{x0+n*unit+10}" y2="{y0}" stroke="#222" stroke-width="3"/>'
    for i in range(n + 1):
        x, v = x0 + i * unit, lo + i
        body += f'<line x1="{x}" y1="{y0-11}" x2="{x}" y2="{y0+11}" stroke="#222" stroke-width="2.5"/>'
        if v in blanks:
            body += f'<rect x="{x-15}" y="{y0+16}" width="30" height="34" fill="white" stroke="#222" stroke-width="2"/>'
        else:
            body += f'<text x="{x}" y="{y0+16+fs}" {_F} font-size="{fs}" text-anchor="middle">{v}</text>'
        if v in circles:
            body += f'<circle cx="{x}" cy="{y0+16+fs*0.64}" r="{fs*0.73}" fill="none" stroke="{BLU}" stroke-width="3"/>'
    if start is not None:
        for j in range(jumps):
            a, b = x0 + (start - lo + j) * unit, x0 + (start - lo + j + 1) * unit
            body += (f'<path d="M{a+3},{y0-14} Q{(a+b)/2},{y0-62} {b-3},{y0-14}" fill="none" stroke="{RED}" stroke-width="3"/>'
                     + svg.arc_head((a+b)/2, y0-62, b-3, y0-14, RED))
    s = svg._svg(W, y0 + 32 + fs, body)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


def beads(a, b, s=34):
    """bead string (rekenrek row): a red beads, then b yellow beads moved across, the rest white."""
    W = 10 * s + 3 * s
    body = f'<line x1="4" y1="{4+s/2}" x2="{W-4}" y2="{4+s/2}" stroke="#555" stroke-width="4"/>'
    body += f'<rect x="2" y="2" width="6" height="{s+4}" fill="#555"/><rect x="{W-8}" y="2" width="6" height="{s+4}" fill="#555"/>'
    for i in range(10):
        moved = i < a + b
        x = 12 + i * s + (0 if moved else 2 * s)
        col = RED if i < a else (YEL if moved else "white")
        body += f'<ellipse cx="{x+s/2}" cy="{4+s/2}" rx="{s/2-1}" ry="{s/2-2}" fill="{col}" stroke="#222" stroke-width="1.8"/>'
    return svg._svg(W, s + 8, body)


def triangle_big():
    return svg._svg(100, 90, '<polygon points="50,8 92,82 8,82" fill="none" stroke="#222" stroke-width="4"/>')


def rect_big():
    return svg._svg(130, 80, '<rect x="6" y="10" width="118" height="62" fill="none" stroke="#222" stroke-width="4"/>')


def circle_big():
    return svg._svg(90, 90, '<circle cx="45" cy="45" r="38" fill="none" stroke="#222" stroke-width="4"/>')


def add_sent(a=None, b=None, c=None):
    """___ + ___ = ___ with any given numbers shown."""
    f = lambda v: BOX if v is None else str(v)
    return f'<p class="frame">{f(a)} + {f(b)} = {f(c)}</p>'


def parts_stem():
    return f'<p class="frame">Part {SBOX} Part {SBOX} Whole {SBOX}</p>'


def ftn_stem():
    return (f'<p class="frame">First {SBOX}. Then {SBOX} more.</p>'
            f'<p class="frame">Now there are {SBOX}.</p>')


TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'


def ftn_rows(kind, first, more, now=True, col=None, col2=None, s=44, write=True, labels=("First", "Then", "Now")):
    """First / Then / Now as 3 stacked bands (fits a half-width sheet cell): label on the left, pictures on the right.
    Then shows only the `more` new pictures with a +. Now shows all of them, or an empty band to write in (now=False)."""
    col2 = col2 or col
    lw, per, pad = 104, 5, 8
    W = lw + per * (s + 6) + 2 * pad
    y, body = 2, ""
    rows = [(labels[0], [col] * first), (labels[1], [col2] * more), (labels[2], ([col] * first + [col2] * more) if now else None)]
    for i, (lab, cols) in enumerate(rows):
        n = len(cols) if cols else 0
        lines = max(1, (n + per - 1) // per) if cols is not None else 1
        h = lines * (s + 6) + 10
        fill = "#fff8e1" if i == 2 else "#fbfbfb"
        body += (f'<rect x="2" y="{y}" width="{W-4}" height="{h}" rx="10" fill="{fill}" stroke="#222" stroke-width="2.5"/>'
                 f'<text x="14" y="{y+h/2+9}" {_F} font-size="26" font-weight="bold">{lab}</text>')
        if i == 1:
            body += f'<text x="{lw-8}" y="{y+h/2+11}" {_F} font-size="34" font-weight="bold" text-anchor="end" fill="{RED}">+</text>'
        if cols is None:
            body += f'<text x="{lw + (W-lw)/2}" y="{y+h/2+12}" {_F} font-size="34" text-anchor="middle" fill="#999">?</text>'
        elif n == 0:
            body += f'<text x="{lw+pad+s/2}" y="{y+h/2+11}" {_F} font-size="32" text-anchor="middle">0</text>'
        for j, c in enumerate(cols or []):
            cx = lw + pad + s / 2 + (j % per) * (s + 6)
            cy = y + 5 + s / 2 + 3 + (j // per) * (s + 6)
            body += icon(kind, cx, cy, s * 0.95, c)
        y += h + 8
    out = svg._svg(W, y - 6, body)
    return out.replace('<svg ', '<svg data-write="1" ', 1) if write else out
