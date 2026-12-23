"""The choice boxes round the letters A, B, C, D in a slide picture (render_html.box_letters) are never cut (23 Dec).

box_letters draws a box round each letter, a little larger than the letter. A letter near the edge of the picture then
has a box that the edge of the <svg> cuts. fit(svg) makes the picture (viewBox, width, height) just large enough to show
every box, lets a small picture inside the picture show its box whole, and changes nothing else. A letter that ends at
its x (text-anchor="end") has its box moved over it.

    python3 fit_letter_boxes.py            # fix the built slides (lessons/<slug>/index.html) in place
    python3 fit_letter_boxes.py --check    # list the pictures with a cut box; exit code 1 if there are any"""
import os, re, sys, glob
KIT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(os.path.join(KIT, '..'))
STROKE = 'stroke="#9aa3ad" stroke-width="2.5"/><text'          # the box as box_letters writes it, just before its letter
TAG = re.compile(r'<(/?)(svg|g)\b([^>]*)>|(<rect [^>]*)' + re.escape(STROKE[:-5]) + r'(?=<text)')
SIDE = 0.5                                                     # room left between a box and the edge of the picture


def _n(a, k, d=None):
    m = re.search(r'(?<![\w-])' + k + r'="(-?[\d.]+)', a)
    return float(m[1]) if m else d


def _view(a):
    m = re.search(r'viewBox="([^"]+)"', a)
    return [float(v) for v in re.split(r'[\s,]+', m[1].strip())] if m else None


def _move(a):
    """an element's transform as (scale, dx, dy): translate and scale only; None for anything else."""
    s, dx, dy = 1.0, 0.0, 0.0
    t = re.search(r'transform="([^"]*)"', a)
    for f, v in re.findall(r'(\w+)\(([^)]*)\)', t[1] if t else ''):
        p = [float(x) for x in re.split(r'[\s,]+', v.strip())]
        if f == 'translate': dx += s * p[0]; dy += s * (p[1] if len(p) > 1 else 0)
        elif f == 'scale' and len(set(p)) == 1: s *= p[0]
        else: return None
    return s, dx, dy


def _over(m):
    """the box over a letter that ends at its x (a bold Andika capital is about 0.66 of its size wide)."""
    a = m[2]
    if 'text-anchor="end"' not in a: return m[0]
    x = _n(a, 'x', 0) - 0.33 * _n(a, 'font-size', 24) - _n(m[1], 'width') / 2
    return re.sub(r'(<rect x=")[-\d.]+', lambda k: f'{k[1]}{x:.1f}', m[1], count=1) + a


def fit(svg):
    """the <svg>...</svg> text with room for each of its letter boxes (the same text when none is cut)."""
    head = re.match(r'<svg\b[^>]*>', svg)
    view = head and _view(head[0])
    if not view or STROKE not in svg: return svg
    body = re.sub(r'(<rect [^>]*' + re.escape(STROKE[:-5]) + r')(<text[^>]*>)', _over, svg[head.end():])
    svg = head[0] + body
    x0, y0, x1, y1 = view[0], view[1], view[0] + view[2], view[1] + view[3]
    X0, Y0, X1, Y1 = x0, y0, x1, y1
    at, inside, open_ = [(1.0, 0.0, 0.0)], [None], set()              # inside: the small <svg> round each level: (tag end, its edges, outer one)
    for m in TAG.finditer(svg, head.end()):
        if m[4]:
            if at[-1] is None: continue
            s, dx, dy = at[-1]; a = m[4]; e = 1.25 + SIDE
            x, y = dx + s * _n(a, 'x', 0), dy + s * _n(a, 'y', 0)
            r, d = x + s * _n(a, 'width'), y + s * _n(a, 'height')
            X0, Y0, X1, Y1 = min(X0, x - e * s), min(Y0, y - e * s), max(X1, r + e * s), max(Y1, d + e * s)
            i, q = inside[-1], 1.25 * s
            while i:
                if x - q < i[1][0] or y - q < i[1][1] or r + q > i[1][2] or d + q > i[1][3]: open_.add(i[0])
                i = i[2]
        elif m[1]:
            if len(at) > 1: at.pop(); inside.pop()
        elif not m[3].endswith('/'):
            t = _move(m[3])
            if m[2] == 'svg':                                  # a picture inside the picture
                v, w = _view(m[3]), _n(m[3], 'width')
                k = w / v[2] if v and w else 1.0
                t = (k, _n(m[3], 'x', 0) - k * (v[0] if v else 0), _n(m[3], 'y', 0) - k * (v[1] if v else 0))
            p = at[-1]
            c = None if t is None or p is None else (p[0] * t[0], p[1] + p[0] * t[1], p[2] + p[0] * t[2])
            at.append(c)
            if m[2] == 'svg' and c and v and 'overflow=' not in m[3]:
                inside.append((m.end() - 1, (c[1] + c[0] * v[0], c[2] + c[0] * v[1], c[1] + c[0] * (v[0] + v[2]), c[2] + c[0] * (v[1] + v[3])), inside[-1]))
            else: inside.append(inside[-1])
    for i in sorted(open_, reverse=True): svg = svg[:i] + ' overflow="visible"' + svg[i:]
    # a box that is not cut keeps the picture as it is: SIDE is only added on a side that has to grow
    if X0 > x0 - SIDE: X0 = x0
    if Y0 > y0 - SIDE: Y0 = y0
    if X1 < x1 + SIDE: X1 = x1
    if Y1 < y1 + SIDE: Y1 = y1
    if (X0, Y0, X1, Y1) == (x0, y0, x1, y1): return svg
    f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
    X0, Y0, w, h = round(X0, 1), round(Y0, 1), round(X1 - X0, 1), round(Y1 - Y0, 1)
    new = re.sub(r'viewBox="[^"]+"', f'viewBox="{f(X0)} {f(Y0)} {f(w)} {f(h)}"', head[0], count=1)
    for k, was, now in (('width', view[2], w), ('height', view[3], h)):
        v = _n(re.sub(r'viewBox="[^"]+"', '', new), k)
        if v: new = re.sub(r'(?<![\w-])' + k + r'="[\d.]+', f'{k}="{f(v * now / was)}', new, count=1)
    return new + svg[head.end():]


def fit_page(h):
    """(page text, number of pictures changed): every outer <svg> of the page."""
    out, last, depth, start, n = [], 0, 0, 0, 0
    for m in re.finditer(r'<svg\b[^>]*?(/?)>|</svg>', h):
        if m[0] == '</svg>':
            depth -= 1
            if depth == 0:
                a = h[start:m.end()]; b = fit(a)
                if a != b: out += [h[last:start], b]; last = m.end(); n += 1
            depth = max(depth, 0)
        elif not m[1]:
            if depth == 0: start = m.start()
            depth += 1
    return ''.join(out) + h[last:], n


def main():
    check, total, pages = '--check' in sys.argv, 0, 0
    for p in sorted(glob.glob(os.path.join(SITE, '*', 'index.html'))):
        h = open(p, encoding='utf-8', newline='').read()
        if STROKE not in h: continue
        t, n = fit_page(h)
        if not n: continue
        total += n; pages += 1
        if check: print(os.path.basename(os.path.dirname(p)), n)
        else: open(p, 'w', encoding='utf-8', newline='').write(t)
    print(f'{total} picture(s) on {pages} page(s) ' + ('have a cut letter box' if check else 'made larger for their letter boxes'))
    return 1 if check and total else 0


if __name__ == '__main__': sys.exit(main())
