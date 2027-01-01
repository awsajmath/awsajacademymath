"""Mastery Practice: number patterns with a rule and growing shapes (Grade 4), add and subtract 1s, 10s, 100s (Grade 2), shapes with a given area (Grade 3). 4 lessons."""
import random
from qg_kit import *
from qg_shape import ty_ as ty

js = lambda L: ', '.join(map(str, L))
# ================================================================ Grade 4: a rule for numbers
class R:
    def __init__(s, a, d, m=8): s.a, s.d, s.k = a, d, abs(d); s.L = [a + d * i for i in range(m)]; s.up = d > 0; s.op = '+' if s.up else '−'; s.w = 'add' if s.up else 'subtract'; s.rule = f'{s.w} {s.k}'; s.W = cap(s.w)
def cells(L, vals=None, h=110, col=None, jump='', z=20, jn=None):
    """the numbers in boxes in a row; None = an empty box"""
    n = len(L); w = min(40, 212 / n - 6); g = (212 - n * w) / (n - 1) if n > 1 else 0; o = ''
    for i, v in enumerate(L):
        x = 4 + i * (w + g); new = v is None and vals; o += f'<rect x="{x:.1f}" y="40" width="{w:.1f}" height="36" rx="5" fill="{(col or {}).get(i, "#fff")}" stroke="#222" stroke-width="1.8"/>'; t = v if v is not None else (vals[i] if vals else '')
        if t != '': o += tx(round(x + w / 2, 1), 65, t, min(z, w / len(str(t)) / .62), RE if new else '#111')
        if jump and i and (jn is None or i <= jn): X = x - g / 2; o += f'<path d="M{x - g - w / 2 + 3:.1f} 36Q{X:.1f} 14 {x + w / 2 - 3:.1f} 36" fill="none" stroke="{OR}" stroke-width="2.2"/>' + tx(round(X, 1), 17, jump, 15, OR)
    return svg(h, o)
def nl(lo, hi, lab, jumps=(), dots=(), new=(), h=104, y=66):
    """a number line, 1 mark for each 1; numbers at every lab"""
    n = hi - lo; X = lambda v: 12 + 196 * (v - lo) / n; o = f'<path d="M4 {y}H216" stroke="#222" stroke-width="2"/>'
    for v in range(lo, hi + 1): b = v % lab == 0; o += f'<path d="M{X(v):.1f} {y - (8 if b else 5)}V{y + (8 if b else 5)}" stroke="#222" stroke-width="{2 if b else 1.5}"/>' + (tx(round(X(v), 1), y + 26, v, 16) if b else '')
    for a, b, t in jumps: m = (X(a) + X(b)) / 2; o += f'<path d="M{X(a):.1f} {y - 9}Q{m:.1f} {y - 44} {X(b):.1f} {y - 9}" fill="none" stroke="{OR}" stroke-width="2.4"/>' + tx(round(m, 1), y - 33, t, 15, OR)
    for v in dots: o += f'<circle cx="{X(v):.1f}" cy="{y}" r="5" fill="{RE if v in new else "#111"}"/>'
    return svg(h, o)
def rtools(s, i, j, short=None, fin=''):
    """a table from term i to term j (counted from 0), and jumps on a number line"""
    lo, hi = sorted((s.L[i], s.L[j])); T = s.L[i:j + 1]; res = short or js(T[1:]); n = len(T)
    say = [f'Start at [{T[0]}].'] + [f'{T[q]} {s.op} ({s.k}) = {T[q + 1]}.' for q in range(n - 2)] + [f'{T[-2]} {s.op} ({s.k}) = {T[-1]}. {fin or "The next numbers are"} [{res}].']
    return [tabtool(['number', 'value'], [['1st' if q + i == 0 else '2nd' if q + i == 1 else '3rd' if q + i == 2 else f'{q + i + 1}th', T[q] if not q else f'{T[q]}@{q}'] for q in range(n)], say, ('Answer:', res), f'We {s.w} {s.k} each time.', f'The rule is *{s.rule}*.'),
            dict(k='numberline', **{'from': lo, 'to': hi, 'step': s.k}, jumps=[[T[q], T[q + 1], f'{s.op} {s.k}'] for q in range(n - 1)])]
RCV = lambda s: ([f'Make {s.a} with tens and ones.', f'{"Add" if s.up else "Take away"} {s.k} each time.', 'Read the new number.'], [f'Draw a number line. Start at {s.a}.', f'Jump {"on" if s.up else "back"} {s.k} each time.', 'Write where you land.'])
def follow(a, d, n=4, done=0):
    s = R(a, d, n + 1); L = [a] + [None] * n; p1, p2 = cells(L), cells(L, s.L, jump=f'{s.op}{s.k}'); r = js(s.L[1:])
    return mk(f'Start at {a}. {s.W} {s.k} each time. Write the next {n} numbers.', [f'Start: write [[{a}]]', f'Use the rule: {a} {s.op} {s.k} = [[{s.L[1]}]]', f'Use it again: [[{js(s.L[2:])}]]'], r, rtools(s, 0, n)[:1] + [dict(rtools(s, 0, n)[1])], (f'I {s.w} {s.k} to each new number.', f'The next numbers are [{r}].'), RCV(s), (p1, p2), p1, p2, str(s.L[-1]), tall=False, sum_=(f'{a}' + f' {s.op} {s.k}' * n + ' = ?', str(s.L[-1]), f'The next numbers are {r}.'), done=done)
def jumps(a, d, n, lo, hi, lab, done=0):
    s = R(a, d, n + 1); J = [(s.L[i], s.L[i + 1], f'{s.op}{s.k}') for i in range(n)]; p1, p2 = nl(lo, hi, lab, dots=[a]), nl(lo, hi, lab, J, dots=s.L, new=s.L[1:]); r = js(s.L[1:])
    return mk(f'Start at {a}. {s.W} {s.k} each time. Draw {n} jumps. Write the numbers.', [f'Start at [[{a}]].', f'Jump {"on" if s.up else "back"} [[{s.k}]] each time.', f'I land on [[{r}]]'], r, rtools(s, 0, n), (f'1 jump is {s.k}. / I write where I land.', f'I land on [{r}].'), RCV(s), (p1, p2), p1, p2, str(s.L[-1]), tall=False, sum_=(f'{a}' + f' {s.op} {s.k}' * n + ' = ?', str(s.L[-1]), f'I land on {r}.'), done=done)
def rule(a, d, done=0):
    s = R(a, d, 6); L = s.L[:4] + [None, None]; p1, p2 = cells(L, z=18), cells(L, s.L, jump=f'{s.op}{s.k}', z=18); r = js(s.L[4:])
    return mk('Write the next 2 numbers. Write the rule.', [f'Look at 2 numbers: [[{s.rule}]]', f'Check the rule: {s.L[1]} {s.op} {s.k} = [[{s.L[2]}]]', f'Go on: {s.L[2]}, {s.L[3]}, [[{r}]]'], f'{cap(s.rule)}. The next numbers are {r}.', rtools(s, 3, 5, fin=f'The rule is {s.rule}. Next:'), (f'I look at 2 numbers. I check the rule on the others.', f'The rule is {s.rule}. / The next numbers are [{r}].'), RCV(s), (p1, p2), cells(L, col={0: LB, 1: LB}, jump=f'{s.op}{s.k}', jn=1, z=18) if done else p1, p2, str(s.L[5]), tall=False, sum_=(f'{s.L[3]} {s.op} {s.k} {s.op} {s.k} = ?', str(s.L[5]), f'The next numbers are {r}.'), done=done)
