"""Answer slots drawn in a card's picture (Tim, 5 Dec, night, "Homework and warm-up papers: fraction answers, buttons").

A picture that holds the answer box itself ("5/8 + [ ] = 1", a number track with an empty cell, a part-whole model with
an empty part) is the answer place: the paper prints no second answer box for it (the item gets inline_answer: true,
lessons/paper/paper.js draws no answer line and writes the key's answer into the slot).

A fraction answer in a picture is a fraction slot, never one box: a numerator box over a bar over a denominator box
(one dashed space per digit), with a whole-number box before it for a mixed number, centred where the one box was and
lined up with the picture's other fractions (its bar on the old box's middle). Room for it is made in the picture: what
stands left of the slot moves left, what stands right of it moves right, and the view box grows to take it in.

  slots(svg)              the plain answer boxes in a picture (rect data-q)
  frac_slot(svg, fb)      svg with its one box made a fraction slot; fb = [whole digits, top digits, bottom digits]
"""
import re

BLUE = '#1F4E8C'
INK = '#222'
RECT_Q = re.compile(r'<rect\b[^>]*\bdata-q="[^"]*"[^>]*/>')
TAG = re.compile(r'<(/?)([a-zA-Z][\w:-]*)((?:[^>"\']|"[^"]*"|\'[^\']*\')*?)(/?)>')
NUM = r'(-?[\d.]+)'


def slots(svg):
    return RECT_Q.findall(svg or '')


def _attr(tag, name):
    m = re.search(r'(?<![\w-])' + name + r'="' + NUM + '"', tag)
    return float(m.group(1)) if m else None


def _split(inner):
    """the top-level elements of an svg's body, in order (text between them kept with the one before)"""
    out, depth, start = [], 0, 0
    for m in TAG.finditer(inner):
        close, selfc = m.group(1), m.group(4)
        if close:
            depth -= 1
            if depth == 0: out.append(inner[start:m.end()]); start = m.end()
        elif selfc:
            if depth == 0:
                if inner[start:m.start()].strip(): out.append(inner[start:m.start()])
                out.append(inner[m.start():m.end()]); start = m.end()
        else:
            if depth == 0:
                if inner[start:m.start()].strip(): out.append(inner[start:m.start()])
                start = m.start()
            depth += 1
    if inner[start:].strip(): out.append(inner[start:])
    return out


def _xmid(el):
    """where an element stands across: the middle of its x / x1 / x2 / cx values (None: no x)"""
    xs = [float(v) for v in re.findall(r'\b(?:x|x1|x2|cx)="(-?[\d.]+)"', el)]
    ws = [float(v) for v in re.findall(r'(?<![\w-])width="(-?[\d.]+)"', el)]
    if not xs:
        pts = re.findall(r'\bpoints="([^"]+)"', el)
        if pts: xs = [float(p.split(',')[0]) for p in pts[0].split()]
    if not xs: return None
    if len(xs) == 1 and ws and el.lstrip().startswith('<rect'): return xs[0] + ws[0] / 2
    return (min(xs) + max(xs)) / 2


def _box(x, y, w, h, nd, part):
    """one dashed answer box at (x, y), nd digit spaces (gray dashed dividers between them)"""
    b = (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="5" fill="#fff" stroke="{BLUE}" stroke-width="3" '
         f'stroke-dasharray="7 4" data-qp="{part}" data-nd="{nd}"/>')
    for i in range(1, nd):
        xx = x + w * i / nd
        b += f'<line x1="{xx:.1f}" y1="{y + 4:.1f}" x2="{xx:.1f}" y2="{y + h - 4:.1f}" stroke="#888" stroke-width="2" stroke-dasharray="5 4"/>'
    return b


def frac_slot(svg, fb):
    """svg with its one answer box (rect data-q) drawn as a fraction slot; unchanged when it has not exactly one box"""
    rs = slots(svg)
    if len(rs) != 1 or not fb or len(fb) != 3: return svg
    r = rs[0]
    x, y, w, h = (_attr(r, k) for k in ('x', 'y', 'width', 'height'))
    if None in (x, y, w, h): return svg
    nw_, nn, nd = max(0, int(fb[0])), max(1, int(fb[1])), max(1, int(fb[2]))
    cx, cy = x + w / 2, y + h / 2
    u = min(w, h)                       # the old box: one digit space wide
    cell, bh, gap = u * .96, u * .84, u * .14
    fw = cell * max(nn, nd)
    barw = fw + u * .24
    ww = cell * nw_ if nw_ else 0
    wgap = u * .22 if nw_ else 0
    W2 = barw + ww + wgap
    H2 = 2 * bh + 2 * gap
    left = cx - W2 / 2
    g = f'<g data-qf="1" data-tok="q" data-fb="{nw_},{nn},{nd}">'
    if nw_:
        g += _box(left, cy - bh * .6, ww, bh * 1.2, nw_, 'w')
    fx = left + ww + wgap + barw / 2
    g += _box(fx - cell * nn / 2, cy - gap - bh, cell * nn, bh, nn, 'n')
    g += f'<line x1="{fx - barw / 2:.1f}" y1="{cy:.1f}" x2="{fx + barw / 2:.1f}" y2="{cy:.1f}" stroke="{INK}" stroke-width="{max(2.5, u * .085):.1f}" data-qb="1"/>'
    g += _box(fx - cell * nd / 2, cy + gap, cell * nd, bh, nd, 'd')
    g += '</g>'
    # make room across: the rest of the picture moves out from the slot's middle
    d = max(0.0, (W2 - w) / 2 + 4)
    m = re.match(r'(\s*<svg\b[^>]*>)(.*)(</svg>\s*)$', svg, re.S)
    if not m: return svg
    head, inner, tail = m.groups()
    parts = []
    for el in _split(inner):
        if el.strip() == r.strip() or (r in el and el.lstrip().startswith('<rect')):
            parts.append(g); continue
        if r in el:                     # the box inside a group: the group stays, the box is swapped
            parts.append(el.replace(r, g)); continue
        xm = _xmid(el)
        if d and xm is not None:
            parts.append(f'<g transform="translate({-d if xm < cx else d:.1f},0)">{el}</g>')
        else:
            parts.append(el)
    # the view box grows to take the slot and the moved parts in
    vb = re.search(r'viewBox="' + NUM + r'[\s,]+' + NUM + r'[\s,]+' + NUM + r'[\s,]+' + NUM + '"', head)
    W0, H0 = _attr(head, 'width'), _attr(head, 'height')
    if vb: vx, vy, vw, vh = (float(v) for v in vb.groups())
    elif W0 and H0: vx, vy, vw, vh = 0.0, 0.0, W0, H0
    else: return svg
    top, bot = min(vy, cy - H2 / 2 - 4), max(vy + vh, cy + H2 / 2 + 4)
    nx, nwid, ny, nh = vx - d, vw + 2 * d, top, bot - top
    nb = f'viewBox="{nx:.1f} {ny:.1f} {nwid:.1f} {nh:.1f}"'
    head = head.replace(vb.group(0), nb) if vb else head.replace('<svg', '<svg ' + nb, 1)
    if W0 and H0:
        k = W0 / vw
        head = re.sub(r'(?<![\w-])width="[\d.]+"', f'width="{nwid * k:.1f}"', head, count=1)
        head = re.sub(r'(?<![\w-])height="[\d.]+"', f'height="{nh * k:.1f}"', head, count=1)
    return head + ''.join(parts) + tail
