"""Mastery Practice: adding, subtracting and multiplying in columns, whole numbers and decimals (Tim, 23 Dec: the rest of the lessons).
A lesson = one line in LIST: its operation, the size of its numbers and how many exchanges. Its problems are picked by the lesson's own
name (always the same ones), worked out here, and checked against those rules. Its 3 types: in columns, Is it right?, word problems.
A number is a whole count of its smallest place (4.45 with p = 2 is 445)."""
import json, os, random
from draw import *
from content import Pn as P, M, wbar, gbar

NAMES = [('th', 'thousandths'), ('h', 'hundredths'), ('t', 'tenths'), ('O', 'ones'), ('T', 'tens'), ('H', 'hundreds'), ('Th', 'thousands'), ('TTh', 'ten thousands'), ('HTh', 'hundred thousands')]
ONE = {'thousandths': 'thousandth', 'hundredths': 'hundredth', 'tenths': 'tenth', 'ones': 'one', 'tens': 'ten', 'hundreds': 'hundred', 'thousands': 'thousand', 'ten thousands': 'ten thousand', 'hundred thousands': 'hundred thousand'}
FC = {'th': '#DDEFD9', 'h': '#E3D7F3', 't': LB, 'O': OO, 'T': TT, 'H': HH, 'Th': '#D9ECF7', 'TTh': '#F7DDEB', 'HTh': '#E8E4D0'}
SIGN = {'+': '+', '-': M, '×': '×'}


def fmt(n, p=0):
    s = f'{n:0{p + 1}d}'
    return f'{int(s[:-p]):,}.{s[-p:]}' if p else f'{n:,}'


def trim(n, p):
    """a decimal as it is written in a problem: no 0 at the end"""
    while p and n % 10 == 0: n, p = n // 10, p - 1
    return fmt(n, p)


def name(i, p): return NAMES[3 - p + i][1]
def u(n, w): return f'{n} {ONE[w] if n == 1 else w}'
def cap(s): return s[0].upper() + s[1:]