def dots(a, d, lo, hi, lab, done=0):
    s = R(a, d, 5); p1 = nl(lo, hi, lab, dots=s.L[:3]); p2 = nl(lo, hi, lab, [(s.L[i], s.L[i + 1], f'{s.op}{s.k}') for i in range(4)], dots=s.L, new=s.L[3:]); r = js(sorted(s.L[3:]) if s.up else s.L[3:])
    return mk(f'The dots start at {a} and follow a rule. Draw the next 2 dots. Write the rule.', [f'The dots are at [[{js(s.L[:3])}]]', f'The rule is [[{s.rule}]]', f'Go on: {s.L[1]}, {s.L[2]}, [[{r}]]'], f'{cap(s.rule)}. The next dots are at {r}.', rtools(s, 2, 4, fin=f'The rule is {s.rule}. Next:'), ('I count from dot to dot.', f'The rule is {s.rule}. / The next dots are at [{r}].'), RCV(s), (p1, p2), p1, p2, str(s.L[4]), tall=False, sum_=(f'{s.L[2]} {s.op} {s.k} {s.op} {s.k} = ?', str(s.L[4]), f'The next dots are at {r}.'), done=done)
def isin(a, d, x, done=0, line=None):
    """is x in the pattern?"""
    s = R(a, d, 40); T = [v for v in s.L if (v <= x if s.up else v >= x)]; ok = T[-1] == x; T = T if ok else s.L[:len(T) + 1]; f = 'Yes' if ok else 'No'; n = len(T); near = T[-2:]
    why = f'{f}. ' + (f'The pattern has {x}.' if ok else f'After {near[0]} comes {near[1]}. {x} is not there.')
    if line: lo, hi, lab = line; p1 = nl(lo, hi, lab, dots=[a]); p2 = nl(lo, hi, lab, [(T[i], T[i + 1], f'{s.op}{s.k}' if s.k > 2 else s.k) for i in range(n - 1)], dots=T, new=T[1:])
    else: L = [a, s.L[1], s.L[2]] + [None] * (n - 3); p1 = cells(L, z=18); p2 = cells(L, T, jump=f'{s.op}{s.k}', z=18, col={n - 1: HH if ok else OO})
    q = f'Start at {a}. {s.W} {s.k} each time. ' + (f'Draw the jumps. Is {x} in the pattern?' if line else f'Is {x} in the pattern?'); eqs = (T[-2], T[-1])
    return mk(q, [f'Start and go on: {T[0]}, [[{js(T[1:3] if n > 3 else T[1:2])}]]', f'Go near {x}: [[{js(T[3:] if n > 3 else T[2:])}]]', f'Write yes or no: [[{f}]]'], why, [dict(rtools(s, 0, n - 1, short=f, fin=f'Is {x} there?')[0]), asktool(f'Is it {x}?', [f'word {v}' for v in T[-3:]], [2] if ok else [], ['yes', 'no'], f'Is {x} in the pattern? [{f}].', f'We {s.w} {s.k} each time.', f'After {near[0]} comes <b>{near[1]}</b>.', ('Is it there?', f), names=[str(v) for v in T[-3:]])], (f'I go on until I come to {x} or pass it.', f'Is {x} in the pattern? [{f}].' + ('' if ok else f' / After {near[0]} comes {near[1]}.')), RCV(s), (p1, p2), p1, p2, f, tall=False, done=done)
def chFollow(a, d):
    s = R(a, d, 5); L = [a] + [None] * 4; J = f'{s.op}{s.k}'; return chart('Follow the rule', f'Start at {a}. {s.W} {s.k} each time.', [('Start', f'Write {{b:{a}}}. The rule is {{o:{s.rule}}}.', cells(L, col={0: LB}, h=100)), ('Use the rule', f'{{b:{a}}} {s.op} {{o:{s.k}}} = {{r:{s.L[1]}}}.', cells([a, None, None, None, None], [a, s.L[1], '', '', ''], col={0: LB}, jump=J, jn=1, h=100)), ('Use it again', f'{s.L[1]} {s.op} {{o:{s.k}}} = {{r:{s.L[2]}}}. Go on.', cells(L, s.L, col={0: LB}, jump=J, h=100))], f'{s.W} {s.k} to the <b>new</b> number each time, not to {a}.', f'“Start at {a}. {s.W} {s.k}: {js(s.L[1:])}.”')
def chRule(a, d):
    s = R(a, d, 6); L = s.L[:4] + [None, None]; J = f'{s.op}{s.k}'; return chart('Find the rule', f'{js(s.L[:4])}, ...', [('Look at 2 numbers', f'From {s.L[0]} to {s.L[1]}: {{o:{s.rule}}}.', cells(L, col={0: LB, 1: LB}, jump=J, jn=1, z=18, h=100)), ('Check the rule', f'{s.L[1]} {s.op} {s.k} = {s.L[2]}. {s.L[2]} {s.op} {s.k} = {s.L[3]}. {{g:✓}}', cells(L, col={i: LB for i in range(4)}, jump=J, jn=3, z=18, h=100)), ('Go on', f'{{r:{s.L[4]}}} and {{r:{s.L[5]}}} come next.', cells(L, s.L, jump=J, z=18, h=100))], 'Check the rule on <b>all</b> the numbers, not only on the first 2.', f'“The rule is {s.rule}. Next: {js(s.L[4:])}.”')
def chIn(a, d, x):
    s = R(a, d, 40); T = s.L[:len([v for v in s.L if v <= x]) + 1]; n = len(T); J = f'{s.op}{s.k}'; L = T; return chart('Is it in the pattern?', f'Start at {a}. {s.W} {s.k}. Is {x} there?', [('Start and go on', f'{s.W} {{o:{s.k}}} each time.', cells(T[:3] + [None] * (n - 3), jump=J, jn=2, z=18, h=100)), (f'Go near {x}', f'Stop when you come to {x} or pass it.', cells(L, col={n - 2: YE, n - 1: YE}, jump=J, z=18, h=100)), ('Write yes or no', f'After {T[-2]} comes {T[-1]}. {{r:{x} is not there.}}', svg(100, tx(110, 48, 'No', 38, RE) + tx(110, 86, f'{T[-2]}, {T[-1]}', 24)))], f'Do not guess. Use the rule until you come to {x} or <b>pass</b> it.', f'“{T[-2]}, then {T[-1]}. {x} is not in the pattern.”')

# ================================================================ Grade 4: growing shapes
def cellsof(kind, k):
    if kind == 'L': return [(0, y) for y in range(k + 1)] + [(x, k) for x in range(1, k + 1)]                       # 3, 5, 7
    if kind == 'two': return [(x, y) for y in (0, 1) for x in range(k + 1)]                                           # 4, 6, 8
    if kind == 'plus': return [(k, k)] + [p for i in range(1, k + 1) for p in ((k - i, k), (k + i, k), (k, k - i), (k, k + i))]      # 5, 9, 13
    if kind == 'T': return [(x, 0) for x in range(2 * k + 1)] + [(k, y) for y in range(1, k + 1)]                      # 4, 7, 10
    if kind == 'three': return [(x, y) for y in range(3) for x in range(k)]                                           # 3, 6, 9
    if kind == 'U': return [(0, y) for y in range(k + 1)] + [(2, y) for y in range(k + 1)] + [(1, k)]                  # 5, 7, 9
    if kind == 'E': return [(x, y) for y in (0, 2, 4) for x in range(k + 1)] + [(0, 1), (0, 3)]                       # 8, 11, 14
    if kind == 'tall': return [(0, y) for y in range(k)] + [(1, k - 1)]                                               # 2, 3, 4
    if kind == 'stairs': return [(x, y) for y in range(k) for x in range(y + 1)]                                      # 1, 3, 6
    if kind == 'four': return [(x, y) for y in range(k) for x in range(4)]                                           # 4, 8, 12
