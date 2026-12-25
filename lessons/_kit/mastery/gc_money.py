"""Mastery Practice: riyals and dirhams, Grade 3. An amount = a whole number of dirhams (QR 5 and 40 dh is 540)."""
from gc_base import *
from gc_place import Ord, dg

def am(x, z=False): q, d = divmod(x, 100); return f'{d} dh' if not q else f'QR {q}' if not d and not z else f'QR {q} and {d} dh'
def bank(x, mx=9):
    """notes and coins for an amount, if they are few"""
    q, d = divmod(x, 100); B, C_ = [], []
    for v in (50, 10, 5, 1):
        while q >= v: B.append(v); q -= v
    for v in (50, 25, 10, 5, 1):
        while d >= v: C_.append(v); d -= v
    return dict(k='coins', bills=B, coins=C_, grade='G3', total=False) if len(B) + len(C_) <= mx else None
def mt(L, op='', res=None, y=30, hi=None, h=30):
    """riyals and dirhams in 2 columns, one amount under the other"""
    o = tx(76, y - 8, 'QR', 15, '#333') + tx(158, y - 8, 'dh', 15, '#333'); Y = y
    if hi is not None: o += hl((30, 116)[hi], y - 2, 84, h * len(L) + 2)
    for i, (q, d) in enumerate(L): o += tx(76, Y + 23, q, 25, (BL, OR, GR)[i % 3]) + tx(158, Y + 23, f'{d:02d}' if isinstance(d, int) else d, 25, (BL, OR, GR)[i % 3]); Y += h
    if op: o += tx(28, Y - h + 23, op, 25) + f'<path d="M20 {Y + 2}H200" stroke="#222" stroke-width="2.2"/>'
    if res: o += hl(38, Y + 6, 158, h) + tx(76, Y + 28, res[0], 25) + tx(158, Y + 28, res[1] if isinstance(res[1], str) else f'{res[1]:02d}', 25)
    return o
dv = lambda x: divmod(x, 100)
CVM = lambda t, u: (['Take play notes and coins.', t, 'Count the riyals. Then count the dirhams.'], ['Draw 2 columns: QR and dh.', u, 'Work in each column.'])
def cal(o, a, b, story=None, right=False):
    r = a + b if o == '+' else a - b
    if r <= 0 or a % 5 or b % 5 or not a % 100 and not b % 100 or a // 100 == 0 or b // 100 == 0: return None
    (qa, da), (qb, db), (qr, dr) = dv(a), dv(b), dv(r); S = '+' if o == '+' else M; x = da + db > 99 if o == '+' else da < db; e = f'{am(a)} {S} {am(b)}'; W = 'Add' if o == '+' else 'Subtract'
    H = ['Line up the money: QR under QR'] + ([f'Add the dirhams: {da} + {db} = [[{da + db}]] dh' + (f' = [[{am(da + db)}]]' if x else ''), f'Add the riyals: {qa} + {qb}' + (' + 1' if x else '') + f' = [[{qr}]]. Answer: [[{am(r)}]]'] if o == '+' else
        [f'Subtract the dirhams: {da + 100 * x} {M} {db} = [[{dr}]]', f'Subtract the riyals: {qa - x} {M} {qb} = [[{qr}]]. Answer: [[{am(r)}]]'])
    top_ = [(qa, da), (qb, db)]; L_ = [(qa - 1, da + 100), (qb, db)] if x and o == '-' else top_; f = (mt(top_, S), mt(L_, S, (qr, dr)))
    mid = (('Add the dirhams', f'{{b:{da}}} + {{o:{db}}} = {{y:{da + db}}} dh.' + (f' {{r:100 dh = QR 1}}, so it is {am(da + db)}.' if x else ''), mt(top_, S, ('?', str(da + db)), hi=1)) if o == '+' else ('Subtract the dirhams', (f'{da} is less than {db}. Change {{r:QR 1}} to {{r:100 dh}}: ' if x else '') + f'{{b:{da + 100 * x}}} {M} {{o:{db}}} = {{y:{dr}}} dh.', mt(L_, S, ('?', dr), hi=1)))
    k = dict(title=f'{W} money', e=e, k=(o, a, b), a=am(r), h=H, T=[z for z in (dict(k='column', op=o, a=a, b=b, mode='steps'), bar(o, a, b), jump(o, a, b)) if z], f=f, Q=f'{a} {S} {b} = ?', A=c(r), F=f'{e} = {am(r)}', y=f'I {W.lower()} dirhams and riyals. / 100 dh is QR 1.', v=CVM(f'Make {am(a)}.' + (f' Add {am(b)}.' if o == '+' else f' Take away {am(b)}. Change QR 1 for 100 dh if you need to.'), f'Write {am(a)} and {am(b)}, one under the other.'),
             C=[('Line up the money', 'Put riyals under riyals and dirhams under dirhams.', mt(top_, S)), mid, (f'{W} the riyals', (f'{qa} + {qb}' + (' + {r:1}' if x else '') if o == '+' else f'{qa - x} {M} {qb}') + f' = {{y:{qr}}}. The answer is {am(r)}. {{g:✓}}', f[1])], bad=('100 dh makes QR 1. Do not write ' + str(da + db) + ' dh.' if x and o == '+' else f'QR 1 is 100 dh, <b>not</b> 10 dh.'), si=f'“{am(a)} {"and" if o == "+" else "take away"} {am(b)} is {am(r)}.”')
    if right:
        if not x: return None
        w = f'QR {qa + qb} and {(da + db) % 100} dh' if o == '+' else f'QR {qa - qb} and {db - da} dh'; return G(**k, w=(w, 'did not add the extra QR 1' if o == '+' else 'took the smaller dirhams from the bigger dirhams'), sv=lambda v: f'Solve it yourself: [[{am(r)}]]', fix='Look at the dirhams.') if qa >= qb else None
    if story: k.update(title='Solve a money problem', t=story[0].replace('{a}', '{b:' + am(a) + '}').replace('{b}', '{o:' + am(b) + '}') + ' {y:' + story[1] + '}', q=True); return G(**k)
    return G(**k, q=False)
