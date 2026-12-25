"""Mastery Practice: tables, combinations, split areas, digit patterns, times in words and digits, degrees. Grade 3 and 4."""
from gc_base import *
from gc_calc import val

def TB(head, rows):
    """a small table in the question"""
    r = lambda L, th: '<tr>' + ''.join(f'<{"th" if th or not i else "td"}>&nbsp;{x}&nbsp; </{"th" if th or not i else "td"}>' for i, x in enumerate(L)) + '</tr>'
    return '<table border="1" cellpadding="1" style="border-collapse:collapse;text-align:center;font-size:.84em;line-height:1.03;margin:.1em 0 .15em">' + r(head, 1) + ''.join(r(x, 0) for x in rows) + '</table>'
def dt(cols, rows, data, corner='', **k): return dict(k='datatable', cols=cols, rows=rows, data=data, corner=corner, **k)
def tab(head, rows, hi=(), y=8):
    """the table as a picture; hi = cells to light up (row, column), row 0 = the names"""
    A = [head] + rows; n = len(head); w0 = 62; w = (208 - w0) / (n - 1); h = min(28, 112 / len(A)); o = ''
    for i, L in enumerate(A):
        for j, x in enumerate(L):
            X, W = (6, w0) if not j else (6 + w0 + (j - 1) * w, w); f = YE if (i, j) in hi else '#EAF1FB' if not i or not j else '#fff'
            o += rect(round(X, 1), round(W, 1), round(y + i * h, 1), h, f, str(x), '#111', fit(str(x), W - 10, 15))
    return o
CVT = lambda w: (['Point to the numbers in the table.', 'Make each number with counters.', w], ['Circle the numbers you need.', 'Draw a bar model.', w])


# ------------------------------------------------------------------ sums and differences from a table
DS = [('Fruit', 'Children', ['Apple', 'Banana', 'Grape', 'Mango'], 'children chose {x}', 'children', 'chose', 'How many {w} children chose {x} than {y}?', 'How many children chose a fruit in all?', 'How many {w} children chose {x} and {z} together than {y}?'),
      ('Day', 'Books', ['Sunday', 'Monday', 'Tuesday', 'Thursday'], '', 'books', '', 'How many {w} books on {x} than on {y}?', 'How many books were read in all?', 'How many {w} books on {x} and {z} together than on {y}?'),
      ('Team', 'Points', ['Team A', 'Team B', 'Team C', 'Team D'], '', 'points', '', 'How many {w} points does {x} have than {y}?', 'Find how many points there are in all.', 'Find how many {w} points {x} and {z} have together than {y}.'),
      ('Car', 'Cars', ['Red', 'Blue', 'White', 'Black'], '', 'cars', '', 'How many {w} {x} cars are there than {y} cars?', 'How many cars are there in all?', 'Find how many {w} {x} and {z} cars there are than {y} cars.'),
      ('Bird', 'Birds', ['Falcon', 'Gull', 'Pigeon', 'Flamingo'], '', 'birds', '', 'How many {w} {x}s were seen than {y}s?', 'How many birds were seen in all?', 'How many {w} {x}s and {z}s together than {y}s?'),
      ('City', 'Hours of sun', ['Doha', 'Muscat', 'Cairo', 'London'], '', 'hours', '', 'How many {w} hours of sun does {x} have than {y}?', 'Find how many hours of sun there are in all.', 'Find how many {w} hours of sun {x} and {z} have together than {y}.'),
      ('Sport', 'Votes', ['Football', 'Tennis', 'Running', 'Swimming'], '', 'votes', '', 'How many {w} votes does {x} have than {y}?', 'How many votes are there in all?', 'How many {w} votes do {x} and {z} have together than {y}?')]
low = lambda i, x: x if DS[i][0] in ('Team', 'Day', 'City') else x.lower()
def tdata(i, kind, V, sw, more=True):
    """V = the numbers; kind diff, all or two"""
    c0, c1, N, _, un, _, q1, q2, q3 = DS[i]; N = N[:len(V)]; hd = [c0] + [x for x in N]; T0 = [c0, c1]; R_ = list(zip(N, V)); H = TB(hd, [[c1, *V]]) if 0 else TB(T0, R_); D = dict(zip(N, V))
    if len(set(V)) < len(V): return None
    if kind == 'all':
        r = sum(V); S_ = V[0] + V[1]; e = ' + '.join(map(str, V)); q = q2; st = ['Find the numbers: ' + ', '.join(f'[[{v}]]' for v in V), f'Add: {V[0]} + {V[1]} = [[{S_}]]', f'Add the rest: {S_} + {" + ".join(map(str, V[2:]))} = [[{r}]]']
        T = [dt([c1], N, [[v] for v in V], c0, totals='cols'), jump('+', r - V[-1], V[-1]), bar('+', r - V[-1], V[-1])]; f = (barn(V, r, 'w'), barn(V, r)); Q = f'{r - V[-1]} + {V[-1]} = ?'; F = f'{e} = {r}'
        C = [('Find the numbers', 'We need {y:all} the numbers.', tab(T0, [list(x) for x in R_], [(k + 1, 1) for k in range(len(V))])), ('Add', f'{{b:{V[0]}}} + {{o:{V[1]}}} = {{y:{S_}}}.', L3(f'{V[0]} + {V[1]}', (f'= {S_}', '#111', 1))), ('Add the rest', f'{S_} + {" + ".join(map(str, V[2:]))} = {{y:{r}}} {un}. {{g:✓}}', f[1])]; ti = 'Find the total'; bad = '“In all” means add {y:every} number in the table.'; y = '“In all” means the total. / I add all the numbers.'; si = f'“{e} is {r}.”'; w = 'Add all the numbers.'
    else:
        N2 = N[:]; sw.shuffle(N2); x, y_ = N2[0], N2[1]; z = N2[2]; a = D[x] + (D[z] if kind == 'two' else 0); b = D[y_]
        if a == b: return None
        wd = 'more' if a > b else 'fewer'
        if kind == 'two' and wd == 'fewer': return None
        r = abs(a - b); q = (q3 if kind == 'two' else q1).format(w=wd, x=low(i, x), y=low(i, y_), z=low(i, z)); A, B = max(a, b), min(a, b); F = f'{A} {M} {B} = {r}'; Q = f'{A} {M} {B} = ?'; T = [bar('-', A, B), jump('-', A, B), col('-', A, B)]
        f = (bar2(A, B, 16, 1), bar2(A, B)); rows = [list(v) for v in R_]; ti = 'Find how many more or fewer' if kind == 'diff' else 'Add, then find the difference'; bad = f'“How many {wd}” means find the {{y:difference}}. Do not add the 2 numbers.' if kind == 'diff' else f'Do not stop at {a}. That is only the first step.'; y = f'“How many {wd}” means the difference. / I subtract the smaller number.' if kind == 'diff' else 'First I add the 2 numbers. / Then I find the difference.'; w = 'Find the difference.'; si = f'“{A} take away {B} is {r}.”'
        if kind == 'diff': st = [f'Read both: [[{D[x]}]], [[{D[y_]}]]', 'Draw 2 bars', f'Subtract: {A} {M} {B} = [[{r}]]']; C = [('Read both', f'{x}: {{b:{D[x]}}}. {y_}: {{o:{D[y_]}}}.', tab(T0, rows, [(N.index(x) + 1, 1), (N.index(y_) + 1, 1)])), ('Draw 2 bars', f'We want the {{y:difference}}.', f[0]), ('Subtract', f'{A} {M} {B} = {{y:{r}}}. {{g:✓}}', f[1])]
        else: st = [f'Add: {D[x]} + {D[z]} = [[{a}]]', f'Other number: [[{b}]]', f'Subtract: {A} {M} {B} = [[{r}]]']; C = [('Add', f'{{b:{D[x]}}} + {{b:{D[z]}}} = {{y:{a}}}.', tab(T0, rows, [(N.index(x) + 1, 1), (N.index(z) + 1, 1)])), ('Other number', f'{y_}: {{o:{b}}}.', f[0]), ('Subtract', f'{A} {M} {B} = {{y:{r}}}. {{g:✓}}', f[1])]
    return G(title=ti, e=F.split(' = ')[0], k=F, t=q + H, S=q, a=f'{r} {un}', A=str(r), F=F, Q=Q, h=st, T=T, f=f, y=y, v=CVT(w), C=C, bad=bad, si=si, u=1, q=True)


