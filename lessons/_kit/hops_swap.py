"""Swap the old place-value-shift arrows for the hops (Tim, 4 Dec; DESIGN_RULES 4; variant 1b in defs/_w07_g5.pv_shift)
in already published pages, without a re-render.

An old chart (pv_shift before 4 Dec) draws orange straight arrows (stroke #E08A1E, a line and a polygon head) from each
digit of the top row to its new column. This reads the chart back (the column headings, the digits of the top row and
the digits under them, the arrow length = the number of places, the operation label), draws it again with
pv_shift(..., arrows=True) and puts it in place, keeping the page's size for the picture (the width; the height follows
the new drawing). An answer key gets the bottom row filled (show=True), so it shows the answer (e.g. 3 4 0).

    python3 lessons/_kit/hops_swap.py files...       prints each page changed and how many charts
"""
import os, re, sys

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
import io, contextlib
with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
    import lessons                                     # (the defs import each other through it)
OLD = re.compile(r'<svg\b(?:(?!</svg>).)*?stroke="#E08A1E" stroke-width="3"/><polygon points="[^"]*" fill="#E08A1E"/>(?:(?!<svg\b).)*?</svg>', re.S)


def read_chart(svg):
    """(num, k, op, show, span) of an old pv_shift chart, or None."""
    from defs._w07_g5 import PV
    lab2e = {v[0]: e for e, v in PV.items()}
    texts = [(float(x), float(y), t) for x, y, t in re.findall(r'<text x="([0-9.]+)" y="([0-9.]+)"[^>]*>([^<]*)</text>', svg)]
    heads = [(x, t) for x, y, t in texts if t in lab2e and y < 40]
    if len(heads) < 2: return None
    heads.sort()
    cw = heads[1][0] - heads[0][0]
    col = {x: lab2e[t] for x, t in heads}
    def e_at(x):
        best = min(col, key=lambda c: abs(c - x))
        return col[best] if abs(best - x) < cw / 3 else None
    rows = sorted({y for x, y, t in texts if re.fullmatch(r'\d', t) and y > 40})
    if not rows: return None
    top = {e_at(x): t for x, y, t in texts if y == rows[0] and re.fullmatch(r'\d', t)}
    show = len(rows) > 1
    if None in top: return None
    hi, lo = heads[0][1], heads[-1][1]
    hi, lo = lab2e[heads[0][1]], lab2e[heads[-1][1]]
    es = sorted(top, reverse=True)
    ip = ''.join(top[e] for e in es if e >= 0) or '0'
    fp = ''.join(top.get(e, '0') for e in range(-1, min(es) - 1, -1)) if min(es) < 0 else ''
    num = ip + ('.' + fp if fp else '')
    ar = re.findall(r'<line x1="([0-9.]+)" y1="[0-9.]+" x2="([0-9.]+)" y2="[0-9.]+" stroke="#E08A1E" stroke-width="3"/>', svg)
    if not ar: return None
    k = round((float(ar[0][0]) - float(ar[0][1])) / cw)
    if not k: return None
    lab = [t for x, y, t in texts if re.search(r'[×÷?]', t)]
    op = lab[0] if lab else None
    return num, k, op, show, (hi, lo)


HOPS = re.compile(r'<svg\b(?:(?!</svg>).)*?<path data-hop="1"(?:(?!<svg\b).)*?</svg>', re.S)