MS = [('A juice costs {a}. A sandwich costs {b}.', 'How much do they cost together?', '+'), ('{A} has {a} and spends {b}.', 'How much money is left?', '-'), ('A ball costs {a}. A kite costs {b}.', 'How much more does the ball cost?', '-'), ('{A} saves {a} in May and {b} in June.', 'How much does {A} save altogether?', '+'), ('{A} pays {a}. The book costs {b}.', 'How much change does {A} get?', '-'), ('A pen costs {a}. A ruler costs {b}.', 'How much do they cost together?', '+'), ('{A} has {a}. {B} has {b}.', 'How much more money does {A} have?', '-'), ('{A} buys a cap for {a} and a drink for {b}.', 'How much does {A} pay?', '+')]
def times(k_, a, t):
    q, d = dv(a); r = a * k_; D = d * k_
    if not d or not q: return None
    e = f'{am(a)} × {k_}'
    return G(title='Find the cost of some items', e=e, k=(k_, a), t=f'1 {t[0]} costs {{b:{am(a)}}}. {{y:Find the cost of {k_} {t[1]}.}}', a=am(r), A=c(r), Q=f'{a} × {k_} = ?', F=f'{e} = {am(r)}', q=True, h=[f'Draw the items: {k_} parts of {am(a)}', f'Multiply both parts: QR [[{k_ * q}]] and [[{D}]] dh', f'Put them together: [[{am(r)}]]'], T=[dict(k='barmodel', mode='equal', groups=k_, each=a, total='?', answer=r), dict(k='column', op='×', a=a, b=k_, mode='steps'), nl(0, r, a, labels='ends', jumps=[[i * a, i * a + a, f'+{a}'] for i in range(k_)])], f=(cost(k_, a, None), cost(k_, a, r)),
             y='Each one costs the same, / so I multiply.', v=CVM(f'Make {k_} groups of {am(a)}.', f'Write {am(a)} {k_} times.'), C=[('Draw the items', f'Draw {k_} equal parts. Each one is {{b:{am(a)}}}.', cost(k_, a, None)), ('Multiply both parts', f'{k_} × {q} = {{y:{k_ * q}}} riyals. {k_} × {d} = {{y:{D}}} dirhams.', L3((f'QR {k_ * q}', BL), (f'{D} dh', OR))), ('Put them together', (f'{D} dh is {am(D)}. ' if D > 99 else '') + f'The cost is {{y:{am(r)}}}. {{g:✓}}', cost(k_, a, r))], bad=f'Multiply the riyals <b>and</b> the dirhams.', si=f'“{k_} times {am(a)} is {am(r)}.”')
def cost(k, a, r): w = 200 / k; t = am(a).split(' and '); return ''.join(rect(10 + i * w, w, 50, 46, LB) + tx(10 + w * (i + .5), 70, t[0], fit(t[0], w - 4, 17), BL) + tx(10 + w * (i + .5), 89, t[1], fit(t[1], w - 4, 15), BL) for i in range(k)) + top(10, 210, 44, '?' if r is None else am(r), q=r is None)