def cnt(kind, k): return len(cellsof(kind, k))
def adds(kind, k): return cnt(kind, k + 1) - cnt(kind, k)
def shp(kind, k, x, y, c, new=False, base='#fff', over=None):
    """step k, its bottom left at x, y; new = the squares that were added get a color"""
    P = cellsof(kind, k); H = max(b for _, b in P) + 1; old = set()
    if new and k > 1: Q = cellsof(kind, k - 1); hq = max(b for _, b in Q) + 1; dx = 1 if kind in ('plus', 'T') else 0; dy = (1 if kind == 'plus' else 0 if kind in ('T', 'two', 'three', 'E', 'stairs', 'four') else H - hq); old = {(a + dx, b + dy) for a, b in Q}
    return ''.join(f'<rect x="{x + a * c:.1f}" y="{y - (H - b) * c:.1f}" width="{c:g}" height="{c:g}" fill="{over or (LO if new and k > 1 and (a, b) not in old else base)}" stroke="#111" stroke-width="1.6"/>' for a, b in P)
def size(kind, k): P = cellsof(kind, k); return max(a for a, _ in P) + 1, max(b for _, b in P) + 1
def steps(kind, ks, h=112, new=False, nums=None, c=None, y=None, base='#fff'):
    W = [size(kind, k)[0] for k in ks]; H = max(size(kind, k)[1] for k in ks); y = y or h - 28; n = len(ks); fs = 15 if n < 4 else 14; col = lambda w, c: max(w * c, fs * 3.1)   # each step is at least as wide as its label
    c = c or min(15, (y - (24 if nums else 6)) / H)
    while sum(col(w, c) for w in W) + 5 * (n - 1) > 212 and c > 4: c -= .25
    g = (212 - sum(col(w, c) for w in W)) / n; X = 4 + g / 2; o = ''
    for w, k in zip(W, ks): m = col(w, c); o += shp(kind, k, X + (m - w * c) / 2, y, c, new, base) + tx(round(X + m / 2, 1), y + 20, f'Step {k}', fs) + (tx(round(X + m / 2, 1), round(y - size(kind, k)[1] * c - 6, 1), nums[k - 1], 16, RE) if nums else ''); X += m + g
    return o
def dgrid(cols, rows, c, x, y): return f'<path d="' + ''.join(f'M{x + i * c:g} {y}v{rows * c}' for i in range(cols + 1)) + ''.join(f'M{x} {y + j * c:g}h{cols * c}' for j in range(rows + 1)) + '" stroke="#999" stroke-width="1.5" fill="none"/>'
def grows(V, D, fin, res):
    """the rows and sentences of a table; from 7 steps on the first steps are there from the start"""
    m = len(V); g = max(1, m - 4); rows = [[f'step {k}', V[k - 1] if k <= g else f'{V[k - 1]}@{k - g}'] for k in range(1, m + 1)][-6:]
    return rows, [f'Step 1 has [{V[0]}] squares.' if g == 1 else f'Each step adds [{D[0]}]. Step {g} has {V[g - 1]}.'] + [f'Add ({D[i]}). Step {i + 2} has {V[i + 1]}.' for i in range(g - 1, m - 2)] + [f'Add ({D[-1]}). {fin} [{res}].']
def gtool(kind, m, res, fin, eq0):
    V = [cnt(kind, k) for k in range(1, m + 1)]; D = [V[i + 1] - V[i] for i in range(m - 1)]; same_ = len(set(D)) == 1
    rows, say = grows(V, D, fin, res)
    return tabtool(['step', 'squares'], rows, say, (eq0, res), f'Each step adds {D[0]} squares.' if same_ else 'Each step adds 1 more than the step before.', f'Step {m} has *{V[-1]}* squares.')
def jtool(kind, m): V = [cnt(kind, k) for k in range(1, m + 1)]; return dict(k='numberline', **{'from': V[0], 'to': V[-1], 'step': 1}, jumps=[[V[i], V[i + 1], f'+ {V[i + 1] - V[i]}'] for i in range(m - 1)])
def jsum(kind, m, fin=''): V = [cnt(kind, k) for k in range(1, m + 1)]; return (f'{V[0]}' + ''.join(f' + {V[i + 1] - V[i]}' for i in range(m - 1)) + ' = ?', str(V[-1]), fin or f'Step {m} has {V[-1]} squares.')
GCV = ([f'Build steps 1, 2 and 3 with cubes.', 'Look at the new cubes in each step.', 'Build the next step.'], ['Draw the 3 steps.', 'Color the new squares.', 'Draw the next step.'])
def flat(kind, on):
    """steps 1 to 3 and an empty grid for step 4, side by side (for the exit ticket)"""
    o = ''.join(shp(kind, k, 24 + 48 * (k - 1) - size(kind, k)[0] * 5, 84, 10, on, LB if on else '#fff') + tx(24 + 48 * (k - 1), 104, f'Step {k}', 14) for k in (1, 2, 3)); return svg(112, o + dgrid(4, 5, 16, 153, 4) + (shp(kind, 4, 153, 84, 16, True, LB) if on else '') + tx(185, 104, 'Step 4', 14))
def nextstep(kind, m=4, done=0, draws=False):
    V = [cnt(kind, k) for k in range(1, m + 1)]; D = [V[i + 1] - V[i] for i in range(m - 1)]; n = V[-1]; w, hh = size(kind, m); same_ = len(set(D)) == 1; p1 = svg(112, steps(kind, (1, 2, 3)))
    if draws:
        c = min(15, 74 / hh); gw, gh = max(w + 2, 9), hh; f = lambda on: svg(212, steps(kind, (1, 2, 3), h=112, new=on) + (lambda gx, gy: dgrid(gw, gh, c, gx, gy) + (shp(kind, m, gx + c, gy + gh * c, c, True, LB) if on else ''))(110 - gw * c / 2, 118) + tx(110, 118 + gh * c + 17, f'Step {m}', 15)); p1, p2 = f(0), f(1)
    else: p2 = svg(112, steps(kind, (1, 2, 3, 4) if m == 4 else (3, 4, 5), new=True, nums=V))
    q = f'Draw step {m}. How many squares are in it?' if draws else f'How many squares are in step {m}?'
    how = [f'Count each step: [[{js(V[:3])}]]', f'Find what is added: [[{D[0]}]]' if same_ else f'Find what is added: [[{js(D[:2])}]], then {js(D[2:])}', 'Add again: ' + (f'{V[-2]} + {D[-1]} = [[{n}]]' if m == 4 else f'step {m} has [[{n}]]')]
    return mk(q, how, f'{n} squares', [gtool(kind, m, str(n), f'Step {m} has', f'Step {m}:'), jtool(kind, m)], ('I count the squares in each step. / I find what is added.', f'Step {m} has [{n}] squares.'), GCV, (svg(112, steps(kind, (1, 2, 3))), p2 if not draws else svg(112, steps(kind, (1, 2, 3, 4) if m == 4 else (3, 4, 5), new=True, nums=V))), svg(112, steps(kind, (1, 2, 3), nums=V, base=LB)) if done and not draws else p1, p2, str(n), sum_=jsum(kind, m), done=done)
def exitdraw(kind): p = nextstep(kind, draws=True); return art(p, flat(kind, 0), flat(kind, 1), str(cnt(kind, 4)), True)
def tab(V, known, h=84, col=None, red=()):
    n = len(V); w = min(26, 150 / n); X = 66; o = tx(31, 34, 'step', 15) + tx(31, 66, 'squares', 15)
    for i, v in enumerate(V):
        x = X + i * w; k = i in known or i in red
        for j, t in enumerate((i + 1, v)): o += f'<rect x="{x:g}" y="{14 + 32 * j}" width="{w:g}" height="32" fill="{(col or {}).get(i, "#fff") if j else "#fff"}" stroke="#222" stroke-width="1.6"/>' + (tx(round(x + w / 2, 1), 36 + 32 * j, t, 16, RE if j and i in red else '#111') if not j or k else '')
    return svg(h, o)
