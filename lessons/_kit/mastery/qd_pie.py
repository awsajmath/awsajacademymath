"""Mastery Practice: pie charts, Grade 5 (2 lessons). 2 charts are read; on 2 the student draws the sectors.
g = dict(title, u (one, many), cats, v (how many), T (the total), d (equal parts of the circle, or 0: marks every 10 degrees)). The first sector starts at the top."""
from fractions import Fraction as F
from qd_base import *
from decimals import summed
from qd_plot import num, eqf
from qd_table import nl

TH = [('Favorite fruit', ['Apple', 'Mango', 'Kiwi', 'Grapes', 'Dates']), ('Favorite color', ['Red', 'Blue', 'Green', 'Pink', 'Yellow']), ('Favorite sport', ['Soccer', 'Tennis', 'Judo', 'Padel', 'Chess']), ('Favorite juice', ['Orange', 'Lemon', 'Mint', 'Grape', 'Carrot']),
      ('How we get to school', ['Bus', 'Car', 'Bike', 'Metro']), ('Favorite subject', ['Math', 'Art', 'Music', 'English']), ('Favorite snack', ['Nuts', 'Dates', 'Yogurt', 'Cheese']), ('Favorite pet', ['Cat', 'Fish', 'Bird', 'Rabbit'])]
CO = [B5, O5, HH, '#E3D7F3', '#FFD6E0']; GY = '#EDEFF2'
low = lambda c: c if c == 'English' else c.lower()
def at(r, a, cx=110, cy=0): return cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a))
def pie(g, show=None, val=None, col=None, lit=(), H=0, W=220, table=None, names=True, tot=True, parts=None, note=True):
    """show = the sectors drawn; val = {i: words in the sector}; col = {i: color} or None for plain; table = rows of numbers over the chart; parts = light lines for d equal parts"""
    n = len(g['cats']); show = range(n) if show is None else show; val = val or {}; o = ''; y = 0; ang = [360 * v / g['T'] for v in g['v']]; st = [sum(ang[:i]) for i in range(n)]
    if table: o, y = tbl2(dict(what=table[0], tn=table[1], cats=g['cats'], vals=table[2]), W=W); y += 4
    if table and tot: t = f'{g["title"]}: {g["T"]} children'; y += 15; o += tx(W / 2, y, t, fit(t, W - 6, 14.5)); y -= 5; tot = False
    else: y += 15; o += tx(W / 2, y, g['title'], 15)
    if tot: y += 17; o += tx(W / 2, y, f'{g["T"]} children', 13.5)
    r = 57; cx, cy = W / 2, y + 27 + r; pt = lambda q, a: at(q, a, cx, cy); d = g['d'] if parts is None else parts
    for i in show:
        a, b = st[i], st[i] + ang[i]; p, q = pt(r, a), pt(r, b); f = (col or {}).get(i, GY) if col is not None else '#fff'
        o += f'<path d="M{cx:.1f} {cy:.1f}L{p[0]:.1f} {p[1]:.1f}A{r} {r} 0 {int(b - a > 180)} 1 {q[0]:.1f} {q[1]:.1f}Z" fill="{f}" stroke="#111" stroke-width="2"/>'
    if d: o += ''.join(ln(cx, cy, *pt(r, 360 * k / d), '#A9B0BA', 1.1, '4 3') for k in range(d) if not any(abs(360 * k / d - z) < .1 for i in show for z in (st[i], (st[i] + ang[i]) % 360)))
    o += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#111" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="2.6" fill="#111"/>'
    if not d: o += ''.join(ln(*pt(r, k * 10), *pt(r + (7 if k % 3 == 0 else 4), k * 10), '#222', 1.4) for k in range(36))
    if not show or min(show) > 0 and n - 1 not in show or 0 not in show and len(show) == 0: o += ln(cx, cy, *pt(r, 0), '#111', 2)
    for i in show:
        m = st[i] + ang[i] / 2; x, yy = pt(r + (13 if not d else 9), m); s = math.sin(math.radians(m)); c = g['cats'][i]; an = 'middle' if abs(s) < .3 else 'start' if s > 0 else 'end'; yy += 5 - (3 if math.cos(math.radians(m)) > .8 else -5 if math.cos(math.radians(m)) < -.8 else 0)
        z = fit(c, ((W - x if an == 'start' else x if an == 'end' else 90) - 3) / 1.1, 13.5); w = wide(c, z); lo = x if an == 'start' else x - w if an == 'end' else x - w / 2
        if names: o += (hl(lo - 3, yy - 12, w + 6, 16) if i in lit else '') + tx(round(x, 1), round(yy, 1), c, z, a=an)
        if i in val:
            x, yy = pt(r * (.62 if ang[i] > 50 else .72), m); t = val[i]; o += num(x, yy, t, 13) if '/' in str(t) else tx(round(x, 1), round(yy + 5, 1), t, 14)
    b = cy + r + 22; t = ('Each mark is 10°.' if not d else f'The circle has {d} equal parts.') if note else ''
    if t: o += tx(W / 2, b + 11, t, 12.5); b += 15
    return svg(round(b + 2), o, W)