def comp(a, b):
    if a == b: return None
    (qa, da), (qb, db) = dv(a), dv(b); S = '<' if a < b else '>'; g = S.replace('<', '&lt;').replace('>', '&gt;'); sq = qa == qb; e1, e2 = am(a), am(b); L = lambda i=None: mt([(qa, da), (qb, db)], hi=i)
    P = tx(110, 40, e1, fit(e1, 200, 21), BL) + tx(110, 78, g, 30, RE) + tx(110, 114, e2, fit(e2, 200, 21), OR); w = 'less' if a < b else 'greater'
    x = G(title='Compare 2 amounts', e=f'{e1}, {e2}', k=frozenset((a, b)), t=f'Write <, > or =. <br>{e1} ___ {e2}', S=f'{e1}, {e2}', a=f'{e1} {S} {e2}', q=False, h=['Line up the money: QR under QR', f'Look at the riyals first: are they the same? [[{"Yes" if sq else "No"}]]', f'Write the sign: {da if sq else qa} [[{S}]] {db if sq else qb}'], T=[dict(k='pvchart', cols=['Th', 'H', 'T', 'O'][-len(str(a)):], digits=str(a)), dict(k='barmodel', mode='compare', a=a, b=b)] + ([nl(*nice(a, b), labels='ends', marks=[a, b])] if abs(a - b) > 9 else []), f=(L(), P), Q=f'Compare {c(a)} and {c(b)}.', F=f'{e1} {S} {e2}', y='I look at the riyals first. / If they are the same, I look at the dirhams.', v=CVM(f'Make {e1} and {e2}.', f'Write {e1} and {e2}, one under the other.'),
             C=[('Line up the money', 'Put riyals under riyals and dirhams under dirhams.', L()), ('Look at the riyals first', f'{{b:{qa}}} and {{o:{qb}}} are the same. Look at the {{y:dirhams}}.' if sq else f'{{b:{qa}}} and {{o:{qb}}} are not the same. Stop here.', L(1 if sq else 0)), ('Write the sign', f'{{b:{da if sq else qa}}} is {w if w == "less" else "more"} than {{o:{db if sq else qb}}}. {{g:✓}}', P)], bad='Look at the <b>riyals</b> first. Dirhams are smaller.' if not sq else f'{min(da, db)} dh is not the same as {min(da, db)}0 dh.' if min(da, db) < 10 else 'The riyals are the same, so the <b>dirhams</b> tell you.', si=f'“{e1} is {w} than {e2}.”')
    x.sy2 = (x.y, f'{e1} is [{w}] than {e2}.'); return x
class MOrd(Ord):
    def __init__(s, L, up): Ord.__init__(s, L, up); s.d = am; s.a = ', '.join(am(x) for x in s.R); s.e = ', '.join(am(x) for x in L)
    def sq(s): return f'Order from {"smallest to greatest" if s.up else "greatest to smallest"}: {", ".join(c(x) for x in s.L)}.'
    def sa(s): return ', '.join(c(x) for x in s.R)
    def how(s): return ['Line up the money: QR under QR', f'Look at the riyals: the {s.w} is [[{am(s.R[0])}]]', f'Write them in order: [[w|{s.a}]]']
    def say(s): return 'I look at the riyals first. / Then I look at the dirhams.'
    def tools(s): return [nl(*nice(min(s.L), max(s.L)), labels='ends', marks=list(s.L)), dict(k='pvchart', cols=['Th', 'H', 'T', 'O'][-len(str(s.L[0])):], digits=s.L[0])]
    def cv(s): return CVM('Make each amount.', 'Write the amounts one under the other.')
    def figs(s): return mt([dv(x) for x in s.L]), ''.join(tx(110, 34 + 38 * i, f'{i + 1}. {am(x)}', 21, dict(zip(s.L, (BL, OR, GR)))[x]) for i, x in enumerate(s.R))
    def cards(s): f = s.figs(); return [('Line up the money', 'Put riyals under riyals.', f[0]), ('Look at the riyals', 'If 2 amounts have the {y:same riyals}, look at the dirhams.', mt([dv(x) for x in s.L], hi=0)), ('Write them in order', f'{cap(s.w)} first: {{y:{am(s.R[0])}}}. {{g:✓}}', f[1])], 'Read the question. Is it {y:smallest} first or {y:greatest} first?', f'“I look at the riyals first. Then I look at the dirhams.”'


def coin(v): return dot(0, 0, '', '#E8D9A8', 15) + tx(0, 5, v, 12)
def money(L, y0=18):
    """notes and coins: [(how many, value, 'QR' or 'dh')], one row for each kind"""
    o = ''; h = 104 / len(L)
    for j, (k, v, u) in enumerate(L):
        Y = y0 + h * j; w = min(42, 200 / k - 3); X = 110 - (w + 3) * k / 2 + 1
        for i in range(k): x = X + i * (w + 3); o += (rect(x, w, round(Y), 26, '#CFE8D5', f'QR {v}', '#111', fit(f'QR {v}', w - 2, 13)) if u == 'QR' else f'<circle cx="{x + w / 2:.1f}" cy="{Y + 13:.1f}" r="{min(16, w / 2):.1f}" fill="#F1E2AE" stroke="#222" stroke-width="1.5"/>' + tx(round(x + w / 2, 1), Y + 17.5, v, 12.5))
    return o
