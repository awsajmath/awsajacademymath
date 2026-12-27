"""Mastery Practice: the graphs and tables of the data lessons (picture graphs, bar graphs, block graphs, tally charts, tables), drawn
plain (black on white) for the question and in color for the charts, the Steps and the answers. A graph g = dict(title, what (the
names' heading), n (the numbers' heading), cats, vals, step, top, key). Numbers always come from g, so a bar of 7 ends at 7."""
import math, random, re
from draw import *
from content import P
from column import WHO, index
from pics import art as art0
def art(p, a='', key='', short='', big=False):
    """a wide flat picture gets room below it: without it the slide makes it so large that the question touches the blue bar"""
    lo = lambda v: re.sub(r'viewBox="0 0 220 (\d+)"', lambda m: f'viewBox="0 0 220 {max(106, int(m[1])) if int(m[1]) > 84 else m[1]}"', v, count=1)
    return art0(p, lo(a), lo(key), short, big)

OK = '#1B8A3A'
def ln(x1, y1, x2, y2, c='#222', w=1.5, d=''): return f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{d}"' if d else '') + '/>'
def bx(x, y, w, h, f='#fff', s='#222', k=1.5): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" stroke="{s}" stroke-width="{k}"/>'
def wide(s, z): return sum(.33 if c in "il.,:;'|!1 jtfrI" else .82 if c in 'mwMW' else .64 if c.isupper() else .55 for c in str(s)) * z * 1.04      # Andika bold
def fit(s, w, z): return round(min(z, z * w / max(1, wide(s, z))), 1)      # the size at which s fits in w
def up(x, y, s, z): return f'<g transform="translate({x:.1f} {y:.1f}) rotate(-90)">{tx(0, 0, s, z)}</g>'

def tbl2(g, y=1, W=220, rh=21, vals=None, z=14):
    """the data as a table with 2 rows, over an empty graph"""
    v = vals or g['vals']; n = len(v); a = max(wide(g['what'], z), wide(g['tn'], z)) + 10; a = min(a, 84); w = (W - 3 - a) / n; o = ''
    for r, L in enumerate(([g['what']] + g['cats'], [g['tn']] + v)):
        for i, t in enumerate(L):
            x, ww = (1.5, a) if not i else (1.5 + a + (i - 1) * w, w)
            o += bx(x, y + r * rh, ww, rh, '#EEF2F7' if not i or not r else '#fff', '#555', 1.2) + tx(round(x + ww / 2, 1), y + r * rh + rh * .72, t, fit(t, ww - 5, z if not r or not i else 15))
    return o, y + 2 * rh

def bars(g, vals=None, table=False, col=False, hot={}, lab=(), guide=(), lit=(), scale=False, W=220, H=178, block=False, two=None):
    """a bar graph (block: a block graph, one block for each child). vals: None = no bar yet. two = (vals2, names) for a double bar graph"""
    v = g['vals'] if vals is None else vals; n = len(v); st, top = g['step'], g['top']; o, y = tbl2(g, W=W) if table else ('', 0); H = H + (38 if table else 0)
    y += 15; o += tx(W / 2, y, g['title'], fit(g['title'], W - 6, 15)); y0, yt = H - 37, y + ((40 if max(*g['vals'], *g.get('v2', [0])) >= top else 32) if two else 11); x0 = 26 + 8.6 * len(str(top)); h = (y0 - yt) / (top / st); X1 = W - 5
    if two:
        a = wide(two[1][0], 13); b = wide(two[1][1], 13); sx = (W - a - b - 52) / 2
        for k, (nm, c) in enumerate(zip(two[1], two[2])): xx = sx + (a + 34) * k; o += bx(xx, y + 5, 12, 12, c) + tx(round(xx + 16, 1), y + 16, nm, 13, a='start')
    o += up(15.5, (y0 + yt) / 2, g['n'], fit(g['n'], y0 - yt + 6, 13)); w = (X1 - x0) / n
    if scale: o += hl(x0 - 5 - 8.8 * len(str(top)), yt - 9, 8.8 * len(str(top)) + 4, y0 - yt + 18)
    for k in range(int(top / st) + 1): yy = y0 - k * h; o += (ln(x0, yy, X1, yy, '#B8BEC7', 1) if k else '') + ln(x0 - 3, yy, x0, yy, '#222', 1.5) + tx(round(x0 - 6, 1), round(yy + 4.8, 1), k * st, 13.5, a='end')
    bw = min(34, w * .6) if not two else min(40, w * .72)
    for i in range(n):
        cx = x0 + (i + .5) * w; yy = lambda q: y0 - q / st * h
        if i in lit: o += hl(cx - w / 2 + 1, y0 + 3, w - 2, 16)
        for k, q in enumerate([v[i]] if not two else [v[i], two[0][i]]):
            if q is None and block: o += ''.join(bx(cx - bw / 2, yy(j + 1), bw, h, '#fff', '#AEB5BF', 1.1) for j in range(int(top)))
            if q is None or q == 0: continue
            c = (hot.get(i) or (B5 if col else '#fff' if block else '#D5DAE1')) if not two else two[2][k]
            xx, ww = (cx - bw / 2, bw) if not two else (cx - bw / 2 + k * bw / 2, bw / 2)
            o += ''.join(bx(xx, yy(j + 1), ww, h, c) for j in range(q)) if block else bx(xx, yy(q), ww, y0 - yy(q), c)
            if i in guide and not two or two and (i, k) in guide: o += ln(x0, yy(q), xx, yy(q), RE, 2, '4 3')
            if i in lab and not two or two and (i, k) in lab: o += tx(round(xx + ww / 2, 1), round(yy(q) - 4, 1), q, 14, OK)
        o += tx(round(cx, 1), y0 + 15, g['cats'][i], fit(g['cats'][i], w - 7, 14))
    o += ln(x0, yt - 4, x0, y0, '#111', 2) + ln(x0, y0, X1, y0, '#111', 2) + tx(round((x0 + X1) / 2, 1), H - 5, g['what'], 13)
    return svg(H, o, W)