# ------------------------------------------------------------------ tables with 2 columns, Grade 4
RT = [('Sport', ['Football', 'Swimming', 'Running'], ['Grade 2', 'Grade 4'], 'children', 'How many more {c} children than {d} children chose {r}?', 'How many {c} children are in the table?', '{n} children chose {r}. How many are in {c}?'),
      ('Day', ['Sunday', 'Monday', 'Tuesday'], ['Books', 'Comics'], 'items', 'How many more {c} than {d} were sold on {r}?', 'How many {c} were sold in all?', '{n} items were sold on {r}. How many were {c}?'),
      ('Class', ['4A', '4B', '4C'], ['Boys', 'Girls'], 'children', 'How many more {c} than {d} are in {r}?', 'How many {c} are there in all?', 'There are {n} children in {r}. How many are {c}?'),
      ('Pool', ['Thursday', 'Friday', 'Saturday'], ['Adults', 'Children'], 'people', 'How many more {c} than {d} swim on {r}?', 'How many {c} swim in all?', '{n} people swim on {r}. How many are {c}?'),
      ('Farm', ['Farm A', 'Farm B', 'Farm C'], ['Goats', 'Camels'], 'animals', 'How many more {c} than {d} does {r} have?', 'How many {c} are there in all?', '{r} has {n} animals. How many are {c}?'),
      ('Shop', ['Shop 1', 'Shop 2', 'Shop 3'], ['Pens', 'Pencils'], 'items', 'How many more {c} than {d} does {r} sell?', 'How many {c} are sold in all?', '{r} sells {n} items. How many are {c}?'),
      ('Trip', ['Museum', 'Zoo', 'Beach'], ['Adults', 'Children'], 'people', 'How many more {c} than {d} go to the {r}?', 'How many {c} go on the trips in all?', '{n} people go to the {r}. How many are {c}?')]
def rtab(i, kind, V, ro, co):
    c0, Rw, Cl, un, q1, q2, q3 = RT[i]; hd = [c0] + Cl; up = i == 0; lw = lambda x: x if up else x.lower(); rn = Rw[ro] if c0 not in ('Trip', 'Sport') else Rw[ro].lower(); u_ = un if up else Cl[co].lower(); x, y_ = V[ro][co], V[ro][1 - co]
    if kind == 'more':
        if x <= y_: return None
        r = x - y_; F = f'{x} {M} {y_} = {r}'; q = q1.format(c=lw(Cl[co]), d=lw(Cl[1 - co]), r=rn); rows = [[Rw[k], *V[k]] for k in range(3)]; f = (bar2(x, y_, 16, 1), bar2(x, y_)); hi = [(ro + 1, 1), (ro + 1, 2)]; st = [f'Find the row: [[{Rw[ro]}]]', f'Read both: [[{x}]], [[{y_}]]', f'Subtract: {x} {M} {y_} = [[{r}]]']; T = [bar('-', x, y_), jump('-', x, y_), col('-', x, y_)]; Q = f'{x} {M} {y_} = ?'
        C = [('Find the row', f'Go across the {{y:{Rw[ro]}}} row.', tab(hd, rows, hi)), ('Read both', f'{Cl[co]}: {{b:{x}}}. {Cl[1 - co]}: {{o:{y_}}}.', f[0]), ('Subtract', f'{x} {M} {y_} = {{y:{r}}}. {{g:✓}}', f[1])]; ti = 'Read a row, then compare'; bad = 'Read the {y:row} name and the {y:column} name before you take a number.'; y = '“How many more” means the difference. / I read the row, then I subtract.'; w = 'Find the difference.'; si = f'“{x} take away {y_} is {r}.”'
    elif kind == 'col':
        L = [V[k][co] for k in range(3)]; r = sum(L); F = ' + '.join(map(str, L)) + f' = {r}'; q = q2.format(c=lw(Cl[co])); rows = [[Rw[k], *V[k]] for k in range(3)]; f = (barn(L, r, 'w'), barn(L, r)); s2 = L[0] + L[1]; st = [f'Find the column: [[{Cl[co]}]]', f'Add: {L[0]} + {L[1]} = [[{s2}]]', f'Add again: {s2} + {L[2]} = [[{r}]]']; T = [dt([Cl[co]], Rw, [[v] for v in L], c0, totals='cols'), bar('+', s2, L[2]), jump('+', s2, L[2])]; Q = f'{s2} + {L[2]} = ?'
        C = [('Find the column', f'Go down the {{y:{Cl[co]}}} column.', tab(hd, rows, [(k, co + 1) for k in range(4)])), ('Add', f'{{b:{L[0]}}} + {{o:{L[1]}}} = {{y:{s2}}}.', L3(f'{L[0]} + {L[1]}', (f'= {s2}', '#111', 1))), ('Add again', f'{s2} + {{r:{L[2]}}} = {{y:{r}}}. {{g:✓}}', f[1])]; ti = 'Find the total of a column'; bad = f'Add only the {{y:{Cl[co]}}} column. Do not add the {Cl[1 - co]} numbers.'; y = 'A column goes down. / I add all the numbers in the column.'; w = 'Add the numbers in the column.'; si = f'“{L[0]} add {L[1]} add {L[2]} is {r}.”'
    else:
        n = x + y_; r = x; F = f'{n} {M} {y_} = {r}'; q = q3.format(n=n, r=rn, c=lw(Cl[co])); rows = [[Rw[k], *[('?' if (k, j) == (ro, co) else V[k][j]) for j in (0, 1)]] for k in range(3)]; f = (barn([y_, x], n, 1, C=(LO, LB), K_=(OR, BL)), barn([y_, x], n, C=(LO, LB), K_=(OR, BL))); st = [f'Find the row: [[{Rw[ro]}]]', f'Known part: [[{y_}]]', f'Subtract: {n} {M} {y_} = [[{r}]]']; T = [bar('-', n, y_), jump('-', n, y_), col('-', n, y_)]; Q = f'{n} {M} {y_} = ?'
        C = [('Find the row', f'The total of the {{y:{Rw[ro]}}} row is {{b:{n}}}.', tab(hd, rows, [(ro + 1, 1), (ro + 1, 2)])), ('Known part', f'{Cl[1 - co]}: {{o:{y_}}}.', f[0]), ('Subtract', f'{n} {M} {y_} = {{y:{r}}}. {{g:✓}}', f[1])]; ti = 'Find a missing number'; bad = f'The total is {n}. The missing number must be {{r:less}} than {n}.'; y = 'I know the total and one part. / So I subtract.'; w = 'Find the missing part.'; si = f'“{n} take away {y_} is {r}.”'
    return G(title=ti, e=F.split(' = ')[0], k=F, t=q + TB(hd, rows) if kind != 'miss' else TB(hd, rows) + q, S=q, a=f'{r} {u_}', A=str(r), F=F, Q=Q, h=st, T=T, f=f, y=y, v=CVT(w), C=C, bad=bad, si=si, u=1, q=True)