def work(op, a, b):
    """each place from the right: its top digit, bottom digit, what comes in, the written digit and what goes on"""
    out = []
    if op == '×':
        c = 0
        for d in reversed(str(a)):
            t = int(d) * b + c; out.append(dict(x=int(d), y=b, c=c, t=t, d=t % 10, o=t // 10)); c = t // 10
        return out
    n = max(len(str(a)), len(str(b))); X = [a // 10 ** i % 10 for i in range(n)]; Y = [b // 10 ** i % 10 for i in range(n)]
    if op == '+':
        c = 0
        for x, y in zip(X, Y):
            t = x + y + c; out.append(dict(x=x, y=y, c=c, t=t, d=t % 10, o=t // 10)); c = t // 10
        return out
    T_ = X[:]; ex = [0] * n
    for i in range(n):
        if T_[i] < Y[i]:
            j = i + 1
            while T_[j] == 0: T_[j] = 9; j += 1
            T_[j] -= 1; T_[i] += 10
            for k in range(i, j): ex[k] = 1
        out.append(dict(x=X[i], y=Y[i], t=T_[i], d=None, o=ex[i]))
    for i, w in enumerate(out): w['t'] = T_[i]; w['d'] = T_[i] - Y[i]; w['o'] = ex[i]
    assert sum(w['d'] * 10 ** i for i, w in enumerate(out)) == a - b
    return out


def solve(op, a, b): return a + b if op == '+' else a - b if op == '-' else a * b
def exchanges(op, a, b): return sum(1 for i, w in enumerate(work(op, a, b)) if w['o'] and not (op != '-' and i == len(work(op, a, b)) - 1))


def grid(op, a, b, p=0, show=0, lit=(), zero=None, w=220, h=128, top=True, empty=False):
    """the column method. show = how many places are done from the right; lit = places in color; zero = 'a' or 'b': its last place is
    a 0 written in to line up; empty = the chart with no numbers yet: the child lines them up"""
    W, r = work(op, a, b), solve(op, a, b); n = max(len(str(a)), len(str(b)), len(str(r)) if show else 0, p + 1); full = show >= len(W)
    s = min(32, (w - 40) / (n + (.42 if p else 0))); pt = s * .42 if p else 0
    x0 = (w - n * s - pt) / 2 + 12; X = lambda i: x0 + (n - 1 - i) * s + (pt if p and i < p else 0)
    y = 4; up = 16 if op == '-' else 0; o = ''
    R = [y + 18 + up + 23 + k * 27 + (k == 2) * 5 for k in range(3)]; ly = R[1] + 8
    for i in range(n):
        k = NAMES[3 - p + i][0]
        o += f'<rect x="{X(i):.1f}" y="{y}" width="{s:.1f}" height="18" fill="{FC[k]}" stroke="#777" stroke-width="1"/>' + tx(X(i) + s / 2, y + 14, k, 13 if len(k) < 2 else 11)
        if i in lit: o += f'<rect x="{X(i):.1f}" y="{y + 18}" width="{s:.1f}" height="{R[2] + 6 - y - 18}" fill="{FC[k]}" opacity=".6"/>'
    fz = min(25, s * .85)
    ch = lambda i, k, d, c='#111': tx(X(i) + s / 2, R[k], d, round(fz, 1), c)
    for k, v in () if empty else ((0, a), (1, b)):
        z = zero == 'ab'[k]
        for i in range(max(len(str(v)), p + 1) if op != '×' or k == 0 else 1): o += ch(i, k, v // 10 ** i % 10, RE if z and i == 0 else '#111')
    if p and not empty:
        q = X(p - 1) - pt / 2
        for k in range(2 if op != '×' else 1): o += tx(q, R[k], '.', round(fz, 1))
        if show or op != '×': o += tx(q, R[2], '.', round(fz, 1))
    o += tx(x0 - 14, R[1], SIGN[op], 22) + f'<line x1="{x0 - 24:.1f}" x2="{x0 + n * s + pt:.1f}" y1="{ly}" y2="{ly}" stroke="#111" stroke-width="2.4"/>'
    for i in range(min(show, len(W))):
        if not (op == '-' and full and i >= max(len(str(r)), p + 1)): o += ch(i, 2, W[i]['d'])
        if op != '-' and W[i]['o']:
            if i == len(W) - 1: o += ch(i + 1, 2, W[i]['o'])
            else: o += tx(X(i + 1) + s / 2, R[2] + 20, W[i]['o'], 15, RE)
    if op == '-':                             # the top digits as they are after the exchanges made so far
        T_ = [w['x'] for w in W]
        for i in range(min(show, len(W))):
            if T_[i] < W[i]['y']:
                k = i + 1
                while T_[k] == 0: T_[k] = 9; k += 1
                T_[k] -= 1; T_[i] += 10
        for j, t in enumerate(T_):
            if t != W[j]['x']:
                o += f'<line x1="{X(j) + s * .22:.1f}" y1="{R[0] + 2}" x2="{X(j) + s * .78:.1f}" y2="{R[0] - 18}" stroke="{RE}" stroke-width="2"/>' + tx(X(j) + s / 2, R[0] - 22, t, 15, RE)
    return svg(R[2] + (24 if op != '-' else 8), o, w)


# ------------------------------------------------------------------ the numbers
def pick(rng, L, seen):
    """two numbers that follow the lesson's rules"""
    op, p = L['op'], L.get('p', 0)
    for _ in range(200000):
        a = rng.randrange(10 ** (L['a'] - 1), 10 ** L['a']); lb = rng.choice(L['b']) if op != '×' else 1
        b = rng.randrange(3 if op == '×' else 10 ** (lb - 1), 10 ** lb)
        z = None
        if L.get('mix'):                      # different numbers of decimal places: one of them ends in 0
            z = 'a' if rng.random() < (.65 if op == '-' else .5) else 'b'
            if z == 'a': a = a // 10 * 10
            else: b = b // 10 * 10
        if op == '×' and b * (a // 10 ** (L['a'] - 1)) < 10 and rng.random() < .7: continue
        o = op
        if op == '±': o = rng.choice('+-') if L.get('last') is None else L['last']
        if o == '-' and a <= b * 1.1: continue
        A, B = str(a), str(b)
        if not z and p and (a % 10 == 0 or b % 10 == 0): continue
        if z and (a // 10 % 10 == 0 or b // 10 % 10 == 0 or (a % 10 == 0 and b % 10 == 0)): continue
        if A.count('0') > (2 if z == 'a' else 1) or (o != '×' and B.count('0') > 1 + (z == 'b')): continue
        if o != '×' and L['a'] < 5 and len(set(A.replace('0', ''))) < 2: continue
        if exchanges(o, a, b) not in L['ex']: continue
        if o == '+' and len(str(a + b)) > L['a'] + (1 if L.get('grow') else 0): continue
        if o != '×' and solve(o, a, b) % 10 == 0 and rng.random() < .8: continue
        if (a, b) in seen or any(a == s[0] or b == s[1] and o != '×' for s in seen): continue
        seen.add((a, b)); return o, a, b, z
    raise SystemExit(f'no numbers for {L}')


def txt(L, o, a, b): p = L.get('p', 0); f = trim if p else fmt; return f'{f(a, p)} {SIGN[o]} {f(b, p) if o != "×" else b}'
def ansT(L, o, a, b): p = L.get('p', 0); return (trim if p else fmt)(solve(o, a, b), p)


def r1(n):
    k = 10 ** (len(str(n)) - 1); return (n + k // 2) // k * k


def tools(L, o, a, b, word=False):
    p, c = L.get('p', 0), solve(o, a, b); f = (lambda n: fmt(n, p).replace(',', '')) if p else (lambda n: n)
    t = [dict(k='column', op=o, a=str(f(a)), b=str(f(b)) if o != '×' else str(b), mode='steps')]
    if o == '×': return t + [dict(k='areamodel', a=a, b=b, split='place'), dict(k='barmodel', mode='equal', groups=b, each=a, total='?', answer=c)]
    num = lambda n: float(trim(n, p).replace(',', '')) if p else n
    bar = dict(k='barmodel', mode='partwhole', whole='?', parts=[num(a), num(b)], answer=num(c)) if o == '+' else dict(k='barmodel', mode='partwhole', whole=num(a), parts=[num(b), '?'], answer=num(c))
    if L['a'] <= 4: t.append(dict(k='base10', a=f(a), b=f(b), op=o, **(dict(whole='flat') if p else {})))
    t.append(bar)
    if L['a'] > 4:
        k = max(len(str(a)), len(str(c))); st = 10 ** (len(str(max(a, c))) - 1); hi = (max(a, c) // st + 1) * st
        t.append(dict(k='numberline', **{'from': 0}, to=hi, step=st, jumps=[[a, c, (o if o == '+' else M) + fmt(b)]]))
    return t


def say(o, w):
    e = any(x['o'] for x in w[:-1] if x)
    if o == '+': return 'I start on the right. / 10 in one place / makes 1 in the next place.' if e else 'I line up the places. / I start on the right.'
    if o == '-': return 'I start on the right. / Not enough? I exchange.' if e else 'I line up the places. / I start on the right.'
    return 'I multiply the ones first. / Then the next place. / I add the extra.'


def cv(L, o, a, b, z=None):
    A, B = txt(L, o, a, b).split(f' {SIGN[o]} ')
    if o == '×': return ([f'Make {b} groups of {A} with place value counters.', 'Count the ones. Exchange 10 for 1 of the next place.', 'Do the same for each place.'], [f'Draw a box. Split {A} by place.', f'Multiply each part by {b}.', 'Add the parts.'])
    if o == '+': return ([f'Build {A} on a place value mat.', f'Build {B} under it.', 'Join each place. Exchange 10 for 1 of the next place.'], [f'Draw a bar with 2 parts: {A} and {B}.', 'The whole is the question.', 'Add in columns.'])
    return ([f'Build {A} on a place value mat.', f'Take away {B}. Start on the right.', 'Not enough? Exchange 1 of the next place for 10.'], [f'Draw a bar. The whole is {A}.', f'One part is {B}. The other part is the question.', 'Subtract in columns.'])


def how(L, o, a, b, z):
    """3 steps, one for each card of chartA: line up; the place that exchanges (or the first place); finish and check"""
    p, W = L.get('p', 0), work(o, a, b); R = ansT(L, o, a, b); A, B = txt(L, o, a, b).split(f' {SIGN[o]} '); f = trim if p else fmt; w = W[0]
    est = f'{f(r1(a), p) if p else f(r1(a))} {SIGN[o]} {b if o == "×" else f(r1(b), p) if p else f(r1(b))} = [[{f(solve(o, r1(a), b if o == "×" else r1(b)), p)}]]'
    if o == '×':
        x = W[1]
        return [f'Multiply the ones: {b} × {w["x"]} = [[{w["t"]}]]', f'Multiply the tens: {b} × {x["x"]}' + (f' + {{r:{x["c"]}}}' if x['c'] else '') + f' = [[{x["t"]}]]', f'Finish and check: [[{R}]]. {est}']
    ex = [i for i, v in enumerate(W[:-1]) if v['o'] and (o == '+' or v['x'] < v['y'])]; i = ex[0] if ex else 0; w = W[i]; n = name(i, p)
    line = f'Line up: write {trim(a if z == "a" else b, p)} as [[{fmt(a if z == "a" else b, p)}]]' if z else f'Line up: put the points in line' if p else f'Line up: ones under ones'
    if o == '+': return [line, ('Add and exchange' if ex and 0 not in L['ex'] else 'Add each place') + f': {n} {w["x"]} + {w["y"]}' + (f' + {{r:{w["c"]}}}' if w['c'] else '') + f' = [[{w["t"]}]]', f'Finish and check: [[{R}]]. {est}']
    return [line, ('Exchange' if ex else 'Subtract each place') + f': {n} ' + (f'{{r:{w["t"]}}}' if ex else str(w['x'])) + f' {M} {w["y"]} = [[{w["d"]}]]', f'Finish and check: [[{R}]] + {B} = {A}']


def calc(L, n, done=0, pic=False):
    o, a, b, z = n; H = how(L, o, a, b, z)
    sh = done if o == '×' else 0        # step 1 is "Line up" (the numbers in the chart), or the ones of a multiplication
    return P(txt(L, o, a, b) + ' =', H, ansT(L, o, a, b), tools(L, o, a, b), (say(o, work(o, a, b)), f'{txt(L, o, a, b)} = [{ansT(L, o, a, b)}].'), cv(L, o, a, b), done=done,
             pic=grid(o, a, b, L.get('p', 0), sh, zero=z if done or not z else None, w=230, empty=not done and o != '×') if pic else '')


# ------------------------------------------------------------------ Is it right? (a mistake students really make)
def wrong(L, n, rng):
    """(the wrong answer, why)"""
    o, a, b, z = n; p, W, r = L.get('p', 0), work(o, a, b), solve(o, a, b)
    ex = [i for i, w in enumerate(W[:-1]) if w['o']]
    if o == '+' and ex and not (z and rng.random() < .5):
        i = ex[0]; return r - 10 ** (i + 1), f'forgot the 1 {ONE[name(i + 1, p)]}'
    if o == '×' and ex:
        i = ex[0]; c = W[i]['o']; return r - c * 10 ** (i + 1), f'forgot the {u(c, name(i + 1, p))}'
    if o == '-' and ex and not (z and a % 10 == 0 and rng.random() < .5):
        lo = [i for i, w in enumerate(W) if w['x'] < w['y']][0]; X, Y = W[lo]['x'], W[lo]['y']
        v = sum((abs(w['x'] - w['y']) if i == lo else w['x'] - w['y'] if i == lo + 1 and W[lo + 1]['x'] >= w['y'] else w['d']) * 10 ** i for i, w in enumerate(W))
        return v, f'did not exchange for the {name(lo, p)}'
    if z:                                      # the last digits lined up, not the points
        s = b // 10 if z == 'b' else a // 10
        v = solve(o, a, s) if z == 'b' else solve(o, s, b)
        return (v, 'did not line up the points') if v > 0 else (None, '')
    k = len(str(a)) - len(str(b))               # no exchange: the numbers start at the left
    return solve(o, a, b * 10 ** k), 'did not line up the ones'


WHO = ['Omar', 'Reem', 'Hamad', 'Noor', 'Ali', 'Sara', 'Yusuf', 'Huda', 'Khalid', 'Mariam', 'Nasser', 'Aisha']


def right(L, n, who, ok, rng, done=0):
    o, a, b, z = n; p = L.get('p', 0); R = ansT(L, o, a, b); e = txt(L, o, a, b)
    v, why = wrong(L, n, rng); C = R if ok else (trim if p else fmt)(v, p)
    assert ok or (C != R and v > 0), (n, v)
    y = 'My answer is the same.' if ok else f'{who} {why}.'
    return P(f'{who} says {e} = {C}. Is {who} right?', [f'Solve it yourself: {e} = [[{R}]]', 'Compare: [[' + ('match' if ok else 'do not match') + ']]', f'Say why: [[w|{y}]]'],
             f'Yes. {e} = {R}.' if ok else f'No. {e} = {R}. {y}', tools(L, o, a, b), ('I solve it myself. / Then I compare.', f'{e} = [{R}]. / {who} is [{"right" if ok else "not right"}].'), cv(L, o, a, b), q=True, done=done, pic=grid(o, a, b, p, 9, zero=z, w=230) if done else '')


# ------------------------------------------------------------------ word problems: {a} {b}; the unit; '$' = QR before the number
BIG = {'+': [('{A school} has {a} books. It buys {b} more books.', 'How many books are there now?', 'books'), ('A farm sells {a} eggs in May and {b} eggs in June.', 'How many eggs in all?', 'eggs'),
             ('{a} people visit a museum on Friday. {b} people visit on Saturday.', 'How many people in all?', 'people'), ('A plane flies {a} km. Then it flies {b} km more.', 'How far does it fly in all?', 'km'),
             ('A shop makes QR {a} on Monday and QR {b} on Tuesday.', 'How much in all?', 'QR'), ('A baker makes {a} loaves in one week and {b} loaves in the next week.', 'How many loaves in all?', 'loaves'),
             ('One truck carries {a} kg of rice. Another truck carries {b} kg.', 'What is the total mass?', 'kg'), ('Team A scores {a} points. Team B scores {b} points.', 'How many points in all?', 'points')],
       '-': [('A farm has {a} eggs. It sells {b} eggs.', 'How many eggs are left?', 'eggs'), ('A school has {a} pencils. Students use {b} pencils.', 'How many pencils are left?', 'pencils'),
             ('A family has QR {a}. They spend QR {b}.', 'How much is left?', 'QR'), ('A stadium has {a} seats. {b} seats are full.', 'How many seats are empty?', 'seats'),
             ('Team A scores {a} points. Team B scores {b} points.', 'How many more points does Team A score?', 'points'), ('A road is {a} m long. Workers fix {b} m.', 'How many meters are left?', 'm'),
             ('A library has {a} books. {b} of them are in Arabic.', 'How many books are not in Arabic?', 'books'), ('A tank holds {a} L of water. {b} L are used.', 'How much water is left?', 'L')],
       '×': [('A school buys {b} boxes. Each box has {a} pencils.', 'How many pencils in all?', 'pencils'), ('One laptop costs QR {a}. A school buys {b} laptops.', 'How much do they pay?', 'QR'),
             ('A plane flies {a} km every day.', 'How far does it fly in {b} days?', 'km'), ('One library has {a} books. There are {b} libraries the same size.', 'How many books in all?', 'books'),
             ('A farm packs {b} trucks. Each truck carries {a} eggs.', 'How many eggs in all?', 'eggs'), ('A factory makes {a} toys every hour.', 'How many toys does it make in {b} hours?', 'toys'),
             ('One box has a mass of {a} g. There are {b} boxes.', 'What is the total mass?', 'g'), ('A stadium has {b} parts. Each part has {a} seats.', 'How many seats in all?', 'seats')]}
DEC = {'+': [('A ribbon is {a} m long. Another ribbon is {b} m long.', 'How long are they in all?', 'm'), ('A juice costs QR {a}. A cake costs QR {b}.', 'How much do they cost in all?', 'QR'),
             ('Sara runs {a} km. Then Sara runs {b} km more.', 'How far does Sara run in all?', 'km'), ('One bag has a mass of {a} kg. Another bag has a mass of {b} kg.', 'What is the total mass?', 'kg'),
             ('A pitcher holds {a} L. A bucket holds {b} L.', 'How much do they hold in all?', 'L'), ('A plant is {a} cm tall. It grows {b} cm.', 'How tall is it now?', 'cm'), ('Ali walks {a} km to school and {b} km to the shop.', 'How far in all?', 'km')],
       '-': [('A rope is {a} m long. Omar cuts off {b} m.', 'How much rope is left?', 'm'), ('Huda has QR {a}. Huda spends QR {b}.', 'How much is left?', 'QR'),
             ('A tank holds {a} L of water. {b} L are used.', 'How much water is left?', 'L'), ('A big bag has a mass of {a} kg. A small bag has a mass of {b} kg.', 'What is the difference?', 'kg'),
             ('Noor walks {a} km. Reem walks {b} km.', 'How much farther does Noor walk?', 'km'), ('A plank is {a} m long. A worker cuts off {b} m.', 'How long is it now?', 'm'), ('A pen is {a} cm long. A crayon is {b} cm long.', 'How much longer is the pen?', 'cm')]}


def word(L, n, S, done=0):
    o, a, b, z = n; s, q, un = S; A, B = txt(L, o, a, b).split(f' {SIGN[o]} '); R = ansT(L, o, a, b); s = s.replace('{A school}', 'A school')
    qr = un == 'QR'
    if qr and L.get('p'): f = lambda v: fmt(v, 2) if L['p'] == 2 else trim(v, L['p']); A, B, R = f(a), f(b), f(solve(o, a, b))
    ans = f'QR {R}' if qr else f'{R} {un}'
    if done:                                  # the first amount blue, the second orange, the question yellow
        import re
        f = lambda t: re.sub(r'(QR )?\{([ab])\}( (?:km|kg|cm|m|L|g)\b)?', lambda m: '{' + ('b' if m[2] == 'a' else 'o') + ':' + (m[1] or '') + (A if m[2] == 'a' else B) + (m[3] or '') + '}', t)
        pr = f(s) + ' {y:' + q.replace('{b}', B) + '}'
    else: pr = (s + ' ' + q).replace('{a}', A).replace('{b}', B)
    w = {'+': 'Add', '-': 'Subtract', '×': 'Multiply'}[o] if not L.get('mixed') else 'Add or subtract'
    return P(pr, ['Read and color: draw a bar', f'{w}: {txt(L, o, a, b)} = [[{ansT(L, o, a, b)}]]' if not (qr and L.get('p')) else f'{w}: {A} {SIGN[o]} {B} = [[{R}]]', f'Write the unit: [[{ans}]]'], ans, tools(L, o, a, b),
             ({'+': 'I put 2 amounts together, / so I add.', '-': 'I know the whole and 1 part, / so I subtract.' if not re_more(q) else 'I find the difference, / so I subtract.', '×': 'The groups are equal, / so I multiply.'}[o], f'{A} {SIGN[o]} {B} = [{R}]. / The answer is [{ans}].'), cv(L, o, a, b), q=True, done=done, pic=(gbar(b, A, f'{b} groups') if o == '×' else wbar(A, B, a=a, b=b) if o == '+' else wbar(B, '?', A, a=b, b=a - b)) if done else '')


def re_more(q): return any(x in q for x in ('more', 'farther', 'longer', 'difference'))


# ------------------------------------------------------------------ the charts
def colors(s, A, B): return s


def chartA(L, n):
    o, a, b, z = n; p, W = L.get('p', 0), work(o, a, b); e, R = txt(L, o, a, b), ansT(L, o, a, b); A, B = e.split(f' {SIGN[o]} ')
    ex = [i for i, w in enumerate(W[:-1]) if w['o']]; i = ex[0] if ex else 0; w = W[i]; nm, nx = name(i, p), name(i + 1, p); g = lambda **k: grid(o, a, b, p, **k)
    est = f'{trim(r1(a), p) if p else fmt(r1(a))} {SIGN[o]} {b if o == "×" else trim(r1(b), p) if p else fmt(r1(b))} = {(trim if p else fmt)(solve(o, r1(a), b if o == "×" else r1(b)), p)}'
    last = name(0, p); more = f' The {name(ex[1], p)} exchange too.' if len(ex) > 1 else ''
    if o == '×':
        c0 = ('Multiply the ones', f'{b} × {W[0]["x"]} = {W[0]["t"]}. ' + (f'Write {{y:{W[0]["d"]}}}. Put the {{r:{u(W[0]["o"], name(1, p))}}} under the tens.' if W[0]['o'] else f'Write {{y:{W[0]["d"]}}}.'), g(show=1, lit=(0,)))
        c1 = ('Multiply the tens', f'{b} × {W[1]["x"]} = {b * W[1]["x"]}. ' + (f'Add the {{r:{W[1]["c"]}}}: {{y:{W[1]["t"]}}}. ' if W[1]['c'] else '')[:-1] + f' Write {{y:{W[1]["d"]}}}.', g(show=2, lit=(1,)))
        c2 = ('Finish and check', f'Do the same for each place: {{y:{R}}}. {est}, so it makes sense. {{g:✓}}', g(show=9))
        return chart('Multiply in columns', e, [c0, c1, c2], f'Do not forget the small {{r:red}} number. Add it after you multiply.', f'“Multiply, then add the extra. {e} = {R}.”')
    c0 = ('Line up', (f'Put the points in line. Write a {{r:0}} so both numbers end in {last}: {trim(a if z == "a" else b, p)} = {{y:{fmt(a if z == "a" else b, p)}}}.' if z else
                      f'Put the {{y:points in line}}. Then every place is in line.' if p else 'Write {y:ones under ones}, tens under tens, hundreds under hundreds.'), g(zero=z, lit=(p,) if not z else (0,)))
    if o == '+':
        c1 = ('Add and exchange', f'{cap(nm)}: {w["x"]} + {w["y"]}' + (f' + {w["c"]}' if w['c'] else '') + f' = {w["t"]}. Write {{y:{w["d"]}}}. Put {{r:1 {ONE[nx]}}} under the {nx}.', g(show=i + 1, lit=(i,), zero=z)) if ex else \
             ('Add each place', f'Start on the right. {cap(nm)}: {w["x"]} + {w["y"]} = {{y:{w["d"]}}}. ' + ('Then go left.' if L['ex'] == [0] else '{r:10 or more}? Put 1 under the next place.'), g(show=1, lit=(0,)))
        c2 = ('Finish and check', (f'Add the {{r:1}} too.{more} ' if ex else 'Do the other places. ') + f'{est}, so {{y:{R}}} makes sense. {{g:✓}}', g(show=9, zero=z))
        bad = f'Do not write {w["t"]} in the {nm}. One place holds one digit.' if ex else 'Do not start both numbers at the left. Line up the places.'
        sy = f'“{w["t"]} {nm} make 1 {ONE[nx]} and {u(w["t"] - 10, nm)}.”' if ex and w['t'] > 10 else f'“Line up. Start on the right. {e} = {R}.”'
        return chart('Add in columns', e, [c0, c1, c2], bad, sy)
    if ex:
        j = i
        while W[j]['x'] >= W[j]['y'] and j < len(W) - 1: j += 1
        i = j; w = W[i]; nm, nx = name(i, p), name(i + 1, p); far = W[i + 1]['x'] == 0; x0_ = w['x']
        c1 = ('Exchange', f'{x0_} {nm if x0_ != 1 else ONE[nm]} {"are" if x0_ != 1 else "is"} not enough to take away {w["y"]}. ' + (f'There are 0 {nx}, so exchange from the next place: ' if far else f'Exchange 1 {ONE[nx]}: ') + f'now {{r:{x0_ + 10} {nm}}}. {x0_ + 10} {M} {w["y"]} = {{y:{x0_ + 10 - w["y"]}}}.', g(show=i + 1, lit=(i, i + 1), zero=z))
        bad = f'Do not turn it around: {w["y"]} {M} {x0_}. The top number is what we have.'
        sy = f'“{x0_} is not enough. I exchange 1 {ONE[nx]}.”'
    else:
        c1 = ('Subtract each place', f'Start on the right. {cap(nm)}: {w["x"]} {M} {w["y"]} = {{y:{w["d"]}}}. Then go left.', g(show=1, lit=(0,)))
        bad = 'Do not start both numbers at the left. Line up the places.'; sy = f'“Line up. Start on the right. {e} = {R}.”'
    c2 = ('Finish and check', f'Do the other places. Add back: {{y:{R}}} + {B} = {A}. {{g:✓}}', g(show=9, zero=z))
    return chart('Subtract in columns', e, [c0, c1, c2], bad, sy)


def chartB(L, n, rng):
    o, a, b, z = n; p = L.get('p', 0); e, R = txt(L, o, a, b), ansT(L, o, a, b); v, why = wrong(L, n, rng); C = (trim if p else fmt)(v, p); r = solve(o, a, b)
    k = max(len(C), len(R)); s = min(27, 150 / k); x = lambda i, m: 78 + (k - m + i) * s
    if p:                                       # the points in line
        l = max(C.index('.') if '.' in C else len(C), R.index('.') if '.' in R else len(R)); off = lambda t: l - (t.index('.') if '.' in t else len(t)); x = lambda i, m, t=None: 78 + i * s
    o_ = tx(38, 52, 'Omar', 18) + tx(38, 98, 'Me', 18)
    at = lambda t: {(i + (l - (t.index('.') if '.' in t else len(t))) if p else k - len(t) + i): ch for i, ch in enumerate(t)}
    U, V = at(C), at(R); bad = [i for i in set(U) | set(V) if U.get(i) != V.get(i)]
    for i in bad: o_ += hl(78 + i * s - s / 2 + 1, 26, s - 2, 80, TT)
    for d, y, c in ((U, 54, RE), (V, 100, BL)):
        for i, ch in d.items(): o_ += tx(78 + i * s, y, ch, round(min(28, s * 1.05), 1), c if i in bad else '#111')
    end = 78 + max(set(U) | set(V)) * s + s / 2
    if end < 200: o_ += tx(208, 78, '✗', 24, RE)
    cards = [('Solve it yourself', 'Use the steps. Do not look at Omar’s answer first.', grid(o, a, b, p, show=9, zero=z)),
             ('Compare', 'Look at each digit. The {y:colored digits} do not match.', svg(122, o_)),
             ('Say why', f'Find the step that went wrong. {{r:Omar {why}.}}', svg(122, '<rect x="4" y="16" width="212" height="92" rx="8" fill="#FFF8DC" stroke="#999"/>' + ''.join(tx(110, 42 + 26 * i, t, 16 if len(t) < 22 else 13.5, '#0D47A1') for i, t in enumerate(two(f'No. {e} = {R}.', f'Omar {why}.')))))]
    return chart('Is it right?', f'Omar says {e} = {C}.', cards, 'Do not only write “no”. Show the right answer and say why.', f'“Omar is not right. Omar {why}.”')


def two(a, b):
    """a line, and the reason on one or two lines"""
    w = b.split(' ')
    if len(b) < 24: return [a, b]
    m = min(range(1, len(w)), key=lambda i: abs(len(' '.join(w[:i])) - len(' '.join(w[i:]))))
    return [a, ' '.join(w[:m]), ' '.join(w[m:])]


def chartC(L, n, S):
    o, a, b, z = n; x = word(L, n, S, 1); p = L.get('p', 0); e, R = txt(L, o, a, b), ansT(L, o, a, b); A, B = e.split(f' {SIGN[o]} '); un = S[2]; f = 19 if len(A) < 6 else 16
    if un == 'QR' and p == 2: A, B, R = fmt(a, 2), fmt(b, 2), fmt(solve(o, a, b), 2)
    cap_ = {'+': 'Color the {b:first amount} and the {o:second amount}. Draw a bar with 2 parts.', '-': 'Color the {b:whole amount} and the {o:part} we know. Draw a bar.' if not re_more(S[1]) else 'Color the {b:bigger amount} and the {o:smaller amount}. Draw a bar.', '×': 'Color the {o:groups} and {b:how many in each group}. Draw equal parts.'}[o]
    if o == '×':
        c = 200 / b; big = c / len(A) * 1.5 >= 11      # too narrow for the number: it goes under the bar
        bar = ''.join(f'<rect x="{10 + i * c:.1f}" y="52" width="{c:.1f}" height="34" fill="#CFE3FA" stroke="#222" stroke-width="1.6"/>' + (tx(10 + (i + .5) * c, 75, A, min(f, c / len(A) * 1.5), BL) if big else '') for i in range(b)) + brace(10, 210, 44) + (tx(110, 112, f'{b} groups', 17, OR) if big else tx(52, 112, f'{b} groups', 17, OR) + tx(150, 112, f'of {A}', 17, BL))
    else:
        k = max(60, min(140, 200 * (a if o == '+' else b) / (a + b if o == '+' else a)))
        l, m = ((A, BL, '#CFE3FA'), (B, OR, '#FFDDBD')) if o == '+' else ((B, OR, '#FFDDBD'), ('?', '#111', YE))
        bar = f'<rect x="10" y="54" width="{k:.1f}" height="38" fill="{l[2]}" stroke="#222" stroke-width="1.6"/><rect x="{10 + k:.1f}" y="54" width="{200 - k:.1f}" height="38" fill="{m[2]}" stroke="#222" stroke-width="1.6"/>' + tx(10 + k / 2, 80, l[0], f, l[1]) + tx(10 + k + (200 - k) / 2, 80, m[0], f, m[1])
        bar += brace(10, 210, 46) if o == '+' else f'<path d="M10 46 v-7 h200 v7" fill="none" stroke="#111" stroke-width="1.8"/>' + tx(110, 32, A, f, BL)
    why = {'+': '{y:In all} or {y:now} means together, so we add.', '-': 'We know the whole and one part, so we subtract.' if not re_more(S[1]) else 'We want the {y:difference}, so we subtract.', '×': 'The groups are equal, so we multiply.'}[o]
    if o == '+': why = 'We put 2 amounts together, so we add.'
    qr = un == 'QR'; N = f'QR {R}' if qr else R; fs = 30 if len(N) < 6 else 24
    pic = svg(122, hl(110 - len(N) * fs * .3 - 8, 44, len(N) * fs * .6 + 16, 38) + tx(110, 73, N, fs)) if qr else svg(122, tx(110, 52, N, fs) + hl(110 - len(un) * 8 - 8, 68, len(un) * 16 + 16, 34) + tx(110, 94, un, 25))
    return chart('Solve a word problem', x['prompt'].replace(S[1].replace('{b}', B), S[1].replace('{b}', B)), [('Read and color', cap_, svg(122, bar)), ({'+': 'Add', '-': 'Subtract', '×': 'Multiply'}[o] if not L.get('mixed') else 'Add or subtract', why + (' 2 amounts together: {y:add}.' if L.get('mixed') else ''), grid(o, a, b, p, show=9, zero=z)),
                 ('Write the unit', f'The question asks for {{y:{"riyals (QR)" if qr else UN.get(un, un)}}}. {{g:✓}}', pic)], f'Do not stop at the number. Write {"<b>QR</b> " + R if qr else R + " <b>" + un + "</b>"}.', f'“{A} {SIGN[o]} {B} = {R}. The answer is {N if qr else R + " " + un}.”')


UN = {'km': 'kilometers (km)', 'm': 'meters (m)', 'cm': 'centimeters (cm)', 'kg': 'kilograms (kg)', 'g': 'grams (g)', 'L': 'liters (L)'}

# ------------------------------------------------------------------ the lessons: a, b = how many digits; p = decimal places; ex = how many exchanges
LIST = {
    'g3-add-up-to-two-4-digit-numbers-no-exchange': dict(op='+', a=4, b=[2, 3, 4], ex=[0]),
    'g3-add-two-4-digit-numbers-one-exchange': dict(op='+', a=3, b=[2, 3, 3], ex=[1]),
    'g3-add-two-4-digit-numbers-more-than-one-exchange': dict(op='+', a=3, b=[2, 3, 3], ex=[2]),
    'g4-add-whole-numbers-with-more-than-four-digits': dict(op='+', a=5, b=[4, 5, 5], ex=[1, 2, 3]),
    'g3-subtract-two-4-digit-numbers-no-exchange': dict(op='-', a=4, b=[2, 3, 4], ex=[0]),
    'g3-subtract-two-4-digit-numbers-one-exchange': dict(op='-', a=3, b=[2, 3, 3], ex=[1]),
    'g3-subtract-two-4-digit-numbers-more-than-one-exchange': dict(op='-', a=3, b=[2, 3, 3], ex=[2]),
    'g4-subtract-whole-numbers-with-more-than-four-digits': dict(op='-', a=5, b=[4, 5, 5], ex=[1, 2, 3]),
    'g4-add-decimals-with-the-same-number-of-decimal-places': dict(op='+', a=3, b=[3], p=2, ex=[1, 2], grow=1),
    'g4-add-decimals-with-different-numbers-of-decimal-places': dict(op='+', a=3, b=[3], p=2, ex=[0, 1], mix=1, grow=1),
    'g4-subtract-decimals-with-the-same-number-of-decimal-places': dict(op='-', a=3, b=[3], p=2, ex=[1, 2]),
    'g4-subtract-decimals-with-different-numbers-of-decimal-places': dict(op='-', a=3, b=[3], p=2, ex=[1, 2], mix=1),
    'g3-multiply-a-3-digit-number-by-a-1-digit-number': dict(op='×', a=3, b=[1], ex=[1, 2]),
    'g4-multiply-up-to-a-4-digit-number-by-a-1-digit-number': dict(op='×', a=4, b=[1], ex=[1, 2, 3]),
}


def index():
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'index.json')
    return {x['path'].split('/')[1]: x for x in json.load(open(d, encoding='utf-8'))['lessons']}


def lesson(slug, L, info):
    rng = random.Random(slug); seen = set(); g = slug[1]
    W = L.get('b')
    nx = lambda LL=L: pick(rng, LL, seen)
    Lb = dict(L, b=[x for x in L['b'] if x < L['a']] or L['b']) if L['ex'] == [0] else L      # no exchange: a shorter number to line up
    def rt():
        while True:
            n = nx(Lb); st = rng.getstate(); v, w = wrong(L, n, rng); rng.setstate(st)
            if v and v > 0 and v != solve(*n[:3]) and (not L.get('p') or (v % 10 and solve(*n[:3]) % 10)) and (L['op'] != '+' or L.get('p') or len(str(v)) <= L['a'] + 1): return n
    who = WHO[:]; rng.shuffle(who); who = [w for w in who if w != 'Omar']
    pool = (DEC if L.get('p') else BIG)[L['op']][:]; rng.shuffle(pool)
    if L.get('p') and L.get('mix'): pool = [s for s in pool if s[2] != 'QR'] + [s for s in pool if s[2] == 'QR']
    def ch(f):
        while True:
            n = f(); o, a, b, z = n; sa, sb = (str(v).rstrip('0') if z == k else str(v) for k, v in (('a', a), ('b', b)))
            if '0' not in sa + sb and (o == '×' or L.get('p') or f is rt or len(sb) == max(L['b'])): return n
            seen.discard((a, b))
    A, B, C = ch(nx), ch(rt), ch(nx)
    oks = [False, True, False, True, True, False]; tail = oks[2:]; rng.shuffle(tail); oks = oks[:2] + tail
    vb = {'+': 'Add', '-': 'Subtract', '×': 'Multiply'}[L['op']]
    cA, cB, cC = chartA(L, A), chartB(L, B, rng), chartC(L, C, pool[6])
    t = [dict(name=f'{vb} in columns', chart=cA, finish=[calc(L, nx(), 1, True), calc(L, nx(), 0, True)], own=[calc(L, nx()) for _ in range(4)]),
         dict(name='Is it right?', chart=cB, finish=[right(L, rt(), who[i], oks[i], rng, 1 - i) for i in range(2)], own=[right(L, rt(), who[i], oks[i], rng) for i in range(2, 6)]),
         dict(name='Solve a word problem', chart=cC, finish=[word(L, nx(), pool[i], 1 - i) for i in range(2)], own=[word(L, nx(), pool[i]) for i in range(2, 6)])]
    return dict(grade=g, cls='g' + g, std=info['ccss'].replace(', ', ' · '), title=info['title'], types=t, exit=[calc(L, nx()), word(L, nx(), pool[(6 + 1) % len(pool)])])


def lessons():
    I = index(); return {s: lesson(s, L, I[s]) for s, L in LIST.items()}