def table(kind, m, done=0):
    """fill in the table up to step m"""
    V = [cnt(kind, k) for k in range(1, m + 1)]; d = V[1] - V[0]; f = lambda c: svg(176, steps(kind, (1, 2, 3), h=100, new=c == 1) + '<g transform="translate(0 98)">' + tab(V, (0, 1), red=range(2, m) if c == 1 else (2,) if c else ()).split('>', 1)[1].rsplit('</svg>', 1)[0] + '</g>')
    return mk(f'Complete the table. How many squares are in step {m}?', [f'Write what you know: step 3 has [[{V[2]}]]', f'Find the rule: add [[{d}]]', f'Go on: [[{js(V[3:])}]]'], f'{V[-1]} squares. The table: {js(V)}', [gtool(kind, m, str(V[-1]), f'Step {m} has', f'Step {m}:'), jtool(kind, m)], (f'Each step adds {d}. / I add {d} until step {m}.', f'Step {m} has [{V[-1]}] squares.'), GCV, (f(0), f(1)), f(2 if done else 0), f(1), str(V[-1]), sum_=jsum(kind, m), done=done)
class Lin:
    """a rule in words: step 1 has a squares, each step adds d"""
    def __init__(s, a, d, m): s.a, s.d, s.m = a, d, m; s.V = [a + d * i for i in range(m)]
def lintools(s, res, fin, eq0):
    V, m, d = s.V, s.m, s.d; return [tabtool(['step', 'squares'], *grows(V, [d] * (m - 1), fin, res), (eq0, res), f'Each step adds {d} squares.', f'Step {m} has *{V[-1]}* squares.'), dict(k='numberline', **{'from': V[0], 'to': V[-1], 'step': 1}, jumps=[[V[i], V[i + 1], f'+ {d}'] for i in range(m - 1)])]
def words(a, d, m, done=0):
    s = Lin(a, d, m); V = s.V; p1, p2 = tab(V, (0,), h=104), tab(V, (0,), red=range(1, m), h=104, col={m - 1: YE})
    return mk(f'Step 1 has {a} squares. Each step adds {d} squares. How many squares are in step {m}?', [f'Write what you know: step 1 has [[{a}]]', f'Find the rule: add [[{d}]]', f'Go on: [[{js(V[1:])}]]'], f'{V[-1]} squares', lintools(s, str(V[-1]), f'Step {m} has', f'Step {m}:'), (f'I start at {a}. / I add {d} for each new step.', f'Step {m} has [{V[-1]}] squares.'), GCV, (p1, p2), p1, p2, str(V[-1]), tall=False, sum_=(f'{a}' + f' + {d}' * (m - 1) + ' = ?', str(V[-1]), f'Step {m} has {V[-1]} squares.'), done=done)
def drawrule(kind, done=0):
    a, d = cnt(kind, 1), adds(kind, 1); s = Lin(a, d, 3); V = s.V; c = 13; g = lambda on: svg(134, dgrid(16, 7, c, 6, 6) + (''.join(shp(kind, k, x, 6 + 6 * c, c, True, LB) for k, x in zip((1, 2, 3), (6 + c, 6 + 5 * c, 6 + 10 * c))) + ''.join(tx(6 + c * z, 118, f'Step {k}', 15) for k, z in zip((1, 2, 3), (2.5, 7, 12.5))) if on else '')); p1, p2 = g(0), g(1)
    return mk(f'Draw steps 1, 2 and 3 of a pattern. Step 1 has {a} squares. Each step adds {d} squares.', [f'Step 1: draw [[{a}]] squares.', f'Step 2: {a} + {d} = [[{V[1]}]]', f'Step 3: {V[1]} + {d} = [[{V[2]}]]'], f'Any pattern with {js(V)} squares. This is 1 way.', lintools(s, str(V[2]), 'Step 3 has', 'Step 3:'), (f'I draw {a} squares. / I add {d} for each new step.', f'Step 3 has [{V[2]}] squares.'), ([f'Take {a} cubes. Build step 1.', f'Add {d} cubes for step 2.', f'Add {d} more for step 3.'], [f'Draw {a} squares.', f'Draw them again. Add {d}.', f'Draw them again. Add {d} more.']), (p1, p2), p1, p2, str(V[2]), sum_=(f'{a} + {d} + {d} = ?', str(V[2]), f'Step 3 has {V[2]} squares.'), done=done)
def whichstep(kind, m, done=0):
    V = [cnt(kind, k) for k in range(1, m + 1)]; d = V[1] - V[0]; n = V[-1]; p1 = svg(112, steps(kind, (1, 2, 3))); p2 = svg(200, steps(kind, (1, 2, 3), new=True) + '<g transform="translate(0 112)">' + tab(V, range(m), col={m - 1: YE}).split('>', 1)[1].rsplit('</svg>', 1)[0] + '</g>')
    return mk(f'Which step has {n} squares?', [], f'Step {m}', [gtool(kind, m, f'Step {m}', f'{n} squares:', 'Answer:')], (f'Each step adds {d}. / I add until I have {n}.', f'[Step {m}] has {n} squares.'), GCV, (p1, p2), p1, p2, f'Step {m}', done=done) if m > 9 else _which(kind, m, V, d, n, p1, p2, done)
def _which(kind, m, V, d, n, p1, p2, done):
    t = [gtool(kind, m, f'step {m}', f'{n} squares is', 'Answer:'), boxtool([(f'word {v}', 0 if v == n else 1, f'Step {i + 1} has {v}', f'step {i + 1}') for i, v in enumerate(V)][-4:], [f'{n} squares', 'fewer'], f'Each step adds [{d}]. Look at each step.', f'[step {m}] has {n} squares.', f'We add {d} each time.', f'Step {m} has <b>{n}</b> squares.', ('Answer:', f'step {m}'))]
    return mk(f'Which step has {n} squares?', [f'Find the rule: add [[{d}]]', f'Go on to {n}: [[{js(V[3:])}]]', f'Write the step: step [[{m}]]'], f'step {m}', t, (f'Each step adds {d}. / I add until I have {n}.', f'It is [step {m}].'), GCV, (p1, p2), svg(112, steps(kind, (1, 2, 3), new=True, base=LB)) if done else p1, p2, f'step {m}', done=done)
def checkstep(kind, m, said, w, done=0):
    """w says step m has `said` squares: draw it to check"""
    p = nextstep(kind, m, draws=True); V = [cnt(kind, k) for k in range(1, m + 1)]; n = V[-1]; ok = said == n; D = V[-1] - V[-2]; f = 'Yes' if ok else 'No'
    return mk(f'{w} says step {m} has {said} squares. Draw step {m} to check. Is {w} right?', [f'Step {m - 1} has [[{V[-2]}]] squares.', f'Step {m} adds [[{D}]]. It has [[{n}]].', f'Same number? [[{f}]]'], f'{f}. Step {m} has {n} squares.', [gtool(kind, m, str(n), f'Step {m} has', f'Step {m}:'), jtool(kind, m)], ('I draw the step. I count the squares.', f'Step {m} has [{n}] squares. / {w} is {"right" if ok else "not right"}.'), GCV, p['fig'], p['art'] if 'art' in p else '', p['key'] if 'key' in p else '', str(n), sum_=jsum(kind, m), done=done)
def chNext(kind):
    V = [cnt(kind, k) for k in range(1, 5)]; d = V[1] - V[0]; return chart('Find the next step', 'How many squares are in step 4?', [('Count each step', f'{{b:{V[0]}}}, {{b:{V[1]}}}, {{b:{V[2]}}} squares.', svg(120, steps(kind, (1, 2, 3), h=120, nums=V, base=LB))), ('Find what is added', f'Look at the {{o:new}} squares. Each step adds {{o:{d}}}.', svg(120, steps(kind, (1, 2, 3), h=120, new=True, base=LB))), ('Add again', f'{V[2]} + {{o:{d}}} = {{y:{V[3]}}}.', svg(120, steps(kind, (3, 4), h=120, new=True, nums=V, base=LB)))], f'Count <b>all</b> the squares in the step, not only the new ones.', f'“Each step adds {d}. Step 4 has {V[3]} squares.”')