# ------------------------------------------------------------------ two-way tables with totals
TW = [('Club', ['Art', 'Chess'], ['Boys', 'Girls']), ('Travel', ['Bus', 'Car'], ['Boys', 'Girls']), ('Fruit', ['Apple', 'Mango'], ['Grade 3', 'Grade 4']), ('Snack', ['Dates', 'Nuts'], ['Class A', 'Class B']), ('Pet', ['Cat', 'Bird'], ['Boys', 'Girls']), ('Drink', ['Water', 'Juice'], ['Adults', 'Children']), ('Shirt', ['Red', 'Blue'], ['Small', 'Large']), ('Room', ['Library', 'Gym'], ['Monday', 'Tuesday'])]
def two2(i, V, kind, pos, pos2=None):
    """V = 2 by 2 numbers. kind part (total − part), total (part + part), both (a, then b with it)"""
    c0, Rw, Cl = TW[i]; g = [[V[0][0], V[0][1], sum(V[0])], [V[1][0], V[1][1], sum(V[1])]]; g.append([g[0][k] + g[1][k] for k in range(3)]); RN, CN = Rw + ['Total'], Cl + ['Total']; hd = [c0] + CN; r0, k0 = pos; x = g[r0][k0]
    A = [row_[:] for row_ in g]; ans = {}
    def put(r, k, nm): ans[nm] = g[r][k]; A[r][k] = nm
    put(r0, k0, 'a')
    if kind == 'part': o1 = g[r0][1 - k0]; W = g[r0][2]; F = f'a = {W} {M} {o1} = {x}'; st = [f'Find the row: [[{RN[r0]}]]', f'Read the total and the part: [[{W}]], [[{o1}]]', f'Subtract: a = {W} {M} {o1} = [[{x}]]']; hi = [(r0 + 1, 1), (r0 + 1, 2), (r0 + 1, 3)]; o_ = ('-', W, o1)
    elif kind == 'total': p, q_ = g[r0][0], g[r0][1]; F = f'a = {p} + {q_} = {x}'; st = [f'Find the row: [[{RN[r0]}]]', f'Find the 2 parts: [[{p}]], [[{q_}]]', f'Add: a = {p} + {q_} = [[{x}]]']; hi = [(r0 + 1, 1), (r0 + 1, 2), (r0 + 1, 3)]; o_ = ('+', p, q_)
    else:
        put(2, k0, 'b'); o1 = g[r0][1 - k0]; W = g[r0][2]; ot = g[1 - r0][k0]; b = g[2][k0]; F = f'a = {x}, b = {b}'; st = [f'Find a: {W} {M} {o1} = [[{x}]]', f'Find b: {ot} + {x} = [[{b}]]', f'Write both: a = [[{x}]], b = [[{b}]]']; o_ = ('+', ot, x); hi = [(r0 + 1, 1), (r0 + 1, 2), (r0 + 1, 3)]
    o, p1, p2 = o_; r = val(p1, o, p2); rows = [[RN[k], *A[k]] for k in range(3)]; tb = TB(hd, rows)
    q = 'Find a and b.' if kind == 'both' else 'Find a.'; f0 = tab(hd, rows, hi); done = [[RN[k], *g[k]] for k in range(3)]; f1 = tab(hd, done, [(r0 + 1, k0 + 1)] + ([(3, k0 + 1)] if kind == 'both' else []))
    aa = [str(g[r][k]) for r in range(3) for k in range(3) if isinstance(A[r][k], str)]; data = [['?' if isinstance(v, str) else v for v in L] for L in A]
    T = [dt(CN, RN, data, c0, answers=[int(z) for z in aa]), bar(o, p1, p2), jump(o, p1, p2)]
    if kind == 'both': C = [('Find a', f'Row {RN[r0]}: {W} {M} {o1} = {{b:{x}}}.', f0), ('Find b', f'Column {CN[k0]}: {ot} + {{b:{x}}} = {{o:{b}}}.', tab(hd, [[v if v != 'a' else x for v in L] for L in rows], [(1, k0 + 1), (2, k0 + 1), (3, k0 + 1)])), ('Write both', f'{{y:a = {x}, b = {b}}}. {{g:✓}}', f1)]; ti = 'Find 2 missing numbers'; bad = 'Start with a row or a column that has only {y:one} missing number.'; y = 'I start where only 1 number is missing. / Then I find the other one.'; si = f'“First a, then b. a is {x} and b is {b}.”'
    elif kind == 'part': C = [('Find the row', f'Look at the {{y:{RN[r0]}}} row.', f0), ('Read the total and the part', f'Total: {{b:{W}}}. Part: {{o:{o1}}}.', barn([o1, x], W, 1, C=(LO, LB), K_=(OR, BL))), ('Subtract', f'a = {W} {M} {o1} = {{y:{x}}}. {{g:✓}}', f1)]; ti = 'Find a missing part'; bad = 'The total is at the {y:end} of the row. Do not add the total.'; y = 'I know the total and one part. / So I subtract.'; si = f'“{W} take away {o1} is {x}.”'
    else: C = [('Find the row', f'Look at the {{y:{RN[r0]}}} row.', f0), ('Find the 2 parts', f'Parts: {{b:{p1}}} and {{o:{p2}}}.', barn([p1, p2], x, 'w')), ('Add', f'a = {p1} + {p2} = {{y:{x}}}. {{g:✓}}', f1)]; ti = 'Find a missing total'; bad = 'Add only the numbers in the {y:same row}.'; y = 'The total is all the parts together. / So I add.'; si = f'“{p1} add {p2} is {x}.”'
    return G(title=ti, e=F, k=F, t=tb + q, S=f'Row {RN[r0]}: {", ".join(str(v) for v in A[r0])}' if kind != 'both' else 'Find a. Then use a to find b.', a=F if kind == 'both' else f'a = {x}', A=str(r), F=F, Q=f'{p1} {SG_[o]} {p2} = ?', h=st, T=T, f=(f0, f1), y=y, v=CVT('Check that the row and the column add up.'), C=C, bad=bad, si=si, q=True)
SG_ = {'+': '+', '-': M, '×': '×'}


# ------------------------------------------------------------------ times
PD = {'in the morning': 'a.m.', 'in the afternoon': 'p.m.', 'in the evening': 'p.m.', 'at night': 'p.m.'}
def face(h, m, y=66, r=58, hands=True, lit=None):
    import math
    P_ = lambda a, l: (110 + l * math.sin(math.radians(a)), y - l * math.cos(math.radians(a))); o = f'<circle cx="110" cy="{y}" r="{r}" fill="#fff" stroke="#222" stroke-width="2.4"/>'
    for i in range(1, 13):
        X, Y = P_(i * 30, r - 12); o += (dot(round(X, 1), round(Y, 1), '', YE, 9.5) if lit == i else '') + tx(round(X, 1), round(Y + 5, 1), i, 14)
    if hands:
        for a, l, k, w in ((h % 12 * 30 + m / 2, r * .46, OR, 5), (m * 6, r * .66, BL, 3.4))[:1 if hands == 'h' else 2]: X, Y = P_(a, l); o += f'<path d="M110 {y}L{X:.1f} {Y:.1f}" stroke="{k}" stroke-width="{w}" stroke-linecap="round"/>'
    return o + f'<circle cx="110" cy="{y}" r="3.5" fill="#222"/>'
def tw(h, m):
    """the time in words"""
    H = h % 12 or 12; N_ = H % 12 + 1; w = {15: 'quarter', 30: 'half'}
    return f'{H} o’clock' if not m else f'{w.get(m, f"{m} minutes")} past {H}' if m <= 30 else f'{w.get(60 - m, f"{60 - m} minutes")} to {N_}'
ck1 = lambda h, m: dict(k='clock', time=f'{h}:{m:02d}')
def min_(m): return nl(0, 60, 15, labels='ends', jumps=[[k * 15, k * 15 + 15, '+15'] for k in range(3)]) if m == 45 else bar('-', 60, m) if m > 30 else nl(0, 60, 5, labels='ends', jumps=[[0, m, f'+{m}']])
def ck2(h, m): return dict(k='clock', time=f'{h}:{m:02d}', to=f'{h % 12 + 1}:00') if m > 30 else dict(k='clock', time=f'{h}:00', to=f'{h}:{m:02d}')
CVK = (['Use a clock with hands.', 'Turn the minute hand and the hour hand.', 'Write the digital time.'], ['Draw a clock face.', 'Draw the minute hand first. Then draw the hour hand.', 'Write the digital time.'])
def dig(h, m, pd):
    """20 minutes to 3 in the afternoon -> 2:40 p.m."""
    N_ = h % 12 + 1; w = tw(h, m); ap = PD[pd]; d = f'{h}:{m:02d}'; a = f'{d} {ap}'; b = 60 - m; to = m > 30
    st = ([f'Find the hour of “to {N_}”: [[{h}]]', f'Find the minutes: 60 {M} {b} = [[{m}]]'] if to else [f'Find the hour of “past {h}”: [[{h}]]', f'Find the minutes: [[{m:02d}]]']) + [f'a.m. or p.m.? [[{a}]]']
    return G(title='Write the digital time', e=f'{w} {pd}', k=('d', h, m), t=f'It is {w} {pd}. Write the digital time.', S=f'{w} {pd}', a=a, F=f'{cap(w)} is {a}'.rstrip('.'), Q=f'{w} = ?', A=d, h=st, T=[ck1(h, m), min_(m)], f=(L3((w, BL)) if 0 else face(h, m, hands=False), face(h, m)), y=('“To” means before the next hour. / I count the minutes from 60.' if to else '“Past” means after the hour. / I write the hour, then the minutes.'), v=CVK, q=False,
             C=[('Find the hour', f'“{"To" if to else "Past"} {N_ if to else h}” is {"before" if to else "after"} {N_ if to else h}. The hour is {{o:{h}}}.', face(h, m, hands='h', lit=h)), ('Find the minutes', f'60 {M} {b} = {{b:{m}}} minutes.' if to else f'{cap(w.split(" past")[0])} past is {{b:{m:02d}}}.', L3(f'60 {M} {b}', (f'= {m}', BL)) if to else L3((f'{h}:{m:02d}', BL))), ('a.m. or p.m.?', f'{pd[0].upper() + pd[1:]} is {{y:{ap}}} It is {a} {{g:✓}}', L3((a, '#111', 1)))], bad=f'{cap(w)} is <b>not</b> {N_}:{b:02d}. “To {N_}” is before {N_}.' if to else 'a.m. is before 12 noon. p.m. is after 12 noon.', si=f'“{cap(w)} is {h} {m if m > 9 else "oh " + str(m)}.”')
