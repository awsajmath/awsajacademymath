"""Drawing helpers for the Mastery Practice anchor charts (Tim, 23 Dec: "use color/highlighting to show HOW to do it").
Words: {b:...} blue (first amount), {o:...} orange (second amount), {y:...} yellow (look here), {r:...} red (what changes),
{g:...} green (a check). 3/4 is written as a stacked fraction. [[...]] is a blank with its answer (build.py)."""
import math, os, re, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import jump_heads
BL, OR, RE, YE, GR = '#1565C0', '#C2560A', '#C0392B', '#FFE45C', '#2E7D32'
LB, LO, TT, OO, HH = '#CFE3FA', '#FFDDBD', '#FBE9A9', '#F8CFCA', '#D6ECD0'
B5, O5 = '#5AA2E8', '#F2A45C'


def T(s):
    s = re.sub(r'\{([boyrg]):([^{}]*)\}', r'<span class="ms-\1">\2</span>', s)
    s = re.sub(r'(<span class="ms-[boyrg]">[^<>]{1,14}</span>[.,:?](?: ✓)?)', r'<span style="white-space:nowrap">\1</span>', s)   # its full stop stays on the line
    f = r'<span class="sfrac"><span class="fn">\2</span><span class="fd">\3</span></span>'
    s = re.sub(r'(?<![\d/,.])(\d+ )(\d+)/(\d+)(?![\d/])', r'<span style="white-space:nowrap">\1' + f + '</span>', s)      # a mixed number stays on one line
    return re.sub(r'(?<![\d/])()(\d+|\?)/(\d+)(?![\d/])', f, s)


def keep(s):
    """a number stays on one line with its sign, its unit and the next number; so does "Is Ali right?"""
    s = re.sub(r'(?<=[\d_]) (?=[×+−=÷]|[a-zA-Z])|(?<=[×+−=÷]) (?=[\d_])|(?<=QR) (?=\d)', '\u00a0', s)
    return re.sub(r'Is (\w+) right', '\\1'.join(['Is\u00a0', '\u00a0right']), s)


def plain(s):
    return re.sub(r'\{[boyrg]:([^{}]*)\}', r'\1', s)


def tx(x, y, s, z=26, c='#111', a='middle', w=700):
    return f'<text x="{x:g}" y="{y:g}" font-family="Andika, sans-serif" font-size="{z}" font-weight="{w}" text-anchor="{a}" fill="{c}">{s}</text>'


def hl(x, y, w, h, c=YE):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="5" fill="{c}"/>'


def fr(x, y, a, b, z=26, c='#111', ha=None, hb=None):
    w = z * .62 * max(len(str(a)), len(str(b))) + 8
    o = (hl(x - w / 2, y - z * 1.12, w, z * 1.02, ha) if ha else '') + (hl(x - w / 2, y + z * .12, w, z * 1.02, hb) if hb else '')
    return o + f'<line x1="{x - w / 2:g}" x2="{x + w / 2:g}" y1="{y}" y2="{y}" stroke="#111" stroke-width="2.4"/>' + tx(x, y - z * .26, a, z, c) + tx(x, y + z * .95, b, z, c)


def mx(x, y, w, n, d, z=26, c='#111', ha=None, hb=None, hw=None):
    """a number w n/d in the middle of x: a whole number, a fraction or a mixed number"""
    if not n: return (hl(x - z * .36 * len(str(w)), y - z * .55, z * .72 * len(str(w)), z * 1.1, hw) if hw else '') + tx(x, y + z * .36, w, z * 1.1, c)
    if not w: return fr(x, y, n, d, z, c, ha, hb)
    k = z * .62 * max(len(str(n)), len(str(d))) + 8; W = z * .66 * len(str(w)); l = x - (k + W) / 2
    return (hl(l - 1, y - z * .55, W + 1, z * 1.1, hw) if hw else '') + tx(l + W / 2, y + z * .36, w, z * 1.1, c) + fr(l + W + k / 2 + 1, y, n, d, z * .86, c, ha, hb)