def notes(L, who=None, right=False):
    """[(how many, value, unit)]"""
    q = sum(k * v for k, v, u in L if u == 'QR'); d = sum(k * v for k, v, u in L if u == 'dh'); r = q * 100 + d
    if not d or not q: return None
    W = lambda k, v, u: f'{k} {"note" if u == "QR" else "coin"}{"s" * (k > 1)} of ' + (f'QR {v}' if u == 'QR' else f'{v} dh'); P = [W(*x) for x in L]; t = ', '.join(P[:-1]) + ' and ' + P[-1]; Qs = [x for x in L if x[2] == 'QR']; Ds = [x for x in L if x[2] == 'dh']; h1 = ' + '.join(str(k * v) for k, v, u in Qs); hd = ' + '.join(str(k * v) for k, v, u in Ds)
    H = [f'Count the notes: {h1 if len(Qs) > 1 else f"{L[0][0]} × {L[0][1]}"} = QR [[{q}]]', f'Count the coins: {hd if len(Ds) > 1 else f"{Ds[0][0]} × {Ds[0][1]}"} = [[{d}]] dh', f'Write the amount: [[{am(r)}]]']
    f = (money(L), money(L).replace('', '') if 0 else L3((f'QR {q}', BL), (f'{d} dh', OR), (f'= {am(r)}', '#111', 1)))
    k = dict(title='Count notes and coins', e=t, k=tuple(sorted(L)), a=am(r), A=am(r), h=H, T=[dict(k='coins', bills=[v for k, v, u in L if u == 'QR' for _ in range(k)], coins=[v for k, v, u in L if u == 'dh' for _ in range(k)], grade='G3'), bar('+', q * 100, d), jump('+', q * 100, d)], f=f, Q=f'{q * 100} + {d} = ?', y='I count the riyals first. / Then I count the dirhams.', v=(['Take the play notes and coins.', 'Count the notes: riyals.', 'Count the coins: dirhams.'], ['Draw the notes and coins.', f'Write QR {q}.', f'Write {d} dh.']),
             C=[('Count the notes', f'The notes make {{b:QR {q}}}.', money(L)), ('Count the coins', f'The coins make {{o:{d} dh}}.' + (f' That is {am(d)}.' if d > 99 else ''), L3((f'{hd} dh' if len(Ds) > 1 else f'{Ds[0][0]} × {Ds[0][1]} dh', OR), (f'= {d} dh', OR))), ('Write the amount', f'Riyals, then dirhams: {{y:{am(r)}}}. {{g:✓}}', f[1])], bad=f'{W(*Ds[0])[0].upper() + W(*Ds[0])[1:]} {"is" if Ds[0][0] == 1 else "are"} <b>not</b> {Ds[0][0]} dh. Look at the number on the coin.', si=f'“QR {q}. {d} dh. That is {am(r)}.”', F=f'{t} = {am(r)}')
    k['A'] = c(r)
    if right: w = f'QR {q} and {Ds[0][0]} dh'; return G(**k, w=(w, 'counted the coins, not the dirhams'), sv=lambda v: f'Solve it yourself: QR [[{q}]] and [[{d}]] dh', fix='Look at the number on each coin.') if Ds[0][1] > 1 and d < 100 and len(Ds) == 1 else None
    return G(**k, t=f'{cap(t) if 0 else t} = ___', S=t, V=lambda v: f'{t} = {v}', q=True)
def to_dh(x, right=False):
    q, d = dv(x); m = q * 100; e = am(x)
    if not q or x > 999 and d: return None
    k = dict(title='Change riyals to dirhams', e=e, k=('d', x), a=c(x), T=[bar('+', m, d), jump('+', m, d), col('+', m, d)] if d else [dict(k='pvslide', n=str(q), op='×', by=100), dict(k='barmodel', mode='equal', groups=q, each=100, total='?', answer=x), nl(0, x, 100, jumps=[[i * 100, i * 100 + 100, '+100'] for i in range(q)])], Q=f'{m} + {d} = ?' if d else f'{q} × 100 = ?', h=[f'Know the fact: QR 1 = [[100]] dh', f'Change the riyals: {q} × 100 = [[{c(m)}]]', f'Add the dirhams: {c(m)} + {d} = [[{c(x)}]]' if d else f'Write the unit: [[{c(x)} dh]]'],
             f=(barn([m, d], x, 'w').replace(f'>{c(m)}<', f'>QR {q}<'), barn([m, d], x)) if d else (eqb(q, 100, x, 'w', lab=f'QR {q}'), eqb(q, 100, x, lab=f'QR {q}')), y='QR 1 is 100 dh. / So I multiply the riyals by 100.', v=CVM(f'Take {am(x)}. Change each QR 1 for 100 dh.', f'Write {q} in QR and {d} in dh.'), C=[('Know the fact', '{b:QR 1} = {o:100 dh}.', L3(('QR 1', BL), ('= 100 dh', OR))), ('Change the riyals', f'{{b:QR {q}}} = {q} × 100 = {{y:{c(m)} dh}}.', L3((f'{q} × 100', BL), (f'= {c(m)}', '#111', 1))), ('Add the dirhams', (f'{c(m)} + {{o:{d}}} = {{y:{c(x)} dh}}. {{g:✓}}'), barn([m, d], x)) if d else ('Write the unit', f'QR {q} = {{y:{c(x)} dh}}. {{g:✓}} If there are dirhams, add them: QR {q} and 5 dh = {c(x + 5)} dh.', eqb(q, 100, x, lab=f'QR {q}'))], bad=f'QR {q} and {d} dh is <b>not</b> {q}{d} dh.' if d and d < 10 else 'QR 1 is 100 dh, <b>not</b> 10 dh.', si=f'“QR 1 is 100 dirhams. {e} is {c(x)} dirhams.”')
    if right: w = q * 100 + d * 10 if d < 10 else q * 10 + d; return G(**k, V=lambda v: f'{e} = {v} dh', w=(c(w), f'read {d} dh as {d * 10} dh' if d < 10 else 'used 10, not 100'), sv=lambda v: f'Solve it yourself: {c(m)} + {d} = [[{c(x)}]] dh', fix='QR 1 is 100 dh.') if d else None
    return G(**k, t=f'{e} = ___ dh', S=f'{e} = ? dh', V=lambda v: f'{e} = {v} dh', q=False)