def words(h, m):
    N_ = h % 12 + 1; w = tw(h, m); d = f'{h}:{m:02d}'; b = 60 - m; to = m > 30
    if m in (15, 30, 45, 0): return None
    st = [f'Look at the minutes: we say [[{"to" if to else "past"}]]', f'Count the minutes: 60 {M} {m} = [[{b}]]' if to else f'Count the minutes: [[{m}]] past {h}', f'Write the time: [[{w}]]']
    return G(title='Say the time with “past” or “to”', e=d, k=('w', h, m), t=f'Write {d} in words. Use “past” or “to”.', S=d, a=w, F=f'{d} is {w}', Q=f'60 {M} {m} = ?' if to else f'{d} = ?', A=str(b if to else m), h=st, T=[ck2(h, m), min_(m)], f=(face(h, m, hands=False), face(h, m)), y='30 minutes or less is past. / More than 30 minutes is to the next hour.', v=(['Use a clock with hands.', f'Turn the hands to {d}.', 'Say the time with past or to.'], ['Draw a clock face.', f'Draw the hands for {d}.', 'Count the minutes to the nearest hour.']), q=False,
             C=[('Look at the minutes', f'{{b:{m}}} is {"more" if to else "less"} than 30. We say {{y:{"to" if to else "past"}}}.', face(h, m)), ('Count the minutes', f'60 {M} {{b:{m}}} = {{o:{b}}} minutes to {N_}.' if to else f'{{b:{m}}} minutes past {h}.', L3(f'60 {M} {m}', (f'= {b}', OR)) if to else L3((f'{m} minutes', BL))), ('Write the time', f'{{y:{w}}}. {{g:✓}}', L3((f'{b if to else m} minutes', OR if to else BL), (f'{"to " + str(N_) if to else "past " + str(h)}', '#111', 1)))], bad=f'“To” uses the {{y:next}} hour. The next hour after {h} is {N_}.' if to else f'“Past” uses the hour that is {{y:already here}}: {h}.', si=f'“{d} is {w}.”')
def hands(h, m, pd):
    N_ = h % 12 + 1; n = m // 5; ap = PD[pd]; d = f'{h}:{m:02d}'; a = f'{d} {ap}'
    if m % 5 or not m: return None
    return G(title='Use the clock hands', e=d, k=('h', h, m), t=f'The hour hand is between {{o:{h}}} and {{o:{N_}}}. The minute hand is on {{b:{n}}}. It is {pd.replace("in the ", "").replace("at ", "")}. {{y:Write the digital time.}}', a=a, F=f'The time is {a}'.rstrip('.'), Q=f'{n} × 5 = ?', A=str(m), h=[f'Hour hand: after [[{h}]]', f'Minute hand: {n} × 5 = [[{m:02d}]]', f'Write the time: [[{a}]]'], T=[ck1(h, m), dict(k='array', rows=n, cols=5), nl(0, m, 5, labels='ends', jumps=[[k * 5, k * 5 + 5, '+5'] for k in range(n)])], f=(face(h, m, hands=False), face(h, m)), y=f'The short hand shows the hour. / The long hand shows the minutes in 5s.', v=CVK, q=True,
             C=[('Hour hand', f'It is after {{o:{h}}} and before {N_}. The hour is {{o:{h}}}.', face(h, m, lit=h)), ('Minute hand', f'It is on {{b:{n}}}. {n} × 5 = {{b:{m}}} minutes.', face(h, m, lit=n)), ('Write the time', f'It is {{y:{a}}} {{g:✓}}', L3((a, '#111', 1)))], bad=f'The minute hand on {n} means {m} minutes, <b>not</b> {n} minutes.', si=f'“The minute hand is on {n}. That is {m} minutes.”')


# ------------------------------------------------------------------ combinations
SETS = [('shirts', 'caps', 'outfits', '1 shirt and 1 cap'), ('cups', 'juices', 'drinks', '1 cup and 1 juice'), ('sandwiches', 'drinks', 'lunches', '1 sandwich and 1 drink'), ('soups', 'breads', 'meals', '1 soup and 1 bread'), ('pens', 'notebooks', 'sets', '1 pen and 1 notebook'), ('ice cream flavors', 'sauces', 'desserts', '1 flavor and 1 sauce'), ('rides', 'games', 'pairs', '1 ride and 1 game'), ('scarves', 'coats', 'outfits', '1 scarf and 1 coat'), ('main dishes', 'salads', 'meals', '1 main dish and 1 salad'), ('toys', 'boxes', 'gifts', '1 toy and 1 box'), ('frames', 'pictures', 'choices', '1 frame and 1 picture'), ('bikes', 'helmets', 'choices', '1 bike and 1 helmet'), ('cakes', 'candles', 'choices', '1 cake and 1 candle'), ('bags', 'keychains', 'choices', '1 bag and 1 keychain')]
def dots(a, b, y0=12, lab=True):
    """a rows (the first set) of b dots"""
    h = min(24, 104 / a); w = min(26, 180 / b); x0 = 116 - w * (b - 1) / 2; return ''.join(dot(round(x0 + j * w, 1), round(y0 + h * (i + .5), 1), '', O5, min(h, w) * .36) for i in range(a) for j in range(b)) + ''.join(tx(round(x0 - w * .5 - 12, 1), round(y0 + h * (i + .5) + 5, 1), i + 1, 15, BL) for i in range(a) if lab)
def comb(i, a, b):
    x, y_, o, w = SETS[i]; r = a * b; e = f'{a} × {b}'
    return G(title='Count the combinations', e=e, k=frozenset((a, b)), t=f'There are {{b:{a} {x}}} and {{o:{b} {y_}}}. You choose {w}. {{y:How many different {o} are there?}}', a=f'{r} {o}', A=str(r), F=f'{e} = {r}', Q=f'{e} = ?', h=[f'Start with 1: [[{b}]] {y_}', f'Count the groups: [[{a}]]', f'Multiply: {e} = [[{r}]]'], T=[dict(k='array', rows=a, cols=b), dict(k='barmodel', mode='equal', groups=a, each=b, total='?', answer=r), nl(0, r, b, labels='ends', jumps=[[k * b, k * b + b, f'+{b}'] for k in range(a)])], f=(eqb(a, b, r, 'w', lab=f'{a} {x}, {b} each'), dots(a, b)), u=1, q=True, y='Each one goes with every one in the other set. / So I multiply.', v=(['Take cards for the 2 sets.', f'Put 1 card with each of the {b} other cards.', f'Do this {a} times. Count the pairs.'], [f'Draw {a} rows.', f'Draw {b} dots in each row.', 'Each dot is 1 choice.']),
             C=[('Start with 1', f'{w.split(" and ")[0]} goes with {{o:{b}}} {y_}.', dots(1, b)), ('Count the groups', f'There are {{b:{a}}} groups of {{o:{b}}}.', dots(a, b)), ('Multiply', f'{{b:{a}}} × {{o:{b}}} = {{y:{r}}} {o}. {{g:✓}}', L3(e, (f'= {r}', '#111', 1)))], bad=f'Do <b>not</b> add: {a} + {b} = {a + b}. Each one goes with every one in the other set.' if a + b != r else 'Do <b>not</b> add. Multiply.', si=f'“{a} groups of {b} is {r}.”',
             V=lambda v: f'{a} {x} and {b} {y_} make {v} {o}', Z=f'{e} = {r}', w=(f'{a + b}', 'added, but had to multiply'), fix='Each one goes with every one in the other set.', sv=lambda v: f'Solve it yourself: {e} = [[{r}]]')
