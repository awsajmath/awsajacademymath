"""Mastery Practice: double bar graphs, two-way tables, ratio tables, measurement tables and thermometers (5 lessons, Grades 1, 2 and 5).
2 pictures are read; on 2 the student draws the bar, the beads, the ribbon, the red line or fills the table."""
from qd_base import *
from decimals import summed
hundred = lambda v: -(-v // 10) * 10
def nl(a, b, w): z = 10 if max(a, b) <= 10 else 20 if max(a, b) <= 20 else hundred(max(a, b)); return dict(k='numberline', **{'from': 0}, to=z, step=1 if z < 21 else 10, jumps=[[a, b, w]])
class Base:
    grade = 5
    def start(s, slug): s.r = random.Random(slug); s.seen = set(); s.q = {};
    def nx(s, k, L):
        """the next one of a list, each used once before one comes again"""
        if not s.q.get(k): s.q[k] = s.r.sample(L, len(L))
        return s.q[k].pop()
    def once(s, f, ok=lambda x: 1):
        for _ in range(20000):
            x = f()
            if x and str(x) not in s.seen and ok(x): s.seen.add(str(x)); return x
        raise AssertionError('nothing new')
    def do(s, k, done=0): f, *a = k.split('/'); return getattr(s, f)(*a, done=done)
    FRONT = {}          # chart: its 2 problems to finish, when they are not the kind of the first one
    def ends(s, T):
        E = [s.do(s.X[0], 2), s.do(s.X[1])]
        for t, (_, ch, F_, _) in zip(T, s.K):          # both problems to finish are the kind on the chart
            for i, k in enumerate(s.FRONT.get(ch, (F_[0], F_[0]))):
                if F_[i] != k: t['finish'][i] = s.do(k, 1 - i)
        ticked(T); return E
    def lesson(s, slug, info):
        s.start(slug); T = [dict(name=nm, chart=s.chart(ch), finish=[s.do(F_[0], 1), s.do(F_[1])], own=[s.do(k) for k in O]) for nm, ch, F_, O in s.K]
        return dict(grade=str(s.grade), cls=f'g{s.grade}', std=info['ccss'].replace(', ', ' · '), title=info['title'], types=T, exit=s.ends(T))

# ------------------------------------------------------------------ double bar graphs
class Dual(Base):
    K = [('Read a double bar graph', 'read', ('read', 'one'), ('read', 'read', 'one', 'one')), ('Find the difference', 'diff', ('diff', 'dmore'), ('diff', 'diff', 'dmore', 'dmore')), ('Find how many in all', 'both', ('both', 'dboth'), ('both', 'both', 'dboth', 'dboth'))]; X = ('diff', 'one')
    TH = [('Favorite color', 'Color', ['Red', 'Blue', 'Green', 'Pink']), ('Favorite sport', 'Sport', ['Soccer', 'Tennis', 'Judo', 'Padel']), ('Favorite fruit', 'Fruit', ['Apple', 'Mango', 'Kiwi', 'Dates']), ('Favorite pet', 'Pet', ['Cat', 'Fish', 'Bird', 'Rabbit']), ('Favorite snack', 'Snack', ['Nuts', 'Dates', 'Fruit', 'Yogurt'])]
    GR_ = [('Class A', 'Class B'), ('Girls', 'Boys'), ('Grade 4', 'Grade 5')]; C1 = ('#fff', '#AEB5BF'); C2 = (B5, O5)
    def g(s):
        t, w, C = s.nx('t', s.TH); N = s.nx('n', s.GR_); st = s.nx('s', [2, 2, 5, 10]); r = s.r
        def f(): h = st // 2 if st != 5 else 5; a, b = [[r.randint(2, 7 * st // h) * h for _ in range(3)] for _ in range(2)]; return (a, b) if len(set(a)) == 3 and len(set(b)) == 3 and all(x != y for x, y in zip(a, b)) and max(a + b) >= 5 * st else 0
        a, b = s.once(f); return dict(title=t, what=w, n='Number of children', tn='Children', u=('child', 'children'), cats=r.sample(C, 3), vals=a, v2=b, N=N, step=st, top=(-(-max(a + b) // st)) * st)
    def pic(s, g, col=False, hide=None, lab=(), lit=()): b = [None if hide == i else v for i, v in enumerate(g['v2'])]; return bars(g, two=(b, g['N'], s.C2 if col else s.C1), lab=lab, guide=lab, lit=lit, H=214)
    def tool(s, g): return dict(k='barchart', cats=g['cats'], vals=g['vals'], vals2=g['v2'], series=list(g['N']), step=g['step'], max=g['top'], title=g['title'], axis='children')
    CV = (['Make a tower of cubes for each bar.', 'Use 2 colors, 1 for each group.', 'Put the 2 towers side by side.'], ['Look at the key.', 'Put a finger on the top of the bar.', 'Go across to the scale.'])
    def w(s, g, k): n = g['N'][k]; return n.lower() if n in ('Girls', 'Boys') else f'{n} children'
    def V(s, g, i, k): return (g['vals'], g['v2'])[k][i]
    def rd(s, g, i, k): v = s.V(g, i, k); q = g['step']; return f'{g["N"][k]}: ' + (f'halfway between {v - v % q} and {v - v % q + q}: ' if v % q else '') + f'[[{v}]]'
    def fin(s, p, g, i, lab, short, hide=False): A = s.pic(g, hide=i if hide else None); Z = s.pic(g, True, lab=lab, lit=(i,)); p['st'] = s.pic(g, True, hide=i if hide else None); p['fig'] = [s.pic(g, hide=i if hide else None, lit=(i,)), Z]; return art(p, A, Z, short, True)
    def read(s, done=0):
        g = s.g(); i, k = s.r.randrange(3), s.r.randrange(2); c = g['cats'][i]; v = s.V(g, i, k); N = g['N'][k]
        p = P(f'How many {s.w(g, k)} chose {c.lower()}?', [f'Read the key: we need {N}', f'Find the bar: {c}, {N}', 'Go across: ' + s.rd(g, i, k).split(': ', 1)[1]], f'{v} children', [s.tool(g), nl(0, v, f'+{v}') if v <= 20 else dict(k='numberline', **{'from': 0}, to=g['top'], step=g['step'], marks=[v])], (f'The key shows the {N} bar. / I go across to the scale.', f'It is [{v}].'), s.CV, q=True, done=done)
        return s.fin(p, g, i, ((i, k),), str(v))
    def one(s, done=0):
        g = s.g(); i = s.r.randrange(3); c = g['cats'][i]; v = g['v2'][i]; N = g['N'][1]; q = g['step']
        p = P(f'{v} {s.w(g, 1)} chose {c.lower()}. Draw the {N} bar for {c}.', [f'Find {v} on the scale' + (f'. It is halfway between {v - v % q} and [[{v - v % q + q}]]' if v % q else f'. Each line is [[{q}]]'), f'Draw the {N} bar up to [[{v}]]'], f'{N}, {c}: a bar up to {v}.', [nl(0, v, f'+{v}'), dict(k='tally', cats=[c], counts=[v], head=g['what'])][:2 if v < 21 else 1], (f'I find {v} on the scale. / I draw the bar next to {g["N"][0]}.', f'My bar stops at [{v}].'), s.CV, q=True, done=done)
        return s.fin(p, g, i, ((i, 1),), str(v), True)
    def diff(s, done=0):
        g = s.g(); i = s.r.randrange(3); c = g['cats'][i]; a, b = g['vals'][i], g['v2'][i]; k = 0 if a > b else 1; h, l = max(a, b), min(a, b); d = h - l
        p = P(f'How many more {s.w(g, k)} than {s.w(g, 1 - k)} chose {c.lower()}?', [f'Read the key: {g["N"][0]}, {g["N"][1]}', f'Read the 2 bars: [[{a} and {b}]]', f'Subtract: {h} − {l} = [[{d}]]'], f'{h} − {l} = {d}', [s.tool(g), dict(k='barmodel', mode='compare', a=h, b=l)], (f'{g["N"][k]} has {h}. / {g["N"][1 - k]} has {l}.', f'{h} − {l} = [{d}].'), s.CV, q=True, done=done)
        summed(p, f'{h} − {l} =', str(d)); return s.fin(p, g, i, ((i, 0), (i, 1)), str(d))
    def dmore(s, done=0):
        g = s.g(); i = s.r.randrange(3); c = g['cats'][i]; a, b = g['vals'][i], g['v2'][i]; d = abs(a - b); up_ = b > a; sg = '+' if up_ else '−'; N = g['N'][1]
        p = P(f'{d} {"more" if up_ else "fewer"} {s.w(g, 1)} than {s.w(g, 0)} chose {c.lower()}. Draw the {N} bar for {c}.', [s.rd(g, i, 0), f'{a} {sg} {d} = [[{b}]]', f'Draw the {N} bar. Stop at [[{b}]]'], f'{a} {sg} {d} = {b}. A bar up to {b}.', [nl(a, b, f'{sg}{d}'), dict(k='partwhole', whole='?', parts=[a, d], answer=b) if up_ else dict(k='partwhole', whole=a, parts=[d, '?'], answer=b)], (f'{g["N"][0]} has {a}. / I {"add" if up_ else "subtract"} {d}.', f'My bar stops at [{b}].'), s.CV, q=True, done=done)
        summed(p, f'{a} {sg} {d} =', str(b)); return s.fin(p, g, i, ((i, 0), (i, 1)), str(b), True)
    def both(s, done=0):
        g = s.g(); i = s.r.randrange(3); c = g['cats'][i]; a, b = g['vals'][i], g['v2'][i]; T = a + b
        p = P(f'How many children chose {c.lower()} in all?', [f'Read the key: {g["N"][0]}, {g["N"][1]}', f'Read the 2 bars: [[{a} and {b}]]', f'Add: {a} + {b} = [[{T}]]'], f'{a} + {b} = {T}', [dict(k='barmodel', mode='partwhole', whole='?', parts=[a, b], answer=T), dict(k='partwhole', whole='?', parts=[a, b], answer=T)], (f'{g["N"][0]} has {a}. / {g["N"][1]} has {b}.', f'{a} + {b} = [{T}].'), s.CV, q=True, done=done)
        summed(p, f'{a} + {b} =', str(T)); return s.fin(p, g, i, ((i, 0), (i, 1)), str(T))
    def dboth(s, done=0):
        g = s.g(); i = s.r.randrange(3); c = g['cats'][i]; a, b = g['vals'][i], g['v2'][i]; T = a + b; N = g['N'][1]
        p = P(f'{T} children chose {c.lower()} in all. Draw the {N} bar for {c}.', [s.rd(g, i, 0), f'{T} − {a} = [[{b}]]', f'Draw the {N} bar. Stop at [[{b}]]'], f'{T} − {a} = {b}. A bar up to {b}.', [dict(k='barmodel', mode='partwhole', whole=T, parts=[a, '?'], answer=b), dict(k='partwhole', whole=T, parts=[a, '?'], answer=b)], (f'{g["N"][0]} has {a}. / {T} − {a} = {b}.', f'My bar stops at [{b}].'), s.CV, q=True, done=done)
        summed(p, f'{T} − {a} =', str(b)); return s.fin(p, g, i, ((i, 0), (i, 1)), str(b), True)
    def chart(s, k):
        g = s.g(); i = 1; c = g['cats'][i]; a, b = g['vals'][i], g['v2'][i]; h, l = max(a, b), min(a, b); K = 0 if a > b else 1; N = g['N']; B = '#111'; ca = ('b', 'o'); CC = (BL, OR)
        c1 = ('Read the key', f'{{b:Blue}} is {{b:{N[0]}}}. {{o:Orange}} is {{o:{N[1]}}}.', s.pic(g, True)); c2 = ('Read the 2 bars', f'{c}: {{b:{a}}} and {{o:{b}}}. Each line is {g["step"]}.', s.pic(g, True, lab=((i, 0), (i, 1)), lit=(i,)))
        if k == 'read': return chart('Read a double bar graph', f'How many {s.w(g, 1)} chose {c.lower()}?', [c1, ('Find the bar', f'Find {{y:{c}}}. Look at the {{o:{N[1]}}} bar.', s.pic(g, True, lit=(i,))), ('Go across', f'Go from the top of the bar to the scale: {{o:{b}}}. {{g:✓}}', s.pic(g, True, lab=((i, 1),), lit=(i,)))], f'Do not read the {N[0]} bar. That is {a}.', f'“{b} {s.w(g, 1)} chose {c.lower()}.”')
        if k == 'diff': return chart('Find the difference', f'How many more {s.w(g, K)} than {s.w(g, 1 - K)} chose {c.lower()}?', [c1, c2, ('Subtract', f'{{{ca[K]}:{h}}} − {{{ca[1 - K]}:{l}}} = {{y:{h - l}}}. {{g:✓}}', eqp([[(h, CC[K]), ('−', B), (l, CC[1 - K])], [('=', B), (h - l, B, 1)]], 150))], f'The answer is not {h}. Find the difference between the 2 bars.', f'“{h} is {h - l} more than {l}.”')
        return chart('Find how many in all', f'How many children chose {c.lower()} in all?', [c1, c2, ('Add', f'{{b:{a}}} + {{o:{b}}} = {{y:{a + b}}}. {{g:✓}}', eqp([[(a, BL), ('+', B), (b, OR)], [('=', B), (a + b, B, 1)]], 150))], 'Read both bars. Do not stop after 1 bar.', f'“{a} and {b} is {a + b}.”')

# ------------------------------------------------------------------ two-way tables
class Two(Base):
    grade = 2
    K = [('Read a two-way table', 'read', ('read', 'write'), ('read', 'read', 'write', 'write')), ('Find the total', 'total', ('total', 'totals'), ('total', 'total', 'totals', 'totals')), ('Find what is missing', 'miss', ('miss', 'fill'), ('miss', 'miss', 'fill', 'fill'))]; X = ('miss', 'totals')
    TH = [('Favorite sport', ['Run', 'Swim', 'Soccer']), ('Favorite color', ['Red', 'Blue', 'Green']), ('Favorite pet', ['Cat', 'Fish', 'Bird']), ('Favorite fruit', ['Apple', 'Mango', 'Kiwi']), ('Favorite snack', ['Nuts', 'Dates', 'Yogurt'])]; RW = [('Girls', 'Boys'), ('Class A', 'Class B')]
    def g(s):
        t, C = s.nx('t', s.TH); R = s.nx('r', s.RW); v = s.once(lambda: [[s.r.randint(2, 9) for _ in C] for _ in R], lambda v: all(len(set(q)) == 3 for q in v) and all(a != b for a, b in zip(*v))); return dict(title=t, C=C, R=R, v=v)
    def pic(s, g, tot=False, hide=(), col=None, row=None, cl=None, W=220):
        """hide = boxes left empty (row, column; 2 is the total row, 3 the total column)"""
        v = [q[:] for q in g['v']]; R = list(g['R']); C = list(g['C']); col = col or {}
        if tot: v = [q + [sum(q)] for q in v] + [[a + b for a, b in zip(*v)]]; v[2] += [sum(v[2])]; R += ['Total']; C += ['Total']
        a = 58; w = (W - 3 - a) / len(C); rh = 32; o = tx(W / 2, 15, g['title'], 15); y = 22
        for i in range(-1, len(R)):
            for j in range(-1, len(C)):
                x, ww = (1.5, a) if j < 0 else (1.5 + a + j * w, w); yy = y + (i + 1) * rh; t = '' if i < 0 and j < 0 else C[j] if i < 0 else R[i] if j < 0 else v[i][j]; h = j < 0 or i < 0
                o += bx(x, yy, ww, rh, YE if (h and (i == row and j < 0 and i >= 0 or j == cl and i < 0 and j >= 0)) else '#EEF2F7' if h or (tot and (i == 2 or j == 3)) else '#fff', '#444', 1.4)
                if (i, j) in col: o += f'<rect x="{x + 3:.1f}" y="{yy + 3}" width="{ww - 6:.1f}" height="{rh - 6}" rx="6" fill="none" stroke="{col[i, j]}" stroke-width="2.4"/>'
                if (i, j) not in hide and t != '': o += tx(round(x + ww / 2, 1), yy + 22, t, fit(t, ww - 6, 14.5 if h else 18), col.get((i, j), '#111'))
        return svg(y + (len(R) + 1) * rh + 3, o, W)
    def tool(s, g, tot=False, hide=()):
        v = [q[:] for q in g['v']]; R = list(g['R']); C = list(g['C'])
        if tot: v = [q + [sum(q)] for q in v] + [[a + b for a, b in zip(*v)]]; v[2] += [sum(v[2])]; R += ['Total']; C += ['Total']
        return dict(k='datatable', cols=C, rows=R, data=[['?' if (i, j) in hide else x for j, x in enumerate(q)] for i, q in enumerate(v)], corner='', title=g['title'], **({'answers': [v[i][j] for i, j in hide]} if hide else {}))
    FRONT = dict(total=('total/1', 'total/1'), miss=('miss', 'fill'))
    CV = (['Put counters in each box of a big table.', 'Point to the row and the column.', 'Count the counters where they meet.'], ['Slide a finger along the row.', 'Slide a finger down the column.', 'Stop where they meet.'])
    def who(s, g, i): n = g['R'][i]; return n.lower() if n in ('Girls', 'Boys') else f'{n} children'
    def read(s, done=0):
        g = s.g(); i, j = s.r.randrange(2), s.r.randrange(3); v = g['v'][i][j]; c = g['C'][j]
        p = P(f'How many {s.who(g, i)} chose {c.lower()}?', [f'Find the row: {g["R"][i]}', f'Find the column: {c}', f'Read the box: they meet at [[{v}]]'], str(v), [s.tool(g), nl(0, v, f'+{v}')], (f'I look at the row {g["R"][i]}. / I look at the column {c}.', f'They meet at [{v}].'), s.CV, q=True, done=done)
        A = s.pic(g); Z = s.pic(g, row=i, cl=j, col={(i, j): RE}); p['st'] = s.pic(g, row=i); p['fig'] = [s.pic(g, row=i, cl=j), Z]; return art(p, A, Z, str(v), True)
    def write(s, done=0):
        g = s.g(); i, j = s.r.randrange(2), s.r.randrange(3); v = g['v'][i][j]; c = g['C'][j]
        p = P(f'{v} {s.who(g, i)} chose {c.lower()}. Complete the table. Write the missing number.', [f'Find the row {g["R"][i]}', f'Find the column {c}', f'Write [[{v}]] in the box where they meet'], f'{g["R"][i]}, {c}: {v}.', [dict(k='tally', cats=[c], counts=[v], head=g['R'][i]), nl(0, v, f'+{v}')], (f'I find {g["R"][i]} and {c}. / I look where they meet.', f'I write [{v}].'), s.CV, q=True, done=done)
        summed(p, f'0 + {v} =', str(v)); A = s.pic(g, hide=((i, j),)); Z = s.pic(g, row=i, cl=j, col={(i, j): RE}); p['fig'] = [s.pic(g, hide=((i, j),), row=i, cl=j), Z]; return art(p, A, Z, str(v), True)
    def total(s, only='', done=0):
        g = s.g(); down = only or s.nx('dn', [1, 1, 0]); r = s.r
        if down: j = r.randrange(3); L = [q[j] for q in g['v']]; q = f'How many children chose {g["C"][j].lower()}?'; N = g['R']; kw = dict(cl=j); I = [(0, j), (1, j)]
        else: i = r.randrange(2); L = g['v'][i]; q = f'How many {s.who(g, i)} are there in all?'; N = g['C']; kw = dict(row=i); I = [(i, j) for j in range(3)]
        T = sum(L); e = ' + '.join(map(str, L)); p = P(q, [f'Find the {"column" if down else "row"}: {g["C"][j] if down else g["R"][i]}', f'Read the numbers: [[w|{", ".join(map(str, L))}]]', f'Add: {e} = [[{T}]]'], f'{e} = {T}', [dict(k='barmodel', mode='partwhole', whole='?', parts=L, answer=T), dict(k='partwhole', whole='?', parts=L, answer=T)], (f'I look at {"1 column" if down else "1 row"}. / I add the numbers.', f'{e} = [{T}].'), s.CV, q=True, done=done)
        summed(p, e + ' =', str(T)); A = s.pic(g); Z = s.pic(g, col={x: (BL, OR, GR)[k] for k, x in enumerate(I)}, **kw); p['st'] = s.pic(g, **kw); p['fig'] = [s.pic(g, **kw), Z]; return art(p, A, Z, str(T), True)
    def totals(s, done=0):
        g = s.g(); H = [(0, 3), (1, 3)] if s.nx('tt', [0, 1]) else [(2, 0), (2, 1)]; rows = H[0][1] == 3; v = g['v']; L = [v[i] if rows else [v[0][j], v[1][j]] for i, j in H]; T = [sum(x) for x in L]; N = [g['R'][i] if rows else g['C'][j] for i, j in H]
        p = P('Complete the table. Write the missing totals.', [f'{n}: {" + ".join(map(str, x))} = [[{t}]]' for n, x, t in zip(N, L, T)] + [f'Write them in the table: [[{T[0]}, {T[1]}]]'], f'{N[0]} {T[0]}, {N[1]} {T[1]}', [s.tool(g, True, H)], ('A total is all the numbers added. / I add each ' + ('row.' if rows else 'column.'), f'The totals are [{T[0]}] and [{T[1]}].'), s.CV, q=True, done=done)
        p['short'] = f'{T[1]}'; A = s.pic(g, True, hide=H); Z = s.pic(g, True, col={H[0]: BL, H[1]: OR}); p['fig'] = [A, Z]; return art(p, A, Z, str(T[1]), True)
    def mis(s, ask, done):
        g = s.g(); i, j = s.r.randrange(2), s.r.randrange(3); v = g['v'][i][j]; o = g['v'][1 - i][j]; T = v + o; c = g['C'][j]; n, m = g['R'][i], g['R'][1 - i]; H = ((i, j),)
        p = P(f'How many {s.who(g, i)} chose {c.lower()}?' if ask else 'Complete the table. Write the missing number.', [f'Read the total: {c} is [[{T}]]', f'Read the other number: {m}, [[{o}]]', f'Subtract: {T} − {o} = [[{v}]]'], f'{T} − {o} = {v}', [nl(o, T, f'+{v}'), dict(k='partwhole', whole=T, parts=[o, '?'], answer=v)], (f'The total for {c} is {T}. / I take away {o}.', f'{T} − {o} = [{v}].'), s.CV, q=True, done=done)
        summed(p, f'{T} − {o} =', str(v)); A = s.pic(g, True, hide=H); Z = s.pic(g, True, cl=j, col={(i, j): RE, (1 - i, j): OR, (2, j): BL}); p['st'] = s.pic(g, True, hide=H, cl=j, col={(2, j): BL}); p['fig'] = [s.pic(g, True, hide=H, cl=j), Z]; return art(p, A, Z, str(v), True)
    def miss(s, done=0): return s.mis(1, done)
    def fill(s, done=0): return s.mis(0, done)
    def chart(s, k):
        g = s.g(); i, j = 1, 1; v = g['v'][i][j]; o = g['v'][0][j]; T = v + o; c, n = g['C'][j], g['R'][i]; B = '#111'
        if k == 'read': return chart('Read a two-way table', f'How many {s.who(g, i)} chose {c.lower()}?', [('Find the row', f'Find {{y:{n}}}. Go across.', s.pic(g, row=i)), ('Find the column', f'Find {{y:{c}}}. Go down.', s.pic(g, row=i, cl=j)), ('Read the box', f'They meet at {{r:{v}}}. {{g:✓}}', s.pic(g, row=i, cl=j, col={(i, j): RE}))], f'Do not stop at {o}. That is the row {g["R"][0]}.', f'“{v} {s.who(g, i)} chose {c.lower()}.”')
        if k == 'total': return chart('Find the total', f'How many children chose {c.lower()}?', [('Find the column', f'Find {{y:{c}}}. Look at every number in it.', s.pic(g, cl=j)), ('Read the numbers', f'{g["R"][0]} is {{b:{o}}}. {n} is {{o:{v}}}.', s.pic(g, cl=j, col={(0, j): BL, (1, j): OR})), ('Add', f'{{b:{o}}} + {{o:{v}}} = {{y:{T}}}. {{g:✓}}', eqp([[(o, BL), ('+', B), (v, OR)], [('=', B), (T, B, 1)]], 122))], 'Add the numbers in 1 column. Do not add the row too.', f'“{T} children chose {c.lower()}.”')
        return chart('Find what is missing', f'How many {s.who(g, i)} chose {c.lower()}?', [('Read the total', f'The total for {{y:{c}}} is {{b:{T}}}.', s.pic(g, True, hide=((i, j),), cl=j, col={(2, j): BL})), ('Read the other number', f'{g["R"][0]} is {{o:{o}}}.', s.pic(g, True, hide=((i, j),), cl=j, col={(2, j): BL, (0, j): OR})), ('Subtract', f'{{b:{T}}} − {{o:{o}}} = {{y:{v}}}. {{g:✓}}', eqp([[(T, BL), ('−', B), (o, OR)], [('=', B), (v, B, 1)]], 150))], f'Do not add {T} and {o}. {T} is already the total.', f'“{o} and {v} make {T}.”')

# ------------------------------------------------------------------ ratio tables
class Ratio(Base):
    K = [('Use a ratio table', 'next', ('next', 'beads'), ('next', 'next', 'beads', 'beads')), ('Multiply both rows', 'times', ('times', 'fill'), ('times', 'times', 'fill', 'fill')), ('Find the other amount', 'back', ('back', 'bback'), ('back', 'back', 'bback', 'bback'))]; X = ('times', 'beads')
    TH = [('red beads', 'blue beads', 'Red', 'Blue'), ('cups of juice', 'cups of water', 'Juice', 'Water'), ('pencils', 'erasers', 'Pencils', 'Erasers'), ('girls', 'boys', 'Girls', 'Boys'), ('eggs', 'cups of flour', 'Eggs', 'Flour'), ('big stars', 'small stars', 'Big', 'Small'), ('goals', 'points', 'Goals', 'Points')]
    def g(s, bead=False, m=(3, 5)):
        t = s.TH[0] if bead else s.nx('t', s.TH[1:]); r = s.r
        def f(): a, b = r.randint(1, 6 if not bead else 4), r.randint(2, 7 if not bead else 4); return (a, b, r.randint(*m)) if a != b and math.gcd(a, b) == 1 else 0
        a, b, k = s.once(f); return dict(t=t, a=a, b=b, k=k)
    def pic(s, g, cols, hide=(), ar=None, col=None, lit=(), W=220):
        """2 rows (the names) and 1 column for each multiple in cols; hide = (row, column); ar = [(from, to)] with × k over and under"""
        t = g['t']; a = 66; w = min(52, (W - 4 - a) / len(cols)); x0 = (W - a - w * len(cols)) / 2; o = ''; y = 32; rh = 36; col = col or {}
        for i in range(2):
            o += bx(x0, y + i * rh, a, rh, YE if i in lit else '#EEF2F7', '#444', 1.4) + tx(round(x0 + a / 2, 1), y + i * rh + 24, t[2 + i], fit(t[2 + i], a - 8, 15))
            for j, m in enumerate(cols):
                x = x0 + a + j * w; v = m * (g['a'], g['b'])[i]; o += bx(x, y + i * rh, w, rh, '#fff', '#444', 1.4)
                if (i, j) in col: o += f'<rect x="{x + 3:.1f}" y="{y + i * rh + 3}" width="{w - 6:.1f}" height="{rh - 6}" rx="6" fill="none" stroke="{col[i, j]}" stroke-width="2.4"/>'
                if (i, j) not in hide: o += tx(round(x + w / 2, 1), y + i * rh + 24, v, 18, col.get((i, j), '#111'))
        for p, q, l in ar or []:
            u, v = x0 + a + (p + .5) * w, x0 + a + (q + .5) * w
            for yy, d in ((y - 2, -14), (y + 2 * rh + 2, 14)): o += f'<path d="M{u:.1f} {yy}Q{(u + v) / 2:.1f} {yy + 2 * d} {v - 2:.1f} {yy + d / 6:.1f}" fill="none" stroke="{RE}" stroke-width="2.2"/><path d="M{v - 9:.1f} {yy + d * .55:.1f}L{v - 1:.1f} {yy}L{v - 1:.1f} {yy + d * .85:.1f}" fill="none" stroke="{RE}" stroke-width="2.2"/>' + tx(round((u + v) / 2, 1), yy + d * 1.05 + (12 if d > 0 else -1), l, 14, RE)
        return svg(140, o, W)
    def bead(s, g, k, col=False, show=1, lab=False, W=220):
        """k rows, each row is 1 group; show = how many groups are drawn"""
        a, b = g['a'], g['b']; o = tx(12, 15, 'white = red' if 0 else '', 12); q = 25; x0 = (W - (a + b) * q - 14) / 2; n = max(k, 1); rh = 27; y = 22
        o = tx(round(x0 + a * q / 2, 1), 15, 'Red (R)', 13) + tx(round(x0 + a * q + 14 + b * q / 2, 1), 15, 'Blue (B)', 13)
        for i in range(n):
            yy = y + i * rh; o += f'<rect x="{x0 - 5:.1f}" y="{yy}" width="{(a + b) * q + 24:.1f}" height="{rh - 3}" rx="11" fill="none" stroke="#8A93A0" stroke-width="1.3"{"" if i < show else " stroke-dasharray=" + chr(34) + "4 3" + chr(34)}/>'
            if i < show:
                for j in range(a + b): x = x0 + j * q + q / 2 + (14 if j >= a else 0); f = ('#F4A3A0' if j < a else B5) if col else '#fff'; o += f'<circle cx="{x:.1f}" cy="{yy + 12}" r="9.6" fill="{f}" stroke="#222" stroke-width="1.6"/>' + tx(round(x, 1), yy + 16.5, 'R' if j < a else 'B', 12.5)
        return svg(y + n * rh + 2, o, W)
    CV = (['Make 1 group with cubes in 2 colors.', 'Make the same group again and again.', 'Count each color.'], ['Look at the first column.', 'Find what we multiply by.', 'Do the same in both rows.'])
    def fe(s, g): return f'For every {g["a"]} {s.nm(g, 0, g["a"])}, there are {g["b"]} {s.nm(g, 1, g["b"])}.'
    def nm(s, g, i, n): t = g['t'][i]; return t if n != 1 else {'cups of juice': 'cup of juice', 'eggs': 'egg', 'pencils': 'pencil', 'girls': 'girl', 'big stars': 'big star', 'goals': 'goal', 'red beads': 'red bead'}.get(t, t)
    def mul(s, p, n, k): summed(p, f'{n} × {k} =', str(n * k)); p['tools'] = [dict(k='barmodel', mode='equal', total='?', groups=k, each=n), dict(k='equalgroups', groups=k, each=n, total='?')] if n * k < 41 else [dict(k='barmodel', mode='equal', total='?', groups=k, each=n), dict(k='countingstick', step=n, ask=[k])]; return p
    def next(s, done=0):
        g = s.g(m=(3, 4)); a, b, k = g['a'], g['b'], g['k']; cols = range(1, k + 1); A_, B_ = a * k, b * k; t = g['t']
        p = P(f'{s.fe(g)} How many {t[1]} for {A_} {t[0]}?', [f'Read the first column: {a} and {b}', f'Add 1 more group: + [[{b}]] each time', f'Write the next number: [[{B_}]]'], f'{B_} {t[1]}', [], (f'Each column is 1 more group. / {t[3]} goes up by {b}.', f'{b * k - b} + {b} = [{B_}].'), s.CV, q=True, done=done); s.mul(p, b, k)
        A = s.pic(g, cols, ((1, k - 1),)); Z = s.pic(g, cols, col={(1, k - 1): RE}, lit=(1,)); p['st'] = s.pic(g, cols, ((1, k - 1),), col={(0, 0): OR, (1, 0): BL}); p['fig'] = [s.pic(g, cols, ((1, k - 1),), lit=(1,)), Z]; return art(p, A, Z, str(B_), True)
    def beads(s, done=0, back=False):
        g = s.g(True, (3, 5)); a, b, k = g['a'], g['b'], g['k']; A_, B_ = a * k, b * k; x, y = (B_, A_) if back else (A_, B_); nx, ny = ('blue', 'red') if back else ('red', 'blue'); u, v = (b, a) if back else (a, b)
        p = P(f'{s.fe(g)} There are {x} {nx} beads. Draw the groups. How many {ny} beads are there?', [f'Groups: {x} ÷ {u} = [[{k}]]', f'Draw [[{k}]] groups', f'{ny.capitalize()}: {k} × {v} = [[{y}]]'], f'{k} groups. {y} {ny} beads.', [], (f'{x} ÷ {u} = {k} groups. / Each group has {v} {ny} beads.', f'{k} × {v} = [{y}].'), s.CV, q=True, done=done); s.mul(p, v, k); summed(p, f'{k} × {v} =', str(y)); p['tools'] = [dict(k='barmodel', mode='equal', total='?', groups=k, each=v), dict(k='equalgroups', groups=k, each=v, total='?')]
        A = s.bead(g, 5, show=1); Z = s.bead(g, k, True, k); p['fig'] = [A, Z]; return art(p, A, Z, str(y), True)
    def bback(s, done=0): return s.beads(done, True)
    def times(s, done=0):
        g = s.g(m=(4, 9)); a, b, k = g['a'], g['b'], g['k']; A_, B_ = a * k, b * k; t = g['t']
        p = P(f'{s.fe(g)} How many {t[1]} for {A_} {t[0]}?', [f'Read the row you know: {t[2]}, [[{a}]] to [[{A_}]]', f'Find the times: {a} × [[{k}]] = {A_}', f'Do the same: {b} × {k} = [[{B_}]]'], f'{b} × {k} = {B_}', [], (f'{a} × {k} = {A_}. / I multiply both rows by {k}.', f'{b} × {k} = [{B_}].'), s.CV, q=True, done=done); s.mul(p, b, k)
        A = s.pic(g, (1, k), ((1, 1),)); Z = s.pic(g, (1, k), ar=[(0, 1, f'× {k}')], col={(1, 1): BL}); p['st'] = s.pic(g, (1, k), ((1, 1),), col={(0, 0): OR, (0, 1): OR}); p['fig'] = [A, Z]; return art(p, A, Z, str(B_), True)
    def back(s, done=0):
        g = s.g(m=(3, 9)); a, b, k = g['a'], g['b'], g['k']; A_, B_ = a * k, b * k; t = g['t']
        p = P(f'{s.fe(g)} How many {t[0]} for {B_} {t[1]}?', [f'Read the row you know: {t[3]}, [[{b}]] to [[{B_}]]', f'Find the times: {b} × [[{k}]] = {B_}', f'Do the same: {a} × {k} = [[{A_}]]'], f'{a} × {k} = {A_}', [], (f'{b} × {k} = {B_}. / I multiply both rows by {k}.', f'{a} × {k} = [{A_}].'), s.CV, q=True, done=done); s.mul(p, a, k)
        A = s.pic(g, (1, k), ((0, 1),)); Z = s.pic(g, (1, k), ar=[(0, 1, f'× {k}')], col={(0, 1): BL}); p['st'] = s.pic(g, (1, k), ((0, 1),), col={(1, 0): OR, (1, 1): OR}); p['fig'] = [A, Z]; return art(p, A, Z, str(A_), True)
    def fill(s, done=0):
        g = s.g(m=(4, 6)); a, b, k = g['a'], g['b'], g['k']; t = g['t']; cols = (1, 2, k); X = (2 * b, k * b)
        p = P(f'{s.fe(g)} Complete the table. Write the missing numbers.', [f'{t[2]}: {a} × 2 = {2 * a}. So {b} × 2 = [[{X[0]}]]', f'{t[2]}: {a} × {k} = {k * a}. So {b} × {k} = [[{X[1]}]]'], f'{t[3]}: {b}, {X[0]}, {X[1]}', [], ('I find what each column is times. / I multiply both rows.', f'The missing numbers are [{X[0]}] and [{X[1]}].'), s.CV, q=True, done=done); s.mul(p, b, k)
        A = s.pic(g, cols, ((1, 1), (1, 2))); Z = s.pic(g, cols, col={(1, 1): BL, (1, 2): BL}); p['fig'] = [A, Z]; return art(p, A, Z, str(X[1]), True)
    def chart(s, k_):
        g = s.g(m=(3, 4) if k_ == 'next' else (4, 6)); a, b, k = g['a'], g['b'], g['k']; t = g['t']; A_, B_ = a * k, b * k; B = '#111'; cols = range(1, k + 1)
        if k_ == 'next': return chart('Use a ratio table', f'{s.fe(g)} How many {t[1]} for {A_} {t[0]}?', [('Read the first column', f'{{o:{a}}} {t[2].lower()} go with {{b:{b}}} {t[3].lower()}.', s.pic(g, cols, ((1, k - 1),), col={(0, 0): OR, (1, 0): BL})), ('Add 1 more group', f'The {t[2]} row goes up by {{o:{a}s}}. The {t[3]} row goes up by {{b:{b}s}}.', s.pic(g, cols, ((1, k - 1),), col={(1, j): BL for j in range(k - 1)}, lit=(1,))), ('Write the next number', f'{B_ - b} + {{b:{b}}} = {{r:{B_}}}. {{g:✓}}', s.pic(g, cols, col={(1, k - 1): RE}))], f'Do not add {a} to the {t[3]} row. Add {b}.', f'“For every {a}, there are {b}.”')
        x, y, n1, n2, i = (a, b, t[2], t[3], 1) if k_ == 'times' else (b, a, t[3], t[2], 0); X, Y = x * k, y * k
        return chart('Multiply both rows' if i else 'Find the other amount', f'{s.fe(g)} How many {t[i]} for {X} {t[1 - i]}?', [('Read the row you know', f'{n1} goes from {{o:{x}}} to {{o:{X}}}.', s.pic(g, (1, k), ((i, 1),), col={(1 - i, 0): OR, (1 - i, 1): OR})), ('Find the times', f'{{o:{x}}} × {{r:{k}}} = {{o:{X}}}. We multiply by {{r:{k}}}.', eqp([[(x, OR), ('×', B), (k, RE)], [('=', B), (X, OR)]], 140)), ('Do the same', f'{n2}: {y} × {{r:{k}}} = {{b:{Y}}}. {{g:✓}}', s.pic(g, (1, k), ar=[(0, 1, f'× {k}')], col={(i, 1): BL}))], f'{x} to {X} is + {X - x}. Do not add {X - x} to {y}. Multiply.', f'“{x} × {k} = {X}, so {y} × {k} = {Y}.”')

# ------------------------------------------------------------------ measure and write it in a table
class Meas(Base):
    grade = 2
    K = [('Measure from 0', 'read', ('read', 'draw'), ('read', 'read', 'draw', 'draw')), ('Fill the table', 'fill', ('fill', 'long'), ('long', 'long', 'fill', 'fill')), ('How much longer?', 'diff', ('diff', 'dmore'), ('diff', 'diff', 'dmore', 'dmore'))]; X = ('fill', 'draw')
    OB = ['Pencil', 'Crayon', 'Ribbon', 'Stick', 'Straw', 'Leaf', 'Spoon', 'Brush']
    def g(s, n=3):
        r = s.r; return s.once(lambda: (r.sample(s.OB, n), r.sample(range(2, 11), n)), lambda x: n < 2 or max(x[1]) - min(x[1]) > 1)
    def pic(s, g, show=None, col=None, tab=None, hide=(), lab=(), ruler=True, lit=(), guide=(), W=220, hot={}):
        """the things over 1 ruler; tab = the table under it (hide = its empty boxes)"""
        N, L = g; show = range(len(N)) if show is None else show; x0, x1 = 14, W - 14; u = (x1 - x0) / 10; o = ''; y = 2
        if ruler:
            for i, (n, v) in enumerate(zip(N, L)):
                o += tx(x0, y + 12, n, 13.5, a='start') if i not in lit else hl(x0 - 3, y, wide(n, 13.5) + 6, 16) + tx(x0, y + 12, n, 13.5, a='start')
                if i in show: o += f'<rect x="{x0}" y="{y + 17}" width="{v * u:.1f}" height="13" rx="3" fill="{(col or {}).get(i, "#D5DAE1") if col is not None else "#D5DAE1"}" stroke="#222" stroke-width="1.6"/>'
                if i in guide: o += ln(x0 + v * u, y + 17, x0 + v * u, 2 + len(N) * 34 + 10, RE, 2, '4 3')
                if i in lab: o += tx(round(x0 + v * u + 5, 1), y + 28, v, 14, OK, 'start') if v < 10 else tx(round(x0 + v * u - 5, 1), y + 28, v, 14, '#111', 'end')
                y += 34
            o += bx(x0 - 10, y + 3, x1 - x0 + 22, 34, '#fff') + ''.join(ln(x0 + i * u, y + 3, x0 + i * u, y + 15, '#222', 1.7) + (ln(x0 + (i + .5) * u, y + 3, x0 + (i + .5) * u, y + 10, '#222', 1.1) if i < 10 else '') + tx(round(x0 + i * u, 1), y + 31, i, 14) for i in range(11)) + tx(W / 2, y + 50, 'inches', 12.5); y += 58
        if tab:
            a = W * .5; rh = 25
            for i in range(-1, len(N)):
                yy = y + (i + 1) * rh; o += bx(12, yy, a, rh, '#EEF2F7' if i < 0 else YE if i in lit else '#fff', '#444', 1.4) + bx(12 + a, yy, W - 24 - a, rh, '#EEF2F7' if i < 0 else '#fff', '#444', 1.4) + tx(12 + a / 2, yy + 18, 'Thing' if i < 0 else N[i], 14.5)
                if i < 0: o += tx(12 + a + (W - 24 - a) / 2, yy + 17, 'Inches', 14)
                elif i not in hide: o += tx(12 + a + (W - 24 - a) / 2, yy + 18.5, L[i], 16.5, hot.get(i, '#111'))
            y += (len(N) + 1) * rh + 2
        return svg(y + 1, o, W)
    CV = (['Get an inch ruler and 3 things.', 'Put 0 at the end of each thing.', 'Read the number at the other end.'], ['Put a finger on 0.', 'Move to the end of the thing.', 'Read the number on the ruler.'])
    def rul(s, n, v): return dict(k='ruler', unit='in', length=12, start=0, end=v, object=n.lower() if n in ('Pencil', 'Crayon', 'Ribbon', 'Stick') else 'stick')
    def dt(s, g): return dict(k='datatable', cols=['Inches'], rows=g[0], data=[[v] for v in g[1]], corner='Thing')
    def read(s, done=0):
        g = s.g(2); i = s.r.randrange(2); n, v = g[0][i], g[1][i]
        p = P(f'Find how long the {n.lower()} is.', [f'Start at 0: find the {n.lower()}', f'Go to the end: [[{v}]] on the ruler', f'Write the length: [[{v} inches]]'], f'{v} inches', [s.rul(n, v), nl(0, v, f'+{v}')], (f'It starts at 0. / I look at the other end.', f'It is [{v}] inches long.'), s.CV, q=True, done=done)
        A = s.pic(g); Z = s.pic(g, col={i: O5}, guide=(i,), lab=(i,), lit=(i,)); p['st'] = s.pic(g, col={i: O5}, lit=(i,)); p['fig'] = [s.pic(g, lit=(i,)), Z]; return art(p, A, Z, str(v), True)
    def draw(s, done=0):
        g = s.g(1); n, v = g[0][0], g[1][0]
        p = P(f'The {n.lower()} is {v} inches long. Draw a bar for the {n.lower()}.', ['Start at 0 on the ruler', f'Go to [[{v}]]. Make a line up', f'Draw the bar from 0 to [[{v}]]'], f'A bar from 0 to {v}.', [nl(0, v, f'+{v}'), dict(k='tally', cats=[n], counts=[v], head='Inches')], ('I start at 0. / I stop at the number.', f'My bar stops at [{v}].'), s.CV, q=True, done=done)
        summed(p, f'0 + {v} =', str(v)); A = s.pic(g, ()); Z = s.pic(g, col={0: O5}, guide=(0,), lab=(0,)); p['fig'] = [A, Z]; p = art(p, A, Z, str(v), True); p.update({k: p[k].replace('0 0 220 106', '0 0 220 150', 1) for k in ('art', 'key')}); return p
    def fill(s, done=0):
        g = s.g(); N, L = g; i = s.r.randrange(3)
        p = P('Measure each thing. Complete the table.', [f'Measure 1 thing: {N[0]}, [[{L[0]}]] inches', f'Write it in its row: [[{L[0]}]]', f'Do the others: [[{L[1]}]] and [[{L[2]}]]'], ', '.join(f'{n} {v}' for n, v in zip(N, L)), [nl(0, L[2], f'+{L[2]}')], ('I measure from 0. / I write the number in the row.', f'The {N[2].lower()} is [{L[2]}] inches.'), s.CV, q=True, done=done)
        summed(p, f'0 + {L[2]} =', str(L[2])); A = s.pic(g, tab=1, hide=(0, 1, 2)); Z = s.pic(g, tab=1, col={0: B5, 1: O5, 2: HH}, hot={0: BL, 1: OR, 2: GR}, guide=(0, 1, 2)); p['st'] = s.pic(g, tab=1, hide=(0, 1, 2), col={0: B5}, guide=(0,), lab=(0,)); p['fig'] = [A, Z]; return art(p, A, Z, str(L[2]), True)
    def long(s, done=0):
        hi = s.nx('hl', [1, 0])
        while True:
            g = s.g(4); N, L = g; v = max(L) if hi else min(L); i = L.index(v)
            if ('long', hi, N[i]) not in s.seen: s.seen.add(('long', hi, N[i])); break
        w = 'longest' if hi else 'shortest'
        p = P(f'Which thing is the {w}?', ['Read every number in the table', f'Find the {"greatest" if hi else "smallest"} number: [[{v}]]', f'Go across to the name: [[{N[i]}]]'], N[i], [s.dt(g)], (f'The {"greatest" if hi else "smallest"} number is {v}. / I read the name in that row.', f'The {w} is the [{N[i].lower()}].'), s.CV, q=True, done=done)
        A = s.pic(g, tab=1, ruler=False); Z = s.pic(g, tab=1, ruler=False, lit=(i,), hot={i: OR}); p['fig'] = [A, Z]; return art(p, A, Z, N[i], True)
    def diff(s, done=0):
        g = s.g(); N, L = g; i, j = sorted(s.r.sample(range(3), 2), key=lambda q: -L[q]); a, b = L[i], L[j]; d = a - b
        p = P(f'The {N[i].lower()} is longer than the {N[j].lower()}. Find the difference.', [f'Read the first length: {N[i]}, [[{a}]]', f'Read the second length: {N[j]}, [[{b}]]', f'Subtract: {a} − {b} = [[{d}]]'], f'{a} − {b} = {d} inch' + ('' if d == 1 else 'es'), [dict(k='barmodel', mode='compare', a=a, b=b), nl(b, a, f'+{d}')], (f'The {N[i].lower()} is {a}. / The {N[j].lower()} is {b}.', f'{a} − {b} = [{d}].'), s.CV, q=True, done=done)
        summed(p, f'{a} − {b} =', str(d)); A = s.pic(g, tab=1, ruler=False); Z = s.pic(g, tab=1, ruler=False, lit=(i, j), hot={i: BL, j: OR}); p['st'] = s.pic(g, tab=1, ruler=False, lit=(i,), hot={i: BL}); p['fig'] = [s.pic(g, tab=1, ruler=False, lit=(i, j)), Z]; return art(p, A, Z, str(d), True)
    def dmore(s, done=0):
        g = s.g(2); N, L = g; a, b = L; d = abs(a - b); up_ = b > a; sg = '+' if up_ else '−'; n, m = N[1].lower(), N[0].lower()
        p = P(f'The {n} is {d} inch{"es" if d > 1 else ""} {"longer" if up_ else "shorter"} than the {m}. Draw a bar for the {n}.', [f'The {m} is [[{a}]] inches', f'{a} {sg} {d} = [[{b}]]', f'Draw the {n} from 0 to [[{b}]]'], f'{a} {sg} {d} = {b}. A bar from 0 to {b}.', [nl(a, b, f'{sg}{d}'), dict(k='partwhole', whole='?', parts=[a, d], answer=b) if up_ else dict(k='partwhole', whole=a, parts=[d, '?'], answer=b)], (f'The {m} is {a}. / I {"add" if up_ else "subtract"} {d}.', f'My bar stops at [{b}].'), s.CV, q=True, done=done)
        summed(p, f'{a} {sg} {d} =', str(b)); A = s.pic(g, (0,)); Z = s.pic(g, col={0: B5, 1: O5}, lab=(0, 1), guide=(1,), lit=(1,)); p['fig'] = [s.pic(g, (0,), lit=(0,)), Z]; return art(p, A, Z, str(b), True)
    def chart(s, k):
        B = '#111'; g = s.g(2 if k == 'read' else 3); N, L = g; n, v = N[0].lower(), L[0]
        if k == 'read': return chart('Measure from 0', f'Find how long the {n} is.', [('Start at 0', f'The {{y:{n}}} starts at {{b:0}}.', s.pic(g, col={0: O5}, lit=(0,))), ('Go to the end', f'Go down from the end to the ruler: {{r:{v}}}.', s.pic(g, col={0: O5}, lit=(0,), guide=(0,))), ('Write the length', f'It is {{o:{v} inches}} long. {{g:✓}}', eqp([[(N[0], B)], [('=', B), (f'{v} inches', OR, 1)]]))], 'Start at 0, not at 1.', f'“The {n} is {v} inches long.”')
        if k == 'fill': return chart('Fill the table', f'Measure the {N[0].lower()}, the {N[1].lower()} and the {N[2].lower()}.', [('Measure 1 thing', f'The {{b:{n}}} is {{b:{v}}} inches.', s.pic(g, col={0: B5}, guide=(0,), lab=(0,), lit=(0,))), ('Write it in its row', f'Find the row {{y:{N[0]}}}. Write {{b:{v}}}.', s.pic(g, tab=1, ruler=False, hide=(1, 2), lit=(0,), hot={0: BL})), ('Do the others', f'{N[1]} is {{o:{L[1]}}}. {N[2]} is {{g:{L[2]}}}. {{g:✓}}', s.pic(g, tab=1, ruler=False, hot={0: BL, 1: OR, 2: GR}))], 'Write each number in the row with the same name.', f'“The {n} is {v} inches. I write {v} in the table.”')
        i, j = L.index(max(L)), L.index(min(L)); a, b = L[i], L[j]; return chart('How much longer?', f'The {N[i].lower()} is longer than the {N[j].lower()}. Find the difference.', [('Read the first length', f'{N[i]} is {{b:{a}}} inches.', s.pic(g, tab=1, ruler=False, lit=(i,), hot={i: BL})), ('Read the second length', f'{N[j]} is {{o:{b}}} inches.', s.pic(g, tab=1, ruler=False, lit=(j,), hot={i: BL, j: OR})), ('Subtract', f'{{b:{a}}} − {{o:{b}}} = {{y:{a - b}}} inch{"es" if a - b > 1 else ""}. {{g:✓}}', eqp([[(a, BL), ('−', B), (b, OR)], [('=', B), (a - b, B, 1)]], 104))], f'The answer is not {a}. Find the difference.', f'“{a} is {a - b} more than {b}.”')

# ------------------------------------------------------------------ thermometers
class Temp(Base):
    grade = 1
    K = [('Read a thermometer', 'read', ('read/5', 'read/2'), ('read', 'read', 'color', 'color')), ('Warmer or colder', 'now', ('now', 'dnow'), ('now', 'now', 'dnow', 'dnow')), ('How much warmer?', 'diff', ('diff', 'ddiff'), ('diff', 'diff', 'ddiff', 'ddiff'))]; X = ('read', 'dnow')
    def th(s, cx, v, m, y=8, H=150, col=False, lit=None, name='', guide=False, ghost=None):
        """1 thermometer: labels every 10, a mark every m degrees, 0 to 40"""
        y0, y1 = y + H - 26, y + 14; Y = lambda q: y0 - q / 40 * (y0 - y1); f = '#E0463E' if col else '#9AA3AF'; o = (tx(cx, y + H + 16, name, 15) if name else '')
        o += f'<path d="M{cx - 7} {y0 + 6}V{y + 8}a7 7 0 0 1 14 0V{y0 + 6}" fill="#fff" stroke="#222" stroke-width="2"/><circle cx="{cx}" cy="{y0 + 14}" r="12" fill="{f}" stroke="#222" stroke-width="2"/>'
        o += f'<rect x="{cx - 4}" y="{Y(v if v is not None else -1):.1f}" width="8" height="{y0 + 8 - Y(v if v is not None else -1):.1f}" fill="{f}"/>'
        if ghost is not None: o += ln(cx - 10, Y(ghost), cx + 10, Y(ghost), BL, 2.4, '3 2')
        for q in range(0, 41, m): o += ln(cx + 8, Y(q), cx + (17 if q % 10 == 0 else 13), Y(q), '#222', 1.7 if q % 10 == 0 else 1.1)
        for q in range(0, 41, 10): o += (hl(cx + 18, Y(q) - 9, 22, 18) if lit == q else '') + tx(cx + 20, round(Y(q) + 5, 1), q, 14.5, a='start')
        if guide: o += ln(cx - 8, Y(v), cx - 20, Y(v), RE, 2.4) + tx(cx - 22, round(Y(v) + 5, 1), v, 16, OK, 'end')
        return o + tx(cx + 19, y + 3, '°C', 13, a='start')
    def one(s, v, m, H=165, **k): return svg(H + 12, s.th(104, v, m, 10, H, **k))
    def two(s, a, b, m, ka={}, kb={}): return svg(192, s.th(52, a, m, 10, 158, name='A', **ka) + s.th(162, b, m, 10, 158, name='B', **kb))
    FRONT = dict(read=('read/5', 'read/2'))
    def m(s): return s.nx('m', [5, 10, 2, 5])
    def rd(s, v, m): L = v - v % 10; return [f'Look at the marks: each mark is [[{m}]]', f'Find the top: it is {"past" if v % 10 else "at"} [[{L}]]'] + ([f'Count on from {L}: [[{", ".join(map(str, range(L + m, v + 1, m)))}]]'] if v % 10 else [])
    CV = (['Make a tower of cubes for the red line.', 'Count the cubes.', 'Say the temperature.'], ['Put a finger at the top of the red line.', 'Go across to the numbers.', 'Read the temperature.'])
    def tool(s, v, m, w=None): return dict(k='thermometer', min=0, max=40, step=m, unit='°C', value=v, lab=10, **({'value2': w} if w is not None else {}))
    def V(s, m): return s.once(lambda: ('v', s.r.randint(1, 39 // m if m < 10 else 4) * m, m), lambda x: x[1] >= 8 and (m == 10 or x[1] % 10))[1]
    def read(s, m=0, done=0):
        m = int(m) or s.m(); v = s.V(m); p = P('What is the temperature?', s.rd(v, m) + [f'Write: [[{v} °C]]'] * (v % 10 == 0), f'{v} °C', [s.tool(v, m), dict(k='numberline', **{'from': 0}, to=40, step=m, marks=[v])], ('I look at the top of the line. / I read the number next to it.', f'It is [{v}] °C.'), s.CV, q=True, done=done)
        A = s.one(v, m); Z = s.one(v, m, col=True, guide=True); p['st'] = s.one(v, m, col=True); p['fig'] = [A, Z]; return art(p, A, Z, str(v), True)
    def color(s, done=0):
        m = s.m(); v = s.V(m); p = P(f'Color the thermometer to show {v} °C.', s.rd(v, m) + [f'Color up to [[{v}]]'], f'The line stops at {v}.', [s.tool(v, m), nl(0, v, f'+{v}')], (f'I find {v} on the thermometer. / I color from the bottom.', f'I stop at [{v}].'), s.CV, q=True, done=done)
        summed(p, f'{v // 10 * 10} + {v % 10} =', str(v)) if v > 9 else summed(p, f'0 + {v} =', str(v)); A = s.one(None, m); Z = s.one(v, m, col=True, guide=True); p['fig'] = [A, Z]; return art(p, A, Z, str(v), True)
    def nw(s, draw, done):
        r = s.r; m = 5; a, d, up_ = s.once(lambda: (r.randrange(5, 40, 5), r.choice([5, 10, 10, 15] if draw else [5, 10, 20]), r.random() < .5), lambda x: 0 < x[0] + (x[1] if x[2] else -x[1]) < 41); b = a + d if up_ else a - d; sg = '+' if up_ else '−'; w = 'warmer' if up_ else 'colder'
        p = P(f'It is {a} °C. It gets {d} °C {w}. ' + ('Color the thermometer to show it.' if draw else 'Find the new temperature.'), [f'Find the start: it is [[{a}]] °C', f'Up or down? Go [[{"up" if up_ else "down"}]]', f'Count to the new number: {a} {sg} {d} = [[{b}]]'] + [f'Color up to [[{b}]]'] * bool(draw), f'{a} {sg} {d} = {b} °C', [s.tool(a, m, d if up_ else -d), dict(nl(a, b, f'{sg}{d}'))], (f'It is {a} °C. / {w.capitalize()} means {"up" if up_ else "down"}.', f'Now it is [{b}] °C.'), s.CV, q=True, done=done)
        summed(p, f'{a} {sg} {d} =', str(b)); A = s.one(None if draw else a, m); Z = s.one(b, m, col=True, guide=True, ghost=a); p['st'] = s.one(a, m, col=True, guide=True); p['fig'] = [A, Z]; return art(p, A, Z, str(b), True)
    def now(s, done=0): return s.nw(0, done)
    def dnow(s, done=0): return s.nw(1, done)
    def ab(s): r = s.r; return s.once(lambda: (r.randrange(5, 41, 5), r.randrange(5, 41, 5)), lambda x: x[0] != x[1] and abs(x[0] - x[1]) < 25)
    def diff(s, done=0):
        a, b = s.ab(); hi = 'A' if a > b else 'B'; lo = 'B' if hi == 'A' else 'A'; h, l = max(a, b), min(a, b); d = h - l
        p = P(f'{hi} is warmer than {lo}. Find the difference.', [f'Read A: it is [[{a}]] °C', f'Read B: it is [[{b}]] °C', f'Subtract: {h} − {l} = [[{d}]]'], f'{h} − {l} = {d} °C', [dict(k='barmodel', mode='compare', a=h, b=l), nl(l, h, f'+{d}')], (f'{hi} is {h}. {lo} is {l}. / I subtract.', f'{h} − {l} = [{d}].'), s.CV, q=True, done=done)
        summed(p, f'{h} − {l} =', str(d)); A = s.two(a, b, 5); g = dict(col=True, guide=True); Z = s.two(a, b, 5, g, g); p['st'] = s.two(a, b, 5, g, dict(col=True)); p['fig'] = [A, Z]; return art(p, A, Z, str(d), True)
    def ddiff(s, done=0):
        a, b = s.ab(); d = abs(a - b); up_ = b > a; sg = '+' if up_ else '−'; w = 'warmer' if up_ else 'colder'
        p = P(f'B is {d} °C {w} than A. Color thermometer B.', [f'A is [[{a}]] °C', f'{a} {sg} {d} = [[{b}]]', f'Color B up to [[{b}]]'], f'{a} {sg} {d} = {b} °C', [nl(a, b, f'{sg}{d}'), dict(k='partwhole', whole='?', parts=[a, d], answer=b) if up_ else dict(k='partwhole', whole=a, parts=[d, '?'], answer=b)], (f'A is {a}. / B is {d} {w}.', f'I color B up to [{b}].'), s.CV, q=True, done=done)
        summed(p, f'{a} {sg} {d} =', str(b)); A = s.two(a, None, 5); g = dict(col=True, guide=True); Z = s.two(a, b, 5, g, g); p['fig'] = [A, Z]; return art(p, A, Z, str(b), True)
    def chart(s, k):
        B = '#111'
        if k == 'read': v = 35; return chart('Read a thermometer', 'What is the temperature?', [('Look at the marks', 'The labels go up by {b:10s}. Each small mark is {r:5}.', s.one(v, 5, 140, col=True)), ('Find the top', 'The red line is past {y:30}.', s.one(v, 5, 140, col=True, lit=30)), ('Count on', '{y:30}, {o:35}. It is {o:35 °C}. {g:✓}', s.one(v, 5, 140, col=True, lit=30, guide=True))], 'The top is not at 31. Each mark is 5.', '“It is 35 degrees.”')
        if k == 'now': return chart('Warmer or colder', 'It is 20 °C. It gets 10 °C warmer. Find the new temperature.', [('Find the start', 'It is {b:20 °C}.', s.one(20, 5, 140, col=True, lit=20)), ('Up or down?', '{r:Warmer} means go {r:up}. {b:Colder} means go {b:down}.', eqp([[('warmer', RE), ('+', RE, 1)], [('colder', BL), ('−', BL, 1)]])), ('Count to the new number', '{b:20} + {r:10} = {o:30}. Now it is {o:30 °C}. {g:✓}', s.one(30, 5, 140, col=True, guide=True, ghost=20))], 'Colder means the number goes down.', '“10 more than 20 is 30.”')
        g = dict(col=True, guide=True); return chart('How much warmer?', 'A is warmer than B. Find the difference.', [('Read A', 'A is {b:30 °C}.', s.two(30, 20, 5, g, dict(col=True))), ('Read B', 'B is {o:20 °C}.', s.two(30, 20, 5, g, g)), ('Subtract', '{b:30} − {o:20} = {y:10}. A is {y:10 °C} warmer. {g:✓}', eqp([[(30, BL), ('−', B), (20, OR)], [('=', B), (10, B, 1)]], 180))], 'The answer is not 30. Find the difference.', '“A is 10 degrees warmer than B.”')
LIST = {'g5-dual-bar-charts': Dual(), 'g2-two-way-tables': Two(), 'g5-solve-ratio-problems-with-a-ratio-table': Ratio(), 'g2-record-the-measurement-data-in-a-table': Meas(), 'g1-temperature': Temp()}
def lessons(): I = index(); return {k: v.lesson(k, I[k]) for k, v in LIST.items()}