def to_qr(x):
    q, d = dv(x); m = q * 100
    if not q or not d: return None
    return G(title='Change dirhams to riyals', e=f'{x} dh', k=('q', x), t=f'Write {x} dh in riyals and dirhams.', S=f'{x} dh in riyals and dirhams', a=am(x), A=str(d), F=f'{x} dh = {am(x)}', q=False, h=[f'Find the hundreds: {m} dh = QR [[{q}]]', f'Find the rest: {x} {M} {m} = [[{d}]] dh', f'Write both: [[{am(x)}]]'], T=[bar('-', x, m), pw(x, [m, '?'], d), jump('-', x, m)], f=(barn([m, d], x, 1), relab(barn([m, d], x), c(m), f'QR {q}', 80)), Q=f'{x} {M} {m} = ?', y='100 dh make QR 1. / I count the hundreds.', v=CVM(f'Take {x} dh. Change each 100 dh for QR 1.', f'Write {x}. Circle the hundreds.'),
             C=[('Find the hundreds', f'{{b:{m} dh}} is {{b:QR {q}}}.', row(x, 46, 50, {2: BL, 1: OR, 0: OR}, (2,))), ('Find the rest', f'{x} {M} {{b:{m}}} = {{o:{d} dh}}.', barn([m, d], x, 1)), ('Write both', f'{{y:{am(x)}}}. {{g:✓}}', L3(f'{x} dh', (f'= {am(x)}', '#111', 1)))], bad=f'The digits after the hundreds are dirhams. {x} dh is <b>not</b> QR {x}.', si=f'“{m} dirhams is QR {q}. {d} dirhams are left.”')
def rq(x): return (x + 50) // 100
def rline(x, q=True):
    n = x // 100; X = 24 + 172 * (x % 100) / 100; r = rq(x); return '<path d="M8 74H212" stroke="#222" stroke-width="2.2"/>' + ''.join((hl(X_ - 26, 86, 52, 24) if not q and k == r else '') + f'<path d="M{X_} 67v14" stroke="#222" stroke-width="2.2"/>' + tx(X_, 105, f'QR {k}', 17) for X_, k in ((24, n), (196, n + 1))) + '<path d="M110 69v10" stroke="#777" stroke-width="2"/>' + tx(110, 98, '50 dh', 13, '#555') + dot(X, 74, '', B5, 7) + tx(min(max(X, 58), 162), 52, am(x), 16, BL) + ('' if q else arr(X, 34, 196 if r > n else 24, 34, RE) if abs(X - (196 if r > n else 24)) > 14 else '')
def rnd1(x):
    q, d = dv(x); r = rq(x)
    if not q or not d: return None
    e = am(x); up = d >= 50; w = q if up else q + 1
    return G(title='Round to the nearest riyal', e=e, k=('r', x), t=f'Round {e} to the nearest whole riyal.', S=e, V=lambda v: f'{e} rounds to {v}', a=f'QR {r}', q=False, h=[f'Find the 2 riyals: QR [[{q}]] and QR [[{q + 1}]]', f'Look at the dirhams: [[{d}]], so [[{"go up" if up else "stay"}]]', f'Write the riyal: [[QR {r}]]'], T=[dict(k='numberline', **{'from': q}, to=q + 1, step=.1, labels='ends', marks=[x / 100]), dict(k='rounding', n=x, to=100)], f=(rline(x), rline(x, False)), Q=f'Round {x} to the nearest 100.', A=c(r * 100),
             y='I look at the dirhams. / 50 or more goes up.', v=(['Draw a floor number line between the 2 riyals.', f'Stand on {e}.', 'Walk to the nearest riyal.'], [f'Draw a line from QR {q} to QR {q + 1}.', f'Mark {e}.', 'Circle the nearest riyal.']), C=[('Find the 2 riyals', f'{{b:{e}}} is between QR {q} and QR {q + 1}.', rline(x)), ('Look at the dirhams', f'{{o:{d}}} is {"50 or more" if up else "less than 50"}. So we {{y:{"go up" if up else "stay"}}}.', L3((f'{d} dh', OR), ('50 or more: go up', '#111'), ('less than 50: stay', '#111'))), ('Write the riyal', f'{e} is about {{y:QR {r}}}. {{g:✓}}', rline(x, False))], bad=f'“Stay” means the riyals stay {q}. Do <b>not</b> go down to {q - 1}.' if not up else '50 dh is halfway. Halfway goes <b>up</b>.', si=f'“{d} is {"50 or more, so I go up" if up else "less than 50, so I stay"}.”')