def combr(i, a, b): g = comb(i, a, b); g.a = str(a * b); return g
def cmiss(i, a, b):
    x, y_, o, w = SETS[i]; r = a * b; f = (eqb(b, a, r, 'e', lab=f'{b} equal groups'), eqb(b, a, r, lab=f'{b} equal groups'))
    return G(title='Find the missing number', e=f'{r} ÷ {b}', k=(r, b), t=f'You choose {w}. There are {{b:{b} {y_}}}. You can make {{o:{r} different {o}}}. {{y:How many {x} are there?}}', a=f'{a} {x}', A=str(a), F=f'{r} ÷ {b} = {a}', Q=f'{r} ÷ {b} = ?', h=[f'Write what you know: ? × {b} = [[{r}]]', f'Divide: {r} ÷ {b} = [[{a}]]', f'Check: {a} × {b} = [[{r}]]'], T=[dict(k='barmodel', mode='equal', groups=b, each='?', total=r, answer=a), dict(k='array', rows=b, cols=a), dict(k='multchart', a=a, b=b)], f=f, u=1, q=True, y='I know the total and one set. / So I divide.', v=([f'Take {r} counters.', f'Share them into {b} equal groups.', 'Count 1 group.'], [f'Draw a bar for {r}.', f'Cut it into {b} equal parts.', 'Find 1 part.']),
             C=[('Write what you know', f'? × {{b:{b}}} = {{o:{r}}}.', L3((f'? × {b} = {r}', '#111'))), ('Divide', f'{{o:{r}}} ÷ {{b:{b}}} = {{y:{a}}}.', f[1]), ('Check', f'{a} × {b} = {r}. {{g:✓}}', dots(b, a, lab=False))], bad=f'{r} is the number of {o}. It is <b>not</b> the number of {x}.', si=f'“{r} divided by {b} is {a}.”')


# ------------------------------------------------------------------ area in 2 parts
def ar(h, L, tot=None, u=''):
    """rectangles side by side; h = the side, L = the widths"""
    s = sum(L); w = [max(.28, x / s) for x in L]; k = 176 / sum(w); x = 34; o = ''
    for i, v in enumerate(L):
        W = w[i] * k; t = tot[i] if tot else ''; o += rect(round(x, 1), round(W, 1), 30, 66, (LB, LO)[i % 2], t, (BL, OR)[i % 2], fit(t, W - 6, 22) if t else 12) + tx(round(x + W / 2, 1), 22, v, 18, (BL, OR)[i % 2]); x += W
    return o + tx(20, 70, h, 18)
def amiss(a, b, p):
    q = b - p
    if q < 2 or p < 1 or p == q or a == p or a == b: return None
    e = f'{a} × {b} = {a} × {p} + {a} × '
    return G(title='Split one side', e=f'{a} × {b}', k=frozenset((a, b)), t=e + '___', S=e + '?', V=lambda v: e + v, a=str(q), h=[f'Find the same side: [[{a}]]', f'Split the other side: {b} = {p} + [[{q}]]', f'Write it: {a} × {b} = {a} × {p} + {a} × [[{q}]]'], T=[bar('-', b, p), pw(b, [p, '?'], q), jump('-', b, p)], f=(ar(a, [p, '?'] and [p, q]).replace(f'>{q}<', '>?<') if q != a else ar(a, [p, q]), ar(a, [p, q], [f'{a}×{p}', f'{a}×{q}'])), Q=f'{b} {M} {p} = ?', y='I split one side into 2 parts. / The other side stays the same.', v=(['Make the rectangle with square tiles.', f'Cut it after {p} columns.', 'Count the columns in each part.'], [f'Draw a rectangle: {a} by {b}.', f'Draw a line after {p}.', 'Write the new side of each part.']), q=False,
             C=[('Find the same side', f'{{y:{a}}} is on both sides of the = sign.', ec(56, (str(a), '#111', 1), (f' × {b}', '#111')) + ec(104, ('= ', '#111'), (str(a), '#111', 1), (f' × {p} + ', '#111'), (str(a), '#111', 1), (' × ?', '#111'))), ('Split the other side', f'{b} = {{b:{p}}} + {{o:{q}}}.', ar(a, [p, q])), ('Write it', f'{a} × {b} = {a} × {{b:{p}}} + {a} × {{o:{q}}}. {{g:✓}}', ar(a, [p, q], [f'{a}×{p}', f'{a}×{q}']))], bad=f'The 2 parts must make {b}: {p} + {q} = {b}.', si=f'“{b} is {p} and {q}.”')
def asplit(a, b, u, p=None):
    p = p or (10 if b > 10 else 5); q = b - p
    if q < 2 or q == p: return None
    r = a * b; e = f'{a} × {b}'; A, B = a * p, a * q
    return G(title='Split a rectangle to find the area', e=e, k=frozenset((a, b)), t=f'Find the area of a rectangle: {a} {u} by {b} {u}. Split {b} into {p} and {q}.', S=f'{a} {u} by {b} {u}', a=f'{r} square {u}', A=str(r), F=f'{e} = {r}', Q=f'{e} = ?', h=[f'Split one side: {b} = {p} + [[{q}]]', f'Find 2 areas: [[{A}]] and [[{B}]]', f'Add the areas: {A} + {B} = [[{r}]] square {u}'], T=[dict(k='areamodel', a=a, b=b, split=[p, q]), dict(k='array', rows=a, cols=b, split=p), bar('+', A, B)], f=(ar(a, [p, q], ['?', '?']), ar(a, [p, q], [A, B])), y='I find the area of each part. / Then I add the 2 areas.', v=(['Make the rectangle with square tiles.', f'Cut it into {a} × {p} and {a} × {q}.', 'Count the tiles in each part. Add.'], [f'Draw a rectangle. Split {b} into {p} and {q}.', 'Write the area in each part.', 'Add the 2 areas.']), q=False,
             C=[('Split one side', f'{b} = {{b:{p}}} + {{o:{q}}}.', ar(a, [p, q])), ('Find 2 areas', f'{a} × {p} = {{b:{A}}}. {a} × {q} = {{o:{B}}}.', ar(a, [p, q], [A, B])), ('Add the areas', f'{{b:{A}}} + {{o:{B}}} = {{y:{r}}} square {u}. {{g:✓}}', L3(f'{A} + {B}', (f'= {r}', '#111', 1)))], bad=f'Multiply {a} by <b>both</b> parts: {p} and {q}.', si=f'“{a} times {p} is {A}. {a} times {q} is {B}. Together, {r}.”')