def read_hops(svg):
    """(num, k, op, show, span) of a hop chart (pv_shift since 4 Dec), or None."""
    from defs._w07_g5 import PV
    lab2e = {v[0]: e for e, v in PV.items()}
    texts = [(float(x), float(y), t) for x, y, t in re.findall(r'<text x="([0-9.]+)" y="([0-9.]+)"[^>]*>([^<]*)</text>', svg)]
    heads = sorted((x, t) for x, y, t in texts if t in lab2e and y < 40)
    if len(heads) < 2: return None
    cw = heads[1][0] - heads[0][0]
    col = {x: lab2e[t] for x, t in heads}
    def e_at(x):
        best = min(col, key=lambda c: abs(c - x))
        return col[best] if abs(best - x) < cw / 3 else None
    rows = sorted({y for x, y, t in texts if re.fullmatch(r'\d', t) and y > 40})
    if not rows: return None
    top = {e_at(x): t for x, y, t in texts if y == rows[0] and re.fullmatch(r'\d', t)}
    if None in top: return None
    es = sorted(top, reverse=True)
    ip = ''.join(top[e] for e in es if e >= 0) or '0'
    fp = ''.join(top.get(e, '0') for e in range(-1, min(es) - 1, -1)) if min(es) < 0 else ''
    num = ip + ('.' + fp if fp else '')
    n = len(re.findall(r'data-hop="1"', svg))
    left = re.search(r'places? left', svg) is not None or re.search(r'>[^<]*×', svg) is not None
    k = n if left else -n
    big = [t for x, y, t in texts if ':' in t and re.search(r'[×÷?]', t)]
    op = big[0].split(':')[0].strip() if big else None
    if op is None:
        q = [t for x, y, t in texts if '?' in t]
        op = ('× ?' if left else '÷ ?') if q else None
    return num, k, op, len(rows) > 1, (lab2e[heads[0][1]], lab2e[heads[-1][1]])


def swap(html, key=False):
    from defs._w07_g5 import pv_shift
    n = [0]
    def one(m):
        old = m.group(0)
        r = read_chart(old)
        if not r: return old
        num, k, op, show, span = r
        new = pv_shift(num, k, op=op, show=show or key, arrows=True, span=span)
        ow = re.search(r'style="([^"]*)"', old.split('>', 1)[0])
        vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', new).group(1).split()]
        open_ = old.split('>', 1)[0] + '>'
        # the old picture's attributes (data-wp, data-write, style) on the new drawing; the height follows its shape
        if ow:
            st = ow.group(1)
            w = re.search(r'(?<![-\w])width:([0-9.]+)px', st); hh = re.search(r'(?<![-\w])height:([0-9.]+)px', st)
            if w and hh:
                # the new drawing fits inside the old picture's box (the page does not move): the same height at most
                ow_, oh_ = float(w.group(1)), float(hh.group(1))
                sc = min(ow_ / vb[2], oh_ / vb[3])
                st = re.sub(r'(?<![-\w])width:[0-9.]+px', f'width:{vb[2] * sc:.3f}px', st)
                st = re.sub(r'(?<![-\w])height:[0-9.]+px', f'height:{vb[3] * sc:.3f}px', st)
                st = re.sub(r';?min-height:[0-9.]+mm', '', st)
            open_ = re.sub(r'style="[^"]*"', f'style="{st}"', open_)
        open_ = re.sub(r'viewBox="[^"]*"', f'viewBox="{vb[0]:g} {vb[1]:g} {vb[2]:g} {vb[3]:g}"', open_)
        open_ = re.sub(r' width="[0-9.]+"', f' width="{vb[2]:g}"', open_, count=1)
        open_ = re.sub(r' height="[0-9.]+"', f' height="{vb[3]:g}"', open_, count=1)
        inner = re.sub(r'^<svg[^>]*>', '', new)
        n[0] += 1
        return open_ + inner
    html = OLD.sub(one, html)
    if key:                                   # a key's hop chart with an empty answer row: the row filled in
        def fill(m):
            old = m.group(0)
            r = read_hops(old)
            if not r or r[3]: return old
            num, k, op, show, span = r
            new = pv_shift(num, k, op=op, show=True, arrows=True, span=span)
            vb_old = re.search(r'viewBox="([^"]+)"', old.split('>', 1)[0]).group(1)
            vb_new = re.search(r'viewBox="([^"]+)"', new).group(1)
            if vb_old != vb_new: return old       # (the same drawing with its answer row filled: the same size)
            n[0] += 1
            return old.split('>', 1)[0] + '>' + re.sub(r'^<svg[^>]*>', '', new)
        html = HOPS.sub(fill, html)
    return html, n[0]


if __name__ == '__main__':
    for f in sys.argv[1:]:
        h = open(f, encoding='utf-8', newline='').read()
        h2, n = swap(h, key=f.endswith('-key.html'))
        if n: open(f, 'w', encoding='utf-8', newline='').write(h2); print(f, n, flush=True)