def circ(x, y, r, half=False, c='#fff'):
    if not half: return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" stroke="#111" stroke-width="1.8"/>'
    return f'<path d="M{x:.1f} {y - r:.1f}a{r:.1f} {r:.1f} 0 0 0 0 {2 * r:.1f}z" fill="{c}" stroke="#111" stroke-width="1.8"/>'
def picto(g, vals=None, table=False, col=False, hot={}, lab=(), lit=(), key=False, cells=False, W=220, keyq=None):
    """a picture graph: one row for each name, circles (half circles too), and the key"""
    v = g['vals'] if vals is None else vals; n, k = len(v), g['key']; o, y = tbl2(g, W=W) if table else ('', 0)
    y += 15; o += tx(W / 2, y, g['title'], fit(g['title'], W - 6, 15)); y += 7; m = max(g.get('m') or 0, max(math.ceil(q / k) for q in list(g['vals']) + [q or 0 for q in v])); a = min(66, max(wide(c, 14.5) for c in g['cats'] + [g['what']]) + 9)
    e = (26 if max(g['vals']) > 9 else 20) if lab else 0; s = min(25, (W - 4 - a - e) / m); rh = max(s, 21) + 1; X = W - 2; r = s / 2 - 2.2
    for i, c in enumerate(g['cats']):
        yy = y + i * rh
        o += bx(2, yy, a, rh, YE if i in lit else '#fff', '#555', 1.2) + bx(2 + a, yy, X - 2 - a, rh, '#fff', '#555', 1.2) + tx(2 + a / 2, round(yy + rh / 2 + 5, 1), c, fit(c, a - 5, 14.5))
        if cells and (v[i] is None): o += ''.join(f'<rect x="{2 + a + j * s:.1f}" y="{yy + rh / 2 - s / 2:.1f}" width="{s:.1f}" height="{s:.1f}" fill="none" stroke="#C9CED6" stroke-width="1"/>' for j in range(m))
        q = v[i] or 0; f = hot.get(i) or (B5 if col else '#fff')
        for j in range(math.ceil(q / k)): o += circ(2 + a + (j + .5) * s, yy + rh / 2, r, q / k - j < 1, f)
        if i in lab: o += tx(X - 3, round(yy + rh / 2 + 5, 1), q, 14, OK, 'end')
    y += n * rh + 6; t = f'= {k if keyq is None else keyq} {g["u"][0] if k == 1 and keyq is None else g["u"][1]}'; w = wide(t, 14) + 40 + 24; x = (W - w) / 2
    if key: o += hl(x - 5, y - 2, w + 8, 23)
    return svg(y + 23, o + tx(round(x, 1), y + 15, 'Key:', 14, a='start') + circ(x + 46, y + 10, 9) + tx(round(x + 60, 1), y + 15, t, 14, a='start'), W)