AS = [('A shape is made of 2 rectangles.', 'Find the area of the shape.', 'cm'), ('A garden has 2 rectangle parts.', 'Find the area of the garden.', 'm'), ('A room has 2 rectangle parts.', 'Find its area.', 'm'), ('A poster has 2 rectangle parts.', 'Find the area of the poster.', 'cm'), ('A pool is made of 2 rectangles.', 'Find the area of the pool.', 'm'), ('A yard is made of 2 rectangles.', 'Find the area of the yard.', 'm'), ('A card has 2 rectangle parts.', 'Find the area of the card.', 'cm')]
def two_r(a, b, d, e_, L):
    A, B = a * b, d * e_; r = A + B; s0, q, u = L
    if A == B or len({a * 100 + b, d * 100 + e_}) < 2: return None
    f = (rect(14, 90, 38, 60, LB, '?', BL, 24) + rect(118, 90, 38, 60, LO, '?', OR, 24) + tx(59, 30, f'{a} × {b}', 17, BL) + tx(163, 30, f'{d} × {e_}', 17, OR), rect(14, 90, 38, 60, LB, A, BL, 24) + rect(118, 90, 38, 60, LO, B, OR, 24) + tx(59, 30, f'{a} × {b}', 17, BL) + tx(163, 30, f'{d} × {e_}', 17, OR))
    return G(title='Add the areas of 2 rectangles', e=f'{A} + {B}', k=(a, b, d, e_), t=f'{s0} One is {{b:{a} {u} by {b} {u}}}. The other is {{o:{d} {u} by {e_} {u}}}. {{y:{q}}}', a=f'{r} square {u}', A=str(r), F=f'{A} + {B} = {r}', Q=f'{A} + {B} = ?', h=[f'First area: {a} × {b} = [[{A}]]', f'Second area: {d} × {e_} = [[{B}]]', f'Add: {A} + {B} = [[{r}]] square {u}'], T=[bar('+', A, B), jump('+', A, B), col('+', A, B)], f=f, u=1, q=True, y='I find the area of each rectangle. / Then I add the 2 areas.', v=(['Make both rectangles with square tiles.', 'Put them next to each other.', 'Count all the tiles.'], ['Draw the 2 rectangles.', 'Write the area in each one.', 'Add the 2 areas.']),
             C=[('First area', f'{a} × {b} = {{b:{A}}}.', f[1].replace(f'>{B}<', '>?<')), ('Second area', f'{d} × {e_} = {{o:{B}}}.', f[1]), ('Add', f'{{b:{A}}} + {{o:{B}}} = {{y:{r}}} square {u}. {{g:✓}}', L3(f'{A} + {B}', (f'= {r}', '#111', 1)))], bad='Area is square units. Multiply the 2 sides of {y:one} rectangle. Do not add the sides.', si=f'“{A} and {B} make {r} square {u}.”'.replace(' cm”', ' centimeters”').replace(' m”', ' meters”').replace('square cm.', 'square centimeters.').replace('square m.', 'square meters.'))


# ------------------------------------------------------------------ patterns
def seqp(L, hi=None, lit=False, sub=None):
    w = 204 / len(L); return ''.join(rect(round(8 + i * w, 1), round(w - 4, 1), 34, 36, '#fff', '', '#111') + (tx(round(6 + i * w + w / 2, 1), 60, x, fit('00', w - 6, 20)) if not (lit and len(str(x)) > 1) else tx(round(6 + i * w + w / 2, 1), 60, x, fit('00', w - 6, 20), OR)) for i, x in enumerate(L)) + (''.join(tx(round(6 + i * w + w / 2, 1), 100, z, 20, RE) for i, z in enumerate(sub)) if sub else '')