def mxw(w, n, d, z=26): return z * .72 * len(str(w)) if not n else (z * .66 * len(str(w)) if w else 0) + z * .62 * max(len(str(n)), len(str(d))) + 8


def eq(y, items, z=24, mid=110, W=214):
    """a line of numbers and signs in the middle of the picture. A number = (w, n, d[, color[, ha, hb, hw]]); a sign = '+'"""
    while True:
        ws = [z * (.8 if len(i) < 2 else 1.6) if isinstance(i, str) else mxw(*i[:3], z) + 3 for i in items]
        if sum(ws) <= W or z < 12: break
        z -= 1
    x, o = mid - sum(ws) / 2, ''
    for i, k in zip(items, ws): o += tx(x + k / 2, y + z * .34, i, z) if isinstance(i, str) else mx(x + k / 2, y, *i[:3], z, *i[3:]); x += k
    return o


def wholes(y, h, d, colors, n=None, x=10, W=200, cross=()):
    """bars, one for each whole, each cut in d parts; colors = a color for each part from the left; cross = the parts taken away"""
    n = n or max(1, -(-len(colors) // d)); g = 8; w = (W - g * (n - 1)) / n; o = ''
    for k in range(n): o += parts(round(x + k * (w + g), 2), y, w, h, d, [c or '#fff' for c in colors[k * d:(k + 1) * d]])
    for i in cross: a, p = x + (i // d) * (w + g) + (i % d) * w / d, w / d; o += f'<path d="M{a + p * .15:.1f} {y + h - 3} L{a + p * .85:.1f} {y + 3}" stroke="{RE}" stroke-width="2.6"/>'
    return o


def jump_d(x1, y1, cx, cy, x2, y2, sw=2.4):
    """the arrowhead (a path's d) for the jump M x1 y1 Q cx cy x2 y2: its tip on the end, pointing the way the curve comes in"""
    return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in jump_heads.head((x1, y1, cx, cy, x2, y2), sw)) + 'z'


def arc(x1, x2, y, up, lab, c=RE):
    d = -1 if up else 1
    return (f'<path d="M{x1} {y} Q{(x1 + x2) / 2:g} {y + d * 30} {x2} {y}" fill="none" stroke="{c}" stroke-width="2.4"/>'
            f'<path d="{jump_d(x1, y, (x1 + x2) / 2, y + d * 30, x2, y)}" fill="{c}"/>' + tx((x1 + x2) / 2, y + d * 17 + (-5 if up else 18), lab, 16, c))


def arr(x1, y1, x2, y2, c=RE):
    t = math.atan2(y2 - y1, x2 - x1)
    p = lambda k: (x2 - 9 * math.cos(t + k), y2 - 9 * math.sin(t + k))
    (a, b), (d, e) = p(.45), p(-.45)
    return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{c}" stroke-width="2.4"/><path d="M{x2:g} {y2:g} L{a:.1f} {b:.1f} L{d:.1f} {e:.1f} z" fill="{c}"/>'


def parts(x, y, w, h, n, cols):
    return ''.join(f'<rect x="{x + i * w / n:.2f}" y="{y}" width="{w / n:.2f}" height="{h}" fill="{cols[i] if i < len(cols) else "#fff"}" stroke="#222" stroke-width="1.5"/>' for i in range(n))


def svg(h, b, w=220):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" aria-hidden="true">{b}</svg>'


def brace(x1, x2, y, lab='?'):
    m = (x1 + x2) / 2
    return f'<path d="M{x1} {y} v-7 h{x2 - x1} v7" fill="none" stroke="#111" stroke-width="1.8"/>' + hl(m - 11, y - 32, 22, 20) + tx(m, y - 15, lab, 19)


def dot(x, y, n='', c=B5, r=13):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{c}" stroke="#222" stroke-width="1.5"/>' + (tx(x, y + r * .42, n, r * 1.2) if n != '' else '')


def frame(x, y, cells, s=30):
    """a ten frame: cells = 10 colors (None: empty; 'y': empty, lit)"""
    o = ''
    for i in range(10):
        cx, cy, c = x + (i % 5) * s, y + (i // 5) * s, cells[i] if i < len(cells) else None
        o += f'<rect x="{cx}" y="{cy}" width="{s}" height="{s}" fill="{YE if c == "y" else "#fff"}" stroke="#222" stroke-width="1.6"/>'
        if c and c != 'y': o += dot(cx + s / 2, cy + s / 2, '', c, s * .36)
    return o


def bond(x, y, w, a, b, cw='#111', ca=BL, cb=OR, d=34, r=17, z=20):
    o = f'<line x1="{x}" y1="{y}" x2="{x - d}" y2="{y + 44}" stroke="#222" stroke-width="2"/><line x1="{x}" y1="{y}" x2="{x + d}" y2="{y + 44}" stroke="#222" stroke-width="2"/>'
    for cx, cy, t, c, f in ((x, y, w, cw, '#fff'), (x - d, y + 44, a, ca, LB if ca == BL else YE), (x + d, y + 44, b, cb, LO)):
        o += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{f}" stroke="#222" stroke-width="1.6"/>' + tx(cx, cy + z * .36, t, z, c)
    return o


def cols(rows, op='×', names='HTO', x=48, y=6, s=34, lit=(), fz=25, under=None, lines=1):
    """a column method: rows of characters (or (char, color)); the line under the second row; under = {column: small red digit}.
    A decimal point: names like 'O.t' keep a narrow column for it."""
    fc = {'H': HH, 'T': TT, 'O': OO, 't': LB, 'h': '#E3D7F3'}
    w = [s * .42 if n == '.' else s for n in names]
    at = [x + sum(w[:i]) for i in range(len(names))]
    end = at[-1] + w[-1]
    o = ''
    for i, n in enumerate(names):
        if n == '.': continue
        o += f'<rect x="{at[i]:g}" y="{y}" width="{w[i]:g}" height="18" fill="{fc[n]}" stroke="#777" stroke-width="1"/>' + tx(at[i] + w[i] / 2, y + 14, n, 13)
        if i in lit: o += f'<rect x="{at[i]:g}" y="{y + 18}" width="{w[i]:g}" height="{len(rows) * 27}" fill="{fc[n]}" opacity=".6"/>'
    for r, row in enumerate(rows):
        for i, d in enumerate(row):
            if d == ' ' or i >= len(names): continue
            c = '#111'
            if isinstance(d, tuple): d, c = d
            o += tx(at[i] + w[i] / 2, y + 18 + r * 27 + 22, d, fz, c)
    ly = y + 18 + 54
    o += tx(x - 12, y + 18 + 27 + 22, op, 22) + f'<line x1="{x - 20}" x2="{end:g}" y1="{ly}" y2="{ly}" stroke="#111" stroke-width="2.4"/>'
    for i, d in (under or {}).items(): o += tx(at[i] + w[i] / 2, ly + 27 + 17, d, 16, RE)
    return o


def chart(name, example, cards, bad, say):
    """the anchor chart: 3 steps, each with its words and its picture, then Watch out and Say it"""
    short = len(re.sub(r'<[^>]+>', '', T(example))) + len(name) < 54
    return (f'<div class="ms-chart{" in" if short else ""}"><div class="ms-ah"><small>ANCHOR CHART</small>{name}</div>'
            f'<div class="ms-ex"><span class="ms-exl">Example</span> {T(example)}</div><div class="ms-dg">'
            + ''.join(f'<div><h4><i>{i + 1}</i>{t}</h4><p>{T(p)}</p>{v}</div>' for i, (t, p, v) in enumerate(cards))
            + f'</div><div class="ms-wo"><div class="x"><b>Watch out:</b> {T(bad)}</div><div class="s"><b>Say it:</b> {T(say)}</div></div></div>')
