"""Mastery Practice: line graphs, Grades 3 to 5 (5 lessons). 2 graphs are read; on 2 the student plots the points, joins them or writes the scale.
g = dict(th, xs, v (the y numbers), st (what 1 line is), top). The tool is the line graph tool with the problem's own graph (job 'grid', tk/gridmap.js)."""
from qd_base import *
from decimals import summed

class T_:
    def __init__(s, k, title, x, y, u, read, when, chg, fact, low=0): s.k, s.title, s.x, s.y, s.u, s.read, s.when, s.chg, s.fact = k, title, x, y, u, read, when, chg, fact
OC = lambda x: f"{x} o'clock"
TH = [T_('plant', 'Height of a plant', 'Week', 'Height (cm)', 'cm', 'Find how tall the plant is in week {x}.', 'Find which week the plant is {y} cm tall.', 'How much does the plant grow from week {a} to week {b}?', 'In week {x} the plant is {y} cm tall.'),
      T_('bike', 'Bike ride', 'Hour', 'Distance (km)', 'km', 'Find how far the bike is after hour {x}.', 'Find which hour the bike is at {y} km.', 'How far does the bike go from hour {a} to hour {b}?', 'After hour {x} the bike has gone {y} km.'),
      T_('tank', 'Water in a tank', 'Minute', 'Water (L)', 'L', 'Find the amount of water at minute {x}.', 'Find which minute the tank has {y} L.', 'How much water goes in from minute {a} to minute {b}?', 'At minute {x} there are {y} L in the tank.'),
      T_('temp', 'Temperature in Doha', 'Time (o’clock)', 'Temperature (°C)', '°C', 'Find the temperature at {x} o’clock.', 'Find the time when it is {y} °C.', 'How much warmer does it get from {a} o’clock to {b} o’clock?', 'At {x} o’clock it is {y} °C.'),
      T_('books', 'Books in the library', 'Month', 'Number of books', 'books', 'How many books are there in month {x}?', 'Find which month has {y} books.', 'How many books are added from month {a} to month {b}?', 'In month {x} there are {y} books.')]
U = {t.k: t for t in TH}
RISE = {'bike', 'tank', 'plant', 'books'}

def geo(g, table=False, H=182, W=220):
    y = 0
    if table: y = 43; H += 39
    y0, yt = H - 38, y + 27; x0 = 27 + 8.6 * len(str(g['top'])); X1 = W - 9; n = len(g['xs']) - 1; o0 = 0 if g['xs'][0] == 0 else .5
    X = lambda i: x0 + (i + o0) * (X1 - x0) / (n + o0); Y = lambda v: y0 - v / g['top'] * (y0 - yt)
    return H, y, y0, yt, x0, X1, X, Y