def gates(x, y, n, h=17, c='#111', w=2, g5=None, k0=1):
    """tally marks from x on: a gate is 4 marks and 1 across; returns (drawing, the end)"""
    o, d = '', 5.6 * k0; pt = 34 * k0
    for i in range(n):
        f = i // 5; X = x + f * pt; k = i % 5; cc = (g5 if g5 and i < n - n % 5 else c)
        o += ln(X + k * d, y - h / 2, X + k * d, y + h / 2, cc, w) if k < 4 else ln(X - 4, y + h / 2 - 2, X + 3 * d + 4, y - h / 2 + 2, cc, w)
    return o, x + max(0, (n - 1) // 5 * pt + (22 if n % 5 == 0 else (n % 5 - 1) * d))
def table(g, vals=None, tally=None, col=False, hot={}, lab=None, lit=(), W=220, rh=27, tot=None):
    """a table: a name and a number in each row; tally = a tally for each name (None: an empty box to draw in). vals None in a row = an empty box"""
    v = list(g['vals'] if vals is None else vals); n = len(v); y = 15; o = tx(W / 2, y, g['title'], fit(g['title'], W - 6, 15)); y += 7; heads = [g['what']] + (['Tally'] if tally else []) + [g['tn']]; rows = [(c, v[i], tally[i] if tally else 0) for i, c in enumerate(g['cats'])] + ([('Total', tot, None)] if tot is not None else [])
    a = min(70, max(wide(c, 15) for c in g['cats'] + [g['what'], 'Total' if tot is not None else '']) + 14); b = max(wide(g['tn'], 14) + 12, 44); b = min(b, 66); ws = [a, W - 4 - a - b, b] if tally else [W * .45, W * .45]; x0 = 2 if tally else W * .05
    for r in range(-1, len(rows)):
        x = x0; yy = y + (r + 1) * rh
        for i, w in enumerate(ws):
            last = i == len(ws) - 1; t = heads[i] if r < 0 else rows[r][0] if not i else rows[r][1] if last else None
            o += bx(x, yy, w, rh, '#EEF2F7' if r < 0 else YE if r in lit and not i else '#fff', '#444', 1.4)
            if r >= 0 and i == 1 and tally:
                if rows[r][2]: o += gates(x + 9, yy + rh / 2, rows[r][2], rh * .62, hot.get(r) or ('#111'), k0=min(1, (w - 16) / 88))[0]
            elif t is not None and t != '?': o += tx(round(x + w / 2, 1), round(yy + rh / 2 + 5.5, 1), t, fit(t, w - 6, 15 if last or r >= 0 else 14.5), (hot.get(r) or '#111') if last and r >= 0 else '#111')
            x += w
    return svg(y + (len(rows) + 1) * rh + 2, o, W)

def eqp(rows, H=150, z=27):
    """big sums, one under the other: a row = [(text, color[, yellow]), ...]"""
    o = ''; n = len(rows); y = H / 2 - (n - 1) * z * .95 + z * .36
    for R in rows:
        k = min(z, z * 206 / sum(wide(t[0], z) + z * .42 for t in R)); x = 110 - sum(wide(t[0], k) + k * .42 for t in R) / 2
        for t in R:
            w = wide(t[0], k)
            if len(t) > 2: o += hl(x - 1, y - k * .95, w + k * .3 + 1, k * 1.28)
            o += tx(round(x + w / 2 + k * .15, 1), round(y, 1), t[0], round(k, 1), t[1]); x += w + k * .42
        y += z * 1.9
    return svg(H, o)
def chart(name, example, *a):
    """the anchor chart of draw.py; a long example goes on its own line, so that it never touches the title"""
    import draw
    h = draw.chart(name, example, *a); return h if len(re.sub(r'<[^>]+>', '', draw.T(example))) + len(name) < 47 else h.replace('ms-chart in', 'ms-chart', 1)
def low(p, d=16):
    """room over a wide picture: its table does not touch the words Work here"""
    return re.sub(r'viewBox="0 0 (\S+) (\d+)"', lambda m: f'viewBox="0 {-d} {m[1]} {int(m[2]) + d}"', p, count=1)
def ticked(T):
    """step 1 is done in the first problem to finish: its picture has that step done on it (p['st'])"""
    for t in T:
        for p in t['finish']:
            if p['done'] and p.get('st'): art(p, p['st'])
    return T
def words2(L): return ' and '.join([', '.join(L[:-1]), L[-1]]) if len(L) > 1 else L[0]
def lessons(): return {}          # drawings only
