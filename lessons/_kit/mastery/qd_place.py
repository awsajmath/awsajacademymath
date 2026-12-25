"""Mastery Practice: place value charts, Grades 1, 3 and 4 (tens and ones; tenths; hundredths; thousandths; 4 lessons). 2 charts are read; on 2 the
student draws the rods, the cubes or the counters. A number is n = its digits (12 -> 1.2 when k = 1 decimal place)."""
from qd_base import *
from decimals import summed

NM = {1: ('ten', 'tens', 'T'), 0: ('one', 'ones', 'O'), -1: ('tenth', 'tenths', 't'), -2: ('hundredth', 'hundredths', 'h'), -3: ('thousandth', 'thousandths', 'th')}
CP = {1: (B5, BL), 0: (O5, OR), -1: (HH, GR), -2: ('#E3D7F3', '#6B3FA0'), -3: ('#FFD6E0', '#A8325A')}
def ink(q, t):
    """words in the color their column has in the picture"""
    return {1: '{b:%s}', 0: '{o:%s}', -1: '{g:%s}'}.get(q, f'<span style="color:{CP[q][1]};font-weight:700">%s</span>') % t
class Z_:
    def __init__(s, grade, ps, k, lo, hi): s.grade, s.ps, s.k, s.lo, s.hi = grade, ps, k, lo, hi; s.base = grade == 1
    def start(s, slug): s.r = random.Random(slug); s.seen = set(); s.zero = 0
    def T(s, n): return str(n) if not s.k else f'{n / 10 ** s.k:.{s.k}f}'
    def D(s, n): return [int(c) for c in str(n).zfill(len(s.ps))]
    def V(s, d, p): """the value of the digit d in the place p"""; return str(d * 10 ** p) if p >= 0 else f'{d * 10 ** p:.{-p}f}'
    def W(s, d, p): return f'{d} {NM[p][0 if d == 1 else 1]}'
    def words(s, n): return words2([s.W(d, p) for d, p in zip(s.D(n), s.ps)])
    def alt(s, I): s.zero += 1; return I[s.zero % len(I)]
    def new(s, ok=lambda D: True, zero=False):
        for _ in range(9999):
            n = s.r.randint(s.lo, s.hi); D = s.D(n)
            if n in s.seen or D[-1] == 0 or (0 in D[1:]) != bool(zero) or len(set(D)) < len(D) or not ok(D) or D[0] == 0 and s.r.random() < .6: continue
            s.seen.add(n); return n
        raise AssertionError('no number')
    def pic(s, n, hide=(), digits=False, both=False, lit=(), hot=None, add=(), H=0, blank=False):
        """the chart. hide = places left empty; digits = numbers in place of counters; both = counters with the digits under them; add = {place: how many more, dashed or colored}"""
        D = s.D(n); m = len(s.ps); W = 220; ws = [(W - 4) / m] * m if m < 4 else [44, 47, 58, 67]; h = 100 if not digits else 60; o = ''; add = dict(add or {}); y1 = 26
        for i, p in enumerate(s.ps):
            w = ws[i]; x = 2 + sum(ws[:i]); nm = NM[p][1].capitalize(); d = D[i]; c = CP[p][0] if hot is not None and (p in hot or not hot) else '#fff'
            o += bx(x, 2, w, 24, YE if p in lit else '#EEF2F7', '#222', 1.6) + tx(round(x + w / 2, 1), 19, nm, fit(nm, (w - 10) / 1.12, 15)) + bx(x, y1, w, h, '#fff', '#222', 1.8)
            if digits:
                if p not in hide: o += tx(round(x + w / 2, 1), y1 + 44, d, 38, CP[p][1] if hot is not None and p in hot else '#111')
            elif p not in hide:
                q = d + add.get(p, 0)
                for j in range(q):
                    new = j >= d; f = (CP[p][0] if new and hot is not None else c)
                    if s.base and p == 1: gx = x + 12 + j * (w - 20) / 9; o += bx(gx, y1 + 12, 7.5, 76, f, '#222', 1.4) + ''.join(ln(gx, y1 + 12 + 7.6 * u, gx + 7.5, y1 + 12 + 7.6 * u, '#222', .8) for u in range(1, 10))
                    elif s.base: o += bx(x + w / 2 - 27 + (j % 3) * 20, y1 + 16 + (j // 3) * 24, 13, 13, f, '#222', 1.6)
                    else: r = min(8.6, min(ws) / 7.6); o += f'<circle cx="{x + w / 2 + (j % 3 - 1) * r * 2.35:.1f}" cy="{y1 + 20 + (j // 3) * 28}" r="{r:.1f}" fill="{f}" stroke="#222" stroke-width="1.7"/>'
            if both: o += bx(x, y1 + h, w, 32, '#fff', '#222', 1.8) + tx(round(x + w / 2, 1), y1 + h + 25, d + add.get(p, 0), 25, CP[p][1])
        yb = y1 + h + (32 if both else 0)
        if s.k: X = 2 + sum(ws[:s.ps.index(0) + 1]); o += f'<circle cx="{X:.1f}" cy="{yb - (11 if both or digits else 9)}" r="4.6" fill="#111"/>'
        return svg(yb + 4, o, W)
    # ---- tools and the words
    def tool(s, n, show='hidden'): return dict(k='pvchart', cols=[NM[p][2] for p in s.ps], n=s.T(n), show=show)
    def line(s, n):
        if s.k == 0: return [dict(k='base10', n=n)]
        if s.k == 1: return [dict(k='numberline', **{'from': n // 10}, to=n // 10 + 1, step=.1, marks=[float(s.T(n))])]
        return [dict(k='partwhole', whole='?', parts=[s.V(d, p) for d, p in zip(s.D(n), s.ps) if d], answer=s.T(n))]
    it = property(lambda s: 'rods and cubes' if s.base else 'counters')
    def cv(s): return (['Get rods and cubes.' if s.base else 'Get counters and a place value chart.', 'Put them in the columns.', 'Say how many are in each column.'], ['Point to the first column.', 'Count what is in it.', 'Do the same for every column.'])
    def cnt(s, n, w='{}'): return [f'{NM[p][1].capitalize()}: [[{d}]]' for d, p in zip(s.D(n), s.ps)]
    def look(s, n):
        D = s.D(n); return [f'Count each column: [[w|{s.words(n) if len(D) < 4 else ", ".join(map(str, D))}]]', f'Write the digits: [[w|{", ".join(map(str, D))}]]']
    def lines(s, n): L = s.cnt(n); return L if len(L) < 4 else [f'{L[0]}. {L[1]}', f'{L[2]}. {L[3]}']
    # ---- type 1: the chart and the number
    def read(s, n, done=0):
        t = s.T(n); p = P('Find the number the chart shows.', s.look(n) + [f'Read the number: [[{t}]]'], t, [s.tool(n)] , (f'I count each column. / There are {s.words(n)}.', f'The number is [{t}].'), s.cv(), q=True, done=done)
        summed(p, ' + '.join(s.V(d, q) for d, q in zip(s.D(n), s.ps) if d) + ' =', t); p['tools'] += s.line(n)
        A = s.pic(n); Z = s.pic(n, both=True, hot=()); p['st'] = s.pic(n, hot=()); p['fig'] = [A, Z]; return art(p, A, Z, t, True)
    def draw(s, n, done=0):
        t = s.T(n); D = s.D(n); what = [f'Draw [[{d}]] ' + (('rod' if q else 'cube') if s.base else 'counter') + ('' if d == 1 else 's') + f' in {NM[q][1].capitalize()}' for d, q in zip(D, s.ps)]
        how = what if len(what) < 4 else [f'{"Ones"}: [[{D[0]}]]. Tenths: [[{D[1]}]]', f'Hundredths: [[{D[2]}]]', f'Thousandths: [[{D[3]}]]']
        p = P(f'Draw {s.it} to show {t}.', how + [(f'Check: {s.words(n)} is [[{t}]]' if len(what) < 3 else f'Check: the chart shows [[{t}]]')], s.words(n)[0].upper() + s.words(n)[1:] + '.', [s.tool(n)], (f'I read {t}. / It has {s.words(n)}.', f'My chart shows [{t}].'), s.cv(), q=True, done=done)
        summed(p, ' + '.join(s.V(d, q) for d, q in zip(D, s.ps) if d) + ' =', t); p['tools'] += s.line(n)
        A = s.pic(n, hide=s.ps); Z = s.pic(n, both=True, hot=()); p['fig'] = [A, Z]; return art(p, A, Z, t, True)
    # ---- type 2: what a digit is worth
    def worth(s, n, done=0, i=None):
        D = s.D(n); I = [j for j, d in enumerate(D) if d > 1]; i = s.alt(I) if i is None else i; q, d = s.ps[i], D[i]; v = s.V(d, q); c = NM[q][1].capitalize()
        p = P(f'Find the value of the {d} in {s.T(n)}.', [f'Find the digit: look for the {d}', f'Read the name: it is [[{s.W(d, q)}]]', f'Write the value: [[{v}]]'], v, [s.tool(n, 'digits')], (f'The {d} is in {c}. / It means {s.W(d, q)}.', f'It is worth [{v}].'), s.cv(), q=True, done=done)
        e = str(10 ** q) if q >= 0 else f'{10 ** q:.{-q}f}'; summed(p, f'{d} × {e} =', v); p['tools'] += [dict(k='countingstick', step=float(e) if q < 0 else int(e), ask=[d])] if d > 1 else []
        A = s.pic(n, digits=True); Z = s.pic(n, digits=True, hot=(q,), lit=(q,)); p['st'] = s.pic(n, digits=True, hot=(q,)); p['fig'] = [A, Z]; return art(p, A, Z, v, True)
    def fill(s, n, i=None, done=0):
        D = s.D(n); I = [j for j, d in enumerate(D) if d > 1]; i = s.alt(I) if i is None else i; q, d = s.ps[i], D[i]; t = s.T(n); c = NM[q][1].capitalize(); o = (('rod' if q else 'cube') if s.base else 'counter') + ('' if d == 1 else 's')
        p = P(f'The number is {t}. 1 column is empty. Draw the {s.it if not s.base else o} that are missing.', [f'{c} is empty', f'{t} has [[{d}]] in the {c} place', f'Draw [[{d}]] {o} in {c}'], f'{d} {o} in {c}.', [], (f'I read {t}. / The {c} column is empty.', f'I draw [{d}] {o}.'), s.cv(), q=True, done=done)
        v = s.V(d, q); rest = [s.V(x, y) for x, y in zip(D, s.ps) if x and y != q]; 
        p['tools'] = [dict(k='countingstick', step=1, ask=[d]), dict(k='tally', cats=[c], counts=[d], head='Place')]
        A = s.pic(n, hide=(q,)); Z = s.pic(n, both=True, hot=(q,), lit=(q,)); p['fig'] = [s.pic(n, hide=(q,), lit=(q,)), Z]; return art(p, A, Z, str(d), True)
    # ---- type 3: split a number, and add more
    def split(s, n, done=0):
        D = s.D(n); V = [s.V(d, q) for d, q in zip(D, s.ps)]; I = [j for j, d in enumerate(D) if d]; i = s.r.choice(I[1:] if len(I) > 2 or s.r.random() < .5 else I); t = s.T(n); v = V[i]; q = s.ps[i]; L = [('___' if j == i else V[j]) for j in I]; R = [V[j] for j in I if j != i]
        p = P(f'{t} = {" + ".join(L)}', [f'Read the chart: {s.words(n) if len(D) < 4 else ", ".join(map(str, D))}', f'Write each part: [[w|{", ".join(V[j] for j in I)}]]', f'Find what is missing: [[{v}]]'], v, [], (f'{t} has {s.words(n)}. / The {NM[q][1]} are missing.', f'{s.W(D[i], q)} is [{v}].'), s.cv(), done=done)
        p['tools'] = [dict(k='partwhole', whole=t, parts=['?' if j == i else V[j] for j in I], answer=v), s.tool(n)][:2]
        A = s.pic(n, digits=True); Z = s.pic(n, digits=True, hot=(q,), lit=(q,)); p['st'] = s.pic(n, digits=True, hot=s.ps); p['fig'] = [A, Z]; return art(p, A, Z, v, True)
    def more(s, n, done=0):
        D = s.D(n); r = s.r; I = [j for j, d in enumerate(D) if 0 < d < 7]; i = s.alt([j for j in I if j or not s.k] or I); q = s.ps[i]; a = r.randint(1, min(3, 9 - D[i])); m = n + a * 10 ** (len(s.ps) - 1 - i); t, u = s.T(n), s.T(m); v = s.V(a, q); w = s.W(a, q).split(' ')[1]
        p = P(f'Draw {a} more {w}. Find the new number.', [f'The chart shows [[{t}]]', f'{NM[q][1].capitalize()}: {D[i]} + {a} = [[{D[i] + a}]]', f'Now it is [[{u}]]'], u, [], (f'The chart shows {t}. / I draw {a} more {w}.', f'Now it is [{u}].'), s.cv(), q=True, done=done)
        summed(p, f'{t} + {v} =', u); p['tools'] = [dict(k='partwhole', whole='?', parts=[t, v], answer=u), s.tool(m)] if s.k else [dict(k='base10', n=m), dict(k='partwhole', whole='?', parts=[t, v], answer=u)]
        A = s.pic(n); Z = s.pic(n, both=True, hot=(9,), add={q: a}, lit=(q,)); p['fig'] = [s.pic(n, lit=(q,)), Z]; return art(p, A, Z, u, True)
    # ---- charts
    def chart(s, k):
        B = '#111'; n = s.new(lambda D: all(1 < d < 7 for d in D[1:]) and 1 < D[0] < 5) if k != 'worth' else s.new(lambda D: D[0] > 0); D = s.D(n); t = s.T(n); co = 'bogrp'; W = [ink(q, s.W(d, q)) for d, q in zip(D, s.ps)]; big = lambda *R: eqp(R, 130, 30); C = lambda q: CP[q][1]
        sm = [(s.V(d, q), C(q)) for d, q in zip(D, s.ps)]; row = [x for z in sm for x in (('+', B), z)][1:]
        if k == 'read':
            return chart('Read the chart', 'Find the number the chart shows.', [('Count each column', f'Count: {", ".join(W)}.', s.pic(n, hot=())), ('Write the digits', 'Write 1 digit under each column.' + (' The point is after the ones.' if s.k else ''), s.pic(n, both=True, hot=())), ('Read the number', f'The number is {{y:{t}}}. {{g:✓}}', big([(t, B, 1)]))], 'An empty column gets a 0.' if s.k > 1 else f'Look at the names of the columns. {D[0]} is in the {NM[s.ps[0]][1].capitalize()} column.', f'“There are {s.words(n)}. The number is {t}.”')
        if k == 'worth':
            i = 0 if s.base else 1; q, d = s.ps[i], D[i]; v = s.V(d, q); c = NM[q][1].capitalize(); return chart('What is the digit worth?', f'Find the value of the {d} in {t}.', [('Find the digit', f'Find {ink(q, d)} in the chart.', s.pic(n, digits=True, hot=(q,))), ('Read the name', f'It is in the {{y:{c}}} column. It means {ink(q, s.W(d, q))}.', s.pic(n, digits=True, hot=(q,), lit=(q,))), ('Write the value', f'{ink(q, s.W(d, q))} is {{y:{v}}}. {{g:✓}}', big([(s.W(d, q), C(q))], [('=', B), (v, B, 1)]))], f'The {d} is not worth {d}. Look at its column.', f'“The {d} is worth {v}.”')
        i = len(D) - 1; v = s.V(D[i], s.ps[i]); c = NM[s.ps[i]][1]
        return chart('Split the number', f'{t} = ' + ' + '.join(['?' if j == i else s.V(D[j], s.ps[j]) for j in range(len(D))]), [('Read the chart', f'{t} is {" and ".join(W) if len(W) < 3 else ", ".join(W)}.', s.pic(n, digits=True, hot=s.ps)), ('Write each part', ', '.join(f'{w} is {ink(q, x[0])}' for w, q, x in zip(W, s.ps, sm)) + '.', eqp([[(s.W(d, q), C(q)), ('=', B), (s.V(d, q), C(q))] for d, q in zip(D, s.ps)], 130, 21 if len(D) < 4 else 16)), ('Find what is missing', f'The {c} are missing. Write {{y:{v}}}. {{g:✓}}', big([(t, B), ('=', B)], row[:-1] + [(v, C(s.ps[i]), 1)]))], f'The missing part is not {D[i]}. It is {D[i]} {c}: {v}.' if s.ps[i] else f'Do not write {D[0]} for the tens. {D[0]} tens is {s.V(D[0], 1)}.', f'“{t} is {" and ".join(x[0] for x in sm)}.”')
    def lesson(s, slug, info):
        s.start(slug); z = s.k > 1; N = s.new; ok = lambda D: all(d < 7 for d in D) and D[-1]; two = lambda D: all(d != 1 for d in D)
        T = [dict(name='Read the chart', chart=s.chart('read'), finish=[s.read(N(), 1), s.draw(N())], own=[s.read(N()), s.read(N(zero=z)), s.draw(N()), s.draw(N(zero=z))]),
             dict(name='What is the digit worth?', chart=s.chart('worth'), finish=[s.worth(N(two), 1), s.fill(N(two))], own=[s.worth(N(two)), s.worth(N(two, zero=z)), s.fill(N(two)), s.fill(N(two))]),
             dict(name='Split the number', chart=s.chart('split'), finish=[s.split(N(), 1), s.more(N(ok))], own=[s.split(N()), s.split(N()), s.more(N(ok)), s.more(N(ok))])]
        E = [s.read(N(), 2), s.draw(N())]
        for t, f in zip(T, (s.read, s.worth, s.split)): t['finish'][1] = f(N(two))          # both problems to finish are the kind on the chart
        return dict(grade=str(s.grade), cls=f'g{s.grade}', std=info['ccss'].replace(', ', ' · '), title=info['title'], types=ticked(T), exit=E)
LIST = {'g1-use-a-place-value-chart': Z_(1, (1, 0), 0, 21, 99), 'g3-tenths-on-a-place-value-chart': Z_(3, (0, -1), 1, 3, 99), 'g3-hundredths-on-a-place-value-chart': Z_(3, (0, -1, -2), 2, 104, 989), 'g4-thousandths-on-a-place-value-chart': Z_(4, (0, -1, -2, -3), 3, 103, 7899)}
def lessons(): I = index(); return {k: v.lesson(k, I[k]) for k, v in LIST.items()}