def lg(g, pts=None, join=None, table=False, col=None, up_=(), cap=(), lit=(), gap=None, W=220, blank=(), chg=None, litY=(), scale=False, rise=(), acr=()):
    """a line graph. pts = the points drawn (all), join = how many of them are joined; up_ = points with a line up and across; rise = only the line up; acr = only the line across; cap = points with their number; blank = numbers of the scale left out"""
    t = g['th']; v = g['v']; n = len(v); pts = list(range(n)) if pts is None else list(pts); H, y, y0, yt, x0, X1, X, Y = geo(g, table, W=W); o = ''
    if table:
        gg = dict(what=t.x.split(' (')[0], tn=t.u if t.u != 'books' else 'Books', cats=g['xs'], vals=v); o, _ = tbl2(gg, W=W)
    o += tx(W / 2, y + 15, t.title, fit(t.title, W - 6, 15)) + up(15.5, (y0 + yt) / 2, t.y, fit(t.y, y0 - yt + 6, 13)) + tx(round((x0 + X1) / 2, 1), H - 5, t.x, 13)
    if scale: o += hl(x0 - 8 - 8.8 * len(str(g['top'])), yt - 9, 8.8 * len(str(g['top'])) + 5, y0 - yt + 18)
    for k in range(int(g['top'] / g['st']) + 1):
        q = k * g['st']; yy = Y(q); o += (ln(x0, yy, X1, yy, '#B8BEC7', 1) if k else '') + ln(x0 - 3, yy, x0, yy)
        if q in litY: o += hl(x0 - 8 - 8.8 * len(str(q)), yy - 8, 8.8 * len(str(q)) + 5, 16)
        o += ln(x0 - 6 - 8 * len(str(g['top'])), yy + 6, x0 - 6, yy + 6, '#111', 1.3) if q in blank else tx(round(x0 - 6, 1), round(yy + 4.8, 1), q, 13.5 if (y0 - yt) / (g['top'] / g['st']) > 12 else 12, a='end')
    for q in litY:          # a number between 2 lines
        if q % g['st']: o += f'<circle cx="{x0:.1f}" cy="{Y(q):.1f}" r="7" fill="{YE}"/>' + ln(x0 - 6, Y(q), x0 + 6, Y(q), '#111', 2)
    for i, x in enumerate(g['xs']): o += (ln(X(i), y0, X(i), yt, '#B8BEC7', 1) if X(i) > x0 + 1 else '') + ln(X(i), y0, X(i), y0 + 3) + (hl(X(i) - 10, y0 + 3, 20, 16) if i in lit else '') + tx(round(X(i), 1), y0 + 15.5, x, 13.5)
    o += ln(x0, yt - 4, x0, y0, '#111', 2) + ln(x0, y0, X1 + 3, y0, '#111', 2)
    j = [p for p in pts if join is None or p < join]
    if len(j) > 1 and join != 0: o += '<path d="' + ''.join(f'{"L" if k else "M"}{X(i):.1f} {Y(v[i]):.1f}' for k, i in enumerate(j)) + f'" fill="none" stroke="{BL if col is not None else "#111"}" stroke-width="2.2"/>'
    for i in up_: o += ln(X(i), y0, X(i), Y(v[i]) + 5, OR, 2.4, '5 3') + ln(x0, Y(v[i]), X(i) - 5, Y(v[i]), RE, 2.4, '5 3')
    for i in rise: o += ln(X(i), y0, X(i), Y(v[i]) + 5, OR, 2.4, '5 3')
    for i in acr: o += ln(x0, Y(v[i]), X(i) - 5, Y(v[i]), RE, 2.4, '5 3')
    if chg: a, b = chg; o += ln(X(a), Y(v[a]), X(b), Y(v[a]), OR, 2, '5 3') + arr(X(b), Y(v[a]), X(b), Y(v[b]) + (5 if v[b] > v[a] else -5), RE)
    for i in pts: o += f'<circle cx="{X(i):.1f}" cy="{Y(v[i]):.1f}" r="{4.6 if (col or {}).get(i) else 3.8}" fill="{(col or {}).get(i) or ("#111" if col is None else BL)}"/>'
    for i in cap:
        w = wide(v[i], 13) + 5; xx = min(X(i), W - w / 2 - 1); yy = Y(v[i]) - 9 if Y(v[i]) - 24 > yt - 14 else Y(v[i]) + 18
        o += f'<rect x="{xx - w / 2:.1f}" y="{yy - 11:.1f}" width="{w:.1f}" height="14" fill="#fff" opacity=".85"/>' + tx(round(xx, 1), round(yy, 1), v[i], 13, OK)
    return svg(H, o, W)