def cyc(s, k, n=5):
    L = [s + k * i for i in range(n)]; U = [str(x % 10) for x in L]; a = ', '.join(U); e = f'Start at {s}. Add {k}.'
    if k % 10 == 0 or L[-1] > 99: return None
    return G(title='Find the units digits', e=e, k=('u', s, k), t=f'The rule is: start at {s}, add {k}. Write the units digits of the first {n} numbers.', S=e, a=a, F=f'The units digits are {a}', Q=f'{L[-2]} + {k} = ?', A=str(L[-1]), h=[f'Write the numbers: {L[0]}, {L[1]}, [[{L[2]}]], [[{L[3]}]], [[{L[4]}]]', f'Look at the units digit: it is on the [[right]]', f'Write the digits: [[{a}]]'], T=[dict(k='ruletable', rule=f'+{k}', inputs=L[:-1], outputs=L[1:]) if 0 else nl(L[0], L[-1], k, jumps=[[L[i], L[i + 1], f'+{k}'] for i in range(n - 1)]), dict(k='hundred', shade=L)], f=(seqp(L[:2] + ['?'] * (n - 2)), seqp(L, sub=U)), y='I write the numbers first. / Then I look only at the ones place.', v=([f'Put counters on {L[0]}, {L[1]}, {L[2]} on a hundred chart.', f'Keep adding {k}.', 'Read the last digit of each number.'], ['Write the numbers in a row.', 'Color the last digit of each number.', 'Look for a pattern.']), q=True,
             C=[('Write the numbers', f'Add {{o:{k}}} each time.', seqp(L)), ('Look at the units digit', 'The units digit is the digit on the {y:right}.', seqp(L, sub=U)), ('Write the digits', f'{{y:{a}}}. {{g:✓}}', L3((a, RE, 1)))], bad=f'The units digit of {L[-1]} is <b>{U[-1]}</b>, not {L[-1] // 10}.' if L[-1] > 9 and L[-1] // 10 != L[-1] % 10 else 'The units digit is the ones digit.', si=f'“The units digits are {a}.”')
def par(s, k):
    L = [s + k * i for i in range(4)]; O_ = ['odd' if x % 2 else 'even' for x in L]; a = 'They take turns' if k % 2 else 'All ' + O_[0]; e = f'Start at {s}. Add {k}.'; pk = 'odd' if k % 2 else 'even'
    return G(title='Odd, even or taking turns?', e=e, k=('p', s, k), t=f'The rule is: start at {s}, add {k}. Are the numbers all odd, all even, or do they take turns?', S=e, a=a, F=f'{a}: {", ".join(O_)}', Q=f'{L[2]} + {k} = ?', A=str(L[3]), h=[f'Write the numbers: {L[0]}, {L[1]}, [[{L[2]}]], [[{L[3]}]]', f'Odd or even? {O_[0]}, {O_[1]}, [[{O_[2]}]], [[{O_[3]}]]', f'Say the pattern: [[{a}]]'], T=[nl(L[0], L[-1], k, jumps=[[L[i], L[i + 1], f'+{k}'] for i in range(3)]), dict(k='hundred', shade=L)], f=(seqp(L[:2] + ['?', '?']), seqp(L, sub=O_)), y='I write the numbers. / Then I look at the ones digit: odd or even.', v=([f'Make {L[0]} with cubes in pairs.', f'Add {k} more. Is 1 cube left over?', 'Do it again. Look for a pattern.'], ['Write the numbers in a row.', 'Write O for odd and E for even.', 'Look for a pattern.']), q=True,
             C=[('Write the numbers', f'Add {{o:{k}}} each time.', seqp(L)), ('Odd or even?', 'Odd ends in 1, 3, 5, 7, 9. Even ends in 0, 2, 4, 6, 8.', seqp(L, sub=O_)), ('Say the pattern', (f'We add an {{r:odd}} number. {{y:They take turns}}.' if k % 2 else f'We add an {{r:even}} number. They stay {{y:all {O_[0]}}}.') + ' {g:✓}', L3((a, '#111', 1)))], bad=f'{k} is {pk}, but look at the <b>start number</b> too. ' + (f'The numbers are not all {pk}.' if k % 2 else f'{s} is {O_[0]}, so all the numbers are {O_[0]}.'), si='“Add an odd number: they take turns.”' if k % 2 else f'“Add an even number: they stay {O_[0]}.”')
def nth(s, k, n):
    if k % 2 == 0: return None
    x = s + k * (n - 1); a = 'even' if x % 2 == 0 else 'odd'; b = 'odd' if a == 'even' else 'even'; e = f'Start at {s}. Add {k}.'; L = [s + k * i for i in range(n)]
    return G(title='Is it right?', e=e, k=('n', s, k, n), t=e, S=e, V=lambda v: f'number {n} is {v}. The rule is: start at {s}, add {k}', Z=f'The number is {x}. It is {a}', a=a, F=f'Number {n} is {x}, so it is {a}', Q=f'{L[-2]} + {k} = ?', A=str(x), h=[], sv=lambda v: f'Solve it yourself: number {n} is [[{x}]], [[{a}]]', T=[nl(L[0], L[-1], k, jumps=[[L[i], L[i + 1], f'+{k}'] for i in range(n - 1)]), dict(k='hundred', shade=L)], f=(seqp(L[:2] + ['?'] * (n - 2)), seqp(L)), y='I count on to find the number. / Then I look at the ones digit.', v=(['Use a hundred chart and counters.', f'Start at {s}. Add {k} each time.', f'Stop at number {n}.'], ['Write the numbers in a row.', f'Stop at number {n}.', 'Look at the ones digit.']), w=(b, f'added {k} one time too many'), fix=f'Number {n} means {n - 1} jumps.', q=True)


# ------------------------------------------------------------------ degrees
import math
def ang(d, y=96, lab=None, whole=0, fill=True, x0=110, R_=78):
    """an angle of d degrees from the arm on the right, counterclockwise; whole = 90, 180 or 360 to show what is left"""
    if whole > 180 or d > 180: y, R_ = 68, 58
    P_ = lambda a, l: (x0 + l * math.cos(math.radians(a)), y - l * math.sin(math.radians(a))); o = ''
    def sec(a, b, l, k):
        if b - a >= 360: return f'<circle cx="{x0}" cy="{y}" r="{l}" fill="{k}" stroke="#222" stroke-width="1.4"/>'
        (X, Y), (U, V) = P_(a, l), P_(b, l); return f'<path d="M{x0} {y}L{X:.1f} {Y:.1f}A{l} {l} 0 {int(b - a > 180)} 0 {U:.1f} {V:.1f}Z" fill="{k}" stroke="#222" stroke-width="1.4"/>'
    if whole: o += sec(d, whole, R_ * .72, YE)
    o += sec(0, d, R_ * .72, LB)
    for a in {0, d, whole or 0}: X, Y = P_(a, R_); o += f'<path d="M{x0} {y}L{X:.1f} {Y:.1f}" stroke="#222" stroke-width="3" stroke-linecap="round"/>'
    def lb(a, t, k): X, Y = P_(a, R_ * (.92 if d < 45 and not whole else .44)); return tx(round(X, 1), round(Y + 6, 1), t, 15, k)
    if lab is not None: o += lb(d / 2, lab[0], BL) + (lb((d + whole) / 2, lab[1], '#111') if whole else '')
    return o
TN = {1: 'a quarter turn', 2: 'a half turn', 3: 'a three-quarter turn', 4: 'a full turn'}
def turn(n, kind):
    d = 90 * n; e = f'{n} × 90'
    if kind == 'name': t = f'How many degrees are in {TN[n]}?'; S = TN[n]; a = f'{d}°'
    elif kind == 'right': t = f'How many degrees are {n} right angles?'; S = f'{n} right angles'; a = f'{d}°'
    else: t = f'How many right angles are in {d}°?'; S = f'{d}°'; a = f'{n} right angles' if n > 1 else '1 right angle'
    if n == 1 and kind != 'name': return None
    bk = kind == 'back'
    return G(title='Turns and degrees', e=e, k=(kind, n), t=t, S=S, a=a, A=str(n if bk else d), F=f'{d}° ÷ 90° = {n}' if bk else f'{n} × 90° = {d}°', Q=f'{d} ÷ 90 = ?' if bk else f'{e} = ?', q=False, h=[f'Know the fact: 1 right angle = [[90]]°', f'Count the right angles: [[{n}]]', f'Multiply: {n} × 90 = [[{d}]]°'], T=[dict(k='turns', start='up', turn={1: 'quarter', 2: 'half', 3: 'three-quarter', 4: 'full'}[n], dir='clockwise')] * (kind == 'name') + [dict(k='barmodel', mode='equal', groups=n, each=90, total='?', answer=d), nl(0, d, 90, jumps=[[90 * i, 90 * i + 90, '+90'] for i in range(n)])] * (n > 1 or 1), f=(eqb(n, 90, d, 'w', lab=f'{n} right angle{"s" * (n > 1)}') if not bk else L3((f'{d}°', BL)), ang(d) if 0 else eqb(n, 90, d, lab=f'{n} right angle{"s" * (n > 1)}')), y='A quarter turn is a right angle: 90 degrees. / I count by 90s.', v=(['Stand up and face the board.', 'Make quarter turns. Say 90, 180, 270, 360.', 'Stop at the right turn.'], ['Draw a circle. Cut it into 4 equal parts.', 'Write 90° in each part.', 'Color the parts you need.']),
             C=[('Know the fact', 'A quarter turn is {b:90°}. It is a {y:right angle}.', ang(90, lab=['90°'])), ('Count the right angles', f'{cap(S)} is {{o:{n}}} right angles.' if kind == 'name' else f'There are {{o:{n}}} right angles.' if kind == 'right' else f'Count by 90s to {S}: {{o:{n}}} right angles.', eqb(n, 90, d, 'w', lab=f'{n} right angle{"s" * (n > 1)}')), ('Multiply', f'{{o:{n}}} × {{b:90}} = {{y:{d}°}}. {{g:✓}}', L3(f'{n} × 90', (f'= {d}°', '#111', 1)))], bad='A full turn is <b>360°</b>, not 100°.', si=f'“{" , ".join(str(90 * i) for i in range(1, n + 1)).replace(" ,", ",")} degrees.”')
WH = {90: 'a right angle', 180: 'a half turn', 360: 'a full turn'}
TR = ['A key', 'A fan', 'A wheel', 'A robot', 'A toy car', 'A crane', 'A camera', 'A dial']
def left(d, W, who):
    r = W - d
    if r <= 0 or r == d: return None
    return G(title='Find how many degrees are left', e=f'{W} {M} {d}', k=(d, W), t=f'{who} turns {{b:{d}°}}. {{y:How many more degrees make {{o:{WH[W]}}}?}}'.replace('{o:' + WH[W] + '}', WH[W]), a=f'{r}°', A=str(r), F=f'{W}° {M} {d}° = {r}°', Q=f'{W} {M} {d} = ?', q=True, h=[f'Find the whole: {WH[W]} = [[{W}]]°', f'Draw a bar: the parts are [[{d}]] and ?', f'Subtract: {W} {M} {d} = [[{r}]]°'], T=[bar('-', W, d), jump('-', W, d), col('-', W, d)], f=(barn([d, r], W, 1), barn([d, r], W)), y=f'I know the whole turn and one part. / So I subtract.', v=(['Use 2 paper strips as arms.', f'Open them to {d}°.', f'See how far it is to {WH[W]}.'], [f'Draw a bar for {W}°.', f'Mark {d}°.', 'Find the part that is left.']),
             C=[('Find the whole', f'{cap(WH[W])} is {{o:{W}°}}.', ang(d, whole=W)), ('Draw a bar', f'One part is {{b:{d}}}. The other part is {{y:?}}', barn([d, r], W, 1)), ('Subtract', f'{W} {M} {d} = {{y:{r}°}}. {{g:✓}}', barn([d, r], W))], bad='A right angle is 90°. A half turn is 180°. A full turn is 360°.', si=f'“{W} take away {d} is {r} degrees.”')
def kind_(d):
    if d == 180: return None
    a = 'acute' if d < 90 else 'right' if d == 90 else 'obtuse'
    return G(title='Name the angle', e=f'{d}°', k=d, t=f'An angle is {d}°. Is it acute, right or obtuse?', S=f'An angle of {d}°', a=a, F=f'{d}° is {a}', A=f'{d} {"<" if d < 90 else ">" if d > 90 else "="} 90', Q=f'Compare {d} and 90.', q=True, h=[f'Know 90°: a right angle is [[90]]°', f'Compare with 90°: {d} [[{"<" if d < 90 else ">" if d > 90 else "="}]] 90', f'Name it: [[{a}]]'], T=[dict(k='angle', deg=d), dict(k='angle', deg=d, protractor=True)], f=(ang(90, lab=['90°']), ang(d, lab=[f'{d}°'])), y='I compare the angle with 90 degrees. / Smaller is acute. Greater is obtuse.', v=(['Use the corner of a paper. It is 90°.', f'Open 2 strips to {d}°.', 'Is it smaller or greater than the corner?'], ['Draw a right angle.', f'Draw an angle of about {d}° next to it.', 'Compare the 2 angles.']),
             C=[('Know 90°', 'A right angle is {b:90°}.', ang(90, lab=['90°'])), ('Compare with 90°', f'{{o:{d}}} is ' + ('less than' if d < 90 else 'more than' if d > 90 else 'equal to') + ' {b:90}.', ang(d, lab=[f'{d}°'])), ('Name it', f'{{y:{cap(a)}}} angle. {{g:✓}}', L3(*[(w_, '#111', 1) if on else (w_, '#111') for w_, on in (('less than 90°: acute', d < 90), ('90°: right', d == 90), ('90° to 180°: obtuse', d > 90))]))], bad='A long arm does not make a bigger angle. Look at the degrees.', si=f'“{d} degrees is {"less" if d < 90 else "more"} than 90, so it is {a}.”' if d != 90 else '“90 degrees is a right angle.”')


def lesson(slug):
    m = Mk(slug); r, R = m.r, m.R; it = lambda n: iter(r.sample(range(n), n) + r.sample(range(n), n) + r.sample(range(n), n))
    if 'comparison-sum' in slug:
        D, A, T_ = it(len(DS)), it(len(DS)), it(len(DS)); mk = lambda I, kind, hi, n: (lambda i: lambda: tdata(i, kind, [R(3, hi) for _ in range(n)], r))(next(I))
        t = [m.three([mk(D, 'diff', h, n) for h, n in ((20, 3), (20, 3), (20, 4), (40, 4), (60, 4), (90, 4))]), m.three([mk(A, 'all', h, n) for h, n in ((20, 3), (20, 3), (20, 3), (30, 3), (30, 4), (40, 4))]), m.three([mk(T_, 'two', h, n) for h, n in ((20, 3), (20, 3), (20, 4), (30, 4), (40, 4), (50, 4))])]; ex = [prob(m.pick(mk(D, 'diff', 40, 4))), prob(m.pick(mk(A, 'all', 25, 3)))]
    elif 'read-and-interpret' in slug:
        mk = lambda I, kind, hi: (lambda i: lambda: rtab(i, kind, [[R(8, hi if i != 2 else 17), R(8, hi if i != 2 else 17)] for _ in range(3)], R(0, 3), R(0, 2)))(next(I)); A, B, C = it(7), it(7), it(7); H = (30, 30, 40, 60, 80, 99)
        t = [m.three([mk(A, 'more', h) for h in H]), m.three([mk(B, 'col', h) for h in H]), m.three([mk(C, 'miss', h) for h in H])]; ex = [prob(m.pick(mk(A, 'more', 60))), prob(m.pick(mk(C, 'miss', 60)))]
    elif 'two-way' in slug:
        def mk(I, kind, hi):
            i = next(I); lo = max(4, hi // 5)
            return lambda: (lambda V, p: two2(i, V, kind, p) if len({x for q in V for x in q}) == 4 else None)([[R(lo, hi), R(lo, hi)], [R(lo, hi), R(lo, hi)]], (R(0, 2), 2) if kind == 'total' else (R(0, 3 if kind == 'part' else 2), R(0, 2)))
        A, B, C = it(8), it(8), it(8); H = (20, 20, 30, 40, 50, 80); t = [m.three([mk(A, 'part', h) for h in H]), m.three([mk(B, 'total', h) for h in H]), m.three([mk(C, 'both', h) for h in H])]; ex = [prob(m.pick(mk(A, 'part', 50))), prob(m.pick(mk(B, 'total', 50)))]
    elif 'analogue' in slug:
        pdh = lambda: r.choice([('in the morning', R(6, 12)), ('in the afternoon', R(1, 5)), ('in the evening', R(5, 9)), ('at night', R(9, 12))])
        dg_ = lambda M_: lambda: (lambda p: dig(p[1], r.choice(M_), p[0]))(pdh()); wd = lambda M_: lambda: words(R(1, 13), r.choice(M_)); hd = lambda M_: lambda: (lambda p: hands(p[1], r.choice(M_), p[0]))(pdh())
        t = [m.three([dg_([15, 30]), dg_([40, 50]), dg_([45]), dg_([5, 10]), dg_([55, 35]), dg_([42, 48, 53, 37])]), m.three([wd([10, 20, 25]), wd([40, 50]), wd([35, 55]), wd([5, 20]), wd([52, 47, 39]), wd([18, 27, 12])]), m.three([hd([10, 20]), hd([40, 50]), hd([25, 5]), hd([35, 55]), hd([15, 25]), hd([45, 50])])]; ex = [prob(m.pick(dg_([40, 50, 35]))), prob(m.pick(hd([20, 35, 55])))]
    elif 'correspondence' in slug:
        A, B, C = it(14), it(14), it(14); c1 = lambda I, f_, lo, hi: (lambda i: lambda: (lambda a, b: f_(i, a, b) if a != b else None)(R(lo, hi), R(2, hi)))(next(I)); W = [(2, 6), (2, 6), (3, 7), (3, 8), (4, 9), (5, 10)]
        t = [m.three([c1(A, comb, *w) for w in W]), m.three([c1(B, cmiss, *w) for w in [(2, 7), (2, 7), (3, 8), (4, 9), (4, 10), (5, 11)]]), m.rt([c1(C, combr, *w) for w in [(2, 7), (2, 7), (3, 8), (4, 9), (4, 10), (5, 11)]], lambda s: s.T[0]['rows'] + s.T[0]['cols'] != s.T[0]['rows'] * s.T[0]['cols'])]; ex = [prob(m.pick(c1(A, comb, 3, 7))), prob(m.pick(c1(B, cmiss, 3, 8)))]
    elif 'distributive' in slug:
        am_ = lambda hi: lambda: (lambda b: amiss(R(3, 10), b, 5 if b < 10 else 10))(R(6, hi)); sp = lambda lo, hi: lambda: (lambda b: asplit(R(3, 10), b, r.choice(['cm', 'm'])))(R(lo, hi)); I = it(7); tr_ = lambda hi: (lambda i: lambda: two_r(R(2, hi), R(3, hi), R(2, hi), R(2, hi), AS[i]))(next(I))
        t = [m.three([am_(10), am_(10), am_(10), am_(16), am_(18), am_(20)], lambda s: 1), m.three([sp(6, 10), sp(6, 10), sp(6, 10), sp(11, 16), sp(11, 18), sp(12, 20)]), m.three([tr_(h) for h in (6, 6, 7, 8, 9, 10)])]; ex = [prob(m.pick(sp(11, 17))), prob(m.pick(tr_(8)))]
    elif 'emergent' in slug:
        cy = lambda K_: lambda: cyc(R(1, 10), r.choice(K_)); pr = lambda K_: lambda: par(R(1, 13), r.choice(K_)); nt = lambda lo, hi: lambda: nth(R(1, 9), r.choice([3, 5, 7, 9]), R(lo, hi))
        t = [m.three([cy([5, 4]), cy([2, 6]), cy([4, 8]), cy([3, 7]), cy([9, 11]), cy([12, 15, 8])]), m.three([pr([2, 4]), pr([3, 5]), pr([4, 6]), pr([7, 9]), pr([8, 10]), pr([5, 11])]), m.rt([nt(5, 7), nt(5, 7), nt(6, 9), nt(6, 9), nt(7, 10), nt(7, 10)])]; ex = [prob(m.pick(cy([6, 7, 3]))), prob(m.pick(pr([3, 4, 6, 9])))]
    else:
        J = it(8)
        lf = lambda W, st: (lambda w: lambda: left(R(2, W // st) * st, W, TR[w]))(next(J)); kd = lambda F_: lambda: kind_(F_())
        t = [m.three(TURNS(turn, r)), m.three([lf(90, 10), lf(180, 10), lf(180, 5), lf(360, 10), lf(180, 1), lf(360, 5)]), m.three([kd(lambda: R(6, 17) * 5), kd(lambda: R(19, 35) * 5), kd(lambda: R(100, 175)), kd(lambda: 90), kd(lambda: R(80, 90)), kd(lambda: R(91, 100))])]; ex = [prob(m.pick(lf(180, 10))), prob(m.pick(kd(lambda: R(95, 170))))]
    return m.out(t, ex)
def TURNS(f, r): return [lambda: f(*r.choice([(2, 'name'), (4, 'right'), (2, 'back')]))] + [(lambda x: lambda: f(*x))(x) for x in ((3, 'right'), (3, 'back'), (4, 'name'), (4, 'back'), (3, 'name'))]


LIST = ['g3-comparison-sum-and-difference', 'g3-convert-between-analogue-and-digital-times', 'g3-correspondence-problems', 'g3-distributive-and-additive-area', 'g4-find-emergent-features-e-g-units-digit-cycle', 'g4-read-and-interpret-tables', 'g4-two-way-tables', 'g4-understand-and-use-degrees']
def lessons(): return {s: lesson(s) for s in LIST}