def estm(o, a, b, story=None):
    if not a % 100 or not b % 100: return None
    A, B = rq(a), rq(b); E = A + B if o == '+' else A - B; S = '+' if o == '+' else M; W = 'Add' if o == '+' else 'Subtract'; e = f'{am(a)} {S} {am(b)}'
    if E <= 0 or not B or not a // 100 or not b // 100: return None
    f = (L3((am(a), BL), (f'{S} {am(b)}', OR)), L3(f'QR {A} {S} QR {B}', (f'= QR {E}', '#111', 1))); H = [f'Round the first amount: [[QR {A}]]', f'Round the second amount: [[QR {B}]]', f'Add or subtract: {A} {S} {B} = [[QR {E}]]']
    k = dict(title='Estimate a total' if o == '+' else 'Estimate money left', e=e, k=('e', o, a, b), a=f'QR {E}', A=str(E), F=f'QR {A} {S} QR {B} = QR {E}', h=H, T=[bar(o, A, B), jump(o, A, B), dict(k='base10', a=A, b=B, op=o) if 0 else col(o, A, B)], f=f, Q=f'{A} {S} {B} = ?', y=f'I round each price. / Then I {W.lower()}.', v=(['Write each amount on a card.', 'Find the nearest riyal for each card.', f'{W} the 2 new amounts.'], ['Draw a number line for each amount.', 'Circle the nearest riyal.', f'{W} the 2 new amounts.']),
             C=[('Round the first amount', f'{{b:{am(a)}}} is about {{y:QR {A}}}.', rline(a, False)), ('Round the second amount', f'{{o:{am(b)}}} is about {{y:QR {B}}}.', rline(b, False)), ('Add or subtract', f'{W}: QR {A} {S} QR {B} = {{y:QR {E}}}. The exact answer is close. {{g:✓}}', f[1])], bad=f'Round first. Then {W.lower()}.', si=f'“About QR {A} {"and" if o == "+" else "take away"} about QR {B} is about QR {E}.”')
    if story: return G(**{**k, 'title': 'Estimate in a story'}, t=story[0].replace('{a}', f'{{b:{am(a)}}}').replace('{b}', f'{{o:{am(b)}}}') + ' {y:' + story[1] + '} Round to the nearest riyal.', q=True)
    return G(**k, t=f'Estimate to the nearest riyal.<br>{e}', S=e, q=False)
EM = [('A bag costs {a}. A cap costs {b}.', 'Estimate the total cost.', '+'), ('{A} has {a} and spends {b}.', 'Estimate how much is left.', '-'), ('{A} buys a book for {a} and a pen for {b}.', 'Estimate how much {A} pays.', '+'), ('A toy costs {a}. A ball costs {b}.', 'Estimate the difference.', '-'), ('{A} saves {a}. {B} saves {b}.', 'Estimate the total they save.', '+'), ('Lunch costs {a}. A snack costs {b}.', 'Estimate the total cost.', '+'), ('{A} has {a}. A kite costs {b}.', 'Estimate how much is left after {A} buys it.', '-')]


