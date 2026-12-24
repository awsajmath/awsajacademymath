"""Answer slots drawn in a card's picture (Tim, 5 Dec, night, "Homework and warm-up papers: fraction answers, buttons").

A picture that holds the answer box itself ("5/8 + [ ] = 1", a number track with an empty cell, a part-whole model with
an empty part) is the answer place: the paper prints no second answer box for it (the item gets inline_answer: true,
lessons/paper/paper.js draws no answer line and writes the key's answer into the slot).

A fraction answer in a picture is a fraction slot, never one box: a numerator box over a bar over a denominator box
(one dashed space per digit), with a whole-number box before it for a mixed number, centred where the one box was and
lined up with the picture's other fractions (its bar on the old box's middle). Room for it is made in the picture: only
what stands beside the slot in its own row moves (left of it to the left, right of it to the right), and the view box
grows to take it in. A bar under the row, and every part of a number line, stays where it is: moving half of one tore it
(22 Dec: a bar of 6 sixths drew its last part 16.8 px too far right). A card the box stands in grows round the slot.

  slots(svg)              the plain answer boxes in a picture (rect data-q)
  fix_slot(svg)           a picture an older frac_slot tore apart, put back and drawn again (fix_paper_answers.py)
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


def _yspan(el):
    """(top, bottom) of an element from its y, y1, y2, cy, r, height and points values, inner translates added"""
    lo, hi, off, st = 1e9, -1e9, 0.0, []
    for m in TAG.finditer(el):
        close, name, attrs, selfc = m.groups()
        if close:
            if st: off -= st.pop()
            continue
        t = re.search(r'translate\(\s*-?[\d.]+[\s,]+(-?[\d.]+)\s*\)', attrs)
        dy = float(t.group(1)) if t else 0.0
        a = '<' + name + attrs
        if name == 'text':
            y, fs = _attr(a, 'y'), _attr(a, 'font-size') or 0
            ys = [] if y is None else [y - .75 * fs, y]
        else:
            y, h, cy, r = (_attr(a, k) for k in ('y', 'height', 'cy', 'r'))
            ys = [v for v in (y, y + h if y is not None and h else None, _attr(a, 'y1'), _attr(a, 'y2')) if v is not None]
            if cy is not None: ys += [cy - (r or 0), cy + (r or 0)]
            pts = re.search(r'\bpoints="([^"]+)"', a)
            if pts: ys += [float(v) for v in re.split(r'[\s,]+', pts.group(1).strip())[1::2]]
        for v in ys: lo, hi = min(lo, v + off + dy), max(hi, v + off + dy)
        if not selfc: st.append(dy); off += dy
    return (lo, hi) if hi >= lo else None


def _box(x, y, w, h, nd, part):
    """one dashed answer box at (x, y), nd digit spaces (gray dashed dividers between them)"""
    b = (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="5" fill="#fff" stroke="{BLUE}" stroke-width="3" '
         f'stroke-dasharray="7 4" data-qp="{part}" data-nd="{nd}"/>')
    for i in range(1, nd):
        xx = x + w * i / nd
        b += f'<line x1="{xx:.1f}" y1="{y + 4:.1f}" x2="{xx:.1f}" y2="{y + h - 4:.1f}" stroke="#888" stroke-width="2" stroke-dasharray="5 4"/>'
    return b


def _is_line(els, w):
    """is the box among the parts of a number line? (a level line much longer than the box, with marks on it)"""
    lines = [tuple(_attr(m.group(0), k) for k in ('x1', 'y1', 'x2', 'y2')) for el in els for m in re.finditer(r'<line\b[^>]*>', el)]
    lines = [t for t in lines if None not in t]
    return any(a[1] == a[3] and abs(a[2] - a[0]) > 3 * w and sum(b[0] == b[2] and min(b[1], b[3]) <= a[1] <= max(b[1], b[3]) for b in lines) > 2
               for a in lines)


def fix_slot(svg):
    """a built picture with a fraction slot (drawn by the frac_slot of 5 Dec, which moved every part of the picture):
    the parts put back, the slot taken out for the one box it came from, and drawn again"""
    m = re.search(r'<g data-qf="1" data-tok="q" data-fb="(\d+),(\d+),(\d+)">.*?</g>', svg, re.S)
    if not m: return svg                    # none, or drawn by the frac_slot below (data-row)
    fb = [int(v) for v in m.groups()]
    rs = {re.search(r'data-qp="(\w)"', t).group(1): t for t in re.findall(r'<rect\b[^>]*>', m.group(0))}
    bar = re.search(r'<line\b[^>]*data-qb="1"[^>]*>', m.group(0)).group(0)
    u = _attr(rs['n'], 'width') / max(1, fb[1]) / .96
    cy = _attr(bar, 'y1')
    left = _attr(rs['w'], 'x') if 'w' in rs else _attr(bar, 'x1')
    right = _attr(bar, 'x2')
    cx, W2 = (left + right) / 2, right - left
    head, inner, tail = re.match(r'(\s*<svg\b[^>]*>)(.*)(</svg>\s*)$', svg, re.S).groups()
    d, els = None, []
    for el in _split(inner):
        t = re.match(r'<g transform="translate\((-?[\d.]+),0\)">(.*)</g>$', el, re.S)
        if t and (d is None or abs(abs(float(t.group(1))) - d) < .06): d = abs(float(t.group(1))); els.append(t.group(2))
        else: els.append(el)
    if d is None: return svg
    w = round(W2 - 2 * (d - 4))             # the old box
    q = f'<rect x="{cx - w / 2:.1f}" y="{cy - u / 2:.1f}" width="{w:.1f}" height="{u:.1f}" data-q="1"/>'
    vb = re.search(r'viewBox="' + NUM + r'[\s,]+' + NUM + r'[\s,]+' + NUM + r'[\s,]+' + NUM + '"', head)
    vx, vy, vw, vh = (float(v) for v in vb.groups())
    k = (_attr(head, 'width') or vw) / vw
    head = head.replace(vb.group(0), f'viewBox="{vx + d:.1f} {vy:.1f} {vw - 2 * d:.1f} {vh:.1f}"')
    head = re.sub(r'(?<![\w-])width="[\d.]+"', f'width="{(vw - 2 * d) * k:.1f}"', head, count=1)
    return frac_slot(head + ''.join(els).replace(m.group(0), q) + tail, fb)


def frac_slot(svg, fb):
    """svg with its one answer box (rect data-q) drawn as a fraction slot; unchanged when it has not exactly one box"""
    rs = slots(svg)
    if len(rs) != 1 or not fb or len(fb) != 3: return svg
    r = rs[0]
    x, y, w, h = (_attr(r, k) for k in ('x', 'y', 'width', 'height'))
    if None in (x, y, w, h): return svg
    nw_, nn, nd = max(0, int(fb[0])), max(1, int(fb[1])), max(1, int(fb[2]))
    cx, cy = x + w / 2, y + h / 2
    m = re.match(r'(\s*<svg\b[^>]*>)(.*)(</svg>\s*)$', svg, re.S)
    if not m: return svg
    head, inner, tail = m.groups()
    # the elements the box stands among: the picture's own, or those of the group it is drawn in
    pre, els, post = '', _split(inner), ''
    while True:
        i = next((k for k, el in enumerate(els) if r in el), None)
        g0 = i is not None and re.match(r'\s*(<g\b[^>]*>)(.*)(</g>\s*)$', els[i], re.S)
        if not g0: break
        pre, post = pre + ''.join(els[:i]) + g0.group(1), g0.group(3) + ''.join(els[i + 1:]) + post
        els = _split(g0.group(2))
    # a card round the box (a rect a little bigger than it, in the same middle)
    card = None
    for el in els:
        if el.lstrip().startswith('<rect') and r not in el:
            ex, ey, ew, eh = (_attr(el, k) for k in ('x', 'y', 'width', 'height'))
            if None not in (ex, ey, ew, eh) and ex <= x and ey <= y and ex + ew >= x + w and ey + eh >= y + h \
                    and abs(ex + ew / 2 - cx) < 3 and ew < 4 * w: card = (el, ex, ew, eh)
    u = min(w, h)                       # the old box: one digit space wide
    if card: u = min(u, (card[3] - 16) / 1.96)
    cell, bh, gap = u * .96, u * .84, u * .14
    fw = cell * max(nn, nd)
    barw = fw + u * .24
    ww = cell * nw_ if nw_ else 0
    wgap = u * .22 if nw_ else 0
    W2 = barw + ww + wgap
    H2 = 2 * bh + 2 * gap
    left = cx - W2 / 2
    g = f'<g data-qf="1" data-tok="q" data-fb="{nw_},{nn},{nd}" data-row="1">'
    if nw_:
        g += _box(left, cy - bh * .6, ww, bh * 1.2, nw_, 'w')
    fx = left + ww + wgap + barw / 2
    g += _box(fx - cell * nn / 2, cy - gap - bh, cell * nn, bh, nn, 'n')
    g += f'<line x1="{fx - barw / 2:.1f}" y1="{cy:.1f}" x2="{fx + barw / 2:.1f}" y2="{cy:.1f}" stroke="{INK}" stroke-width="{max(2.5, u * .085):.1f}" data-qb="1"/>'
    g += _box(fx - cell * nd / 2, cy + gap, cell * nd, bh, nd, 'd')
    g += '</g>'
    # make room across: what stands beside the slot in its row moves out from the slot's middle
    d = max(0.0, (W2 + 16 - card[2]) / 2) if card else max(0.0, (W2 - w) / 2 + 4)
    if _is_line(els, w): d = 0.0            # a number line: every mark and label keeps its place
    parts = []
    for el in els:
        if r in el:
            parts.append(el.replace(r, g)); continue
        if card and el is card[0]:
            el = re.sub(r'(?<![\w-])x="[^"]*"', f'x="{card[1] - d:.1f}"', el, count=1)
            parts.append(re.sub(r'(?<![\w-])width="[^"]*"', f'width="{card[2] + 2 * d:.1f}"', el, count=1)); continue
        xm, ys = _xmid(el), _yspan(el)
        if d and xm is not None and ys and ys[0] < y + h and ys[1] > y:
            parts.append(f'<g transform="translate({-d if xm < cx else d:.1f},0)">{el}</g>')
        else:
            parts.append(el)
    parts = [pre] + parts + [post]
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
