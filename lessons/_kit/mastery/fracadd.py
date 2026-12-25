"""Mastery Practice: adding and subtracting fractions and mixed numbers, Grades 3 to 5 (17 lessons). A lesson = one line in LIST;
its problems are picked by the lesson's own name (always the same ones), worked out here and checked. Its 3 types: add / subtract,
Is it right? (a mistake students really make), word problems. A number = (w, n, d): w wholes and n of d parts."""
import random
from math import gcd
from draw import *
from content import Pn as P, M, bl, og
from column import WHO, two, index

PN = {2: 'halves', 3: 'thirds', 4: 'fourths', 5: 'fifths', 6: 'sixths', 7: 'sevenths', 8: 'eighths', 9: 'ninths', 10: 'tenths', 12: 'twelfths', 14: 'fourteenths', 15: 'fifteenths', 18: 'eighteenths', 20: 'twentieths', 21: 'twenty-firsts', 24: 'twenty-fourths'}
SG = {'+': '+', '-': M}


def top(x): return x[0] * x[2] + x[1]
def S(x): w, n, d = x; return str(w) if not n else f'{n}/{d}' if not w else f'{w} {n}/{d}'
def to(x, D): return (x[0], x[1] * D // x[2], D)
def mixed(t, D): return (t // D, t % D, D)
def lcm(a, b): return a * b // gcd(a, b)


class N:
    """a problem: a op b, both in D parts (A, B), the answer R (a mixed number when it is more than 1)"""
    def __init__(s, o, a, b):
        s.o, s.a, s.b = o, a, b; s.D = lcm(a[2], b[2]); s.A, s.B = to(a, s.D), to(b, s.D)
        s.t = top(s.A) + top(s.B) if o == '+' else top(s.A) - top(s.B); s.R = mixed(s.t, s.D)
        s.e = f'{S(a)} {SG[o]} {S(b)}'; s.r = S(s.R); s.eD = f'{S(s.A)} {SG[o]} {S(s.B)}'
        s.over = s.A[1] + s.B[1] >= s.D if o == '+' else s.A[1] < s.B[1]
        s.mix = bool(a[0] or b[0]); s.whole = not a[1]; s.diff = not s.whole and a[2] != b[2]
        s.two = False          # two: this lesson adds and subtracts
        s.ch = [(x, y) for x, y in ((a, s.A), (b, s.B)) if x[2] != s.D] if s.diff else []

    def broken(s): return (s.A[0] - 1, s.A[1] + s.D, s.D)


def pick(rng, L, seen, op=None):
    o = op or rng.choice(L['op'])
    for _ in range(100000):
        if L['dens'] == 'same': d = rng.choice(L['d']); d1 = d2 = d
        else: d1, d2 = rng.choice(L['d']); d1, d2 = (d1, d2) if rng.random() < .5 else (d2, d1)
        fa, fb = L['form']; wa = rng.randrange(1, 7) if fa == 'w' else rng.randrange(1 if o == '+' else 2, 5) if fa == 'm' else 0; wb = rng.randrange(1, max(2, wa) if o == '-' else 4) if fb == 'm' else 0
        a = (wa, 0 if fa == 'w' else rng.randrange(1, d1), d1); b = (wb, rng.randrange(1, d2), d2)
        if fa == 'f' and o == '-' and L.get('big'): a = (0, rng.randrange(1, 2 * d1), d1)      # 7/5 - 3/5
        if o == '-' and fa == 'f' and not L.get('big') and top(a) * d2 <= top(b) * d1: continue
        if fa == 'm' and fb == 'f' and o == '+' and rng.random() < .3: a, b = b, a
        if L['dens'] != 'same' and any(x[1] and gcd(x[1], x[2]) > 1 for x in (a, b)): continue
        n = N(o, a, b)
        if n.t <= 0 or not n.R[1] or gcd(n.R[1], n.D) > 1: continue            # one clear answer: already in its simplest form
        if L.get('over') is not None and n.over != L['over'] and not n.whole: continue
        if n.t > 6 * n.D or (n.e in seen) or sum(k.startswith(S(a) + ' ') for k in seen) > (4 if n.whole else 0): continue
        if a[1:] == b[1:] and rng.random() < .9: continue
        seen.add(n.e); return n
    raise SystemExit(f'no numbers for {L}')


def tools(n):
    D, A, B, R = n.D, n.A, n.B, n.R; hi = max(top(A), n.t); W = -(-hi // D); f = lambda t: f'{t}/{D}'
    line = dict(k='numberline', **{'from': 0}, to=W, den=D, labels='ends', marks=[dict(at=f(top(A)))], jumps=[[f(top(A)), f(n.t), f'{SG[n.o]}{S(B)}']])
    if D <= 12 and (n.mix or (n.o == '+' and hi > D)): return [dict(k='mixedfrac', whole=R[0], num=R[1], den=D, shape='square', show='mixed'), dict(k='fractionbar', den=D, shaded=n.t), line]
    return [dict(k='fractionbar', den=D, shaded=n.t), line, dict(k='fractionlines', dens=sorted({n.a[2], n.b[2]}) if n.diff else [D], to=W)]


def verb(n, rest=' parts'): return 'Work it out' if n.two else ('Add' if n.o == '+' else 'Subtract') + rest


def how(n):
    """3 steps, one for each card of chartA"""
    sg = SG[n.o]; same = [f'Same parts: {S(n.ch[0][0])} = [[{S(n.ch[0][1])}]]' if len(n.ch) == 1 else f'Same parts: [[{S(n.A)}]] and [[{S(n.B)}]]'] if n.ch else []
    if n.o == '-' and (n.whole or (n.over and n.mix)):
        k = n.broken(); look = [f'Look: {n.A[0]} has no [[{PN[n.D]}]]' if n.whole else f'Look at the parts: {n.A[1]} is [[not enough]] to take away {n.B[1]}']
        out = (same or look) + [f'Break a whole: {S(n.A)} = [[{S(k)}]]', f'Subtract: {S(k)} {M} {S(n.B)} = [[{n.r}]]']
    elif n.mix:
        add = n.o == '+'; pt = n.A[1] + n.B[1] if add else n.A[1] - n.B[1]; wt = n.A[0] + n.B[0] if add else n.A[0] - n.B[0]; v = 'Add' if add else 'Subtract'; both = n.A[0] and n.B[0]
        ps = f'{n.A[1]}/{n.D} {sg} {n.B[1]}/{n.D} = [[{pt}/{n.D}]]'
        out = (same + [f'{v} parts: {ps}'] if same else [f'{v} the wholes: {n.A[0]} {sg} {n.B[0]} = [[{wt}]]' if both else f'Keep the wholes: [[{wt}]]', f'{v} parts: {ps}']) + [f'Put together: {wt} + {pt}/{n.D} = [[{n.r}]]' if wt else f'Put together: [[{n.r}]]']
    else:
        t = f'{n.t}/{n.D}'; out = (same or [f'Look: all the parts are [[{PN[n.D]}]]']) + [f'{verb(n)}: {n.eD} = [[{t}]]', f'Check for a whole: {t} = [[{n.r}]]' if n.t > n.D else f'Check for a whole: {t} [[<]] 1']
    assert len(out) == 3, (n.e, out); return out


def say(n):
    if n.o == '-' and (n.whole or (n.over and n.mix)): s = 'Not enough parts? / I break 1 whole into parts. / Then I subtract.'
    elif n.diff: s = f'I make the denominators the same. / Then I {"add" if n.o == "+" else "subtract"} the numerators.'
    elif n.mix: s = f'I {"add" if n.o == "+" else "subtract"} the wholes. / I {"add" if n.o == "+" else "subtract"} the parts.'
    else: s = f'The parts are the same size. / I {"add" if n.o == "+" else "subtract"} the numerators.'
    return s


def cv(n):
    D = n.D; a, b = S(n.A), S(n.B); ch = f' That is the same as {S(n.a)}.' if n.ch and n.ch[0][0] == n.a else ''
    if n.o == '+': return ([f'Make bars with {D} equal parts in each whole.', f'Color {a} blue.{ch}', f'Color {b} more in orange. Count the wholes and the parts.'], [f'Draw bars with {D} equal parts.', f'Shade {a} blue, then {b} orange.', 'Count the wholes and the parts.'])
    return ([f'Make bars with {D} equal parts in each whole.', f'Color {a} blue.{ch}', f'Take away {b}. Count the parts that are left.'], [f'Draw bars with {D} equal parts. Shade {a}.', f'Cross out {b}.', 'Count the parts that are left.'])


def bar_pic(n):
    k = max(top(n.A), n.t); W = -(-k // n.D); h = 40; cl = bl(top(n.A)); cr = ()
    if n.whole: return svg(120, eq(28, [(*n.A, BL), SG[n.o], (*n.B, OR)], 28) + wholes(66, h, 1, [B5] * n.A[0], n.A[0]), 220)
    if W > 3: return ''
    if n.o == '-': cr = range(n.t, top(n.A))
    return svg(120, eq(28, [(*n.A, BL), SG[n.o], (*n.B, OR)], 28) + wholes(66, h, n.D, cl if n.o == '-' else [], W), 220)


def calc(n, done=0, pic=False):
    return P(n.e + ' =', how(n), n.r, tools(n), (say(n), f'{n.e} = [{n.r}].'), cv(n), done=done, pic=same_pic(n) if done and n.ch else keep_pic(n, 136) if done and n.mix and not (n.o == '-' and n.over) else bar_pic(n) if pic and not n.ch else '')


# ------------------------------------------------------------------ Is it right?
def wrong(n):
    D, sg = n.D, SG[n.o]
    if n.o == '-' and n.whole: return (n.a[0], n.B[1], D), 'did not break a whole', 'Then there is 1 whole less.'
    if n.o == '-' and n.mix and n.over:
        w = n.A[0] - n.B[0]; return (w, n.B[1] - n.A[1], D), 'turned the parts around', f'{n.A[1]} is not enough. Break a whole.'
    if n.mix and n.o == '+' and n.over: return (n.R[0] - 1, n.R[1], D), 'forgot the new whole', 'The parts make 1 more whole.'
    if n.diff and n.o == '-':
        x = abs(n.a[1] - n.b[1])
        if x: return ((n.a[0] - n.b[0]), x, D), 'did not change the numerators', 'Change the top and the bottom.'
    x, y = n.a[1] + n.b[1], n.a[2] + n.b[2]
    if n.o == '+': return (n.a[0] + n.b[0], x, y), 'added the denominators', 'Keep the size of the parts.'
    if n.mix: return (n.A[0] + n.B[0], n.R[1], D), 'added the wholes', 'Subtract the wholes too.'
    return (n.t, 0, 1), 'forgot the denominator', 'Write the size of the parts.'


def okwrong(n):
    v, *_ = wrong(n); return top(v) > 0 and v[2] <= 40 and top(v) * n.D != n.t * v[2] and (not v[1] or v[1] < v[2])


def right(n, who, ok, done=0):
    v, why, _ = wrong(n); C = n.r if ok else S(v); y = 'My answer is the same.' if ok else f'{who} {why}.'
    return P(f'{who} says {n.e} = {C}. Is {who} right?', [f'Solve it: {n.e} = [[{n.r}]]', 'Compare: [[' + ('match' if ok else 'do not match') + ']]', f'Say why: [[w|{y}]]'],
             f'Yes. {n.e} = {n.r}.' if ok else f'No. {n.e} = {n.r}. {y}', tools(n), ('I solve it myself. / Then I compare.', f'{n.e} = [{n.r}]. / {who} is [{"right" if ok else "not right"}].'), cv(n), q=True, done=done, pic=solved(n) if done else '')


# ------------------------------------------------------------------ word problems
WP = {'+': [('A pitcher has {a} L of juice. Mariam adds {b} L.', 'How much juice is there now?', 'L'), ('Hamad walks {a} km. Then Hamad walks {b} km.', 'How far in all?', 'km'),
            ('A ribbon is {a} m long. Another ribbon is {b} m long.', 'How long are they in all?', 'm'), ('One bag has {a} kg of rice. Another bag has {b} kg.', 'How much rice in all?', 'kg'),
            ('Reem reads for {a} hours. Then Reem reads for {b} hours.', 'How many hours in all?', 'hours'), ('Khalid pours {a} L of water. Then Khalid pours {b} L.', 'How much water in all?', 'L'),
            ('Huda uses {a} kg of flour. Then Huda uses {b} kg.', 'How much flour in all?', 'kg'), ('A tree is {a} m tall. It grows {b} m.', 'How tall is it now?', 'm')],
      '-': [('A pitcher has {a} L of juice. Ali drinks {b} L.', 'How much juice is left?', 'L'), ('A rope is {a} m long. Omar cuts off {b} m.', 'How much rope is left?', 'm'),
            ('A bag has {a} kg of rice. A cook uses {b} kg.', 'How much rice is left?', 'kg'), ('Noor walks {a} km. Reem walks {b} km.', 'How much farther does Noor walk?', 'km'),
            ('A plank is {a} m long. A worker cuts off {b} m.', 'How long is it now?', 'm'), ('A path is {a} km long. Sara has walked {b} km.', 'How far is left?', 'km'),
            ('Yusuf has {a} kg of dates. Yusuf gives away {b} kg.', 'How much is left?', 'kg'), ('A tank has {a} L of water. {b} L are used.', 'How much water is left?', 'L')]}
UN = {'km': 'kilometers (km)', 'm': 'meters (m)', 'kg': 'kilograms (kg)', 'L': 'liters (L)', 'hours': 'hours'}
HR = lambda s, a, b: s.replace(S(a) + ' hours', S(a) + (' hour' if top(a) <= a[2] else ' hours')).replace(S(b) + ' hours', S(b) + (' hour' if top(b) <= b[2] else ' hours'))


def word(n, s_, done=0):
    s, q, un = s_; a, b = S(n.a), S(n.b); un_ = 'hour' if un == 'hours' and n.t < n.D else un; ans = f'{n.r} {un_}'
    if done: pr = s.replace('{a} ' + un, '{b:' + a + ' ' + un + '}').replace('{b} ' + un, '{o:' + b + ' ' + un + '}') + ' {y:' + q + '}'
    else: pr = s.replace('{a}', a).replace('{b}', b) + ' ' + q
    pr = HR(pr, n.a, n.b)
    return P(pr, ['Read and color: draw a bar', f'{verb(n, "")}: {n.e} = [[{n.r}]]', f'Write the unit: [[{ans}]]'], ans, tools(n),
             ('I put 2 amounts together, / so I add.' if n.o == '+' else 'I find the difference, / so I subtract.' if 'farther' in q else 'I know the whole and 1 part, / so I subtract.', f'{n.e} = [{n.r}]. / The answer is [{ans}].'), cv(n), q=True, done=done, pic=svg(112, word_bar(n)) if done else '')


# ------------------------------------------------------------------ the charts
def change(y, x, D, c, light):
    """x = the same fraction in D parts, with its arrows"""
    k = D // x[2]; b = (0, x[1] * k, D)
    return fr(58, y, x[1], x[2], 26, c) + tx(110, y + 9, '=', 26) + fr(162, y, b[1], D, 26, c, light, YE) + arc(68, 150, y - 30, True, f'× {k}') + arc(68, 150, y + 30, False, f'× {k}')


def same_pic(n):
    """step 1 when the denominators are not the same: the change of 1 fraction with its bars, or both number lists and both changes"""
    D = n.D
    if len(n.ch) == 1:
        x = n.ch[0][0]; c, lt, col = (BL, LB, B5) if x == n.a else (OR, LO, O5); return svg(150, change(52, (0, x[1], x[2]), D, c, lt) + parts(20, 100, 180, 18, x[2], [col] * x[1]) + parts(20, 124, 180, 18, D, [col] * (x[1] * (D // x[2]))))
    p, q = n.a[2], n.b[2]; rows = ''
    for i, (d, col) in enumerate(((p, BL), (q, OR))):
        ms = list(range(d, D + 1, d)); st = min(32, 186 / len(ms)); yy = 40 + i * 44
        for j, m in enumerate(ms): rows += (hl(14 + j * st, yy - 20, st + (4 if m > 9 else 0), 26) if m == D else '') + tx(14 + j * st + st / 2, yy, m, min(21, st * .72), col)
    return svg(150, rows + eq(120, [(0, n.a[1], p, BL), '=', (0, n.A[1], D, BL, LB, YE)], 20, 58, 100) + eq(120, [(0, n.b[1], q, OR), '=', (0, n.B[1], D, OR, LO, YE)], 20, 164, 100))


def keep_pic(n, H=150):
    """step 1 of a mixed number with parts of 1 size: the wholes"""
    A, B, D, add = n.A, n.B, n.D, n.o == '+'; w = A[0] + B[0] if add else A[0] - B[0]
    return svg(H, eq(38, [(*A, BL, None, None, YE), SG[n.o], (*B, OR, None, None, YE)], 27) + wholes(H - 58, 34, 1, bl(A[0]) + og(B[0]) if add else bl(A[0]), None, cross=() if add else range(w, A[0])))


def chartA(n):
    D, A, B, R, sg = n.D, n.A, n.B, n.R, SG[n.o]; add = n.o == '+'; pn = PN[D]; H = 150
    cb, co = bl(top(A)), og(top(B)); W = -(-max(top(A), n.t) // D); c = []; bad, sy = '', ''
    aq = lambda y, res=True, z=24: eq(y, [(*A, BL, LB, YE), sg, (*B, OR, LO, YE)] + (['=', (*R,)] if res else []), z)
    both = lambda y: wholes(y, 30, D, (cb + co) if add else cb, W, cross=() if add else range(n.t, top(A)))
    # step 1: the same parts
    if n.diff:
        if len(n.ch) == 1: x = n.ch[0][0]; c.append(('Same parts', f'{x[2]} {{r:× {D // x[2]}}} = {D}, so make {{y:{pn}}}. Multiply top <b>and</b> bottom by {{r:{D // x[2]}}}.', same_pic(n)))
        else: p, q = n.a[2], n.b[2]; c.append(('Same parts', f'Count by {{b:{p}s}} and by {{o:{q}s}}. The first number in both is {{y:{D}}}. Make {{y:{pn}}}.', same_pic(n)))
    if not add and (n.whole or (n.mix and n.over)):
        k = n.broken(); nr = '' if n.diff else ''
        if n.whole: look = ('Look', f'{A[0]} has no {pn}. We must take away {{o:{S(B)}}}, so we need parts.', svg(H, eq(38, [(A[0], 0, D, BL, None, None, LB), sg, (*B, OR, LO, YE)], 30) + wholes(92, 34, 1, [B5] * A[0], A[0])))
        else: look = ('Look at the parts', f'{{b:{A[1]}/{D}}} is not enough to take away {{o:{B[1]}/{D}}}. We need more parts.', svg(H, eq(38, [(*A, BL, YE), sg, (*B, OR, YE)], 28) + wholes(92, 34, D, cb, W)))
        if not n.diff: c.append(look)
        pre = f'{A[1]} parts are not enough. ' if n.diff else ''
        c.append(('Break a whole', pre + f'Change {{r:1 whole}} into {{r:{D}/{D}}}. {S(A)} is now {{y:{S(k)}}}.', svg(H, eq(34, [(*A, BL), '=', (k[0], k[1], D, BL, YE, None, LB)], 27) + (wholes(86, 34, D, cb, W) if not n.whole else ''.join(parts(round(10 + j * ((200 - 8 * (W - 1)) / W + 8), 2), 86, (200 - 8 * (W - 1)) / W, 34, 1 if j < W - 1 else D, [B5] * D) for j in range(W)))
                  + (lambda w, j: f'<rect x="{8 + j * (w + 8):.1f}" y="82" width="{w + 4:.1f}" height="42" rx="5" fill="none" stroke="{RE}" stroke-width="3"/>' + tx(10 + j * (w + 8) + w / 2, 142, f'{D}/{D}', 17, RE))((200 - 8 * (W - 1)) / W, (W - 1) if n.whole else A[0] - 1))))
        c.append(('Subtract', f'{k[0]} {M} {B[0]} = {k[0] - B[0]} and {k[1]} {M} {B[1]} = {{y:{R[1]}}}. The answer is {{y:{n.r}}}. {{g:✓}}' if B[0] else f'{k[1]} {M} {B[1]} = {{y:{R[1]}}} parts. The {k[0]} {"stays" if 1 else ""}. The answer is {{y:{n.r}}}. {{g:✓}}', svg(H, eq(36, [(*k, BL), sg, (*B, OR), '=', (*R,)], 24) + both(92))))
        bad = f'{S(n.a)} {M} {S(n.b)} is <b>not</b> {S(wrong(n)[0])}. ' + ('The whole must be broken.' if n.whole else 'Do not turn the parts around.')
        sy = f'“{"I need parts" if n.whole else "Not enough parts"}. I break 1 whole. {S(A)} is {S(k)}.”'
    elif n.mix:
        w = A[0] + B[0] if add else A[0] - B[0]; t = A[1] + B[1] if add else A[1] - B[1]; v = 'Add' if add else 'Subtract'; both_w = A[0] and B[0]
        ws = f'{A[0]} {sg} {B[0]} = {w}'
        cw = (f'{v} the wholes' if both_w else 'Keep the wholes', (f'{{b:{A[0]}}} {sg} {{o:{B[0]}}} = {{y:{w}}}. ' if both_w else f'There {"is" if w == 1 else "are"} {{y:{w}}} whole{"" if w == 1 else "s"}. The other number has only parts. '), keep_pic(n))
        pw = f'{{b:{A[1]}}} {sg} {{o:{B[1]}}} = {t}. The parts are still {pn}: {{y:{t}/{D}}}.'
        pb = wholes(92, 34, D, bl(A[1]) + og(B[1]) if add else bl(A[1]), None, cross=() if add else range(t, A[1]))
        cp = (f'{v} parts', pw, svg(H, eq(38, [(0, A[1], D, BL, LB, YE), sg, (0, B[1], D, OR, LO, YE), '=', (0, t, D, '#111', None, YE)], 26) + pb))
        big = f'{t}/{D} is {{r:1 whole}} and {t - D}/{D}. ' if add and n.over else ''
        cl = ('Put together', (f'Wholes: {ws}. ' if n.diff and both_w else '') + big + f'{w} + {t}/{D} = {{y:{n.r}}}. {{g:✓}}', svg(H, eq(38, [(w, 0, D), '+', (0, t, D), '=', (*R, '#111', YE, YE, YE)], 26) + wholes(92, 34, D, (bl(top(A)) + og(top(B))) if add else bl(top(A)), W, cross=() if add else range(n.t, top(A)))))
        if n.diff: c += [(f'{v} parts', f'{{b:{A[1]}}} {sg} {{o:{B[1]}}} = {t}. They are {pn}: {{y:{t}/{D}}}.', cp[2]), cl]
        else: c += [cw, cp, cl]
        x = wrong(n); bad = f'{n.e} is <b>not</b> {S(x[0])}. {x[2]}'
        sy = f'“{v} the wholes. {v} the parts. {n.e} = {n.r}.”' if both_w else f'“{v} the parts. Keep the wholes. {n.e} = {n.r}.”'
    else:
        t = f'{n.t}/{D}'; v = 'Add' if add else 'Subtract'; ta, tb = top(A), top(B)
        if not n.diff: c.append(('Look', f'The denominators are {{y:the same}}. All the parts are {{y:{pn}}}.', svg(H, eq(40, [(0, ta, D, BL, None, YE), sg, (0, tb, D, OR, None, YE)], 30) + (wholes(82, 26, D, bl(ta), max(W, 1)) + (wholes(116, 26, D, og(tb), max(W, 1)) if add else '')))))
        c.append((verb(n), (f'{{b:{ta} parts}} and {{o:{tb} parts}} make {ta + tb} parts. ' if add else f'Start with {{b:{ta} parts}}. Take away {{o:{tb}}}. {n.t} {"is" if n.t == 1 else "are"} left. ').replace('{b:1 parts}', '{b:1 part}').replace('{o:1 parts}', '{o:1 part}') + f'They are still {pn}: {{y:{D} stays {D}}}.',
                  svg(H, eq(40, [(0, ta, D, BL, LB, YE), sg, (0, tb, D, OR, LO, YE), '=', (0, n.t, D, '#111', None, YE)], 26) + both(96))))
        if n.t > D: c.append(('Check for a whole', f'{{r:{D}/{D}}} is 1 whole. {n.t - D}/{D} {"is" if n.t - D == 1 else "are"} left. So {t} = {{y:{n.r}}}. {{g:✓}}', svg(H, eq(40, [(0, n.t, D), '=', (*R, '#111', YE, YE, YE)], 28) + both(92) + f'<rect x="7" y="88" width="{(200 - 8 * (W - 1)) / W + 6:.1f}" height="38" rx="5" fill="none" stroke="{RE}" stroke-width="3"/>' + tx(10 + (200 - 8 * (W - 1)) / W / 2, 144, '1 whole', 16, RE))))
        else: c.append(('Check for a whole', f'{t} is less than {D}/{D}. It is {{y:less than 1 whole}}, so we stop. {{g:✓}}', svg(H, eq(40, [(0, n.t, D, '#111', YE, YE), '&lt;', (1, 0, D)], 28) + wholes(96, 30, D, (bl(ta) + og(tb)) if add else bl(n.t), 1))))
        x = wrong(n); bad = f'{n.e} is <b>not</b> {S(x[0])}. {x[2]}'
        sy = f'“{ta} {pn} {"and" if add else "take away"} {tb} {"more " if add else ""}{"make" if add else "leaves"} {n.t} {pn if n.t != 1 else pn[:-1]}.”'
    v = 'Add' if add else 'Subtract'
    assert len(c) == 3, (n.e, [x[0] for x in c])
    return chart(f'{v} {"mixed numbers" if n.mix and (n.a[0] and n.b[0]) else ("to" if add else "from") + " a mixed number" if n.mix and not n.whole else "from a whole number" if n.whole else "fractions"}', n.e, c, bad, sy)


def solved(n, raw=False):
    """the sum worked out, as on the chart"""
    sg = SG[n.o]; z = 20 if n.diff else 26; p1 = eq(24 if n.diff else 34, [(*n.a, BL), sg, (*n.b, OR)], z) + (eq(75, ['=', (*n.A, BL, LB, YE), sg, (*n.B, OR, LO, YE)], z) if n.diff else '') + eq(126 if n.diff else 100, ['=', (*n.R, '#111', YE, YE, YE)], z); return p1 if raw else svg(150 if n.diff else 124, p1)


def chartB(n):
    D = n.D; v, why, fix = wrong(n); sg = SG[n.o]; W = max(1, -(-max(top(n.R), top(v) * D // v[2] + (top(v) * D % v[2] > 0)) // D))
    st = how(n); ln = [x for x in st if not x.startswith(('Check', 'Look'))][-1]
    p1 = solved(n, True)
    if W > 5: W = 5
    fits = v[2] <= 24
    p2 = tx(30, 48, 'Omar', 17) + mx(94, 42, *v, 24, RE, TT, TT, TT) + tx(30, 112, 'Me', 17) + mx(94, 106, *n.R, 24, BL, TT, TT, TT) + tx(176, 86, '✗', 34, RE)
    c = [('Solve it', 'Use the steps. Do not look at Omar’s answer first.', svg(150, p1)),
         ('Compare', 'Look at each number. The {y:answers} do not match.', svg(150, p2)),
         ('Say why', f'Find the step that went wrong. {{r:Omar {why}.}} {fix}', svg(150 if len(why + fix) < 46 else 122, '<rect x="4" y="16" width="212" height="96" rx="8" fill="#FFF8DC" stroke="#999"/>' + tx(28, 50, 'No.', 18, '#0D47A1') + eq(44, [(*n.a, '#0D47A1'), sg, (*n.b, '#0D47A1'), '=', (*n.R, '#0D47A1')], 19, 128, 168) + ''.join(tx(110, 84 + 20 * i, t, 15, '#0D47A1') for i, t in enumerate(two('', f'Omar {why}.')[1:]))))]
    return chart('Is it right?', f'Omar says {n.e} = {S(v)}.', c, 'Do not only write “no”. Show the right answer and say why.', f'“Omar is not right. Omar {why}.”')


def word_bar(n):
    add = n.o == '+'; ta, tb = top(n.A), top(n.B)
    k = max(52, min(148, 200 * (ta if add else tb) / ((ta + tb) if add else ta))); z = 19
    l, m = ((n.a, BL, '#CFE3FA'), (n.b, OR, '#FFDDBD')) if add else ((n.b, OR, '#FFDDBD'), None)
    bar = f'<rect x="10" y="54" width="{k:.1f}" height="50" fill="{l[2]}" stroke="#222" stroke-width="1.6"/><rect x="{10 + k:.1f}" y="54" width="{200 - k:.1f}" height="50" fill="{m[2] if m else YE}" stroke="#222" stroke-width="1.6"/>' + mx(10 + k / 2, 79, *l[0], z, l[1]) + (mx(10 + k + (200 - k) / 2, 79, *m[0], z, m[1]) if m else tx(10 + k + (200 - k) / 2, 87, '?', 23))
    bar += brace(10, 210, 46) if add else '<path d="M10 50 v-6 h200 v6" fill="none" stroke="#111" stroke-width="1.8"/>' + mx(110, 21, *n.a, z, BL)
    return bar


def chartC(n, s_):
    x = word(n, s_, 1); add = n.o == '+'; sg = SG[n.o]; a, b = S(n.a), S(n.b); un = s_[2]; ta, tb = top(n.A), top(n.B)
    bar = word_bar(n)
    B = '-' if not add and (n.whole or (n.mix and n.over)) else ''
    lines = [[(*n.a, BL, LB), sg, (*n.b, OR, LO)]]
    if n.diff: lines.append(['=', (*n.A, BL), sg, (*n.B, OR)])
    if B: lines.append(['=', (*n.broken(), BL, YE), sg, (*n.B, OR)])
    lines.append(['=', (*n.R, '#111', YE, YE, YE)])
    H = {2: 130, 3: 146, 4: 160}[len(lines)]; st = (H - 8) / len(lines)
    pic = ''.join(eq(4 + st * (i + .5), l_, {2: 24, 3: 19, 4: 15}[len(lines)]) for i, l_ in enumerate(lines))
    why = ('We put 2 amounts together, so we add.' if add else 'We want the {y:difference}, so we subtract.' if 'farther' in s_[1] else 'We know the whole and one part, so we subtract.')
    u = 'hour' if un == 'hours' and n.t < n.D else un; k = mxw(*n.R, 32); uw = len(u) * 17 + 12; x0 = 110 - (k + uw + 6) / 2
    return chart('Solve a word problem', x['prompt'], [('Read and color', ('Color the {b:first amount} and the {o:second amount}. Draw a bar with 2 parts.' if add else 'Color the {b:bigger amount} and the {o:smaller amount}. Draw a bar.' if 'farther' in s_[1] else 'Color the {b:whole amount} and the {o:part} we know. Draw a bar.'), svg(120, bar)),
                 (verb(n, ''), why + ((' A part taken away: {y:subtract}.' if add else ' 2 amounts together: {y:add}.') if n.two else ''), svg(H, pic)), ('Write the unit', f'The question asks for {{y:{UN[un]}}}. {{g:✓}}', svg(120, mx(x0 + k / 2, 60, *n.R, 32) + hl(x0 + k + 6, 42, uw, 36) + tx(x0 + k + 6 + uw / 2, 70, u, 27)))],
                 f'Do not stop at the number. Write {n.r} <b>{u}</b>.', f'“The answer is {n.r} {u}.”')


# ------------------------------------------------------------------ the lessons. dens: same, rel (one is a multiple of the other), any; form: f fraction, m mixed, w whole; over: the parts pass 1 whole / are not enough
SM = [3, 4, 5, 6, 7, 8, 9, 10]
RL = [(2, 4), (2, 6), (2, 8), (3, 6), (3, 9), (4, 8), (2, 10), (5, 10), (3, 12), (4, 12), (6, 12)]
AN = [(2, 3), (3, 4), (2, 5), (4, 6), (3, 5), (2, 7), (4, 5), (6, 8), (6, 9)]; AS = [(2, 3), (3, 4), (2, 5), (4, 6), (6, 4)]
LIST = {
    'g3-add-two-or-more-fractions': dict(op='+', dens='same', d=SM, form='ff'),
    'g3-add-fractions-and-mixed-numbers': dict(op='+', dens='same', d=SM, form='mf'),
    'g3-subtract-two-fractions': dict(op='-', dens='same', d=SM, form='ff', big=1),
    'g3-subtract-from-whole-amounts': dict(op='-', dens='same', d=SM, form='wf'),
    'g3-subtract-from-mixed-numbers': dict(op='-', dens='same', d=SM, form='mf'),
    'g4-add-and-subtract-fractions-with-the-same-denominator': dict(op='+-', dens='same', d=SM + [12], form='ff', big=1),
    'g4-add-fractions-with-total-greater-than-1': dict(op='+', dens='rel', d=RL, form='ff', over=True),
    'g4-add-to-a-mixed-number': dict(op='+', dens='rel', d=RL, form='mf', over=False),
    'g4-add-two-mixed-numbers': dict(op='+', dens='rel', d=RL, form='mm'),
    'g4-subtract-fractions': dict(op='-', dens='rel', d=RL, form='ff'),
    'g4-subtract-from-a-mixed-number': dict(op='-', dens='rel', d=RL, form='mf', over=False),
    'g4-subtract-from-a-mixed-number-breaking-the-whole': dict(op='-', dens='rel', d=RL, form='mf', over=True),
    'g4-subtract-two-mixed-numbers': dict(op='-', dens='rel', d=RL, form='mm', over=False),
    'g5-add-and-subtract-simple-fractions': dict(op='+-', dens='rel', d=RL, form='ff'),
    'g5-add-and-subtract-any-two-fractions': dict(op='+-', dens='any', d=AN, form='ff'),
    'g5-add-mixed-numbers': dict(op='+', dens='any', d=AS, form='mm'),
    'g5-subtract-mixed-numbers': dict(op='-', dens='any', d=AS, form='mm'),
}


def lesson(slug, L, info):
    rng = random.Random(slug); seen = set(); g = slug[1]; two_ = len(L['op']) > 1; k = [0]
    def nx(f=lambda n: True, op=None):
        o = op or L['op'][k[0] % len(L['op'])]
        while True:
            n = pick(rng, L, seen, o)
            if f(n): k[0] += 1; n.two = two_; return n
            seen.discard(n.e)
    mixb = L['form'][0] == 'm' and L.get('over') is None                 # some with a new whole (or a broken one), some without
    neat = lambda n: n.D <= 12 and max(top(n.A), n.t) <= (4 if L['form'] == 'mm' and n.o == '+' else 3) * n.D and (not n.whole or n.a[0] in (2, 3)) and (not mixb or n.over)
    A = nx(lambda n: neat(n) and (L['dens'] != 'any' or len(n.ch) == 2) and (L['form'] != 'ff' or L.get('over') or n.t != n.D), L['op'][0]); B = nx(lambda n: neat(n) and okwrong(n), L['op'][-1]); C = nx(neat, L['op'][0])
    who = [w for w in WHO if w != 'Omar']; rng.shuffle(who); pool = {o: WP[o][:] for o in WP}
    for o in pool: rng.shuffle(pool[o])
    oks = [False, True, False, True, True, False]; tail = oks[2:]; rng.shuffle(tail); oks = oks[:2] + tail
    nm = ' and '.join({'+': 'Add', '-': 'Subtract'}[o] for o in L['op']).replace('and S', 'and s')
    k[0] = 0; sc = pool[C.o].pop()
    for o in pool: q = sorted(pool[o], key=lambda x: len(x[0] + x[1]))[:2]; pool[o] = [x for x in pool[o] if x not in q] + q[::-1]      # the shortest stories go with the steps
    w = lambda d=0: (lambda n: word(n, pool[n.o].pop(), d))(nx())
    f0 = nx(lambda n: neat(n)); f1 = nx(); own = [nx() for _ in range(4)]
    rs = [nx(okwrong) for _ in range(6)]
    t = [dict(name=nm, chart=chartA(A), finish=[calc(f0, 1, True), calc(f1, 0, True)], own=[calc(n) for n in own]),
         dict(name='Is it right?', chart=chartB(B), finish=[right(rs[i], who[i], oks[i], 1 - i) for i in range(2)], own=[right(rs[i], who[i], oks[i]) for i in range(2, 6)]),
         dict(name='Solve a word problem', chart=chartC(C, sc), finish=[w(1), w()], own=[w() for _ in range(4)])]
    return dict(grade=g, cls='g' + g, std=info['ccss'].replace(', ', ' · '), title=info['title'], types=t, exit=[calc(nx()), w()])


def lessons():
    I = index(); return {s: lesson(s, L, I[s]) for s, L in LIST.items()}