def lesson(slug):
    m = Mk(slug); r, R = m.r, m.R; A5 = lambda lo, hi: R(lo * 20, hi * 20) * 5
    def reg(o, a, b): return (a % 100 + b % 100 > 99) if o == '+' else a % 100 < b % 100
    def cl(o, x, lo=1, hi=9, rt=False, wh=False):
        def g():
            a, b = A5(lo, hi), A5(1, hi); a = a // 100 * 100 if wh else a; return cal(o, a, b, None, rt) if reg(o, a, b) == x and (o == '+' or a > b + 50) else None
        return g
    def st(T_, F):
        it = iter(r.sample(range(len(T_)), len(T_)) + list(range(len(T_))))
        def mk():
            i = next(it); A_, B_ = r.sample(m.who, 2); t = tuple(z.replace('{A}', A_).replace('{B}', B_) for z in T_[i]); return lambda: F(t)
        return mk
    if 'calculate' in slug: t = [m.three([cl('+', False)] * 3 + [cl('+', True)] * 3, lambda s: s.k[1] % 100 and s.k[2] % 100), m.three([cl('-', False), cl('-', False), cl('-', False, 3), cl('-', True, 3), cl('-', True, 3, 10, False, True), cl('-', True, 3)]), m.rt([cl('+', True, rt=True), cl('-', True, 3, rt=True)] * 3, lambda s: s.k[1] % 100 and s.k[2] % 100)]; ex = [prob(m.pick(cl('+', True))), prob(m.pick(cl('-', True, 3, 10, False, True)))]
    elif 'compare' in slug:
        same = lambda: (lambda q: comp(q * 100 + R(5, 100), q * 100 + R(5, 100)))(R(2, 60)); tenx = lambda: (lambda q, d: comp(*r.sample([q * 100 + d, q * 100 + d * 10], 2)))(R(2, 30), R(2, 10)); dq = lambda: (lambda q, p: comp(q * 100 + R(5, 50), p * 100 + R(50, 100)))(R(3, 60), R(2, 60)); swp = lambda: (lambda a, b: comp(a * 100 + b, b * 100 + a))(R(11, 60), R(11, 60))
        def o3(up):
            def g(): q = R(2, 50); L = r.sample([q * 100 + R(1, 10), q * 100 + R(2, 10) * 10, q * 100 + R(11, 99), (q + 1) * 100 + R(1, 100), (q - 1) * 100 + R(1, 100)], 3); return MOrd(L, up)
            return g
        t = [m.three([same, tenx, dq, tenx, same, swp]), m.three([o3(1), o3(1), o3(1), o3(0), o3(0), o3(0)], name='Put 3 amounts in order')]; W = []
        for i in range(7):
            def g():
                x = [(R(1, 3), 5, 'QR'), (R(1, 5), r.choice([10, 25, 50]), 'dh')]; y = [(R(4, 10), 1, 'QR'), (R(1, 5), r.choice([10, 25, 50]), 'dh')]; (x := x), (y := y); L = [x, y]; r.shuffle(L); return whom(L[0], L[1], *r.sample(m.who, 2))
            W.append(m.pick(g))
        t.append(dict(name='Who has more money?', chart=chA(W[0]), finish=[prob(W[1], 1, True), prob(W[2], 0, True)], own=[prob(x) for x in W[3:]])); ex = [prob(m.pick(tenx)), prob(m.pick(o3(1)))]
    elif 'convert' in slug: d = lambda k: lambda: to_dh(R(2, 10) * 100 + (0 if k == 0 else R(1, 10) if k == 1 else R(2, 20) * 5)); q = lambda z=0: lambda: to_qr(R(1, 10) * 100 + (R(1, 10) if z else R(11, 100))); rt = lambda z: lambda: to_dh(R(2, 10) * 100 + (R(1, 10) if z else R(11, 100)), True); t = [m.three([d(0), d(0), d(2), d(2), d(1), d(2)], lambda s: 1), m.three([q(), q(), q(), q(1), q(), q(1)]), m.rt([rt(1), rt(0)] * 3)]; ex = [prob(m.pick(d(2))), prob(m.pick(q()))]
    elif 'estimate' in slug:
        n1 = lambda: rnd1(R(1, 20) * 100 + R(1, 20) * 5); es = lambda o, hi=10: lambda: estm(o, A5(3, hi), A5(1, hi if o == '+' else 5)); S_ = st(EM, lambda s: estm(s[2], A5(6, 20), A5(2, 6), s)); t = [m.three(n1), m.three([es('+'), es('+'), es('-'), es('+', 20), es('-', 20), es('+', 20)], name='Estimate a total or a difference'), m.three([S_() for _ in range(6)])]; ex = [prob(m.pick(n1)), prob(m.pick(es('+')))]
    elif 'tens-ones' in slug:
        a1 = lambda: notes([(R(2, 9), 1, 'QR'), (R(2, 10), 10, 'dh')]); a2 = lambda: notes([(R(1, 4), 10, 'QR'), (R(1, 6), 1, 'QR'), r.choice([(R(1, 4), 25, 'dh'), (R(2, 8), 10, 'dh'), (1, 50, 'dh')])]); a3 = lambda: notes([(R(1, 4), 10, 'QR'), (R(1, 5), 1, 'QR'), (1, 50, 'dh'), (R(1, 5), 10, 'dh')]); rt = lambda: notes([(R(2, 9), r.choice([1, 5, 10]), 'QR'), (R(2, 9), r.choice([10, 10, 5]), 'dh')], None, True)
        t = [m.three(a1, name='Riyals and 10 dh coins'), m.three([a2, a2, a2, a2, a3, a3], name='Tens, ones and dirhams'), m.rt(rt)]
        for p in t[2]['finish'] + t[2]['own']: p['tools'] = [z for z in p['tools'] if z['k'] != 'coins']       # no Show me for a student's claim
        ex = [prob(m.pick(a1)), prob(m.pick(a2))]
    else:
        def F(o): return lambda t: (lambda a, b: cal(o, a, b, t) if (o == '+' or a > b + 100) else None)(A5(3, 12) if o == '+' or r.random() < .6 else R(4, 13) * 100, A5(1, 8))
        P_, N_ = [x for x in MS if x[2] == '+'], [x for x in MS if x[2] == '-']; P_ += [('A bus ticket costs {a}. A snack costs {b}.', 'How much do they cost together?', '+'), ('{A} has {a}. {B} has {b}.', 'How much money do they have together?', '+'), ('A comb costs {a}. A soap costs {b}.', 'How much do they cost together?', '+')]; N_ += [('{A} has {a} and gives {b} to a friend.', 'How much money is left?', '-'), ('A game costs {a} in Shop A. It costs {b} in Shop B.', 'How much cheaper is Shop B?', '-'), ('{A} needs {a} for a toy. {A} has {b}.', 'How much more does {A} need?', '-')]
        S1, S2 = st(P_, F('+')), st(N_, F('-')); I = [('pencil', 'pencils'), ('juice', 'juices'), ('banana', 'bananas'), ('sticker', 'stickers'), ('cookie', 'cookies'), ('pen', 'pens'), ('ruler', 'rulers'), ('eraser', 'erasers')]; r.shuffle(I); it = iter(I)
        def tm(lo): x = next(it); return lambda: times(R(2, 6), R(1, 5) * 100 + r.choice([10, 20, 25, 50, 15, 30, 75]), x)
        t = [m.three([S1() for _ in range(6)], name='Find the total'), m.three([S2() for _ in range(6)], name='Find what is left or the difference'), m.three([tm(1) for _ in range(6)])]; ex = [prob(m.pick(S1())), prob(m.pick(S2()))]
    return m.out(t, ex)