def chTab(kind, m=6):
    V = [cnt(kind, k) for k in range(1, m + 1)]; d = V[1] - V[0]; return chart('Use a table', f'How many squares are in step {m}?', [('Write what you know', f'{{b:{js(V[:3])}}} squares.', svg(120, steps(kind, (1, 2, 3), h=120, nums=V, base=LB))), ('Find the rule', f'Each step adds {{o:{d}}}.', tab(V, (0, 1, 2), h=120, col={0: LB, 1: LB, 2: LB})), ('Go on', f'Add {{o:{d}}} until step {m}: {{y:{V[-1]}}}.', tab(V, (0, 1, 2), h=120, red=(3, 4, 5), col={m - 1: YE}))], f'Do not skip a step. Add {d} for <b>each</b> new step.', f'“Each step adds {d}. Step {m} has {V[-1]} squares.”')
def chWhich(kind, m):
    V = [cnt(kind, k) for k in range(1, m + 1)]; d = V[1] - V[0]; return chart('Find the step', f'Which step has {V[-1]} squares?', [('Find the rule', f'Each step adds {{o:{d}}}.', svg(120, steps(kind, (1, 2, 3), h=120, new=True, base=LB))), (f'Go on to {V[-1]}', f'{js(V[:3])}, {{r:{js(V[3:])}}}.', tab(V, (0, 1, 2), h=120, red=range(3, m), col={m - 1: YE})), ('Write the step', f'{V[-1]} squares is {{y:step {m}}}.', big(f'step {m}', 120, 34))], f'The answer is the <b>step</b> number, not {V[-1]}.', f'“Step {m} has {V[-1]} squares.”')

# ================================================================ Grade 2: add and subtract 1s, 10s, 100s
PN = ('hundreds', 'tens', 'ones'); PC = (BL, OR, GR); PF = (LB, LO, HH)
def dg(n): return n // 100, n // 10 % 10, n % 10
def pvc(n, more=(0, 0, 0), cross=(0, 0, 0), col=False, foot=None, lit=None, h=136):
    """a place value chart with counters; more = counters drawn in; cross = counters crossed out"""
    o = ''
    for j, a in enumerate(dg(n)):
        x = 5 + 70 * j; o += f'<rect x="{x}" y="4" width="70" height="24" fill="{PF[j] if col else "#fff"}" stroke="#222" stroke-width="1.8"/>' + tx(x + 35, 21, PN[j], 14, w=600) + f'<rect x="{x}" y="28" width="70" height="{h - 32 - (24 if foot else 0)}" fill="{YE if lit == j else "#fff"}" stroke="#222" stroke-width="1.8"/>'
        for i in range(a + more[j]):
            X, Y = x + 15 + i % 3 * 20, 42 + i // 3 * 20; o += f'<circle cx="{X}" cy="{Y}" r="7.5" fill="{(RE if i >= a else (PF[j] if col else "#444"))}" stroke="#111" stroke-width="1.5"/>'
            if i >= a + more[j] - cross[j]: o += f'<path d="M{X - 8} {Y - 8}L{X + 8} {Y + 8}M{X + 8} {Y - 8}L{X - 8} {Y + 8}" stroke="{RE}" stroke-width="2.6"/>'
        if foot: o += tx(x + 35, h - 6, foot[j], 20, RE if lit == j else '#111')
    return svg(h, o)
class C2:
    """a number and a change of 1s, 10s or 100s; no regrouping"""
    def __init__(s, n, j, c, up=True): s.n, s.j, s.c, s.up = n, j, c, up; s.v = c * (100, 10, 1)[j]; s.r = n + s.v if up else n - s.v; s.op = '+' if up else '−'; assert 0 <= dg(n)[j] + (c if up else -c) <= 9, (n, j, c); s.e = f'{n} {s.op} {s.v}'; s.u = PN[j]; s.d0, s.d1 = dg(n)[j], dg(s.r)[j]; s.w = pl(c, PN[j][:-1])
    def fig(s): m = tuple(s.c if i == s.j else 0 for i in range(3)); return (pvc(s.n, h=112), pvc(s.n, more=m if s.up else (0, 0, 0), cross=(0, 0, 0) if s.up else m, lit=s.j, foot=dg(s.r)))
    def tools(s): return [dict(k='pvchart', cols=['H', 'T', 'O'], digits=str(s.n)), dict(k='base10', n=s.n), dict(k='column', a=s.n, b=s.v, op=s.op)]
    def cv(s): return ([f'Make {s.n} with hundreds, tens and ones.', f'{"Add" if s.up else "Take away"} {s.w}.', 'Read the new number.'], [f'Draw a place value chart for {s.n}.', f'{"Draw" if s.up else "Cross out"} {s.w}.', 'Write the new number.'])
def digit(n, j, c, up=True, done=0):
    s = C2(n, j, c, up); p1, p2 = s.fig()
    return mk(f'{s.e} = ? Which digit changes?', [f'Look at the change: {s.v} is [[{s.w}]]', f'Change 1 digit: {s.d0} {s.op} {c} = [[{s.d1}]] [[w|{s.u}]]', f'Write the number: [[{s.r}]]'], f'{s.r}. The {s.u} digit changes.', s.tools()[:2], (f'{s.v} is {s.w}. / Only the {s.u} digit changes.', f'{s.e} = [{s.r}].'), s.cv(), (p1, p2), pvc(n, h=112), p2, str(s.r), sum_=(f'{s.e} = ?', str(s.r), f'The {s.u} digit changes.'), done=done)
def change(n, j, c, up=True, done=0):
    """draw more counters or cross them out"""
    s = C2(n, j, c, up); p1, p2 = s.fig(); q = f'The chart shows {n}. ' + (f'Draw {c} more {s.u if c > 1 else s.u[:-1]}.' if up else f'Cross out {s.w}.') + ' Write the new number.'
    return mk(q, [f'{s.w} is [[{s.v}]].', f'{cap(s.u)}: {s.d0} {s.op} {c} = [[{s.d1}]]', f'{s.e} = [[{s.r}]]'], str(s.r), s.tools()[:2], (f'I {"draw" if up else "cross out"} {s.w}. / Then I read the chart.', f'The new number is [{s.r}].'), s.cv(), (p1, p2), pvc(n, h=126 if up else 112), p2, str(s.r), sum_=(f'{s.e} = ?', str(s.r), f'The new number is {s.r}.'), done=done)
def lines(E, A=None, h=112): return svg(h, ''.join(tx(136, 28 + 36 * i, f'{e} =', 21, a='end') + f'<rect x="146" y="{7 + 36 * i}" width="62" height="29" fill="#fff" stroke="#222" stroke-width="1.8"/>' + (tx(177, 29 + 36 * i, A[i], 22, RE) if A else '') for i, e in enumerate(E)))
def three(n, c, up=True, done=0):
    S3 = [C2(n, j, c, up) for j in (2, 1, 0)]; p1 = lines([s.e for s in S3]); p2 = lines([s.e for s in S3], [s.r for s in S3]); a = js([s.r for s in S3]); s = S3[2]
    return mk('Find the 3 answers. Which digit changes each time?', [f'{"Add" if up else "Take away"} {x.v}: {x.e} = [[{x.r}]]' for x in S3], f'{a}. The ones change, then the tens, then the hundreds.', [tabtool(['problem', 'answer'], [[x.e, f'{x.r}@{i}'] for i, x in enumerate(S3)], [f'{S3[0].v} is ({S3[0].w}). The ones change: {S3[0].r}.', f'{S3[1].v} is ({S3[1].w}). The tens change: {S3[1].r}.', f'{S3[2].v} is ({S3[2].w}). The hundreds change: [{s.r}].'], ('Last answer:', str(s.r)), 'Only 1 digit changes each time.', f'*{c}* ones, *{c}* tens, *{c}* hundreds.'), dict(k='pvchart', cols=['H', 'T', 'O'], digits=str(n))], ('I look at the size of the number. / Is it ones, tens or hundreds?', f'The answers are {S3[0].r}, {S3[1].r} and [{s.r}].'), s.cv(), (p1, p2), p1, p2, str(s.r), sum_=(f'{s.e} = ?', str(s.r), f'The answers are {a}.'), done=done)