class G_:
    """one lesson: steps of the scale, the most lines, points between 2 lines"""
    def __init__(s, kinds, steps, half=False, n=(5, 6), jump=(1, 3), ths=None): s.kinds, s.steps, s.half, s.n, s.jump, s.ths = kinds, steps, half, n, jump, ths
    def start(s, slug): s.r = random.Random(slug); s.q = []; s.i = 0; s.seen = set(); s.who = WHO[:]; s.r.shuffle(s.who)
    def g(s, th=None, n=None, st=None):
        r = s.r
        if not s.q: s.q = [t for t in TH if not s.ths or t.k in s.ths]; r.shuffle(s.q)
        t = U[th] if th else s.q.pop(); s.i += 1
        for _ in range(9000):
            k = st or s.steps[(s.i + _ // 60) % len(s.steps)]; m = 5 if t.k == 'temp' else n or r.choice(s.n)
            if t.k == 'temp' and k != 5 or t.k == 'bike' and k not in (5, 10, 2) or t.k == 'plant' and k > 20 or t.k == 'tank' and k > 100 or t.k == 'books' and k < 5: continue
            h = k / 2 if s.half and k % 2 == 0 else k; J = max(1, int(k / h))
            if t.k == 'temp': xs = [8, 9, 10, 11, 12]; v = [r.choice([15, 20])]
            else: z = r.random() < .5 and t.k != 'books'; xs = list(range(0 if z else 1, m + (0 if z else 1))); v = [int(h * r.randint(0 if t.k in ('bike',) and z else 1, 2 * J))] if not (t.k == 'bike' and z) else [0]
            while len(v) < m: v.append(int(v[-1] + h * r.randint(s.jump[0], s.jump[1])))
            if t.k == 'temp' and max(v) - v[0] > 25 or t.k == 'bike' and max(b - a for a, b in zip(v, v[1:])) > 20 or max(v) > (9 if t.k == 'temp' else 8) * k or max(v) < 4 * k or len(set(v)) < m or len({b - a for a, b in zip(v, v[1:])}) < 2: continue
            if s.half and h != k and not any(x % k for x in v[1:]): continue
            if tuple(v) in s.seen: continue
            s.seen.add(tuple(v)); return dict(th=t, xs=xs, v=v, st=k, top=-(-max(v) // k) * k)
        raise AssertionError(('no graph', t.k))
    # ---- the tool: this graph, worked step by step
    def tool(s, g, steps, eq, start=None, base=(), ops=None):
        t = g['th']; x0 = g['xs'][0]; n = len(g['xs'])
        return dict(k='linegraph', job='grid', x1=n - 1 if x0 in (0, ) else n, xl=[str(x) for x in g['xs']] if x0 == 0 else [''] + [str(x) for x in g['xs']], y1=g['top'], ys=g['st'], yn=g['st'], xt=t.x, yt=t.y, base=[list(b) for b in base], steps=steps, eq=eq)
    def at(s, g, i): return i if g['xs'][0] == 0 else i + 1
    def table(s, g): t = g['th']; return dict(k='datatable', cols=[t.y], rows=[s.X(g, i) for i in range(len(g['xs']))], data=[[x] for x in g['v']], corner=t.x.split(' (')[0])
    def onscale(s, g, v): k = g['st']; return [dict(k='countingstick', step=k, ask=[v // k])] if v % k == 0 and 1 < v // k < 11 else [dict(k='numberline', **{'from': 0}, to=g['top'], step=k, marks=[v])]
    def hop_(s, p, g, i): A, B = g['v'][i - 1], g['v'][i]; summed(p, f'{A} + {B - A} =', str(B)); return [dict(k='numberline', **{'from': 0}, to=g['top'], step=g['st'], jumps=[[A, B, f'+{B - A}']])]
    def pts(s, g, I=None, line=True):
        I = range(len(g['v'])) if I is None else I; P = [[s.at(g, i), g['v'][i]] for i in I]; return ([['jn', 'L', P, 'k']] if line and len(P) > 1 else []) + [['pt', f'p{i}', *p, '', 'k'] for i, p in zip(I, P)]
    def X(s, g, i): x = g['xs'][i]; return f'{x} o’clock' if g['th'].k == 'temp' else f'{g["th"].x} {x}'
    def V(s, g, v): return f'{v} {g["th"].u}'
    def mid(s, g, v): k = g['st']; return f'halfway between {v - v % k} and {v - v % k + k}' if v % k else ''
    def cv(s, g, i): return ([f'Put a finger on {s.X(g, i)}.', 'Move a counter up to the point.', 'Slide a ruler across to the scale.'], [f'Circle {s.X(g, i)}.', 'Draw a line up to the point.', 'Draw a line across to the scale.'])
    def fig(s, p, g, a, b, k=None): p['fig'] = [a, b]; return p
    def up2(s, g, i, c='a'): x = s.at(g, i); v = g['v'][i]; L = []; return [['go', c, x, 0, x, v, 'o']] if v else [], [['go', c + 'b', x, v, 0, v, 'g']]
    def read(s, g, i, done=0):
        t = g['th']; v = g['v'][i]; m = s.mid(g, v); x = s.X(g, i); u, a = s.up2(g, i); xx = s.at(g, i)
        p = P(t.read.format(x=g['xs'][i]), [f'Go up from {x} to the point', (f'Go across: {m}, [[{v}]]' if m else f'Go across to the scale: [[{v}]]'), f'Write the number: [[{s.V(g, v)}]]'], s.V(g, v), [s.tool(g, [[f'Find {{{x}}} at the bottom. Go |up| to the point.', *u], [f'Go ~across~ to the scale.' + (f' It is {m}.' if m else ''), *a], [f'It is [{s.V(g, v)}]. // Go up, then across. // {x}: *{s.V(g, v)}*.', ['tx', 'z', xx, v, str(v), 'b'] if v == g['top'] else ['pt', 'z', xx, v, str(v), 'b']]], [f'{x}:', s.V(g, v)], base=s.pts(g)), *s.onscale(g, v)], (f'I find {x}. / I go up, then across.', f'It is [{s.V(g, v)}].'), s.cv(g, i), q=True, done=done)
        K = lg(g, col={i: OR}, up_=(i,), lit=(i,), cap=(i,)); p['st'] = lg(g, rise=(i,), lit=(i,)); p['fig'] = [lg(g, lit=(i,)), K]; return art(p, lg(g), K, str(v), True)
    def when(s, g, i, done=0):
        t = g['th']; v = g['v'][i]; x = g['xs'][i]; m = s.mid(g, v); xx = s.at(g, i); X = s.X(g, i)
        p = P(t.when.format(y=v), [f'Find the number {v}' + (f': {m}' if m else ''), 'Go across to the point', f'Go down: it is [[{X}]]'], X, [s.tool(g, [[f'Find {{{s.V(g, v)}}} on the scale.' + (f' It is {m}.' if m else ''), ['tx', 'y', 0, v, str(v), 'y']], ['Go |across| to the point.', ['go', 'a', 0, v, xx, v, 'o']], [f'Go ~down~. It is [{X}]. // Start at the number you know. // {s.V(g, v)}: *{X}*.', ['go', 'b', xx, v, xx, 0, 'g']]], [f'{s.V(g, v)}:', X], base=s.pts(g))] + [s.table(g)] * (t.k != 'temp'), (f'I find {v} on the scale. / I go across, then down.', f'It is [{X}].'), s.cv(g, i), q=True, done=done)
        K = lg(g, col={i: OR}, up_=(i,), lit=(i,)); p['st'] = lg(g, litY=(v,)); p['fig'] = [p['st'], K]; return art(p, lg(g), K, X, True)
    def plot(s, g, i=None, done=0):
        """the last point is missing"""
        i = len(g['v']) - 1; t = g['th']; v = g['v'][i]; xx = s.at(g, i); X = s.X(g, i); m = s.mid(g, v); I = range(i)
        p = P(f'{t.fact.format(x=g["xs"][i], y=v)} Draw the point. Join it.', [f'Go across to {X}', 'Go up to the number' + (f'. It is {m}' if m else ''), f'Draw a dot at [[{v}]]. Join it to the last point'], f'A point at {X} and {s.V(g, v)}, joined to the line.', [s.tool(g, [[f'Go |across| to {X}.', ['go', 'a', 0, 0, xx, 0, 'o']], [f'Go ~up~ to {v}.' + (f' It is {m}.' if m else ''), ['go', 'b', xx, 0, xx, v, 'g']], [f'Draw the point at [{s.V(g, v)}]. Join it to the line. // First across, then up. // {X}: *{s.V(g, v)}*.', ['jn', 'n', [[s.at(g, i - 1), g['v'][i - 1]], [xx, v]], 'b'], ['pt', 'z', xx, v, '', 'b']]], [f'{X}:', s.V(g, v)], base=s.pts(g, I))], (f'I go across to {X}. / I go up to {v}.', f'My point is at [{v}].'), s.cv(g, i), q=True, done=done)
        p['tools'] += s.hop_(p, g, i); A = lg(g, I); K = lg(g, col={i: OR}, up_=(i,), lit=(i,), cap=(i,)); p['fig'] = [lg(g, I, lit=(i,)), K]; return art(p, A, K, str(v), True)
    def draw(s, g, done=0, first=False):
        t = g['th']; V = g['v']; n = len(V); L = ', '.join(f'{x}: {v}' for x, v in zip(g['xs'], V)); A = [0] if first else []
        st = [[f'{"Go |across| to " if i else "Read the table. Go |across| to "}{s.X(g, i)}. Go ~up~ to {V[i]}.', *([['-', 'ab']] if i else []), ['go', 'a', s.at(g, i), 0, s.at(g, i), V[i], 'g'] if V[i] else ['tx', 'a', 0, 0, '', 'w'], ['pt', f'p{i}', s.at(g, i), V[i], str(V[i]), 'y', 'u' if V[i] < g['top'] else 'r']] for i in range(n)]
        if n > 5: st = [[f'{s.X(g, i)}: go ~up~ to {V[i]}. {s.X(g, i + 1)}: go ~up~ to {V[i + 1]}.' if i + 1 < n else f'{s.X(g, i)}: go ~up~ to {V[i]}.', *[['pt', f'p{j}', s.at(g, j), V[j], str(V[j]), 'y', 'u' if V[j] < g['top'] else 'r'] for j in (i, i + 1) if j < n]] for i in range(0, n, 2)]
        st = [z for z in st]; st.append([f'Join the points in order. The points are [{", ".join(map(str, V))}]. // Time goes across. The other numbers go up. // *Across, then up.* Then join.', ['-', 'a', 'ah'], ['jn', 'L', [[s.at(g, i), v] for i, v in enumerate(V)], 'b']]); a = ', '.join(map(str, V))
        for z in st: z[1:] = [q for q in z[1:] if q[:2] != ['-', 'ab'] and q[-1] != 'w']
        p = P('Draw the line graph. Use the table.', [f'Go across, then up: {s.X(g, 0)}, [[{V[0]}]]', f'Plot every point: [[w|{", ".join(map(str, V[1:]))}]]', 'Join the points in order'], f'Points at {a}, joined in order.', [s.tool(g, st, ['The points are at', a])], ('I go across, then up. / I draw a dot.', f'My points are at [{a}].'), s.cv(g, 0), q=True, done=done)
        K = lg(g, col={}, cap=range(n), table=True); p['st'] = lg(g, [0], join=0, table=True, col={0: OR}, up_=(0,), lit=(0,)); p['fig'] = [lg(g, [], table=True), K]; return art(p, lg(g, [], table=True), K, a, True)
    def chg(s, g, a, b, done=0):
        t = g['th']; A, B = g['v'][a], g['v'][b]; d = B - A; xa, xb = s.at(g, a), s.at(g, b); u1, a1 = s.up2(g, a, 'a'); u2, a2 = s.up2(g, b, 'b')
        p = P(t.chg.format(a=g['xs'][a], b=g['xs'][b]), [f'Read the first point: {s.X(g, a)}, [[{A}]]', f'Read the second point: {s.X(g, b)}, [[{B}]]', f'Subtract: {B} − {A} = [[{d}]]'], f'{B} − {A} = {s.V(g, d)}', [s.tool(g, [[f'{s.X(g, a)}: go up, then across. It is |{A}|.', *u1, *a1], [f'{s.X(g, b)}: go up, then across. It is ~{B}~.', *u2, *a2], [f'{B} − {A} = [{d}]. // The change is the difference. // The change is *{s.V(g, d)}*.', ['tx', 'z', xb, B - d / 2, f'+{d}', 'b']]], [f'{B} − {A} =', s.V(g, d)], base=s.pts(g))], (f'{s.X(g, a)} is {A}. {s.X(g, b)} is {B}. / I subtract.', f'{B} − {A} = [{d}]. / The change is [{s.V(g, d)}].'), s.cv(g, a), q=True, done=done)
        summed(p, f'{B} − {A} =', str(d)); p['tools'] += [dict(k='barmodel', mode='compare', a=B, b=A)] if A else [dict(k='numberline', **{'from': 0}, to=g['top'], step=g['st'], jumps=[[A, B, f'+{d}']])]
        K = lg(g, col={a: OR, b: OR}, chg=(a, b), cap=(a, b), lit=(a, b)); p['st'] = lg(g, col={a: OR}, up_=(a,), cap=(a,), lit=(a,)); p['fig'] = [lg(g, lit=(a, b)), K]; return art(p, lg(g), K, str(d), True)
    def dchg(s, g, done=0):
        """the last point is found by adding, then plotted"""
        t = g['th']; i = len(g['v']) - 1; A, B = g['v'][i - 1], g['v'][i]; d = B - A; X, Y_ = s.X(g, i - 1), s.X(g, i); m = s.mid(g, B); xx = s.at(g, i); xa, xb = g['xs'][i - 1:]
        q = dict(plant=f'From week {xa} to week {xb} the plant grows {d} cm.', bike=f'From hour {xa} to hour {xb} the bike goes {d} km.', tank=f'From minute {xa} to minute {xb}, {d} L of water go in.', temp=f'From {xa} o’clock to {xb} o’clock it gets {d} °C warmer.', books=f'From month {xa} to month {xb}, {d} books are added.')[t.k]
        p = P(f'{q} Draw the next point.', [f'{X}: [[{A}]]', f'Add: {A} + {d} = [[{B}]]', f'Go across to {Y_}. Draw a dot at [[{B}]]'], f'{A} + {d} = {B}. A point at {Y_} and {s.V(g, B)}.', [s.tool(g, [[f'{X} is |{A}|.', ['pt', f'p{i - 1}', s.at(g, i - 1), A, str(A), 'o']], [f'Add {d}: |{A}| + {d} = ~{B}~.', ['go', 'a', xx, 0, xx, B, 'g']], [f'Draw the point at [{s.V(g, B)}]. Join it. // The line goes up {d}. // {Y_}: *{s.V(g, B)}*.', ['jn', 'n', [[s.at(g, i - 1), A], [xx, B]], 'b'], ['pt', 'z', xx, B, '', 'b']]], [f'{A} + {d} =', s.V(g, B)], base=s.pts(g, range(i)))], (f'{X} is {A}. / I add {d}.', f'My point is at [{B}].'), s.cv(g, i), q=True, done=done)
        summed(p, f'{A} + {d} =', str(B)); p['tools'] += [dict(k='barmodel', mode='partwhole', whole='?', parts=[A, d], answer=B)] if A else s.hop_(p, g, i)
        K = lg(g, col={i: OR}, chg=(i - 1, i), cap=(i - 1, i), lit=(i,)); p['fig'] = [lg(g, range(i), lit=(i - 1,)), K]; return art(p, lg(g, range(i)), K, str(B), True)
    # ---- the scale
    def scale(s, g, miss=1, done=0):
        while not miss and ('scale', g['st'], g['top']) in s.seen: g = s.g()
        if not miss: s.seen.add(('scale', g['st'], g['top']))
        k, top = g['st'], g['top']; N = list(range(0, top + 1, k)); r = s.r; I = sorted(r.sample(N[2:-1], miss)) if miss else N; t = g['th']; full = ', '.join(map(str, N))
        a, b = N[I[0] // k - 1] if miss else 0, k
        if miss: q = 'What number is missing on the scale?' if miss == 1 else 'What numbers are missing on the scale?'; ans = ' and '.join(map(str, I)); how = [f'Find the jump: 0 to {k} is [[{k}]]', 'Count on: ' + ', '.join(f'{x - k} + {k} = [[{x}]]' for x in I), f'Check the scale: count by {k}s']
        else: q = f'Write the scale. Count by {k}s. Start at 0.'; ans = full; how = [f'Find the jump: each line is [[{k}]] more', f'Count on: [[w|{full}]]', f'Check the scale: every jump is {k}']
        sh = str(I[-1]) if miss else full; hid = [['tx', f'h{x}', 0, x, '?', 'y'] for x in I if x or miss]
        p = P(q, how, ans, [dict(k='countingstick', step=k, ask=[top // k])] if not miss and top // k <= 10 else [], (f'I count by {k}s. / Every jump is the same.', f'The scale {"has" if miss else "is"} [{ans if miss else full}].'), ([f'Count by {k}s out loud.', 'Clap for each line.', 'Write each number by its line.'], ['Draw a line with marks.', f'Jump {k} each time.', 'Write each number.']), q=True, done=done)
        if miss: summed(p, f'{I[-1] - k} + {k} =', str(I[-1])); z = -(-top // k) * k; p['tools'] = [dict(k='numberline', **{'from': 0}, to=z, step=k, jumps=[[I[-1] - k, I[-1], f'+{k}']]), dict(k='barmodel', mode='partwhole', whole='?', parts=[I[-1] - k, k], answer=I[-1])]
        K = lg(g, col={} if miss else None, litY=I if miss else (), scale=not miss, pts=None if miss else []); A = lg(g, blank=I, pts=None if miss else [])
        p['tools'] = p['tools'] if miss else [s.tool(g, [[f'The first line is {{0}}. Each line is |{k}| more.', ['tx', 'c0', 0, 0, '0', 'y']], *[[f'Count on: |{", ".join(map(str, N[j:j + 3]))}|.', *[['tx', f'c{x}', 0, x, str(x), 'o'] for x in N[j:j + 3]]] for j in range(1, len(N), 3)], [f'The scale is [{full}]. // Every jump is {k}. // Count by *{k}s*.']], ['The scale is', full])]
        if miss: p['st'] = lg(g, blank=I, litY=(0, k))
        p['fig'] = [A, K]; return art(p, A, K, sh, True)
    # ---- charts
    def chart(s, kind):
        g = s.g(n=5); t = g['th']; V = g['v']; i = 2; v = V[i]; x = s.X(g, i); m = s.mid(g, v); B = '#111'
        if kind == 'read':
            cd = [('Go up', f'Find {{y:{x}}} at the bottom. Go {{o:up}} to the point.', lg(g, col={i: OR}, lit=(i,), rise=(i,))), ('Go across', f'Go {{r:across}} to the scale.' + (f' It is {m}.' if m else f' Each line is {g["st"]}.'), lg(g, col={i: OR}, lit=(i,), up_=(i,))), ('Write the number', f'{{y:{s.V(g, v)}}}. Write the unit too. {{g:✓}}', eqp([[(x, B)], [(s.V(g, v), OR, 1)]]))]
            return chart('Read a line graph', t.read.format(x=g['xs'][i]), cd, f'Read the scale first. Each line is {g["st"]}, not 1.', f'“{t.fact.format(x=g["xs"][i], y=v)}”')
        if kind == 'when':
            cd = [('Find the number', f'Find {{y:{v}}} on the scale.' + (f' It is {m}.' if m else ''), lg(g, col={}, litY=(v,))), ('Go across', f'Go {{r:across}} until you touch the {{o:point}}.', lg(g, col={i: OR}, litY=(v,), acr=(i,))), ('Go down', f'Go {{o:down}} to {{y:{x}}}. {{g:✓}}', lg(g, col={i: OR}, up_=(i,), lit=(i,)))]
            return chart('Find when', t.when.format(y=v), cd, f'{v} is a number on the side, not at the bottom. Start at the side.', f'“{t.fact.format(x=g["xs"][i], y=v)}”')
        if kind == 'chg':
            a, b = 1, 3; A, C = V[a], V[b]; cd = [('Read the first point', f'{s.X(g, a)} is {{b:{A}}}.', lg(g, col={a: OR}, up_=(a,), cap=(a,), lit=(a,))), ('Read the second point', f'{s.X(g, b)} is {{o:{C}}}.', lg(g, col={b: OR}, up_=(b,), cap=(b,), lit=(b,))), ('Subtract', f'{{o:{C}}} − {{b:{A}}} = {{y:{C - A}}}. {{g:✓}}', eqp([[(C, OR), ('−', B), (A, BL)], [('=', B), (s.V(g, C - A), GR, 1)]]))]
            return chart('Find the change', t.chg.format(a=g['xs'][a], b=g['xs'][b]), cd, f'The answer is not {C}. Find the difference between the 2 points.', f'“{C} − {A} = {C - A}. The change is {C - A} {dict(cm="centimeters", km="kilometers", L="liters").get(t.u, "degrees" if t.u == "°C" else t.u)}.”')
        if kind == 'draw':
            cd = [('Go across, then up', f'Go across to {{y:{x}}}. Go up to {{o:{v}}}. Draw a dot.' , lg(g, [i], join=0, col={i: OR}, up_=(i,), lit=(i,))), ('Plot every point', 'Read the table. Plot the other points the same way.', lg(g, col={}, join=0, table=True)), ('Join the points', 'Use a ruler. Join them in order, from left to right. {g:✓}', lg(g, col={}))]
            return chart('Draw a line graph', f'{x}: {s.V(g, v)}', cd, f'{t.x.split(" (")[0]} goes across. {t.y} goes up.', f'“Across to {x}, then up to {v}.”')
        N = list(range(0, g['top'] + 1, g['st'])); k = g['st']; h = N[2]
        cd = [('Find the jump', f'From {{b:0}} to {{b:{k}}} is {{r:{k}}}. Each line is {{r:{k}}} more.', lg(g, col={}, litY=(0, k), blank=(h,))), ('Count on', f'{{b:{h - k}}} + {{r:{k}}} = {{y:{h}}}', eqp([[(h - k, BL), ('+', B), (k, RE)], [('=', B), (h, B, 1)]])), ('Check the scale', f'Count: {{g:{", ".join(map(str, N))}}}. {{g:✓}}', lg(g, col={}, scale=True))]
        return chart('Write the scale', f'What number is missing: {", ".join("?" if q == h else str(q) for q in N)}', cd, 'Every jump on the scale must be the same.', f'“I count by {k}s.”')
    def type_(s, kind):
        r = s.r; far = lambda g: sorted(r.sample(range(len(g['v'])), 2)); mid = lambda g: r.randrange(1, len(g['v'])); one = lambda f, **k: (lambda g: f(g, mid(g), **k))(s.g()); two = lambda f, **k: (lambda g: f(g, *far(g), **k))(s.g())
        nm = dict(read='Read a line graph', when='Find when', chg='Find the change', draw='Draw a line graph', scale='Write the scale')[kind]
        if kind == 'read': F, O = [one(s.read, done=1), one(s.read)], [one(s.read), one(s.read), s.plot(s.g()), s.plot(s.g())]
        if kind == 'when': F, O = [one(s.when, done=1), one(s.when)], [one(s.when), one(s.when), s.plot(s.g()), s.draw(s.g(n=5))]
        if kind == 'chg': F, O = [two(s.chg, done=1), two(s.chg)], [two(s.chg), two(s.chg), s.dchg(s.g()), s.dchg(s.g())]
        if kind == 'draw': F, O = [s.plot(s.g(), done=1), s.draw(s.g(n=5))], [one(s.read), one(s.when), s.draw(s.g(n=5)), s.draw(s.g())]
        if kind == 'scale': F, O = [s.scale(s.g(), 1, 1), s.scale(s.g(), 0)], [s.scale(s.g(), 1), s.scale(s.g(), 2), s.scale(s.g(), 0), s.scale(s.g(), 0)]
        return dict(name=nm, chart=s.chart(kind), finish=F, own=O)
    def lesson(s, slug, info):
        s.start(slug); h = slug[1]; T = [s.type_(k) for k in s.kinds]; g = s.g(); E = [s.read(g, 2), s.plot(s.g())]
        for t, k in zip(T, s.kinds):          # both problems to finish go with the chart
            if k == 'draw': t['finish'][0] = s.draw(s.g(n=5), 1)
        return dict(grade=h, cls='g' + h, std=info['ccss'].replace(', ', ' · '), title=info['title'], types=ticked(T), exit=E)

LIST = {'g3-draw-line-graphs': G_(('draw', 'scale', 'chg'), (2, 5, 10)), 'g3-interpret-line-graphs': G_(('read', 'when', 'chg'), (2, 5, 10), half=True),
        'g4-draw-line-graphs': G_(('draw', 'scale', 'chg'), (5, 10, 20, 100), half=True, jump=(1, 4)), 'g4-read-and-interpret-line-graphs': G_(('read', 'when', 'chg'), (10, 5, 20, 50), half=True, jump=(1, 4)),
        'g5-line-graphs': G_(('read', 'draw', 'chg'), (4, 5, 10, 20, 100), half=True, jump=(1, 4))}
def lessons(): I = index(); return {k: v.lesson(k, I[k]) for k, v in LIST.items()}
