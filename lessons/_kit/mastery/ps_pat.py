"""Mastery Practice for Pre-K: patterns. Copy, go on, find the part that repeats, find the mistake, make one, patterns around us (9 lessons).
The part that repeats: 1st time blue, 2nd time orange, 3rd time green."""
from ps_kit import *

CO, LT = (BL, OR, GR), (LB, LO, HH)
FILL = dict(red='#E8524A', blue='#4F8FE0', yellow='#F8D44C', green='#5DB56A')
BEAD = set(FILL)
def one(n, x, y, z, f=W): return f'<circle cx="{x:g}" cy="{y:g}" r="{z * .44:.1f}" fill="{FILL[n]}" stroke="#111" stroke-width="2.4"/>' if n in BEAD else D(n, x, y, z, f)
def row(S, y=None, u=0, lit=False, z=None, ch=None, hi=None, h=0, under=True):
    """a row of things; None = an empty box. u = the part that repeats has u things: a line under each part (and light colors)"""
    y = y or (28 if ch else 40); n = len(S); st = min(50, 216 / n); x0 = 110 - st * n / 2; z = z or st - 7; o = ''
    for i, k in enumerate(S):
        x = x0 + st * (i + .5)
        if k is None: o += box_(round(x - z / 2, 1), round(y - z / 2, 1), round(z, 1), round(z, 1))
        else: o += one(k, round(x, 1), y, z, LT[i // u % 3] if u and lit else W)
    if u and under:
        for j in range(0, n, u): a, b = x0 + st * j + 4, x0 + st * min(j + u, n) - 4; o += f'<path d="M{a:.1f} {y + z / 2 + 6:.1f}v6H{b:.1f}v-6" fill="none" stroke="{CO[j // u % 3]}" stroke-width="3.6"/>'
    if ch:
        for j, k in enumerate(ch): x = 110 + (j - (len(ch) - 1) / 2) * 76; o += one(k, x, y + 77, 56, YE if hi == j and k not in BEAD else W) + (ringed(x, y + 77, 35) if hi == j else '')
    return svg(h or (144 if ch else 80), o)
def two(A, B, u=0, ub=0, c='', gap=64, top=31):
    """2 rows; c = the ring round row A or B"""
    f = lambda S, y, k: body(row(S, y, k, bool(k), under=bool(k))); r = {'A': top, 'B': top + gap}.get(c)
    return svg(top + gap + 34, f(A, top, u) + f(B, top + gap, ub) + (f'<rect x="3" y="{r - 28}" width="214" height="58" rx="16" fill="none" stroke="{GR}" stroke-width="4.5"/>' if r else ''))
TNM = {'bear': 'teddy'}
def tl(L): return [k if k in BEAD else {'circle': 'circle', 'square': 'square', 'triangle': 'triangle'}.get(k, toolname(k)) for k in L]
W_ = lambda L: ', '.join('teddy' if k == 'bear' else k for k in L)
def rep(U, n): return [U[i % len(U)] for i in range(n)]
CV_ = lambda U: ([f'Put things in a row: {W_(U)}.', 'Do the same again.', 'Say the pattern.'], ['Say the pattern.', 'Look for the part that repeats.', 'Say what comes next.'])
def parts(U, n, **k): return dict(k='cube', towers=[n], work=dict(do='parts', row=tl(rep(U, n)), u=len(U), **k))
def table(U, n, k, last, eq, res):
    """the parts one under the other"""
    u = len(U); R = tl(rep(U, n + k)); rows = [[f'Part {r // u + 1}'] + [f'pic {R[r + c]}' + ('@1' if r + c >= n else '') if r + c < n + k else '' for c in range(u)] for r in range(0, n + k, u)]
    return tabtool(['Part'] + ['1st', '2nd', '3rd'][:u], [[c.replace('pic', 'pic', 1) for c in r] for r in rows], [f'The part that repeats is [{W_(U)}].', last], (eq, res), 'Each part is the same.', f'We say *{res}*.')

def nxt(U, n, other, done=0):
    """circle what comes next"""
    N = U[n % len(U)]; S = rep(U, n) + [None]; ch_ = [N, other] if (n + len(W_(U))) % 2 else [other, N]; i = ch_.index(N); w = W_([N]); a, b = row(S, ch=ch_), row(rep(U, n + 1), u=len(U), lit=True, ch=ch_, hi=i)
    t = [parts(U, n, next=1), dict(k='patternmaker', pattern='AB', items='shapes', repeats=2, blanks=1, work=dict(do='seq', row=tl(rep(U, n)), unit=len(U), blanks=1, ask='next')), table(U, n, 1, f'The next one is [{w}].', 'Next:', w)]
    if N == 'bear': pass
    return mk('Circle what comes next.', a=a, key=b, how=[f'It goes [[{W_(U)}]].', f'Next: circle the {w}.'], ans=f'The {w}.', tools=t, say=(f'It goes {W_(U)}, again and again.', f'Next: [{w}].'), cv=CV_(U), fig=(a, b), short=w, done=done)
def go(U, n, k, done=0, verb='Draw', q=''):
    """draw or color the next ones"""
    N = rep(U, n + k)[n:]; w = W_(N); S = rep(U, n) + [None] * k; e = body(row(S)); a, b = row(S), row(rep(U, n + k), u=len(U), lit=True); q = q or f'{verb} the next {k if k > 1 else "one"}.'
    return mk(q, [f'It goes [[{W_(U)}]].', f'{verb}: {w}.'], cap(w) + '.', [parts(U, n, next=k), table(U, n, k, f'Next: [{w}].', 'Next:', w)], (f'It goes {W_(U)}, again and again.', f'Next: [{w}].'), CV_(U), (a, b), a, b, w, done=done)
def copy(U, n, done=0, verb='Draw'):
    """the same row again, under it"""
    R = rep(U, n); w = W_(R); k = 0; a, b = two(R, R[:k] + [None] * (n - k)), two(R, R, len(U), len(U)); b = two(R, R, len(U), len(U))
    return mk('Copy the pattern.', [f'It goes [[{W_(U)}]].', f'{verb} the same.'], cap(w) + '.', [parts(U, n, copy=1), tabtool(['Row'] + [str(i + 1) for i in range(n)] , [['the pattern'] + [f'pic {x}' for x in tl(R)], ['my copy'] + [f'pic {x}@1' for x in tl(R)]], [f'Say the pattern: [{w}].', f'Put the same ones under it: [{w}].'], ('Copy:', w), 'The same things, in the same order.', f'*{w}*.')], ('I look at 1 thing. / I put the same thing under it.', f'My copy: [{w}].'), CV_(U), (a, b), a, b, w, done=done)
def isp(A, B, top, q='Circle the pattern.', done=0, rule=None):
    """2 rows: circle the one that is a pattern, or that has the rule"""
    good = A if top else B; u = next(u for u in (2, 3) if good == rep(good[:u], len(good))); U = good[:u]; r = 'top' if top else 'bottom'; a, b = two(A, B), two(A, B, u if top else 0, 0 if top else u, 'A' if top else 'B'); w = f'the {r} row'
    why = f'It goes {W_(U)}, again and again.'; bad = B if top else A
    return mk(q, [f'The {r} row: [[{W_(U)}]]' if not rule else f'The rule is [[{W_(U)}]].', f'Circle {w}.'], cap(w) + '. ' + why, [parts(U, len(good), ans=w, eq='The pattern:' if not rule else 'The rule is in', fin=f'{cap(W_(U))} comes again and again. Circle [{w}].'), tabtool(['Row'] + [str(i + 1) for i in range(len(A))], [['top'] + [f'pic {x}' for x in tl(A)], ['bottom'] + [f'pic {x}' for x in tl(B)]], ['Look at [each row]. Say it.', f'{cap(W_(U))} comes again and again. Circle [{w}].'], ('Circle:', w), why, f'We circle *{w}*.')], (why, f'Circle [{w}].'), CV_(U), (a, b), a, b, w, done=done)
def wrong(U, n, i, done=0):
    """find the mistake: thing number i (from 1) is not right"""
    u = len(U); R = rep(U, n); R[i - 1] = U[i % u]; rt = W_([U[(i - 1) % u]]); bd = W_([R[i - 1]]); f = lambda k: svg(84, body(row(R)) + (ringed(110 - 216 / n * n / 2 + 216 / n * (i - .5), 40, 21, 24).replace(GR, RE) if k else '')); a, b = f(0), f(1); Rt = tl(R); w = f'number {i}'
    return mk('Find the mistake. Circle it.', [f'It goes [[{W_(U)}]].', 'Circle the one that is wrong.'], f'Number {i} is wrong. It must be {an(rt)}.', [dict(k='patternmaker', pattern='AB', items='shapes', repeats=2, blanks=0, work=dict(do='seq', row=Rt, unit=u, ask='mistake', i=i)), parts(U, n) | dict(work=dict(do='parts', row=Rt, u=u, bad=(i - 1) // u))], (f'It goes {W_(U)}. / Here it is {an(bd)}.', f'It must be {an(rt)[:-len(rt)]}[{rt}].'), CV_(U), (a, b), a, b, rt, done=done)
def unit(U, n, done=0):
    """a ring round the part that repeats, 1 time"""
    u = len(U); st = 216 / n; R = rep(U, n); f = lambda k: svg(84, body(row(R, u=u if k else 0, lit=bool(k), under=False)) + (f'<rect x="{2 + 1}" y="10" width="{st * u - 2:.1f}" height="60" rx="16" fill="none" stroke="{GR}" stroke-width="4.5"/>' if k else '')); a, b = f(0), f(1); w = W_(U)
    return mk('Circle 1 part that repeats.', [f'It goes [[{w}]].', 'Circle 1 part.'], cap(w) + '.', [parts(U, n), tabtool(['Part'] + ['1st', '2nd', '3rd'][:u], [[f'Part {r // u + 1}'] + [f'pic {x}@{min(1, r // u)}' if r else f'pic {x}' for x in tl(R[r:r + u])] for r in range(0, n, u)], [f'Look at the start: [{w}].', f'It comes again. The part that repeats is [{w}].'], ('It repeats:', w), 'Each part is the same.', f'The part is *{w}*.')], ('I look for the place where it starts again.', f'It repeats: [{w}].'), CV_(U), (a, b), a, b, w, done=done)
def card(U, n, other, done=0):
    """which card shows the part that repeats?"""
    R = rep(U, n); first = len(W_(R)) % 2; C = [U, other] if first else [other, U]; u = len(U); w = W_(U)
    def f(k):
        o = body(row(R, 26, u=u if k else 0, lit=bool(k)))
        for j, c in enumerate(C):
            x = 58 + 104 * j; s = min(32, 88 / len(c)); o += f'<rect x="{x - 48}" y="68" width="96" height="58" rx="10" fill="{YE if k and c == U else W}" stroke="#111" stroke-width="2.2"/>' + ''.join(one(t, x + (i - (len(c) - 1) / 2) * s, 97, s - 4) for i, t in enumerate(c)) + (f'<rect x="{x - 53}" y="62" width="106" height="70" rx="16" fill="none" stroke="{GR}" stroke-width="4.5"/>' if k and c == U else '')
        return svg(136, o)
    a, b = f(0), f(1); return mk('Circle the part that repeats.', [f'It goes [[{w}]].', 'Circle the card.'], cap(w) + '.', [parts(U, n), tabtool(['Part'] + ['1st', '2nd', '3rd'][:u], [[f'Part {r // u + 1}'] + [f'pic {x}' + ('@1' if r else '') for x in tl(R[r:r + u])] for r in range(0, n, u)], [f'Look at the start: [{w}].', f'It comes again. The part that repeats is [{w}].'], ('It repeats:', w), 'Each part is the same.', f'The part is *{w}*.')], ('I look for the place where it starts again.', f'It repeats: [{w}].'), CV_(U), (a, b), a, b, w, done=done)
def make(U, n, verb='Draw', done=0, q='', own=False, neck=False):
    """make a pattern with a rule. The rule is shown on top; own = the child picks the things"""
    w = W_(U); k = len(U) if done else 0; R = rep(U, n)
    def f(c):
        S = R if c else R[:k] + [None] * (n - k); P = [(110 + 74 * math.cos(math.radians(-90 + 360 * i / n)), 112 + 56 * math.sin(math.radians(-90 + 360 * i / n))) for i in range(n)]
        top = '' if own else ''.join(one(t, 110 + (i - (len(U) - 1) / 2) * 38, 22, 34) for i, t in enumerate(U)) + '<path d="M20 44H200" stroke="#999" stroke-width="1.6"/>'
        if neck: return svg(182, (g_(0, -28, top) if 0 else '') + f'<ellipse cx="110" cy="92" rx="78" ry="62" fill="none" stroke="#777" stroke-width="2"/>' + ''.join(one(t, 110 + 78 * math.cos(math.radians(-90 + 360 * i / n)), 92 + 62 * math.sin(math.radians(-90 + 360 * i / n)), 46) if t else f'<circle cx="{110 + 78 * math.cos(math.radians(-90 + 360 * i / n)):.1f}" cy="{92 + 62 * math.sin(math.radians(-90 + 360 * i / n)):.1f}" r="20" fill="#fff" stroke="#111" stroke-width="2.4"/>' for i, t in enumerate(S)) + (''.join(one(t, 110 + (i - (len(U) - 1) / 2) * 36, 92, 30) for i, t in enumerate(U)) if not own else ''))
        bd = f'<g transform="translate(0 {0 if own else 50})">' + ''.join((one(t, 110 + (i - (n - 1) / 2) * 36, 40, 31, W) if t else (f'<circle cx="{110 + (i - (n - 1) / 2) * 36}" cy="40" r="14.5" fill="#fff" stroke="#111" stroke-width="2.4"/>' if verb == 'Color' else box_(110 + (i - (n - 1) / 2) * 36 - 16, 24, 32, 32))) for i, t in enumerate(S)) + (''.join(f'<path d="M{110 + (j - (n - 1) / 2) * 36 - 15} 62v6h{36 * (len(U) - 1) + 30}v-6" fill="none" stroke="{CO[j // len(U) % 3]}" stroke-width="3.6"/>' for j in range(0, n, len(U))) if c else '') + '</g>'
        return svg(80 if own else 128, top + bd)
    a, b = f(0), f(1); q = q or f'{verb} a pattern: {w}.'; ans = f'{cap(w)}, again and again.' if not own else f'Any pattern that repeats. This is 1 way: {w}, again and again.'
    return mk(q, [f'{verb} [[{w}]].' if not own else f'Pick 2 {"colors" if verb == "Color" else "shapes"}.', 'Do it again.'], ans, [dict(k='patternmaker', pattern='AB', items='shapes', repeats=3, blanks=0, work=dict(do='seq', row=tl(R), unit=len(U), ask='make')) if len(U) == 2 else parts(U, n), table(U, len(U), n - len(U), f'Do it again and again: [{w}].', 'My pattern:', w)] + ([parts(U, n)] if len(U) == 2 else []), (f'I do {w}. / I do it again and again.', f'My pattern: [{w}].'), CV_(U), (a, b), a, b, w, done=done)

# ---------------------------------------------------------------- cloth, shirts and other patterns around us
def cloth(kind, x, y, z, f=W):
    """a T-shirt with stripes, spots, checks or nothing on it"""
    q = z / 100; d = 'M-22 -40L-46 -24L-36 -4L-26 -10V42H26V-10L36 -4L46 -24L22 -40Q0 -26 -22 -40Z'; g = '#444'; cut = f'<path fill-rule="evenodd" fill="#fff" d="M-51 -43H51V47H-51Z{d}"/>'   # white all around the shirt: a clip with an id is lost when its first copy is hidden
    m = dict(plain='', stripes=''.join(f'<path d="M-50 {v}H50" stroke="{g}" stroke-width="7"/>' for v in range(-26, 44, 16)), spots=''.join(f'<circle cx="{u}" cy="{v}" r="5.4" fill="{g}"/>' for r, v in enumerate(range(-22, 42, 15)) for u in range(-44 + (r % 2) * 8, 48, 16)), checks=''.join(f'<rect x="{u}" y="{v}" width="12" height="12" fill="{g}"/>' for r, v in enumerate(range(-40, 44, 12)) for u in range(-48 + (r % 2) * 12, 48, 24)))[kind]
    return f'<g transform="translate({x:g} {y:g}) scale({q:.3f})"><path d="{d}" fill="{f}"/>{m}{cut if m else ''}<path d="{d}" fill="none" stroke="#111" stroke-width="{2.4 / q:.1f}" stroke-linejoin="round"/></g>'
sh = lambda k: (lambda x, y, z, f: cloth(k, x, y, z * 1.12, f)); TS = dict(plain='shirt plain', stripes='shirt stripes', spots='shirt spots', checks='shirt check'); NS_ = dict(plain='plain shirt', stripes='striped shirt', spots='spotted shirt', checks='checked shirt'); WS = dict(plain='It has no pattern', stripes='It has lines, again and again', spots='It has spots, again and again', checks='It has squares, again and again'); WQ = dict(stripes='lines', spots='spots', checks='squares')
def shirt(L, w, act='circle', done=0):
    i = L.index(w); a = f'the {NS_[w]}'; do = 'Color' if act == 'color' else 'Circle'; r = f'{cap(WQ[w])} come again and again.'
    return pick(f'{do} the shirt with {WQ[w]}.', [sh(k) for k in L], [i], [NS_[k] for k in L], r, a, [f'Look for [[{WQ[w]}]].', f'{do} {a}.'], f'Does it have {WQ[w]}?', [WQ[w], 'no'], {NS_[k]: WS[k] for k in L}, act, done, tn=[TS[k] for k in L])
def haspat(L, done=0, act='circle'):
    hit = [i for i, k in enumerate(L) if k != 'plain']; a = f'the {len(hit)} shirts with a pattern'; do = 'Color' if act == 'color' else 'Circle'
    return pick(f'{do} the shirts with a pattern.', [sh(k) for k in L], hit, [NS_[k] for k in L], 'A pattern comes again and again.', a, ['A pattern comes [[again]].', f'{do} {len(hit)} shirts.'], 'Is there a pattern?', ['a pattern', 'no pattern'], {NS_[k]: WS[k] for k in L}, act, done, tn=[TS[k] for k in L])
def shirts(L, R, done=0):
    to = [R.index(k) for k in L]; N = [WQ[k] for k in L]; return join('Join the patterns that are the same.', [sh(k) for k in L], [(lambda k: lambda x, y, z, f: rug(k, x, y, z * 1.1, f))(k) for k in R], to, N, [WQ[k] for k in R], None, 'I look at the pattern.', [f'The shirt has {WQ[k]}. The cloth has {WQ[k]}' for k in L], done, tl=[TS[k] for k in L], tr=[f'cloth {k.replace("checks", "check")}' for k in R], h=176 if len(L) > 2 else 140, z=52 if len(L) > 2 else 64)
def rug(kind, x, y, z, f=W):
    q = z / 100; g = '#444'; m = dict(stripes=''.join(f'<rect x="-48" y="{v}" width="96" height="8" fill="{g}"/>' for v in range(-28, 32, 16)), spots=''.join(f'<circle cx="{u}" cy="{v}" r="5.4" fill="{g}"/>' for r, v in enumerate((-22, -7, 8, 23)) for u in range(-38 + (r % 2) * 8, 46, 17)), checks=''.join(f'<rect x="{-48 + 12 * u}" y="{-36 + 12 * v}" width="12" height="12" fill="{g}"/>' for v in range(6) for u in range(v % 2, 8, 2)))[kind]
    return f'<g transform="translate({x:g} {y:g}) scale({q:.3f})"><rect x="-48" y="-36" width="96" height="72" fill="{f}"/>{m}<rect x="-48" y="-36" width="96" height="72" fill="none" stroke="#111" stroke-width="{2.4 / q:.1f}"/></g>'
def stripes():
    f = lambda k: svg(150, cloth('plain', 110, 76, 150, W) if not k else cloth('stripes', 110, 76, 150, L5)); return pic('Draw stripes on the shirt.', f(0), f(1), ['Draw 1 line across.', 'Draw more lines. Leave a space each time.'], 'Any shirt with lines that come again and again.', 'stripes', [table(['blue', 'yellow'], 2, 4, 'Line, space, line, space: these are [stripes].', 'The pattern:', 'stripes'), asktool('Does it have stripes?', ['shirt stripes', 'shirt plain'], [0], ['stripes', 'no'], 'Lines again and again: [stripes].', 'Stripes are lines that repeat.', 'We draw <b>stripes</b>.', ('The pattern:', 'stripes'), names=['striped shirt', 'plain shirt'])], 'Line, space, line, space.', 'I draw [stripes].', (['Take strips of paper.', 'Put them in lines.', 'Leave a space each time.'], ['Draw a line.', 'Leave a space.', 'Draw a line again.']))
def fence(kind, y, c=W):
    """a fence or a wall: tall, short, tall, short ... (a pattern) or not"""
    H = dict(pat=(46, 28, 46, 28, 46, 28, 46, 28), mix=(46, 46, 28, 46, 28, 28, 28, 46))[kind]; return f'<path d="M6 {y - 12}H214" stroke="#111" stroke-width="5"/>' + ''.join(f'<path d="M{10 + 26 * i} {y}V{y - h + 6}L{19 + 26 * i} {y - h}L{28 + 26 * i} {y - h + 6}V{y}Z" fill="{c if c == W else (LB if h > 40 else LO)}" stroke="#111" stroke-width="2.2" stroke-linejoin="round"/>' for i, h in enumerate(H))
def fences(top, done=0):
    f = lambda k: svg(148, fence('pat' if top else 'mix', 62, LB if k and top else W) + fence('mix' if top else 'pat', 134, LB if k and not top else W) + (f'<rect x="2" y="{6 if top else 78}" width="216" height="64" rx="14" fill="none" stroke="{GR}" stroke-width="4.5"/>' if k else '')); a, b = f(0), f(1); w = f'the {"top" if top else "bottom"} fence'; why = 'It goes tall, short, tall, short.'
    T = lambda L: [f'pic tower {n}' for n in L]; return mk('Circle the fence with a pattern.', ['It goes [[tall, short]].', f'Circle {w}.'], cap(w) + '. ' + why, [tabtool(['Fence', '1', '2', '3', '4'], [['top'] + (['tall', 'short', 'tall', 'short'] if top else ['tall', 'tall', 'short', 'tall']), ['bottom'] + (['tall', 'short', 'tall', 'short'] if not top else ['tall', 'tall', 'short', 'tall'])], ['Say [each fence].', f'Tall, short comes again and again. Circle [{w}].'], ('Circle:', w), why, f'We circle *{w}*.'), dict(k='cube', towers=[4], work=dict(do='parts', row=['blue', 'yellow'] * 3, u=2, ans=w, eq='The pattern:', fin=f'Tall, short: like blue, yellow. Circle [{w}].'))], (why, f'Circle [{w}].'), (['Put a tall block and a short block.', 'Do it again.', 'Say: tall, short.'], ['Look at each fence.', 'Say tall or short.', f'Circle {w}.']), (a, b), a, b, w, done=done)
def tiles(U, n, k, done=0):
    """a row of floor tiles: color the empty ones"""
    tw = min(34, 210 // (n + k)); N = rep(U, n + k)[n:]; w = W_(N); S = lambda c: svg(70, ''.join(f'<rect x="{110 + (i - (n + k) / 2) * tw:.0f}" y="16" width="{tw}" height="38" fill="{FILL[t] if i < n or c else W}" stroke="#111" stroke-width="2.4"/>' for i, t in enumerate(rep(U, n + k))) + (''.join(f'<path d="M{110 + (j - (n + k) / 2) * tw + 3:.0f} 60h{tw * len(U) - 6}" stroke="{CO[j // len(U) % 3]}" stroke-width="4"/>' for j in range(0, n + k - len(U) + 1, len(U))) if c else '')); a, b = S(0), S(1)
    return mk('Color the next tiles.' if k > 1 else 'Color the next tile.', [f'It goes [[{W_(U)}]].', f'Color: {w}.'], cap(w) + '.', [parts(U, n, next=k), table(U, n, k, f'Next: [{w}].', 'Next:', w)], (f'It goes {W_(U)}, again and again.', f'Next: [{w}].'), CV_(U), (a, b), a, b, w, done=done)

# ---------------------------------------------------------------- the charts
def chNext(U, n, name='What comes next?'):
    N = U[n % len(U)]; S = rep(U, n) + [None]; w = W_(U); return ch(name, 'Say the pattern.', [('Say it', f'{cap(W_(rep(U, len(U) + 1)))} ...', row(S)), ('Look', 'It {b:starts} {o:again}.', row(S, u=len(U), lit=True)), ('Next', f'Next is {{y:{W_([N])}}}.', svg(80, body(row(rep(U, n + 1), u=len(U), lit=True)) + ringed(110 + min(50, 216 / (n + 1)) * n / 2, 40, 21, 25)))], 'Look at the <b>whole</b> part, not only the last one.', f'{cap(w)}, again and again.')
def chCopy(U):
    R = U * 2; return ch('Copy the pattern', 'Make the same row.', [('Say it', f'{cap(W_(R))}.', two(R, [None] * 4)), ('Copy 1', f'Put a {{b:{W_(U[:1])}}} under it.', two(R, U[:1] + [None] * 3).replace('</svg>', ar(35, 50, 35, 74, BL, 5) + '</svg>')), ('Go on', 'Do all of them. It is {g:the same}.', two(R, R, 2, 2))], 'Go in <b>order</b>. Start on the left.', f'{cap(W_(R))}.')
def chIs(U, B, q='Which row is a pattern?'):
    A = rep(U, 6); return ch('Find the pattern', q, [('Say it', 'Say each row.', two(A, B)), ('Look', f'{{b:{W_(U)}}}, {{o:{W_(U)}}}', row(A, u=len(U), lit=True)), ('Circle', 'This row {g:repeats}.', two(A, B, len(U), 0, 'A'))], 'The other row does <b>not</b> repeat.', f'{cap(W_(U))}. It comes again and again.')
def chWrong(U, i): R = rep(U, 6); R[i - 1] = U[i % 2]; m = lambda c: svg(84, body(row(R)) + ringed(2 + 36 * (i - .5), 40, 21, 24).replace(GR, c)); return ch('Find the mistake', '1 thing is wrong.', [('Say it', f'{cap(W_(U))}, {W_(U)} ...', row(R)), ('Look', f'This {{r:{U[i % 2]}}} is wrong.', m(RE)), ('Fix it', f'It must be {{g:{an(U[(i - 1) % 2])}}}.', svg(84, body(row(rep(U, 6), u=2, lit=True)) + ringed(2 + 36 * (i - .5), 40, 21, 24)))], 'Say it out loud. Then you <b>hear</b> the mistake.', f'After {an(U[i % 2])} comes {an(U[(i - 1) % 2])}. This is a mistake.')
def chMake(U, verb='Draw'): e = lambda k: row(rep(U, k) + [None] * (6 - k), u=2 if k else 0, lit=True, under=False) if k else row([None] * 6); return ch('Make a pattern', f'My rule: {W_(U)}.', [('Pick', f'{{b:{cap(U[0])}}} and {{b:{U[1]}}}.', row(U + [None] * 4, u=2, lit=True, under=False)), ('Again', f'{{o:{cap(W_(U))}}}.', row(U * 2 + [None] * 2, u=2, lit=True, under=False)), ('And again', f'{{g:{cap(W_(U))}}}.', row(U * 3, u=2, lit=True))], 'Do the <b>same</b> part each time.', f'My rule is {W_(U)}.')
def chUnit(U, n): u = len(U); st = 216 / n; return ch('The part that repeats', 'Where does it start again?', [('Say it', f'{cap(W_(rep(U, u + 1)))} ...', row(rep(U, n))), ('Look', 'Here it {o:starts again}.', svg(84, body(row(rep(U, n), u=u, lit=True)))), ('Circle', 'Circle {g:1 part}.', svg(84, body(row(rep(U, n), u=u, lit=True, under=False)) + f'<rect x="3" y="8" width="{st * u - 2:.1f}" height="62" rx="16" fill="none" stroke="{GR}" stroke-width="4.5"/>'))], 'Circle <b>1</b> part, not all of it.', f'The part is {W_(U)}.')
def chShirt(): L = ['plain', 'stripes', 'spots']; S = [sh(k) for k in L]; return ch('See a pattern', 'Which shirt has a pattern?', [('Look', 'Look at each shirt.', show(S)), ('Again?', '{o:Line, line, line.} It comes again.', svg(110, cloth('stripes', 110, 55, 104, LO))), ('Circle', 'These have a {g:pattern}.', show(S, [1, 2], lit=[1, 2]))], 'The plain shirt has <b>no</b> pattern.', 'I see lines again and again. It is a pattern.')
def chShJ(): L, R, to = ['stripes', 'spots'], ['spots', 'stripes'], [1, 0]; g = lambda k: lines_([sh(x) for x in L], [(lambda x: lambda a, b, z, f: rug(x, a, b, z * 1.1, f))(x) for x in R], to, k, h=130, zl=60, zr=56); return ch('Join the same pattern', 'Shirt and cloth: the same?', [('Look', 'Start on the left.', g(0)), ('Join', '{b:Lines} and {b:lines}.', g(1)), ('Join', '{o:Spots} and {o:spots}.', g(2))], 'Look at the <b>pattern</b>, not the thing.', 'Lines here and lines here. It is the same pattern.')
def chFence(): f = lambda k, c=0: svg(148, fence('pat', 62, LB if k else W) + fence('mix', 134) + (f'<rect x="2" y="6" width="216" height="64" rx="14" fill="none" stroke="{GR}" stroke-width="4.5"/>' if c else '')); return ch('Find a pattern', 'Which fence has a pattern?', [('Look', 'Look at each fence.', f(0)), ('Say it', '{b:Tall}, {o:short}, {b:tall}, {o:short}.', svg(74, fence('pat', 62, LB))), ('Circle', 'It comes {g:again}.', f(1, 1))], 'The other fence does <b>not</b> repeat.', 'Tall, short, tall, short. It is a pattern.')
def chTiles(): U = ['blue', 'yellow']; s = lambda n, c=0: svg(80, ''.join(f'<rect x="{8 + 34 * i}" y="20" width="34" height="38" fill="{FILL[U[i % 2]] if i < n else W}" stroke="#111" stroke-width="2.4"/>' for i in range(6)) + (''.join(f'<path d="M{11 + 68 * j} 66h62" stroke="{CO[j]}" stroke-width="4"/>' for j in range(c)))); return ch('What comes next?', 'Look at the floor tiles.', [('Say it', 'Blue, yellow, blue, yellow.', s(4)), ('Look', 'The part is {b:blue, yellow}.', s(4, 2)), ('Color', 'Next: {g:blue, yellow}.', s(6, 3))], 'Keep the <b>same</b> order.', 'Blue, yellow, again and again.')

def lessons():
    O = {}
    def add(s, n1, c1, a, n2, c2, b, ex): O[s] = pk(s, [ty(n1, c1, [a[0]], a[1:]), ty(n2, c2, [b[0]], b[1:])], [ex])
    add('pk-copy-and-continue-simple-patterns', 'What comes next?', chNext(['car', 'ball'], 5), [nxt(['apple', 'fish'], 4, 'fish', 1), nxt(['star', 'leaf'], 5, 'star'), go(['circle', 'triangle'], 5, 1)],
        'Copy the pattern', chCopy(['circle', 'star']), [copy(['square', 'circle'], 4, 1), nxt(['cup', 'spoon'], 5, 'cup'), copy(['circle', 'triangle'], 4)], go(['square', 'circle'], 4, 1))
    add('pk-copy-and-continue-patterns', 'What comes next?', chNext(['ball', 'star', 'star'], 5), [nxt(['fish', 'fish', 'apple'], 5, 'fish', 1), nxt(['leaf', 'flower', 'flower'], 6, 'flower'), go(['circle', 'square', 'square'], 5, 1)],
        'Copy the pattern', chCopy(['square', 'triangle']), [copy(['circle', 'circle', 'triangle'], 6, 1), nxt(['cup', 'cup', 'spoon'], 6, 'spoon'), copy(['circle', 'square', 'square'], 6)], go(['triangle', 'circle', 'circle'], 4, 2))
    add('pk-create-own-pattern-rules', 'Which row has the rule?', chIs(['flower', 'star'], ['flower', 'flower', 'star', 'flower', 'star', 'star'], 'Rule: flower, star.'), [isp(['star', 'leaf'] * 3, ['star', 'star', 'leaf', 'star', 'leaf', 'leaf'], 1, 'Circle the row: star, leaf.', 1, 1), isp(['cat', 'fish', 'fish', 'cat', 'cat', 'fish'], ['cat', 'fish'] * 3, 0, 'Circle the row: cat, fish.', 0, 1), make(['blue', 'yellow'], 6, 'Color', q='Color the necklace: blue, yellow.', neck=True)],
        'Make a rule', chMake(['circle', 'square']), [make(['triangle', 'circle'], 6, done=1), nxt(['flower', 'cup'], 5, 'flower'), make(['circle', 'square'], 6, own=True, q='Draw your own pattern. Use 2 shapes.')], make(['red', 'green'], 6, 'Color'))
    add('pk-create-simple-patterns', 'Find the mistake', chWrong(['ball', 'cup'], 4), [wrong(['apple', 'star'], 6, 4, 1), wrong(['fish', 'leaf'], 6, 5), go(['square', 'triangle'], 4, 2)],
        'Make a pattern', chMake(['triangle', 'circle']), [make(['red', 'blue'], 6, 'Color', 1), isp(['ball', 'ball', 'car', 'ball', 'car', 'car'], ['ball', 'car'] * 3, 0), make(['yellow', 'blue'], 6, 'Color', own=True, q='Color a pattern. Use 2 colors.')], wrong(['car', 'flower'], 6, 3))
    add('pk-explore-own-pattern-rules', 'Is it a pattern?', chIs(['spoon', 'cup'], ['spoon', 'cup', 'cup', 'cup', 'spoon', 'spoon']), [isp(['ball', 'star', 'star', 'star', 'ball', 'ball'], ['ball', 'star'] * 3, 0, done=1), isp(['cat', 'cat', 'bird'] * 2, ['cat', 'bird', 'bird', 'bird', 'cat', 'bird'], 1), copy(['star', 'circle'], 4)],
        'What is the rule?', chUnit(['shell', 'stone'], 6) if 0 else chUnit(['apple', 'leaf'], 6), [card(['flower', 'fish'], 6, ['flower', 'flower'], 1), card(['car', 'ball', 'star'], 6, ['car', 'ball']), make(['circle', 'triangle'], 6)], isp(['apple', 'cup'] * 3, ['apple', 'apple', 'cup', 'apple', 'cup', 'cup'], 1))
    add('pk-explore-simple-patterns', 'See a pattern', chShirt(), [shirt(['plain', 'spots', 'stripes'], 'stripes', done=1), haspat(['stripes', 'plain', 'checks', 'spots']), stripes()],
        'Join the same patterns', chShJ(), [shirts(['spots', 'stripes'], ['stripes', 'spots'], 1), shirts(['checks', 'stripes', 'spots'], ['spots', 'checks', 'stripes']), shirt(['stripes', 'checks', 'plain'], 'checks', 'color')], shirt(['checks', 'plain', 'spots', 'stripes'], 'spots'))
    add('pk-identify-more-complex-patterns', 'The part that repeats', chUnit(['bird', 'bird', 'fish'], 6), [unit(['cup', 'cup', 'spoon'], 6, 1), unit(['star', 'ball', 'leaf'], 6), go(['circle', 'triangle', 'triangle'], 4, 2)],
        'What comes next?', chNext(['apple', 'car', 'star'], 5), [nxt(['ball', 'fish', 'cup'], 5, 'ball', 1), nxt(['flower', 'flower', 'leaf'], 5, 'flower'), go(['square', 'circle', 'triangle'], 5, 1)], unit(['cat', 'fish', 'fish'], 6))
    add('pk-identify-units-of-repeating-patterns', 'Circle 1 part', chUnit(['leaf', 'star'], 6), [unit(['ball', 'apple'], 6, 1), unit(['car', 'car', 'cup'], 6), go(['triangle', 'square'], 4, 2)],
        'Which card repeats?', chUnit(['flower', 'cat', 'cat'], 6), [card(['star', 'fish'], 6, ['star', 'star'], 1), card(['leaf', 'leaf', 'ball'], 6, ['leaf', 'ball']), make(['green', 'red', 'blue'], 6, 'Color')], card(['cup', 'apple', 'apple'], 6, ['cup', 'apple']))
    add('pk-patterns-in-the-environment', 'Find a pattern around us', chFence(), [fences(0, 1), haspat(['plain', 'spots', 'plain', 'stripes']), tiles(['red', 'yellow'], 4, 2)],
        'What comes next?', chTiles(), [tiles(['green', 'blue'], 5, 1, 1), nxt(['palm', 'house'], 5, 'palm'), tiles(['blue', 'blue', 'yellow'], 5, 2)], fences(1))
    # the skill page (skill.py): new problems for each type
    m = lambda s, *T: new(O, s, *T)
    m('pk-copy-and-continue-simple-patterns', [nxt(['flower', 'cup'], 4, 'cup'), go(['square', 'triangle'], 5, 1)], [copy(['triangle', 'square'], 4), copy(['circle', 'square'], 4)])
    m('pk-copy-and-continue-patterns', [nxt(['car', 'car', 'ball'], 5, 'car'), go(['triangle', 'square', 'square'], 5, 1)], [nxt(['apple', 'leaf', 'leaf'], 5, 'apple'), copy(['square', 'square', 'circle'], 6)])
    m('pk-create-own-pattern-rules', [isp(['ball', 'cup', 'cup', 'ball', 'ball', 'cup'], ['ball', 'cup'] * 3, 0, 'Circle the row: ball, cup.', 0, 1), make(['green', 'red'], 6, 'Color', q='Color the necklace: green, red.', neck=True)], [make(['square', 'triangle'], 6), nxt(['star', 'fish'], 5, 'star')])
    m('pk-create-simple-patterns', [wrong(['leaf', 'car'], 6, 4), go(['circle', 'square'], 4, 2)], [make(['green', 'yellow'], 6, 'Color'), isp(['cup', 'star'] * 3, ['cup', 'cup', 'star', 'star', 'cup', 'star'], 1)])
    m('pk-explore-own-pattern-rules', [isp(['apple', 'fish'] * 3, ['apple', 'fish', 'fish', 'fish', 'apple', 'fish'], 1), copy(['square', 'star'], 4)], [card(['star', 'cup', 'cup'], 6, ['star', 'cup']), make(['square', 'circle'], 6)])
    m('pk-explore-simple-patterns', [shirt(['spots', 'plain', 'checks'], 'spots'), haspat(['plain', 'checks', 'stripes', 'plain'])], [shirts(['stripes', 'spots', 'checks'], ['checks', 'stripes', 'spots']), shirt(['plain', 'spots', 'stripes'], 'stripes', 'color')])
    m('pk-identify-more-complex-patterns', [unit(['apple', 'apple', 'star'], 6), unit(['car', 'fish', 'cup'], 6)], [nxt(['leaf', 'cup', 'cup'], 5, 'leaf'), go(['triangle', 'circle', 'square'], 5, 1)])
    m('pk-identify-units-of-repeating-patterns', [unit(['star', 'cup'], 6), unit(['fish', 'leaf', 'leaf'], 6)], [card(['ball', 'ball', 'flower'], 6, ['ball', 'flower']), make(['yellow', 'red', 'red'], 6, 'Color')])
    m('pk-patterns-in-the-environment', [haspat(['stripes', 'plain', 'spots', 'plain']), tiles(['green', 'yellow'], 4, 2)], [nxt(['house', 'palm', 'palm'], 5, 'house'), tiles(['red', 'red', 'green'], 5, 2)])
    return O