def added(n, j, c, done=0):
    """the chart shows n: draw counters to make r. What did you add?"""
    s = C2(n, j, c); p1, p2 = s.fig()
    return mk(f'The chart shows {n}. Draw counters to make {s.r}. What did you add?', [f'Which digit changes? The [[w|{s.u}]]', f'{cap(s.u)}: from {s.d0} to {s.d1} is [[{c}]] more.', f'I add [[{s.v}]].'], f'{s.v}', [tabtool(['place', f'{n}', f'{s.r}'], [[PN[i], dg(n)[i], f'{dg(s.r)[i]}@1'] for i in range(3)], [f'Look at each digit of [{n}].', f'Only the ({s.u}) digit changes: {s.d0} to {s.d1}.', f'That is {s.w}. We add [{s.v}].'], ('Added:', str(s.v)), f'{c} {s.u if c > 1 else s.u[:-1]} is {s.v}.', f'{n} + *{s.v}* = {s.r}.'), dict(k='numberline', **{'from': n, 'to': s.r, 'step': s.v // c}, jumps=[[n + s.v // c * i, n + s.v // c * (i + 1), f'+ {s.v // c}'] for i in range(c)])][:1] + [dict(k='partwhole', whole=s.r, parts=[n, '?'])], (f'I look for the digit that changes. / It is the {s.u} digit.', f'I add [{s.v}].'), s.cv(), (p1, p2), pvc(n, h=126), p2, str(s.v), sum_=(f'{n} + ___ = {s.r}', str(s.v), f'I add {s.v}.'), done=done)
def chDig(n, j, c, up):
    s = C2(n, j, c, up); f = s.fig(); return chart('Which digit changes?' if up else 'Take away', f'{s.e}', [('Look at the change', f'{s.v} is {{o:{s.w}}}.', big(f'{s.v}', 136, 46, OR, s.w)), ('Change 1 digit', f'Only the {s.u} change: {s.d0} {s.op} {{o:{c}}} = {{r:{s.d1}}} {s.u}.', pvc(n, more=tuple(c if i == j else 0 for i in range(3)) if up else (0, 0, 0), cross=tuple(c if i == j else 0 for i in range(3)) if not up else (0, 0, 0), col=True, lit=j)), ('Write the number', f'{s.e} = {{y:{s.r}}}. The other digits stay the same.', big(str(s.r), 136, 46))], f'{s.v} is {s.w}, <b>not</b> {pl(c, "one") if j != 2 else pl(c, "ten")}. Look at the zeros.' if j != 2 else f'{s.v} is {s.w}. The tens and hundreds stay the <b>same</b>.', f'“{s.v} is {s.w}. Only the {s.u} digit changes.”')
def chThree(n, c):
    S3 = [C2(n, j, c) for j in (2, 1, 0)]; return chart('See the pattern', f'{n} + {c}, {n} + {c}0, {n} + {c}00', [(f'Add {c}', f'{{g:{pl(c, "one")}}}: the {{g:ones}} change. {n} + {c} = {S3[0].r}.', pvc(n, more=(0, 0, c), lit=2, foot=dg(S3[0].r))), (f'Add {c}0', f'{{o:{pl(c, "ten")}}}: the {{o:tens}} change. {n} + {c}0 = {S3[1].r}.', pvc(n, more=(0, c, 0), lit=1, foot=dg(S3[1].r))), (f'Add {c}00', f'{{b:{pl(c, "hundred")}}}: the {{b:hundreds}} change. {n} + {c}00 = {S3[2].r}.', pvc(n, more=(c, 0, 0), lit=0, foot=dg(S3[2].r)))], f'The {c} is the same, but its <b>place</b> is not.', f'“{c} ones, {c} tens, {c} hundreds. Only 1 digit changes.”')

# ================================================================ Grade 3: shapes with a given area
def poly_(n, r, W=6, H=4):
    """n squares that join on full sides"""
    while 1:
        P = [(r.randrange(W), r.randrange(H))]
        while len(P) < n:
            x, y = r.choice(P); a, b = r.choice(((1, 0), (-1, 0), (0, 1), (0, -1))); q = (x + a, y + b)
            if 0 <= q[0] < W and 0 <= q[1] < H and q not in P: P.append(q)
        w, h = max(p[0] for p in P) - min(p[0] for p in P) + 1, max(p[1] for p in P) - min(p[1] for p in P) + 1
        if w >= 2 and h >= 2: return P
def agrid(P=(), W=8, H=5, c=24, extra=(), num=False, fill='#ddd', h=None, lab=(), xc=LO):
    h = h or H * c + 8; x0 = 110 - W * c / 2; y0 = (h - H * c) / 2; o = ''
    for L, f, k0 in ((P, fill, 0), (extra, xc, 0)):
        for i, (a, b) in enumerate(L): o += f'<rect x="{x0 + a * c:g}" y="{y0 + b * c:g}" width="{c}" height="{c}" fill="{f}"/>' + (tx(x0 + (a + .5) * c, y0 + (b + .5) * c + 5.5, i + 1, 15) if num else '')
    o += '<path d="' + ''.join(f'M{x0 + i * c:g} {y0:g}v{H * c}' for i in range(W + 1)) + ''.join(f'M{x0:g} {y0 + j * c:g}h{W * c}' for j in range(H + 1)) + '" stroke="#888" stroke-width="1.5" fill="none"/>'; A = list(P) + list(extra); S_ = set(A)
    e = ''.join(f'M{x0 + (a + p) * c:g} {y0 + (b + q) * c:g}L{x0 + (a + s) * c:g} {y0 + (b + t) * c:g}' for a, b in A for (dx, dy, p, q, s, t) in ((0, -1, 0, 0, 1, 0), (0, 1, 0, 1, 1, 1), (-1, 0, 0, 0, 0, 1), (1, 0, 1, 0, 1, 1)) if (a + dx, b + dy) not in S_)
    return svg(h, o + (f'<path d="{e}" stroke="#111" stroke-width="3" stroke-linecap="round"/>' if e else '') + ''.join(tx(x, y, t, 17) for x, y, t in lab))
def mv(P, dx, dy): return [(a + dx, b + dy) for a, b in P]
def order_(P): return sorted(P, key=lambda p: (p[1], p[0]))
SU = lambda n: f'{n} square units'
def rowsof(P): R_ = {}; [R_.setdefault(b, []).append(a) for a, b in P]; return [len(R_[k]) for k in sorted(R_)]
def ACV(n): return ([f'Take {n} square tiles.', 'Put them side by side. Leave no gap.', 'Count the tiles.'], ['Use squared paper.', f'Shade {n} squares that join.', 'Count them again.'])
def rowtool(P, res, fin):
    q = rowsof(P); T = 0; say = ['Count the squares in [each row].']; rows = []
    for i, k in enumerate(q): T += k; rows.append([f'row {i + 1}', f'{k}@{i + 1}']); say.append(f'Row {i + 1} has ({k}). Now we have {T}.' if i < len(q) - 1 else f'Row {i + 1} has ({k}). {fin} [{res}].')
    return tabtool(['row', 'squares'], rows, say, ('Area:', res), 'Each square is 1 square unit.', f'{" + ".join(map(str, q))} = *{T}*.')
def area(n, r, done=0):
    P = order_(mv(poly_(n, r), 1, 0)); q = rowsof(P); p1, p2 = agrid(P), agrid(P, fill=LB, num=True)
    return mk('What is the area of the shape?', ['Look at 1 square: [[1]] square unit', f'Count all the squares: {" + ".join(map(str, q))} = [[{n}]]', f'Write the area: [[{SU(n)}]]'], SU(n), [rowtool(P, SU(n), 'The area is'), dict(k='counters', n=n)][:1] + [dict(k='tenframe', count=min(n, 20))], ('I count the squares inside the shape.', f'The area is [{SU(n)}].'), ACV(n), (p1, p2), p1, p2, str(n), sum_=(f'Count the counters. Write the number.', str(n), f'The area is {SU(n)}.'), done=done)
def drawa(n, r, done=0):
    P = order_(mv(poly_(n, r), 1, 0)); p1, p2 = agrid(), agrid(P, fill=LB, num=True)
    return mk(f'Draw a shape with an area of {SU(n)}.', [f'I need [[{n}]] squares.', 'The squares join on [[w|full sides]].', f'Count again: [[{n}]] squares'], f'Any {n} squares that join on full sides. This is 1 way.', [dict(k='grid', cols=6, rows=5), rowtool(P, SU(n), 'The area is')], (f'Area {n} means {n} squares. / I join them side by side.', f'My shape has an area of [{SU(n)}].'), ACV(n), (p1, p2), p1, p2, str(n), done=done)
def grow(n, r, need, sh=''):
    P = poly_(n, r, 6, 4); E_ = []
    while len(E_) < need:
        x, y = r.choice(P + E_); a, b = r.choice(((1, 0), (-1, 0), (0, 1), (0, -1))); q = (x + a, y + b)
        if 0 <= q[0] < 6 and 0 <= q[1] < 4 and q not in P + E_: E_.append(q)
    return order_(mv(P, 1, 0)), order_(mv(E_, 1, 0))
def moresq(n, m, r, done=0, draws=False):
    P, X = grow(n, r, m - n); d = m - n; p1, p2 = agrid(P), agrid(P, extra=X, fill=LB, num=True)
    q = f'Shade more squares. Make the area {SU(m)}. How many did you shade?' if draws else f'How many more squares make the area {SU(m)}?'
    return mk(q, [f'Count the squares: [[{n}]]', f'Count on: {n} + [[{d}]] = {m}', f'Shade more: [[{d}]] squares'], f'{d} more squares', [dict(k='partwhole', whole=m, parts=[n, '?']), dict(k='tenframe', count=n)] if m <= 10 else [dict(k='partwhole', whole=m, parts=[n, '?']), rowmore(n, m)], (f'I count the shaded squares: {n}. / I count on to {m}.', f'We need [{d}] more squares.'), ([f'Put out {n} square tiles.', f'Add tiles until you have {m}.', f'Count the new tiles: {d}.'], [f'Draw the shape on squared paper.', f'Shade more squares. Stop at {m}.', f'Count the new squares: {d}.']), (p1, p2), agrid(P, fill=LB, num=True) if done else p1, p2, str(d), sum_=(f'{n} + ___ = {m}', str(d), f'We need {d} more squares.'), done=done)
def rowmore(n, m): d = m - n; return tabtool(['part', 'squares'], [['now', n], ['more', f'{d}@1'], ['in all', m]], [f'We have [{n}] squares. We want {m}.', f'{m} − {n} = {d}. We need [{d}] more.'], ('More squares:', str(d)), f'{n} and {d} make {m}.', f'{n} + *{d}* = {m}.')
def onlyA(A, B, a, b=''): return svg(112, agrid(A, extra=mv(B, 5, 0), W=9, H=3, c=23, h=84, fill=LB if a else '#ddd', xc=LO if b else '#ddd').split('>', 1)[1].rsplit('</svg>', 1)[0] + tx(52, 104, f'A: {a}' if a else 'A', 18) + tx(168, 104, f'B: {b}' if b else 'B', 18))
def same2(a, b, r, w, done=0):
    A, B = poly_(a, r, 4, 3), poly_(b, r, 4, 3); z = lambda P: order_([(x - min(p[0] for p in P), y - min(p[1] for p in P)) for x, y in P]); A, B = z(A), z(B)
    if A == B: return same2(a, b, r, w, done)
    f = lambda c: agrid(A + mv(B, 5, 0), W=9, H=3, c=23, h=104, lab=((40, 14, 'A'), (156, 14, 'B')) if False else (), fill=LB if c else '#ddd'); L = lambda s: s.replace('</svg>', tx(52, 101, 'A', 17) + tx(168, 101, 'B', 17) + '</svg>')
    g = lambda c: svg(112, agrid(A + mv(B, 5, 0), W=9, H=3, c=23, h=84, fill=LB if c else '#ddd').split('>', 1)[1].rsplit('</svg>', 1)[0] + tx(52, 104, 'A' + (f': {a}' if c else ''), 18) + tx(168, 104, 'B' + (f': {b}' if c else ''), 18)); p1, p2 = g(0), g(1); ok = a == b; t = 'Yes' if ok else 'No'; s = '=' if ok else '<' if a < b else '>'
    return mk(f'{w} says A and B have the same area. Is {w} right?', [f'Count A: [[{a}]] squares', f'Count B: [[{b}]] squares', f'Compare: same area? [[{t}]]'], f'{t}. A has {a} squares. B has {b} squares.', [tabtool(['shape', 'squares'], [['A', f'{a}@1'], ['B', f'{b}@2']], ['Count the squares in [each shape].', f'A has ({a}) squares.', f'B has ({b}) squares. Is it the same? [{t}].'], ('Same area?', t), 'The area is the number of squares.' if not ok else 'Shapes can look different and have the same area.', f'A has *{a}*. B has *{b}*.'), boxtool([(f'word {a}', 0, f'A has {a} squares', 'A'), (f'word {b}', 0 if ok else 1, f'B has {b} squares', 'B')], [f'area {a}', 'other area'], 'Count the squares in [each shape].', f'Do they have the same area? [{t}].', 'The area is the number of squares.', f'A: <b>{a}</b>. B: <b>{b}</b>.', ('Same area?', t))], ('I count the squares in A and in B.', f'Same area? [{t}]. / {w} is {"right" if ok else "not right"}.'), ([f'Make A with tiles. Count.', 'Make B with tiles. Count.', 'Compare the 2 numbers.'], ['Put a dot in each square of A.', 'Do it again for B.', 'Compare the 2 numbers.']), (p1, p2), onlyA(A, B, a) if done else p1, p2, t, done=done)
def rects(n, X, done=0, one_=None):
    """2 different rectangles with area n. X = ((rows, columns), (rows, columns))"""
    (a, b), (c, d) = X; assert a * b == c * d == n; R1 = [(x, y) for y in range(a) for x in range(b)]; R2 = [(x, y) for y in range(c) for x in range(d)]; w = b + 1 + d; h = max(a, c)
    if one_: base = R1; p1 = agrid(R1, W=9, H=6, c=20); p2 = agrid(R1, W=9, H=6, c=20, extra=mv(R2, b + 1, 0) if b + 1 + d <= 9 else mv(R2, 0, a + 1), fill=LB)
    else: p1 = agrid(W=10, H=6, c=20); p2 = agrid(R1, W=10, H=6, c=20, extra=mv(R2, b + 1, 0) if b + 1 + d <= 10 else mv(R2, 0, a + 1), fill=LB)
    q = f'This rectangle has an area of {SU(n)}. Draw a different rectangle with the same area.' if one_ else f'Draw 2 different rectangles. Each has an area of {SU(n)}.'
    how = [f'{a} rows of {b} is [[{n}]] squares.', f'{c} rows of [[{d}]] is {n} squares.' if c > 1 else f'1 row of [[{d}]] is {n} squares.', f'Both have an area of [[{SU(n)}]].']
    return mk(q, how, f'One way: ' + (f'{pl(a, "row")} of {b} and ' if not one_ else '') + f'{pl(c, "row")} of {d}.', [dict(k='array', rows=c, cols=d), rowtool(R2, SU(n), 'The area is')] if c > 1 else [rowtool(R1, SU(n), 'The area is'), rowtool(R2, SU(n), 'The area is')][:1] + [dict(k='array', rows=a, cols=b)], (f'I look for rows that make {n}.', f'{pl(c, "row")} of {d} is [{n}] squares.'), ([f'Take {n} square tiles.', 'Make equal rows.', 'Make other equal rows.'], ['Use squared paper.', f'Draw equal rows. Stop at {n} squares.', 'Draw a different one.']), (p1, p2), p1, p2, str(n), sum_=(f'{c} × {d} = ?', str(n), f'The area is {SU(n)}.') , done=done)
def chArea(P):
    n = len(P); P = order_(P); q = rowsof(P); return chart('Find the area', 'What is the area of the shape?', [('Look at 1 square', '1 square is {b:1 square unit}.', agrid(P[:1], fill=LB, c=22, extra=())), ('Count all the squares', f'Count each row: {{b:{" + ".join(map(str, q))}}}.', agrid(P, fill=LB, c=22, num=True)), ('Write the area', f'The area is {{y:{SU(n)}}}.', big(str(n), 118, 48, sub='square units'))], 'Count the squares <b>inside</b> the shape, not the lines around it.', f'“{n} squares. The area is {SU(n)}.”')
def chMore(n, m, r): P, X = grow(n, r, m - n); d = m - n; return chart('Make the area bigger', f'Make the area {SU(m)}.', [('Count the squares', f'Now the area is {{b:{n}}}.', agrid(P, fill=LB, c=22, num=True)), ('Count on', f'{{b:{n}}} + {{o:{d}}} = {m}. We need {{o:{d}}} more.', big(f'{n} + {d} = {m}', 118, 34)), ('Shade more', f'Shade {{o:{d}}} squares. They join on full sides.', agrid(P, fill=LB, c=22, extra=X, num=True))], 'The new squares must touch the shape on a <b>full side</b>, not only at a corner.', f'“{n} and {d} more make {m}.”')
def chSame():
    A, B = [(x, y) for y in range(2) for x in range(3)], [(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (0, 2)]; f = lambda c, n=False: svg(112, agrid(A + mv(B, 5, 0), W=9, H=3, c=23, h=84, fill=c).split('>', 1)[1].rsplit('</svg>', 1)[0] + tx(52, 104, 'A' + (': 6' if n else ''), 18) + tx(168, 104, 'B' + (': 6' if n else ''), 18)); return chart('Same area?', 'Do A and B have the same area?', [('Count A', 'A has {b:6} squares.', onlyA(A, B, 6)), ('Count B', 'B has {o:6} squares.', onlyA(A, B, '', 6)), ('Compare', '6 = 6. They have the {y:same area}.', big('6 = 6', 112, 40))], 'A long shape can have the <b>same</b> area as a short shape. Count.', '“A and B look different. They have the same area.”')

def lessons():
    O = {}
    s = 'g4-follow-a-given-rule-to-extend-a-number-pattern'
    O[s] = lesson(s, [
        ty('Follow the rule', chFollow(12, 5), [follow(8, 6, 4, 1), follow(60, -4)], [follow(25, 7), follow(91, -6), jumps(3, 4, 4, 0, 20, 5), jumps(28, -3, 5, 10, 30, 5)]),
        ty('Find the rule', chRule(4, 6), [rule(7, 5, 1), rule(48, -3)], [rule(15, 9), rule(76, -8), dots(2, 3, 0, 20, 5), dots(25, -4, 5, 25, 5)]),
        ty('Is it in the pattern?', chIn(6, 4, 24), [isin(5, 6, 29, 1), isin(9, 5, 30)], [isin(10, 7, 45), isin(50, -8, 25), isin(2, 5, 17, line=(0, 20, 5)), isin(20, -3, 6, line=(0, 20, 5))])],
        [follow(14, 8), dots(1, 5, 0, 25, 5)])
    s = 'g4-extend-growing-shape-patterns'; r = random.Random(s); w = who(r)
    O[s] = lesson(s, [
        ty('Find the next step', chNext('L'), [nextstep('two', done=1), nextstep('T')], [nextstep('plus'), nextstep('E'), nextstep('U', draws=True), nextstep('stairs', draws=True)]),
        ty('Use a table', chTab('three'), [table('L', 6, 1), words(5, 3, 5)], [table('T', 7), words(6, 4, 7), drawrule('two'), drawrule('T')]),
        ty('Find the step', chWhich('two', 6), [whichstep('three', 5, 1), whichstep('tall', 7)], [whichstep('L', 7), whichstep('plus', 6), checkstep('four', 4, 16, w()), checkstep('L', 4, 11, w())])],
        [exitdraw('three'), words(3, 5, 6)])
    s = 'g2-spot-the-pattern'
    O[s] = lesson(s, [
        ty('Which digit changes?', chDig(253, 1, 4, True), [digit(341, 1, 5, True, 1), digit(214, 0, 6)], [digit(632, 2, 7), digit(425, 1, 3), change(143, 1, 4), change(326, 0, 2)]),
        ty('Take away', chDig(568, 1, 3, False), [digit(475, 1, 2, False, 1), digit(689, 0, 5, False)], [digit(758, 2, 6, False), digit(896, 1, 7, False), change(364, 0, 2, False), change(587, 1, 5, False)]),
        ty('See the pattern', chThree(222, 3), [three(145, 4, done=1), three(333, 5)], [three(214, 5), three(788, 6, False), added(231, 1, 5), added(152, 0, 7)])],
        [digit(516, 1, 8), change(275, 2, 4)])
    s = 'g3-make-shapes'; r = random.Random(s); w = who(r)
    O[s] = lesson(s, [
        ty('Find the area', chArea([(2, 1), (3, 1), (4, 1), (2, 2), (3, 2)]), [area(6, r, 1), area(8, r)], [area(9, r), area(11, r), drawa(7, r), drawa(10, r)]),
        ty('Make the area bigger', chMore(5, 8, r), [moresq(4, 7, r, 1), moresq(6, 10, r)], [moresq(5, 11, r), moresq(8, 12, r), moresq(3, 9, r, draws=True), moresq(7, 12, r, draws=True)]),
        ty('Same area?', chSame(), [same2(7, 7, r, w(), 1), same2(6, 8, r, w())], [same2(9, 8, r, w()), same2(8, 8, r, w()), rects(12, ((3, 4), (2, 6)), one_=1), rects(8, ((2, 4), (1, 8)))])],
        [area(7, r), drawa(9, r)])
    return O

# ================================================================ the skill pages (skill.py): new problems for each type
def skill_more():
    return {
        'g4-follow-a-given-rule-to-extend-a-number-pattern': [[follow(16, 9), follow(70, -8), follow(35, 6), follow(99, -11), jumps(2, 5, 3, 0, 20, 5), jumps(30, -4, 4, 10, 30, 5)],
                                                              [rule(12, 7), rule(90, -9), rule(21, 8), rule(64, -6), rule(5, 12), dots(3, 4, 0, 20, 5)],
                                                              [isin(4, 9, 40), isin(12, 6, 43), isin(80, -10, 45), isin(3, 8, 35), isin(1, 4, 17, line=(0, 20, 5)), isin(45, -7, 24)]],
        'g4-extend-growing-shape-patterns': [[nextstep('three'), nextstep('L'), nextstep('stairs'), nextstep('U'), nextstep('two', draws=True), nextstep('T', draws=True)],
                                             [table('two', 7), table('three', 6), words(4, 5, 6), words(7, 2, 7), words(10, 3, 5), table('U', 6)], []],
        'g2-spot-the-pattern': [[digit(452, 1, 3), digit(163, 0, 5), digit(724, 2, 4), digit(306, 1, 7), change(241, 2, 6), change(415, 0, 3)],
                                [digit(684, 1, 6, False), digit(947, 0, 4, False), digit(538, 2, 5, False), digit(873, 1, 2, False), change(466, 2, 4, False), change(752, 0, 3, False)],
                                [three(321, 6), three(452, 3), three(867, 5, False), three(999, 4, False), added(314, 0, 5), added(426, 2, 3), added(163, 1, 2)]]}