def tot(L): return sum(k * v * (100 if u == 'QR' else 1) for k, v, u in L)
def whom(x, y, A, B):
    a, b = tot(x), tot(y)
    if a == b or abs(a - b) > 600: return None
    W = lambda L: ' and '.join(f'{k} {"note" if u == "QR" else "coin"}{"s" * (k > 1)} of ' + (f'QR {v}' if u == 'QR' else f'{v} dh') for k, v, u in L); w = A if a > b else B; S = '<' if a < b else '>'; g = S.replace('<', '&lt;').replace('>', '&gt;'); f = (tx(110, 16, A, 14, '#333') + f'<g transform="translate(0 4) scale(1 .5)"></g>' + sm(x, 22) + tx(110, 80, B, 14, '#333') + sm(y, 86), L3((f'{A}: {am(a)}', BL), (f'{B}: {am(b)}', OR), (f'{w} has more', '#111', 1)))
    return G(title='Who has more money?', e=f'{am(a)} and {am(b)}', k=(a, b), t=f'{{b:{A}}} has {W(x)}. {{o:{B}}} has {W(y)}. {{y:Who has more money?}}', a=f'{w}. {am(a)} {S} {am(b)}', A=f'{c(a)} {S} {c(b)}', F=f'The answer is {w}', q=True, h=[f'Count for {A}: [[{am(a)}]]', f'Count for {B}: [[{am(b)}]]', f'Compare: [[{w}]] has more'], T=[dict(k='compare', a=a, b=b, towers=False), nl(*nice(a, b), labels='ends', marks=[a, b])], f=f, Q=f'Compare {c(a)} and {c(b)}.', y='I count the money of each person. / Then I compare.', v=CVM('Make the money of each person.', f'Write {am(a)} and {am(b)}.'),
             C=[(f'Count for {A}', f'{A} has {{b:{am(a)}}}.', money(x)), (f'Count for {B}', f'{B} has {{o:{am(b)}}}.', money(y)), ('Compare', f'{am(a)} {g} {am(b)}. {{y:{w}}} has more. {{g:✓}}', f[1])], bad='More notes and coins is <b>not</b> always more money. Look at the values.', si=f'“{am(max(a, b))} is more. {w} has more money.”')
def sm(L, y):
    o = ''; n = sum(k for k, _, _ in L); w = min(30, 210 / n - 2); x = 110 - (w + 2) * n / 2
    for k, v, u in L:
        for _ in range(k): o += rect(x, w, y, 20, '#CFE8D5', str(v), '#111', 11) if u == 'QR' else f'<circle cx="{x + w / 2:.1f}" cy="{y + 10}" r="{min(10.5, w / 2):.1f}" fill="#F1E2AE" stroke="#222" stroke-width="1.4"/>' + tx(round(x + w / 2, 1), y + 14, v, 11); x += w + 2
    return o


LIST = ['g3-calculate-with-money-us-dollars-cents', 'g3-compare-amounts-of-money', 'g3-convert-between-pounds-and-pence', 'g3-estimate-with-money-us-dollars-cents', 'g3-pounds-tens-ones-and-pence-us-dollars-cents', 'g3-solve-problems-with-money-us-dollars-cents']
def lessons(): return {s: lesson(s) for s in LIST}