def fz(v, T): f = F(v, T); return f'{f.numerator}/{f.denominator}'

class Q_:
    def __init__(s, kinds, ex): s.kinds, s.ex = kinds, ex
    def start(s, slug): s.r = random.Random(slug); s.q = []; s.seen = set()
    def g(s, d=0, ok=lambda g: 1, n=(3, 4), T=None):
        r = s.r; s.q = s.q or r.sample(TH, len(TH)); t, C = s.q.pop()
        for _ in range(90000):
            k = r.choice(n); dd = r.choice(d) if d else 0; To = dd * r.randint(2, 9) if d else r.choice([12, 18, 20, 24, 30, 36, 40, 60, 72]); u = To // dd if d else 1
            cut = sorted(r.sample(range(1, dd if d else To), k - 1)); v = [(b - a) * u for a, b in zip([0] + cut, cut + [dd if d else To])]; A = [360 * x / To for x in v]
            if len(set(v)) < k or min(A) < 30 or max(A) > 200 or not d and (any(a % 10 for a in A) or 360 % To): continue
            g = dict(title=t, cats=r.sample(C, k), v=v, T=To, d=dd, u=u); x = ok(g)
            if not x or (To, tuple(v)) in s.seen: continue
            s.seen.add((To, tuple(v))); g['x'] = x if ok.__code__.co_code != (lambda g: 1).__code__.co_code else r.randrange(k); return g
        raise AssertionError('no pie')
    A = staticmethod(lambda g, i: 360 * g['v'][i] // g['T'])
    def tool(s, g, *ask, u='n', vals=None): t = dict(k='piegraph', cats=g['cats'], vals=vals or g['v'], u=u, ask=list(ask)); t.update({'total': g['T']} if u != 'n' else {}); return t
    def ftool(s, g, i): d = g['d']; K = [v // g['u'] for v in g['v']]; f = f'{K[i]}/{d}'; return dict(k='piegraph', cats=g['cats'], vals=K, u='', ask=['frac', i], fin=dict(say=f'{g["cats"][i]} is {K[i]} of the {d} equal parts: [{f}].', why='Every part is the same size.', echo=f'{K[i]} of {d} equal parts.', eq=[g['cats'][i], f]))
    CV = (['Fold a paper circle into equal parts.', 'Color the parts for each name.', 'Talk about the biggest part.'], ['Put a finger on the sector.', 'Look at how much of the circle it is.', 'Say the fraction.'])
    def tb(s, g, deg=False, hide=()): return [g['title'].split(' ')[-1].capitalize() if 'school' not in g['title'] else 'Trip', 'Angle' if deg else 'Children', ['?' if i in hide else f'{s.A(g, i)}°' if deg else v for i, v in enumerate(g['v'])]]
    def nm(s, g, i): c = low(g['cats'][i]); return c
    # ---- Draw pie charts
    def ang(s, g, draw=False, done=0):
        i = g['x']; T, v = g['T'], g['v'][i]; e = 360 // T; a = s.A(g, i); c = g['cats'][i]
        q = f'Find the angle for {c}. Draw its sector.' if draw else f'Find the angle of the {c} sector.'
        p = P(q, [f'Find 1 child: 360° ÷ {T} = [[{e}°]]', f'Multiply: {v} × {e}° = [[{a}°]]', f'Draw to [[{a}°]]. Write {c}' if draw else f'Check the picture: [[{"less" if a < 90 else "more"}]] than 90°' if a != 90 else 'Check the picture: [[the same as]] 90°'], f'{v} × {e}° = {a}°', [s.tool(g, 'deg', i)], (f'The whole circle is 360°. / 1 child is {e}°.', f'{v} children are [{a}°].'), s.CV, q=True, done=done)
        summed(p, f'{v} × {e}° =', f'{a}°'); p['tools'] += [dict(k='barmodel', mode='equal', total='?', groups=v, each=e)] if v < 7 else []
        g1 = dict(g, cats=[c] + [x for j, x in enumerate(g['cats']) if j != i], v=[v] + [x for j, x in enumerate(g['v']) if j != i])
        if draw: A = pie(g1, [], table=s.tb(g1)); Z = pie(g1, [0], {0: f'{a}°'}, {0: O5}, table=s.tb(g1), lit=(0,)); p['fig'] = [A, Z]
        else: A = pie(g, val=dict(enumerate(g['v'])), note=False); Z = pie(g, val={i: f'{a}°'}, col={i: O5}, lit=(i,), note=False); p['fig'] = [pie(g, val=dict(enumerate(g['v'])), lit=(i,), note=False), Z]
        return art(p, A, Z, str(a), True)
    def dang(s, g, done=0): return s.ang(g, True, done)
    def whole(s, g, done=0):
        T = g['T']; e = 360 // T; L = [s.A(g, i) for i in range(len(g['v']))]; a = ', '.join(f'{c} {x}°' for c, x in zip(g['cats'], L))
        p = P('Draw the pie chart. Use the table.', [f'Find the angles: 1 child is {e}°. [[w|{", ".join(f"{x}°" for x in L)}]]', f'Draw the first angle: {g["cats"][0]}, [[{L[0]}°]]', f'Draw the others: [[{", ".join(f"{x}°" for x in L[1:])}]]'], a + '.', [s.tool(g, 'each', T, 'deg')], (f'1 child is {e}°. / I multiply by each number.', f'The angles are [{", ".join(f"{x}°" for x in L)}].'), s.CV, q=True, done=done)
        A = pie(g, [], table=s.tb(g)); Z = pie(g, None, {i: f'{x}°' for i, x in enumerate(L)}, {i: CO[i] for i in range(len(L))}, table=s.tb(g)); p['fig'] = [A, Z]; return art(p, A, Z, a, True)
    def back(s, g, done=0):
        i = g['x']; T, v = g['T'], g['v'][i]; a = s.A(g, i); e = 360 // T; c = g['cats'][i]
        p = P(f'How many children chose {s.nm(g, i)}?' if 'school' not in g['title'] else f'How many children come by {s.nm(g, i)}?', [f'Find 1 child: 360° ÷ {T} = [[{e}°]]', f'Read the angle: {c} is [[{a}°]]', f'Divide: {a}° ÷ {e}° = [[{v}]]'], f'{a}° ÷ {e}° = {v} children', [s.tool(g, 'val', i, u='', vals=g['v'])], (f'1 child is {e}°. / The {c} sector is {a}°.', f'{a} ÷ {e} = [{v}].'), s.CV, q=True, done=done)
        summed(p, f'{a} ÷ {e} =', str(v)); p['tools'] = [dict(k='barmodel', mode='group', total=a, each=e, groups='?', unit='', answer=v), dict(k='equalgroups', groups=v, each=e, total=a)][:1 if v > 10 or e > 10 else 2]
        va = {j: f'{s.A(g, j)}°' for j in range(len(g['v']))}; A = pie(g, val=va, note=False); Z = pie(g, val={i: v}, col={i: O5}, lit=(i,), note=False); p['fig'] = [pie(g, val=va, lit=(i,), note=False), Z]; return art(p, A, Z, str(v), True)
    def left(s, g, done=0):
        """1 angle is not in the table: find it, draw the last line"""
        n = len(g['v']); i = n - 1; L = [s.A(g, j) for j in range(n)]; R = L[:-1]; q = sum(R); a = L[i]; c = g['cats'][i]
        p = P(f'Find the angle for {c}. Finish the pie chart.', [f'Add: {" + ".join(f"{x}°" for x in R)} = [[{q}°]]', f'360° − {q}° = [[{a}°]]', f'Draw each sector. {c} is [[{a}°]].'], f'360° − {q}° = {a}°', [], (f'All the angles make 360°. / I take away {q}°.', f'{c} is [{a}°].'), s.CV, q=True, done=done)
        summed(p, f'360 − {q} =', str(a)); p['tools'] = [dict(k='barmodel', mode='partwhole', whole=360, parts=[q, '?'], answer=a), dict(k='partwhole', whole=360, parts=[q, '?'], answer=a)]
        T_ = s.tb(g, True, (i,)); I = [0]; A = pie(g, I, table=T_, tot=False); Z = pie(g, None, {j: f'{x}°' for j, x in enumerate(L)}, {j: O5 if j == i else B5 for j in range(n)}, table=T_, tot=False, lit=(i,)); p['fig'] = [A, Z]; return art(p, A, Z, str(a), True)
    # ---- Read and interpret
    def frac(s, g, done=0):
        i = g['x']; d = g['d']; k = g['v'][i] // g['u']; f = f'{k}/{d}'; c = g['cats'][i]; sch = 'school' in g['title']
        p = P(f'What fraction of the children {"come by" if sch else "chose"} {s.nm(g, i)}?', [f'Count all the parts: [[{d}]]', f'Count the sector: {c} has [[{k}]]', f'Write the fraction: [[{f}]]'], f, [s.ftool(g, i), dict(k='fractionbar', den=d, shaded=k)], (f'The circle has {d} equal parts. / {c} has {k} parts.', f'It is [{f}].'), s.CV, q=True, done=done)
        A = pie(g, tot=False); Z = pie(g, None, {i: f}, {i: O5}, lit=(i,), tot=False); p['st'] = pie(g, col={}, tot=False); p['fig'] = [pie(g, lit=(i,), tot=False), Z]; return art(p, A, Z, f, True)
    def first(s, g): i = g['x']; J = [i] + [j for j in range(len(g['v'])) if j != i]; return dict(g, cats=[g['cats'][j] for j in J], v=[g['v'][j] for j in J], x=0)
    def dfrac(s, g, done=0):
        g = s.first(g); d = g['d']; k = g['v'][0] // g['u']; f = f'{k}/{d}'; c = g['cats'][0]; sch = 'school' in g['title']
        p = P(f'{f} of the children {"come by" if sch else "chose"} {s.nm(g, 0)}. Draw the {c} sector.', [f'The bottom number is {d}. The circle has [[{d}]] equal parts', f'The top number is {k}. Color [[{k}]] parts', f'Write {c} on it. It is [[{f}]]'], f'{k} of the {d} parts.', [dict(k='fractionbar', den=d, shaded=k)], (f'The circle has {d} equal parts. / I color {k} of them.', f'I draw [{f}] of the circle.'), s.CV, q=True, done=done)
        p['tools'] = [s.ftool(g, 0)]; A = pie(g, [], tot=False); Z = pie(g, [0], {0: f}, {0: O5}, lit=(0,), tot=False); p['fig'] = [A, Z]; return art(p, A, Z, f, True)
    def of(s, g, done=0):
        i = g['x']; d, T, v = g['d'], g['T'], g['v'][i]; k = v // g['u']; c = g['cats'][i]; sch = 'school' in g['title']; F_ = {j: f'{x // g["u"]}/{d}' for j, x in enumerate(g['v'])}
        p = P(f'How many children {"come by" if sch else "chose"} {s.nm(g, i)}?', [f'Read the fraction: {c} is [[{k}/{d}]]', f'Find 1 part: {T} ÷ {d} = [[{g["u"]}]]', f'Find the sector: {k} × {g["u"]} = [[{v}]]'], f'{k}/{d} of {T} = {v} children', [s.tool(g, 'val', i, u='f', vals=[F_[j] for j in F_])], (f'{c} is {k}/{d}. / 1 part is {T} ÷ {d} = {g["u"]}.', f'{k} × {g["u"]} = [{v}].'), s.CV, q=True, done=done)
        summed(p, f'{k}/{d} of {T} =', str(v)); p['tools'] += [dict(k='barmodel', mode='equal', total='?', groups=k, each=g['u'])] if k > 1 else [dict(k='barmodel', mode='equal', total=T, groups=d, each='?')]
        A = pie(g, val=F_, note=False); Z = pie(g, None, {i: v}, {i: O5}, lit=(i,), note=False); p['st'] = pie(g, val=F_, col={i: O5}, lit=(i,), note=False); p['fig'] = [pie(g, val=F_, lit=(i,), note=False), Z]; return art(p, A, Z, str(v), True)
    def dof(s, g, done=0):
        g = s.first(g); d, T, v, u = g['d'], g['T'], g['v'][0], g['u']; k = v // u; c = g['cats'][0]; sch = 'school' in g['title']
        p = P(f'{v} of the {T} children {"come by" if sch else "chose"} {s.nm(g, 0)}. Draw the {c} sector.', [f'1 part: {T} ÷ {d} = [[{u}]] children', f'{v} ÷ {u} = [[{k}]] parts', f'Color [[{k}/{d}]] of the circle. Write {c} on it'], f'{v} ÷ {u} = {k}. {k} parts, or {k}/{d}', [s.tool(g, 'frac', 0)] if False else [], (f'1 part is {u} children. / {v} is {k} parts.', f'I color [{k}/{d}].'), s.CV, q=True, done=done)
        summed(p, f'{v} ÷ {u} =', str(k)); p['tools'] = [s.ftool(g, 0)]; A = pie(g, []); Z = pie(g, [0], {0: v}, {0: O5}, lit=(0,)); p['fig'] = [A, Z]; return art(p, A, Z, f'{k}/{d}', True)
    def diff(s, g, done=0):
        i, j = g['x']; d, T, u = g['d'], g['T'], g['u']; a, b = g['v'][i], g['v'][j]; A_, B_ = a // u, b // u; sch = 'school' in g['title']
        p = P(f'How many more children {"come by" if sch else "chose"} {s.nm(g, i)} than {s.nm(g, j)}?', [f'Find 1 part: {T} ÷ {d} = [[{u}]]', f'Find the 2 numbers: [[{a}]] and [[{b}]]', f'Subtract: {a} − {b} = [[{a - b}]]'], f'{a} − {b} = {a - b}', [nl(b, a, f'+{a - b}')], (f'1 part is {u} children. / {g["cats"][i]} is {a}. {g["cats"][j]} is {b}.', f'{a} − {b} = [{a - b}].'), s.CV, q=True, done=done)
        summed(p, f'{a} − {b} =', str(a - b)); p['tools'] += [dict(k='barmodel', mode='compare', a=a, b=b)]; A = pie(g); Z = pie(g, None, {i: a, j: b}, {i: B5, j: O5}, lit=(i, j)); p['fig'] = [pie(g, lit=(i, j)), Z]; return art(p, A, Z, str(a - b), True)
    def dwhole(s, g, done=0):
        d, T, u = g['d'], g['T'], g['u']; K = [x // u for x in g['v']]; a = ', '.join(f'{c} {k}' for c, k in zip(g['cats'], K))
        p = P('Draw the pie chart. Use the table.', [f'1 part: {T} ÷ {d} = [[{u}]] children', f'{g["cats"][0]}: {g["v"][0]} ÷ {u} = [[{K[0]}]] part{"s" * (K[0] != 1)}. Do the same for the others', f'Draw the parts: [[w|{a}]]'], f'Parts: {a}.', [], (f'1 part is {u} children. / I divide each number by {u}.', f'The parts are [{a}].'), s.CV, q=True, done=done)
        p['tools'] = [dict(s.tool(g, 'each', d, 'n'), fin=dict(say=f'The parts are [{a}].', why=f'1 part is {u} children.', echo=f'{" + ".join(map(str, K))} = *{d}* parts.', eq=['Parts:', a]))]
        A = pie(g, [], table=s.tb(g)); Z = pie(g, None, {i: k for i, k in enumerate(K)}, {i: CO[i] for i in range(len(K))}, table=s.tb(g)); p['fig'] = [A, Z]; return art(p, A, Z, a, True)
    # ---- what each kind needs
    def pick(s, k):
        r = s.r; D = (8, 6, 5, 10, 12); any_ = lambda g: r.randrange(len(g['v'])) + 1
        if k in ('ang', 'dang'): g = s.g(0, lambda g: all(v < 13 for v in g['v']) and g['T'] < 41 and g['T'] not in (20, 40) or 0); g['x'] = r.choice([i for i, v in enumerate(g['v']) if v > 1]); return g
        if k in ('whole', 'left'): return s.g(0, n=(3,) if k == 'whole' and r.random() < .5 else (3, 4))
        if k == 'back': g = s.g(0, lambda g: 360 // g['T'] in (10, 12, 20, 30, 15, 6, 5) or 0); g['x'] = r.choice([i for i, v in enumerate(g['v']) if v > 1]); return g
        if k in ('frac', 'dfrac', 'of', 'dof'):
            fit_ = lambda g: [i + 1 for i, v in enumerate(g['v']) if v > g['u'] and math.gcd(v // g['u'], g['d']) == 1]
            g = s.g((8, 5, 10, 12), fit_); g['x'] = r.choice(g['x']) - 1; return g
        g = s.g(D[:4]); L = [(i, j) for i in range(len(g['v'])) for j in range(len(g['v'])) if g['v'][i] > g['v'][j]]; g['x'] = r.choice(L); return g
    def do(s, k, done=0): return getattr(s, k)(s.pick(k), done=done)
    def chart(s, k):
        B = '#111'; g = s.pick(k); i = g['x']; T, d, u = g['T'], g['d'], g['u']; V = g['v']; C = g['cats']; sch = 'school' in g['title']; vb = 'come by' if sch else 'chose'; W_ = 'chart'
        if k in ('ang', 'whole'):
            e = 360 // T; i = 0 if k == 'whole' else i; v, c, a = V[i], C[i], s.A(g, i); L = [s.A(g, j) for j in range(len(V))]
            c1 = ('Find 1 child', f'{{b:360°}} ÷ {{o:{T}}} children = {{y:{e}°}} for 1 child.', eqp([[('360°', BL), ('÷', B), (T, OR)], [('=', B), (f'{e}°', B, 1)]])); c2 = ('Multiply', f'{{o:{v}}} children chose {c}: {{o:{v}}} × {{y:{e}°}} = {{r:{a}°}}.'.replace('children chose', 'children for'), eqp([[(v, OR), ('×', B), (f'{e}°', B, 1)], [('=', B), (f'{a}°', RE)]]))
            if k == 'ang': return chart('Find the angle', f'Find the angle of the {c} sector.', [c1, c2, ('Check the picture', f'{{r:{a}°}} is {"more" if a > 90 else "less" if a < 90 else "the same as"} {"than " if a != 90 else ""}a right angle. {{g:✓}}', pie(g, None, {i: f'{a}°'}, {i: O5}, lit=(i,), note=False))], f'{v} children is not {v}°. Multiply by {e}°.', f'“{v} children are {a} degrees.”')
            return chart('Draw a pie chart', ', '.join(f'{x} {y}' for x, y in zip(C, V)) + f' (total {T})', [('Find the angles', f'360° ÷ {T} = {{y:{e}°}}. ' + ', '.join(f'{C[j]} {{{q}:{L[j]}°}}' for j, q in zip(range(len(L)), 'bogr')) + '.', eqp([[(f'{V[j]} × {e}° =', B), (f'{L[j]}°', (BL, OR, GR, RE)[j])] for j in range(len(L))], z=22)), ('Draw the first angle', f'Start at the line at the top. Count {{b:{L[0]}°}}. Draw a line to the center.', pie(g, [0], {0: f'{L[0]}°'}, {0: B5}, tot=False)), ('Draw the others', 'Start each angle where the last one stops. Write the names. {g:✓}', pie(g, None, {j: f'{x}°' for j, x in enumerate(L)}, dict(enumerate(CO)), tot=False))], 'All the angles together must be 360°.', f'“{" + ".join(map(str, L))} = 360.”')
        if k == 'back':
            e = 360 // T; v, c, a = V[i], C[i], s.A(g, i); return chart('From the angle to the number', f'How many children {vb} {s.nm(g, i)}?', [('Find 1 child', f'{{b:360°}} ÷ {{o:{T}}} = {{y:{e}°}} for 1 child.', eqp([[('360°', BL), ('÷', B), (T, OR)], [('=', B), (f'{e}°', B, 1)]])), ('Read the angle', f'The {c} sector is {{r:{a}°}}.', pie(g, None, {i: f'{a}°'}, {i: O5}, lit=(i,), note=False)), ('Divide', f'{{r:{a}°}} ÷ {{y:{e}°}} = {{g:{v}}} children. {{g:✓}}', eqp([[(f'{a}°', RE), ('÷', B), (f'{e}°', B, 1)], [('=', B), (v, GR)]]))], f'{a} is the angle. It is not the number of children.', f'“{a} degrees are {v} children.”')
        if k == 'frac':
            q = V[i] // u; c = C[i]; return chart('Find the fraction', f'What fraction of the children {vb} {s.nm(g, i)}?', [('Count all the parts', f'The circle has {{b:{d}}} equal parts.', pie(g, tot=False, col={}, note=False)), ('Count the sector', f'{c} has {{o:{q}}} part{"s" if q > 1 else ""}.', pie(g, col={i: O5}, lit=(i,), tot=False, note=False)), ('Write the fraction', f'{{o:{q}}} of {{b:{d}}} parts is {{y:{q}/{d}}}. {{g:✓}}', eqf(f'{q}/{d}', '', '', '', top=f'{q} of {d} parts'))], f'The bottom number is all the parts, {d}. It is not {d - q}.', f'“{q} of the {d} parts are {c}.”')
        if k == 'of':
            v, q, c = V[i], V[i] // u, C[i]; return chart('Find the number', f'{T} children voted. How many {vb} {s.nm(g, i)}?', [('Read the fraction', f'The {c} sector is {{o:{q}/{d}}}.', pie(g, None, {i: f'{q}/{d}'}, {i: O5}, lit=(i,), note=False)), ('Find 1 part', f'{{b:{T}}} ÷ {{r:{d}}} = {{y:{u}}}. 1 part is {{y:{u}}} children.', eqp([[(T, BL), ('÷', B), (d, RE)], [('=', B), (u, B, 1)]])), ('Find the sector', f'{{o:{q}}} part{"s" if q > 1 else ""}: {{o:{q}}} × {{y:{u}}} = {{g:{v}}} children. {{g:✓}}', eqp([[(q, OR), ('×', B), (u, B, 1)], [('=', B), (v, GR)]]))], f'{q} is the parts. It is not the children. 1 part is {u} children.', f'“{q}/{d} of {T} is {v}.”')
        i, j = g['x']; a, b = V[i], V[j]; return chart('How many more?', f'How many more children {vb} {s.nm(g, i)} than {s.nm(g, j)}?', [('Find 1 part', f'{{b:{T}}} ÷ {{r:{d}}} parts = {{y:{u}}} children.', eqp([[(T, BL), ('÷', B), (d, RE)], [('=', B), (u, B, 1)]])), ('Find the 2 numbers', f'{C[i]}: {a // u} × {u} = {{b:{a}}}. {C[j]}: {b // u} × {u} = {{o:{b}}}.', pie(g, None, {i: a, j: b}, {i: B5, j: O5}, lit=(i, j), note=False)), ('Subtract', f'{{b:{a}}} − {{o:{b}}} = {{g:{a - b}}}. {{g:✓}}', eqp([[(a, BL), ('−', B), (b, OR)], [('=', B), (a - b, GR)]]))], f'The answer is not {(a - b) // u}. That is the parts, not the children.', f'“{a} is {a - b} more than {b}.”')
    def ends(s, T):
        E = [s.do(s.ex[0], 2), s.do(s.ex[1])]
        for t, (_, _, F_, _) in zip(T, s.kinds):          # both problems to finish are the kind on the chart
            if F_[1] != F_[0]: t['finish'][1] = s.do(F_[0])
        ticked(T); return E
    def lesson(s, slug, info):
        s.start(slug); T = [dict(name=nm, chart=s.chart(ch), finish=[s.do(F_[0], 1), s.do(F_[1])], own=[s.do(k) for k in O]) for nm, ch, F_, O in s.kinds]
        return dict(grade='5', cls='g5', std=info['ccss'].replace(', ', ' · '), title=info['title'], types=T, exit=s.ends(T))
LIST = {'g5-draw-pie-charts': Q_([('Find the angle', 'ang', ('ang', 'dang'), ('ang', 'ang', 'dang', 'dang')), ('Draw a pie chart', 'whole', ('whole', 'whole'), ('ang', 'back', 'whole', 'whole')), ('From the angle to the number', 'back', ('back', 'left'), ('back', 'back', 'left', 'left'))], ('ang', 'whole')),
        'g5-read-and-interpret-pie-charts': Q_([('Find the fraction', 'frac', ('frac', 'dfrac'), ('frac', 'frac', 'dfrac', 'dfrac')), ('Find the number', 'of', ('of', 'dof'), ('of', 'of', 'dof', 'dof')), ('How many more?', 'diff', ('diff', 'dwhole'), ('diff', 'diff', 'dwhole', 'dwhole'))], ('of', 'dfrac'))}
def lessons(): I = index(); return {k: v.lesson(k, I[k]) for k, v in LIST.items()}
