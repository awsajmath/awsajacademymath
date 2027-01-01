"""Mastery Practice: count, count out, show with counters, match one to one (K) and compare groups (Grade 1). 5 lessons."""
import random
from qg_kit import *
from qg_shape import ty_ as ty

# ---------------------------------------------------------------- plain pictures of things, each in a box of 40 round 0, 0
def star5(): p = [((19 if i % 2 == 0 else 8) * math.sin(math.pi * i / 5), -(19 if i % 2 == 0 else 8) * math.cos(math.pi * i / 5)) for i in range(10)]; return 'M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in p) + 'Z'
E_ = lambda *p: ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#111" stroke="none"/>' for x, y, r in p)
P_ = lambda d, f='F': f'<path d="{d}" fill="{f}"/>'
C_ = lambda x, y, r, f='F': f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"/>'
IC = dict(
    apple=P_('M0 -8C-6 -14 -18 -11 -17 2C-16 13 -8 19 0 16C8 19 16 13 17 2C18 -11 6 -14 0 -8Z') + P_('M0 -8C0 -13 2 -17 5 -19', 'none'),
    ball=C_(0, 0, 17) + P_('M-16 -5C-6 2 6 2 16 -5M-16 6C-6 13 6 13 15 7', 'none'),
    car=P_('M-19 9V0C-19 -3 -12 -3 -10 -4L-5 -12H7L13 -4C18 -3 19 -1 19 3V9Z') + P_('M-6 -4L-3 -9H1V-4ZM5 -9L9 -4H5Z', '#fff') + C_(-10, 10, 5, '#fff') + C_(10, 10, 5, '#fff'),
    star=P_(star5()),
    bear=C_(-12, -11, 6) + C_(12, -11, 6) + C_(0, 2, 16) + C_(0, 8, 6, '#fff') + E_((-6, -2, 2), (6, -2, 2), (0, 6, 2.2)),
    cat=P_('M-14 -3L-14 -18L-4 -12H4L14 -18V-3C16 14 8 17 0 17C-8 17 -16 14 -14 -3Z') + E_((-6, -1, 2), (6, -1, 2), (0, 5, 1.8)) + P_('M-6 8L-18 6M-6 10L-17 12M6 8L18 6M6 10L17 12', 'none'),
    fish=P_('M-17 0C-10 -13 6 -12 11 -1L19 -9V9L11 1C6 12 -10 13 -17 0Z') + E_((-9, -2, 2)),
    cup=P_('M-14 -13H9L6 15H-11Z') + P_('M8 -7C20 -8 19 7 7 6', 'none'),
    spoon=P_('M0 -19C8 -19 8 -5 0 -4C-8 -5 -8 -19 0 -19Z') + P_('M-2 -4H2V18H-2Z'),
    flower=''.join(C_(round(10 * math.cos(math.radians(a)), 1), round(10 * math.sin(math.radians(a)), 1), 7.4) for a in range(-90, 270, 72)) + C_(0, 0, 5.5, '#fff'),
    cookie=C_(0, 0, 17) + E_((-6, -7, 2.4), (6, -5, 2.4), (-8, 5, 2.4), (2, 3, 2.4), (8, 8, 2.4)),
    leaf=P_('M0 18C-17 8 -14 -10 0 -19C14 -10 17 8 0 18Z') + P_('M0 19V-10M0 6L7 -1M0 6L-7 -1', 'none'),
    hat=P_('M-10 7C-10 -14 10 -14 10 7Z') + P_('M-19 7H19V12H-19Z'),
    child=P_('M-12 19C-12 6 12 6 12 19Z') + C_(0, -5, 13) + E_((-5, -5, 1.9), (5, -5, 1.9)) + P_('M-5 1C-2 4 2 4 5 1', 'none'),
    bird=P_('M-13 -3C-10 -14 4 -14 6 -3L19 -7C17 10 4 15 -4 13C-12 11 -15 4 -13 -3Z') + P_('M-13 -5L-20 -2L-13 0Z', '#fff') + E_((-6, -5, 2)) + P_('M0 2C4 7 9 5 11 1', 'none'),
    circle=C_(0, 0, 14), square=P_('M-13 -13H13V13H-13Z'), dot=C_(0, 0, 11), counter=C_(0, 0, 14))
def ic(k, x, y, z=36, fill='#fff', w=2.2): return f'<g transform="translate({x:g} {y:g}) scale({z / 40:g})" stroke="#111" stroke-width="{w * 40 / z:.2f}" stroke-linejoin="round" stroke-linecap="round">{IC[k].replace(chr(34) + "F" + chr(34), chr(34) + fill + chr(34))}</g>'
TK = {'apple', 'ball', 'car', 'star', 'flower', 'fish', 'cup', 'spoon', 'leaf'}      # the things the Objects tool has
def ob(k, n): return dict(k='objects', kind=k, n=n) if k in TK else dict(k='objects', kind='teddy', n=n) if k == 'bear' else dict(k='counters', n=n)
frame10 = lambda n, dots=None, y0=16, s=40, fill='#333', nums=False, x0=10, h=112: svg(h, fr10(n, x0, y0, s, fill, nums))
def fr10(n, x0, y0, s, fill='#333', nums=False, fr_=0, fill2=None):
    o = ''
    for i in range(10): o += f'<rect x="{x0 + i % 5 * s:g}" y="{y0 + i // 5 * s:g}" width="{s}" height="{s}" fill="#fff" stroke="#111" stroke-width="1.8"/>'
    for i in range(n): X, Y = x0 + (i % 5 + .5) * s, y0 + (i // 5 + .5) * s; o += f'<circle cx="{X:g}" cy="{Y:g}" r="{s * .34:g}" fill="{fill if i >= fr_ else (fill2 or fill)}" stroke="#111" stroke-width="1.6"/>' + (tx(X, Y + 6, i + 1, 17) if nums else '')
    return o
def spots(n, r, W=220, H=130, cx=4, cy=3):
    """n places on a grid, a little out of line"""
    while cx * cy < n: cy += 1
    c = r.sample(range(cx * cy), n) if n < cx * cy else list(range(n)); c.sort()
    return [(W / cx * (i % cx + .5) + r.randint(-6, 6), H / cy * (i // cx + .5) + r.randint(-2, 2)) for i in c]
FR = lambda h=130, dash='': f'<rect x="4" y="4" width="212" height="{h - 8}" rx="10" fill="#fff" stroke="#222" stroke-width="1.8"{dash}/>'
def nb(x, y, n, c=RE): return f'<circle cx="{x:g}" cy="{y:g}" r="9.5" fill="#fff" stroke="{c}" stroke-width="1.6"/>' + tx(x, y + 6, n, 17 if n < 10 else 15, c)
def things(L, sp, z=36, col=None, num=None, h=130, pre='', post=''):
    """L = names, sp = places, col(i) color, num = {i: number}"""
    o = pre
    for i, (k, (x, y)) in enumerate(zip(L, sp)): o += ic(k, x, y, z, fill=(col or {}).get(i, '#fff'))
    for i, m in (num or {}).items(): o += nb(sp[i][0] + 11, sp[i][1] + 10, m)
    return svg(h, o + post)
def rows(L, z, h, per=5, y0=0, col=None, num=None, x0=0, W=220):
    n = len(L); R = -(-n // per); o = ''; sp = []
    for i, k in enumerate(L): sp.append((x0 + W / per * (i % per + .5), y0 + h / R * (i // per + .5)))
    return sp
def one2(n): return ', '.join(map(str, range(1, n + 1)))
PK = [1]            # 0 while the Kindergarten and Grade 1 lessons of this file are made: Pre-K (pn_, pa_) calls these makers too, and its lessons keep their words
tk = lambda *t: tuple(x if PK[0] else y for x, y in t) if len(t) > 1 else t[0][0 if PK[0] else 1]
CV = lambda n, W: ([f'Take {n} counters.', f'Touch and count: 1 to {n}.', f'Say: {n} {W}.'], [f'Draw {n} dots.', tk(('Put a check mark on each dot.', 'Put a check on each dot.')), f'Write {n}.'])

# ---------------------------------------------------------------- count
def count(k, n, r, done=0):
    sp = spots(n, r); W = pls(k); a = things([k] * n, sp); b = things([k] * n, sp, col={i: LB for i in range(n)}, num={i: i + 1 for i in range(n)}); a_ = things([k] * n, sp, col={0: LB}, num={0: 1}) if done else a
    return mk(f'Count the {W}. Write the number.', ['Touch 1: say [[1]]', f'Touch each one: [[{one2(n)}]]', f'Write the last number: [[{n}]]'], str(n), [ob(k, n), dict(k='tenframe', count=n), dict(k='fingers', n=n)], (f'I touch each {k} one time. / I count to {n}.', f'There are [{n}] {W}.'), CV(n, W), (a, b), a_, b, str(n), done=done)
def drawn(k, n, done=0):
    W = pls(k); sp = rows([k] * n, 0, 122, y0=4, x0=4, W=212); b = things([k] * n, sp, z=34, col={i: LB for i in range(n)}, num={i: i + 1 for i in range(n)}, pre=FR())
    return mk(f'Draw {n} {W}.', [f'Draw 1 {k} at a time.', f'Count: [[{one2(n)}]]', f'Stop at [[{n}]].'], f'{n} {W}', [dict(k='counters', n=n), dict(k='objects', kind='ball', n=n)], (f'I say a number for each {k}. / I stop at {n}.', f'I drew [{n}] {W}.'), CV(n, W), (svg(130, FR()), b), svg(130, FR()), b, str(n), done=done)
def onframe(n, done=0):
    a = frame10(n); b = frame10(n, fill=LB, nums=True); hi = n > 5
    return mk('Count the counters. Write the number.', ([f'Look at the top row: [[5]]', f'Count on from 5: [[{", ".join(map(str, range(6, n + 1)))}]]'] if hi else [f'Look at the top row: [[{n}]]', 'Count on: [[0]] more']) + [f'Write the number: [[{n}]]'], str(n), [dict(k='tenframe', count=n), dict(k='counters', n=n), dict(k='rekenrek', n=n)], ('The top row is full. That is 5. / I count on.' if hi else 'I count each counter.', f'There are [{n}] counters.'), CV(n, 'counters'), (a, b), a, b, str(n), done=done)
def fillframe(n, done=0, q='', top=None, why=''):
    e, b = frame10(0), frame10(n, fill=LB, nums=True)
    if top: k, r = top; sp = rows([k] * n, 0, 58 if n > 5 else 40, y0=0); g = lambda c: svg(136, ''.join(ic(k, x, y, 27, LB if c else '#fff') for x, y in sp) + fr10(n if c else 0, 45, 72 if n > 5 else 60, 26, LB)); e, b = g(0), g(1)
    hi = n > 5; how = ([f'Fill the top row: [[5]]', f'Draw [[{n - 5}]] more below.'] if hi and n < 10 else ['Fill the top row: [[5]]', 'Fill the next row: [[5]]'] if n == 10 else [f'Start in the top row.', f'Draw [[{n}]] counters.']) + [f'Count all: [[{n}]]']
    return mk(q or f'Draw {n} counters on the ten frame.', how, f'{n} counters' + (f': 5 on top and {n - 5} below' if hi and not top else ''), [dict(k='tenframe', count=n), dict(k='counters', n=n)], (why or 'I fill the top row first.' + (' / Then I go to the next row.' if hi else ''), f'I drew [{n}] counters.'), CV(n, 'counters'), (e, b), e, b, str(n), done=done)
def two(k, G, h=130, hot=None, num=False, letters='AB', c=LB):
    """2 boxes, A and B, with things in them"""
    o = ''
    for j, n in enumerate(G):
        x = 4 + j * 108; on = hot == j; o += f'<rect x="{x}" y="4" width="104" height="{h - 8}" rx="10" fill="{YE if on else "#fff"}" stroke="{GR if on else "#222"}" stroke-width="{3 if on else 1.8}"/>' + tx(x + 14, 24, letters[j], 18)
        per = 3 if n > 4 else 2; R = -(-n // per); z = min(29, 92 / R - 3, 84 / per)
        for i in range(n): X, Y = x + 56 + (i % per - (per - 1) / 2) * 29, 26 + (h - 34) * (i // per + .5) / R; o += ic(k, round(X, 1), round(Y, 1), z, c if num else '#fff')
        if num: o += tx(x + 92, 24, n, 18, RE)
    return svg(h, o)
def which(k, want, G, done=0, frames=None):
    j = G.index(want); L = 'AB'[j]; W = pls(k)
    if frames: f = lambda c: svg(118, ''.join((f'<rect x="{2 + i * 109}" y="26" width="107" height="50" rx="6" fill="{YE}"/>' if c and i == j else '') + tx(55 + i * 110, 20, 'AB'[i], 19) + fr10(n, 5 + i * 110, 30, 20, LB if c else '#333') + (tx(55 + i * 110, 98, n, 20, GR if i == j else RE) if c else '') for i, n in enumerate(G))); a, b = f(0), f(1); q = f'{frames} has {want} {W}. Which ten frame shows {want}? Write the letter.'
    else: a, b = two(k, G), two(k, G, hot=j, num=True); q = f'Which group has {want} {W}? Write the letter.'
    t = [asktool(f'Does it have {want}?', [f'{n} dots' for n in G], [j], ['yes', 'no'], f'Group [{L}] has {want}.', f'I count {want} in {L}.', f'<b>{L}</b> has {want}.', ('Group:', L), names=['A', 'B'])]
    t.append(boxtool([(f'{n} dots', 0 if i == j else 1, f'{"AB"[i]} has {n}', 'AB'[i]) for i, n in enumerate(G)], [str(want), f'not {want}'], 'Count [each group].', f'[{L}] has {want}.', f'The last number is {want}.', f'<b>{L}</b> has {want}.', ('Group:', L)))
    return mk(q, [f'Count A: [[{G[0]}]]', f'Count B: [[{G[1]}]]', f'Find {want}: [[{L}]]'], L, t, ('I count each group.', f'Group [{L}] has {want}.'), ([f'Count A with counters.', 'Count B with counters.', f'Find {want}.'], ['Put a check on each one.', 'Write the 2 numbers.', f'Circle {want}.']), (a, b), a, b, L, done=done)
def upto_(n, m, done=0):
    """there are n balls: draw more, make m"""
    sp = rows(['ball'] * m, 0, 122, y0=4, x0=4, W=212); d = m - n; a = things(['ball'] * n, sp, z=34, pre=FR()); b = things(['ball'] * m, sp, z=34, col={i: LB if i < n else LO for i in range(m)}, num={i: i + 1 for i in range(m)}, pre=FR())
    return mk(f'Draw more balls. Make {m} in all.', [f'Now there are [[{n}]].', f'Count on: [[{", ".join(map(str, range(n + 1, m + 1)))}]]', f'I draw [[{d}]] more.'], f'{d} more balls. Now there are {m}.', [dict(k='tenframe', count=n), dict(k='partwhole', whole=m, parts=[n, '?'])], (f'I start at {n}. / I draw and count on to {m}.', f'I draw [{d}] more.'), ([f'Put out {n} counters.', f'Add more. Count on to {m}.', f'Count the new ones: {d}.'], [f'Draw {n} dots.', f'Draw more. Stop at {m}.', f'Count the new dots: {d}.']), (a, b), a, b, str(d), sum_=(f'{n} + ___ = {m}', str(d), f'I draw {d} more.'), done=done)

# ---------------------------------------------------------------- count from a larger group
def mix(k, n, o, m, r): L = [k] * n + [o] * m; r.shuffle(L); return L, spots(n + m, r)
def only(k, n, o, m, r, done=0, draws=False):
    L, sp = mix(k, n, o, m, r); W = pls(k); hit = [i for i, x in enumerate(L) if x == k]; a = things(L, sp); b = things(L, sp, col={i: YE for i in hit}, num={i: j + 1 for j, i in enumerate(hit)}); a_ = things(L, sp, col={i: YE for i in hit}); D = lambda c: rows(['dot'] * n, 0, 34, y0=132, per=10)
    if draws: g = lambda c: things(L, sp, col={i: YE for i in hit} if c else None, num={i: j + 1 for j, i in enumerate(hit)} if c else None, h=172, post=f'<rect x="4" y="134" width="212" height="34" rx="8" fill="#fff" stroke="#222" stroke-width="1.8"/>' + (''.join(f'<circle cx="{18 + 20 * i}" cy="151" r="7.5" fill="{B5}"/>' for i in range(n)) if c else '')); a, b = g(0), g(1)
    q = f'Count only the {W}. Draw 1 dot for each {k}.' if draws else f'Count only the {W}. Write the number.'
    return mk(q, [f'Color them: only the {W}', f'Count them: [[{one2(n)}]]', f'Draw [[{n}]] dots' if draws else f'Write the number: [[{n}]]'], f'{n} dots' if draws else str(n), [dict(k='tenframe', count=n), dict(k='counters', n=n), ob(k, n)][:2 if draws or k not in TK else 3], (f'I look only for {W}. / I do not count the {pls(o)}.', f'There are [{n}] {W}.'), ([f'Take away the {pls(o)}.', f'Touch the {W}.', f'Count: 1 to {n}.'], [f'Put a check on each {k}.', 'Count the checks.', f'Write {n}.']), (a, b), a_ if done else a, b, str(n), done=done)
def loop(k, c, n, col=None, num=None, ring='#111'):
    """c things in the circle (left), the others next to it"""
    m = n - c; wl = 110 if c < 5 else 128; pl_ = 2 if c < 5 else 3; Rl = -(-c // pl_); o = f'<rect x="4" y="4" width="{wl}" height="122" rx="46" fill="none" stroke="{ring}" stroke-width="2.6"/>'; sp = [(4 + wl / 2 + (i % pl_ - (min(pl_, c - i // pl_ * pl_) - 1) / 2) * 36, 65 + (i // pl_ - (Rl - 1) / 2) * 37) for i in range(c)]
    w = 216 - wl - 8; pr = 2 if w > 60 else 1; Rr = -(-m // pr); sp += [(wl + 12 + w / pr * (i % pr + .5), 65 + (i // pr - (Rr - 1) / 2) * 37) for i in range(m)]
    return things([k] * n, sp, z=32, col=col, num=num, pre=o)
def inring(k, c, n, done=0):
    W = pls(k); a = loop(k, c, n); b = loop(k, c, n, col={i: YE for i in range(c)}, num={i: i + 1 for i in range(c)}, ring=GR)
    return mk(f'Count the {W} in the circle. Write the number.', ['Look only in the circle', f'Count: [[{one2(c)}]]', f'Write the number: [[{c}]]'], str(c), [dict(k='tenframe', count=c), dict(k='counters', n=c)] + ([ob(k, c)] if k in TK else []), ('I look only in the circle.', f'There are [{c}] {W} in the circle.'), CV(c, W), (a, b), a, b, str(c), done=done)
def notin(k, c, n, done=0):
    W = pls(k); m = n - c; a = loop(k, c, n); b = loop(k, c, n, col={i: LO for i in range(c, n)}, num={i: i - c + 1 for i in range(c, n)})
    return mk(f'Count the {W} that are not in the circle. Write the number.', [f'Look at the circle: [[{c}]]', f'Look outside: [[{one2(m)}]]', f'Write the number: [[{m}]]'], str(m), [dict(k='counters', n=m), dict(k='partwhole', whole=n, parts=[c, '?'])], ('I look outside the circle.', f'[{m}] {W} are not in the circle.'), CV(m, W), (a, b), a, b, str(m), sum_=(f'{c} + ___ = {n}', str(m), f'{m} {W} are not in the circle.') , done=done)
def hoop(sp, c, col=RE):
    """a line around the first c places (they stand in rows of 5)"""
    x0, y0 = sp[0][0] - 20, sp[0][1] - 20; f = min(c, 5); X = sp[f - 1][0] + 20
    if c <= 5: return f'<rect x="{x0:g}" y="{y0:g}" width="{X - x0:g}" height="40" rx="18" fill="none" stroke="{col}" stroke-width="3"/>'
    e, Y, Z = sp[c - 1][0] + 20, sp[0][1] + (sp[5][1] - sp[0][1]) / 2, sp[5][1] + 20
    return f'<path d="M{x0 + 12:g} {y0:g}H{X - 12:g}Q{X:g} {y0:g} {X:g} {y0 + 12:g}V{Y:g}H{e:g}V{Z - 10:g}Q{e:g} {Z:g} {e - 10:g} {Z:g}H{x0 + 12:g}Q{x0:g} {Z:g} {x0:g} {Z - 10:g}V{y0 + 12:g}Q{x0:g} {y0:g} {x0 + 12:g} {y0:g}Z" fill="none" stroke="{col}" stroke-width="3"/>' if c < 10 else f'<rect x="{x0:g}" y="{y0:g}" width="{X - x0:g}" height="{Z - y0:g}" rx="18" fill="none" stroke="{col}" stroke-width="3"/>'
def circ(k, c, n, done=0, left=False):
    W = pls(k); m = n - c; sp = rows([k] * n, 0, 112, y0=6, x0=6, W=208); a = things([k] * n, sp, z=33); b = things([k] * n, sp, z=33, col={i: YE if i < c else (LO if left else '#fff') for i in range(n)}, num={i: i + 1 for i in range(c)} if not left else {i: i - c + 1 for i in range(c, n)}, post=hoop(sp, c))
    if not left: return mk(f'Circle {c} {W}.', tk(([f'Count: [[{one2(c)}]]', f'Stop at [[{c}]].', 'Draw 1 big circle around them.'], ['Start to count: [[1]]', f'Stop at {c}: [[{one2(c)}]]', 'Circle them: draw 1 circle'])), f'1 circle around any {c} {W}', [dict(k='objects', kind=k if k in TK else 'ball', n=n), dict(k='counters', n=n)], (f'I count {c}. Then I stop. / I do not count the others.', f'I circle [{c}] {W}.'), ([f'Put out {n} counters.', f'Move {c} away. Count them.', f'Stop at {c}.'], ['Touch and count.', f'Stop at {c}.', 'Draw a circle around them.']), (a, b), things([k] * n, sp, z=33, col={0: YE}, num={0: 1}) if done and not PK[0] else a, b, str(c), done=done)
    return mk(f'Circle {c} {W}. How many {W} are not in the circle?', [f'Look at the circle: draw it around [[{c}]]', f'Look outside: count [[{one2(m)}]]', f'Write the number: [[{m}]]'], str(m), [dict(k='partwhole', whole=n, parts=[c, '?']), dict(k='tenframe', count=c)], (f'I circle {c}. / I count the others.', f'[{m}] {W} are not in the circle.'), ([f'Put out {n} counters.', f'Move {c} away.', f'Count what is left: {m}.'], [f'Circle {c}.', *tk(('Put a check mark on the others.', 'Put a check on the others.'), (f'Count the ticks: {m}.', f'Count the checks: {m}.'))]), (a, b), a, b, str(m), sum_=(f'{c} + ___ = {n}', str(m), f'{m} {W} are not in the circle.'), done=done)

# ---------------------------------------------------------------- show with counters
def need(k, n, r, done=0):
    W = pls(k); sp = spots(n, r); a = things([k] * n, sp); b = svg(136, ''.join(ic(k, x, y, 27, LB) for x, y in rows([k] * n, 0, 58 if n > 5 else 40, y0=0)) + fr10(n, 45, 72 if n > 5 else 60, 26, LB))
    return mk(f'We need 1 counter for each {k}. How many counters do we need?', [f'Count them: [[{one2(n)}]]', f'Take 1 for each: [[{n}]] counters', f'Write the number: [[{n}]]'], f'{n} counters', [dict(k='tenframe', count=n), dict(k='counters', n=n)], (f'I match 1 counter to 1 {k}.', f'We need [{n}] counters.'), ([f'Put 1 counter on each {k}.', 'Take them off. Count them.', f'Say: {n} counters.'], [f'Draw 1 dot for each {k}.', 'Count the dots.', f'Write {n}.']), (a, b), things([k] * n, sp, num={i: i + 1 for i in range(n)}) if done else a, b, str(n), done=done)

# ---------------------------------------------------------------- match one to one
XP = lambda n, k: [220 / 5 * (i + .5 + (5 - 5) / 2) for i in range(n)] if n > 4 else [220 / 4 * (i + .5) for i in range(n)]
def pair(a, ka, b, kb, lines=0, ghost=(), h=130, hot=False, wide=0):
    """2 rows; lines = how many are joined; ghost = things of row 2 that are drawn in"""
    N = max(a, b, wide or 0); cw = 220 / max(N, 4); x = lambda i: cw * (i + .5) + (0 if N >= 4 else 0); o = ''; z = 36
    for i in range(lines): o += f'<path d="M{x(i):g} {30 + 18}L{x(i):g} {h - 26 - 18}" stroke="{GR}" stroke-width="3.4"/>'
    for i in range(a): o += ic(ka, x(i), 26, z, (LB if hot and i < lines else OO if hot and i >= b else '#fff'))
    for i in range(b): o += ic(kb, x(i), h - 26, z, (LO if hot and i < lines else '#fff') if i not in ghost else YE)
    return svg(h, o)
def mline(a, ka, b, kb): K = lambda k: 'teddy' if k == 'bear' else k; return dict(k='matchline', a=a, b=b, kind_a=ka, kind_b=kb)
def enough(a, ka, b, kb, done=0):
    ok = b >= a; A, B = pls(ka), pls(kb); d = a - b; f = 'Yes' if ok else 'No'; p1, p2 = pair(a, ka, b, kb), pair(a, ka, b, kb, min(a, b), hot=True); c = lambda n, k: pl(n, k)
    ans = f'Yes. There is {an(kb)} for each {ka}.' if ok else f'No. {pl(d, ka)} {"has" if d == 1 else "have"} no {kb}.'
    t = [mline(a, ka, b, kb), boxtool([(f'{"blue" if i < b else "red"} circle', 0 if i < b else 1, f'{cap(ka)} {i + 1} has {an(kb) if i < b else "no " + kb}', f'{ka} {i + 1}') for i in range(a)], [f'has {an(kb)}', f'no {kb}'], f'Match [each {ka}] to 1 {kb}.', f'Can each {ka} have {an(kb)}? [{f}].', 'We match 1 to 1.', f'{f}.', ('Can each one have 1?', f))]
    return mk(f'Draw lines. Can each {ka} have {an(kb)}?', [f'Draw lines: 1 {ka} to 1 {kb}', f'Look for no line: [[{max(0, d)}]] {ka if d == 1 else A}', f'Write yes or no: [[{f}]]'], ans, t, (f'I draw a line from each {ka} to 1 {kb}.', f'Can each {ka} have {an(kb)}? [{f}].'), ([f'Put out {a} blue counters.', f'Put 1 red counter on each. Use {b}.', 'Are there enough?'], ['Draw 2 rows of dots.', 'Join them with lines.', 'Look for a dot with no line.']), (p1, p2), pair(a, ka, b, kb, min(a, b)) if done else p1, p2, f, sum_=(f'{c(a, ka)}. {c(b, kb)}. Can each {ka} have {an(kb)}?', f), done=done)
def each1(a, ka, kb, done=0):
    A, B = pls(ka), pls(kb); e, p2 = pair(a, ka, 0, kb), pair(a, ka, a, kb, a, ghost=range(a))
    return mk(f'Draw 1 {kb} for each {ka}.', [f'Count the {A}: [[{a}]]', f'Draw 1 {kb} under each {ka}.', f'Count the {B}: [[{a}]]'], pl(a, kb), [dict(k='matchline', work=dict(do='each', a=a, b=a, top=ka if ka != 'child' else 'bear', bot=kb, ask='draw')), dict(k='counters', n=a)], (f'I draw 1 {kb} under each {ka}.', f'I draw [{a}] {B}.'), ([f'Put out {a} blue counters.', 'Put 1 red counter under each.', f'Count the red ones: {a}.'], [f'Draw {a} dots.', f'Draw 1 {kb} under each dot.', f'Count: {a}.']), (e, p2), e, p2, str(a), done=done)
def more(a, ka, b, kb, done=0):
    j = 0 if a > b else 1; W = [pls(ka), pls(kb)]; d = abs(a - b); p1 = pair(a, ka, b, kb); p2 = pair(a, ka, b, kb, min(a, b), hot=True); hi, lo = max(a, b), min(a, b)
    t = [mline(a, ka, b, kb), dict(k='numbertrack', **{'from': 1, 'to': 10})]
    return mk(f'Draw lines. Are there more {W[0]} or more {W[1]}?', tk(([f'Join 1 {ka} to 1 {kb}.', f'Which ones have no line? [[w|{W[j]}]]', f'So there are more [[w|{W[j]}]].'], [f'Draw lines: 1 {ka} to 1 {kb}', f'Look for no line: [[{pl(d, (ka, kb)[j])}]]', f'Write which has more: [[{W[j]}]]'])), f'more {W[j]}', [asktool(f'Does each one have a line?', [f'{n} dots' for n in (a, b)], [1 - j], ['yes', 'no'], f'There are more [{W[j]}].', f'{hi} is more than {lo}.', f'There are more <b>{W[j]}</b>.', ('More:', W[j]), names=W), t[0]] if False else [t[0], boxtool([(f'{n} dots', 0 if i == j else 1, f'{n} {W[i]}', W[i]) for i, n in enumerate((a, b))], ['more', 'fewer'], 'Count [each group].', f'There are more [{W[j]}].', f'{hi} is more than {lo}.', f'<b>{hi}</b> is more than {lo}.', ('More:', W[j]))], ('I join them 1 to 1. / The group with some left over has more.', f'There are more [{W[j]}].'), ([f'Put {a} blue counters in a row.', f'Put {b} red counters under them.', 'Which row is longer?'], ['Draw 2 rows of dots.', 'Join them with lines.', 'Look for dots with no line.']), (p1, p2), pair(a, ka, b, kb, min(a, b)) if done else p1, p2, W[j], sum_=(f'{pl(a, ka)}. {pl(b, kb)}. Which has more?', W[j]), done=done)
def moredraw(a, ka, kb, done=0):
    n = a + 1; W = pls(ka); e, p2 = pair(a, ka, 0, kb, wide=n), pair(a, ka, n, kb, a, ghost=range(n))
    return mk(f'Draw balls. Make more balls than {W}.', [f'Count the {W}: [[{a}]]', f'Draw 1 ball under each {ka}.', f'Draw [[1]] more ball. Now there are [[{n}]] balls.'], f'Any number more than {a}. {n} balls is one way.', [dict(k='tenframe', count=a), dict(k='partwhole', whole='?', parts=[a, 1])], (f'I match 1 ball to 1 {ka}. / Then I draw 1 more.', f'[{n}] balls are more than {a} {W}.'), ([f'Put out {a} counters.', 'Put 1 under each.', f'Add 1 more: {n}.'], [f'Draw {a} dots.', 'Draw 1 ball under each.', f'Draw 1 more: {n}.']), (e, p2), e, p2, str(n), sum_=(f'{a} + 1 = ?', str(n), f'{n} is more than {a}.'), done=done)
def missing(a, ka, b, kb, done=0, draws=False):
    A, B = pls(ka), pls(kb); d = a - b; p1 = pair(a, ka, b, kb); p2 = pair(a, ka, a, kb, a, ghost=range(b, a)); is_ = 'is' if d == 1 else 'are'
    q = f'Each {ka} needs {an(kb)}. ' + (f'Draw the missing {B}.' if draws else f'How many {B} are missing?')
    return mk(q, ['Draw lines: 1 to 1', f'Look for no line: [[{d}]]', f'Draw the missing ones: [[{d}]]'], pl(d, kb), [dict(k='partwhole', whole=a, parts=[b, '?']), dict(k='tenframe', count=b)], (f'I match 1 {ka} to 1 {kb}. / I look for {A} with no {kb}.', f'[{d}] {kb if d == 1 else B} {is_} missing.'), ([f'Put out {a} blue counters.', f'Put {b} red counters on them.', f'Count the empty ones: {d}.'], [f'Draw {a} dots.', f'Put a check on {b} dots.', f'Count the others: {d}.']), (p1, p2), pair(a, ka, b, kb, b) if done else p1, p2, str(d), sum_=(f'{b} + ___ = {a}', str(d), f'{d} {kb if d == 1 else B} {is_} missing.'), done=done)

# ---------------------------------------------------------------- compare, Grade 1
def b10(n, x, y, tc='#fff', oc='#fff', w=104, h=70):
    """n in tens and ones in a box w wide"""
    t, u = divmod(n, 10); o = ''; tw = t * 12; uw = 0 if not u else 12 * min(3, u); X = x + (w - tw - uw - (8 if t and u else 0)) / 2
    for i in range(t): a = X + i * 12; o += f'<rect x="{a:g}" y="{y}" width="8" height="{h}" fill="{tc}" stroke="#111" stroke-width="1.5"/>' + f'<path d="' + ''.join(f'M{a:g} {y + h * j / 10:g}h8' for j in range(1, 10)) + '" stroke="#111" stroke-width=".9"/>'
    for i in range(u): o += f'<rect x="{X + tw + (8 if t else 0) + i % 3 * 12:g}" y="{y + h - 9 - i // 3 * 12:g}" width="8.5" height="8.5" fill="{oc}" stroke="#111" stroke-width="1.5"/>'
    return o
def bag(x, y, k, z=26): return f'<path d="M{x - 11} {y + 14}C{x - 17} {y - 2} {x - 8} {y - 8} {x - 6} {y - 12}H{x + 6}C{x + 8} {y - 8} {x + 17} {y - 2} {x + 11} {y + 14}Z" fill="{k}" stroke="#111" stroke-width="1.8" stroke-linejoin="round"/>' + tx(x, y + 9, 10, 14)
def cmpbox(G, titles, mode='b10', col=False, foot=None, fill=(1, 1), h=130, sign='', hot=None):
    o = ''
    for j, n in enumerate(G):
        x = 4 + j * 108; o += f'<rect x="{x}" y="4" width="104" height="{h - 8}" rx="10" fill="{YE if hot == j else "#fff"}" stroke="#222" stroke-width="1.8"/>' + tx(x + 52, 24, titles[j], 17 if len(str(titles[j])) < 9 else 15)
        if not fill[j] or n is None: continue
        if mode == 'b10': o += b10(n, x, 34, LB if col else '#fff', LO if col else '#fff')
        else:
            t, u = divmod(n, 10)
            for i in range(t): o += bag(x + 52 + (i - (t - 1) / 2) * 25 if t < 5 else x + 12 + i * 20, 48, LB if col else '#fff')
            for i in range(u): o += ic('cookie', x + 52 + (i % 5 - (min(5, u - i // 5 * 5) - 1) / 2) * 18, 78 + i // 5 * 19, 16, LO if col else '#fff', 1.5)
        if foot: o += tx(x + 52, h - 10, foot[j], 17, RE)
    if sign: o += f'<circle cx="110" cy="66" r="15" fill="#fff" stroke="{GR}" stroke-width="2.6"/>' + tx(110, 74, sign, 24, GR)
    return svg(h, o)
sg = lambda a, b: '>' if a > b else '<' if a < b else '='
WD = {'>': 'is greater than', '<': 'is less than', '=': 'is equal to'}
def to(n): t, u = divmod(n, 10); return f'{t} tens' if not u else f'{pl(t, "ten")} and {pl(u, "one")}'
def ctools(a, b):
    c = dict(k='compare', a=a, b=b)
    if a != b: return [dict(k='base10', a=a, b=b), c]
    return [c, boxtool([(f'word {a // 10} tens', 0, 'The tens are the same', 'tens'), (f'word {a % 10} ones', 0, 'The ones are the same', 'ones')], ['the same', 'different'], 'Look at [the tens and the ones].', f'So [{a} = {b}].', 'The tens and the ones are the same.', f'<b>{a}</b> is equal to <b>{b}</b>.', ('Compare:', f'{a} = {b}'))]
def look(a, b):
    ta, tb = a // 10, b // 10
    return f'Look at the tens: {ta} and {tb}.' if ta != tb else f'The tens are the same. Look at the ones: {a % 10} and {b % 10}.' if a != b else 'The tens are the same. The ones are the same.'
def cmpb(a, b, done=0, draws=False):
    s = sg(a, b); p1 = cmpbox((a, b), ('A', 'B')); p2 = cmpbox((a, b), (a, b), col=True, sign=s); T = ('A', 'B')
    if draws: p1 = cmpbox((None, None), (a, b))
    q = f'Draw tens and ones for {a} and {b}. Compare: write >, < or =.' if draws else 'How many are in A and in B? Compare: write >, < or =.'
    how = ['Count tens and ones: ' + (f'A is [[{a}]], B is [[{b}]]' if not draws else f'draw {a} and {b}'), 'Compare the tens: ' + (f'[[{a // 10}]] is {"more" if a > b else "less"} than [[{b // 10}]]' if a // 10 != b // 10 else f'same. Ones: [[{a % 10}]] and [[{b % 10}]]'), f'Write the sign: {a} [[{s}]] {b}']
    return mk(q, how, f'{a} {s} {b}', ctools(a, b), (look(a, b), f'[{a} {s} {b}] / {a} {WD[s]} {b}.'), ([f'Make {a} with tens and ones.', f'Make {b}.', 'Compare the tens first.'], [f'Draw {a}. Use lines for tens and dots for ones.', f'Draw {b} the same way.', 'Compare the tens first.']), (p1, p2), p1, p2, f'{a} {s} {b}', sum_=(f'Compare {a} and {b}.', f'{a} {s} {b}'), done=done)
def bags(A, B, a, b, want, done=0):
    j = 0 if (a > b) == (want == 'more') else 1; w = (A, B)[j]; s = sg((a, b)[j], (a, b)[1 - j]); x, y = ((a, b)[j], (a, b)[1 - j]); p1 = cmpbox((a, b), (A, B), 'bag'); p2 = cmpbox((a, b), (f'{A}: {a}', f'{B}: {b}'), 'bag', col=True, hot=j)
    return mk(f'Each bag has 10 cookies. Who has {want} cookies?', [f'Count the bags: [[{a // 10}]] and [[{b // 10}]]', f'Add the ones: [[{a}]] and [[{b}]]', f'Compare: {x} {s} {y}. [[{w}]] has {want}'], f'{w}. {x} {s} {y}', ctools(x, y), ('1 bag is 1 ten. / ' + look(a, b), f'[{x} {s} {y}] / {w} has {want}.'), ([f'Make {a} with tens and ones.', f'Make {b}.', 'Compare the tens first.'], ['Write the 2 numbers.', 'Circle the tens.', f'Who has {want}?']), (p1, p2), p1, p2, f'{x} {s} {y}', sum_=(f'Compare {x} and {y}.', f'{x} {s} {y}', f'{w} has {want}.'), done=done)
def make(a, want, done=0):
    n = a + 1 if want == 'greater' else a - 1; s = sg(n, a); p1 = cmpbox((a, None), (a, 'My number')); p2 = cmpbox((a, n), (a, n), col=True); W = f'{want} than'
    return mk(f'Draw tens and ones. Show a number that is {W} {a}.', [f'{a} is [[{to(a)}]].', f'1 {"more" if want == "greater" else "less"} is [[{n}]].', f'Check: {n} [[{s}]] {a}'], f'Any number {W} {a}. {n} is one way.', ctools(n, a), (f'{a} is {to(a)}. / I draw 1 {"more" if want == "greater" else "less"}.', f'[{n} {s} {a}] / {n} is {W} {a}.'), ([f'Make {a} with tens and ones.', f'Make it again. {"Add 1." if want == "greater" else "Take 1 away."}', f'Read it: {n}.'], [f'Draw {a}.', f'Draw 1 {"more" if want == "greater" else "less"}.', f'Write {n}.']), (p1, p2), p1, p2, f'{n} {s} {a}', sum_=(f'Compare {n} and {a}.', f'{n} {s} {a}'), done=done)
def claim(w, a, b, done=0, draws=False):
    """w says a is greater than b"""
    ok = a > b; s = sg(a, b); f = 'Yes' if ok else 'No'; p1 = cmpbox((a, b) if not draws else (None, None), (a, b)); p2 = cmpbox((a, b), (a, b), col=True, sign=s)
    return mk(f'{w} says {a} is greater than {b}. ' + ('Draw tens and ones to check. ' if draws else '') + f'Is {w} right?', [f'Look at the tens: [[{a // 10}]] and [[{b // 10}]]', f'Compare: {a} [[{s}]] {b}', f'Is {w} right? [[{f}]]'], f'{f}. {a} {s} {b}. ' + (look(a, b) if a // 10 == b // 10 else 'Compare the tens first.'), ctools(a, b), (look(a, b), f'[{a} {s} {b}] / {w} is {"right" if ok else "not right"}.'), ([f'Make {a} with tens and ones.', f'Make {b}.', 'Compare the tens first.'], [f'Draw {a} and {b}.', 'Circle the tens.', 'Which has more tens?']), (p1, p2), p1, p2, f'{a} {s} {b}', sum_=(f'Compare {a} and {b}.', f'{a} {s} {b}'), done=done)

# ---------------------------------------------------------------- the charts
def chCount(k, n, r): W = pls(k); sp = spots(n, r); f = lambda m: things([k] * n, sp, col={i: LB for i in range(m)}, num={i: i + 1 for i in range(m)}); return chart('Count the objects', f'How many {W}?', [('Touch 1', 'Say {r:1}.', f(1)), ('Touch each one', f'Say 1 number for each: {{r:{one2(n)}}}.', f(n)), ('Write the last number', f'The last number is {{y:{n}}}. There are {n}.', big(n, 130, 54))], 'Touch each one <b>1 time</b>. Do not miss one.', f'“{one2(n)}. There are {n} {W}.”')
def chFrame(n, nm='Count on a ten frame'): return chart(nm, 'How many counters?', [('Look at the top row', 'It is full. That is {b:5}.', svg(112, fr10(5, 10, 16, 40, LB))), ('Count on', f'Start at 5. Say {{o:{", ".join(map(str, range(6, n + 1)))}}}.', svg(112, fr10(n, 10, 16, 40, LO, fr_=5, fill2=LB))), ('Write the number', f'{{b:5}} and {{o:{n - 5}}} make {{y:{n}}}.', big(n, 112, 54))], 'Fill the <b>top row</b> first. Then go to the next row.', f'“5 on top and {n - 5} below. That is {n}.”')
def chWhich(k, want, G):
    j = G.index(want); return chart('Find the group', f'Which group has {want} {pls(k)}?', [('Count A', f'A has {{b:{G[0]}}}.', two(k, G, hot=0)), ('Count B', f'B has {{o:{G[1]}}}.', two(k, G, hot=1)), (f'Find {want}', f'{{y:{"AB"[j]}}} has {want}. Write {"AB"[j]}.', two(k, G, hot=j, num=True))], 'A big group can look small. <b>Count</b> it.', f'“Group {"AB"[j]} has {want}.”')
def chOnly(k, n, o, m, r):
    L, sp = mix(k, n, o, m, r); W = pls(k); hit = [i for i, x in enumerate(L) if x == k]; return chart('Count only one kind', f'How many {W} are there?', [('Color them', f'Color only the {{y:{W}}}.', things(L, sp, col={i: YE for i in hit})), ('Count them', f'Say {{r:{one2(n)}}}.', things(L, sp, col={i: YE for i in hit}, num={i: j + 1 for j, i in enumerate(hit)})), ('Write the number', f'There are {{y:{n}}} {W}.', big(n, 130, 54))], f'Do <b>not</b> count the {pls(o)}.', f'“I count only the {W}. There are {n}.”')
def chCirc(k, c, n):
    W = pls(k); sp = rows([k] * n, 0, 112, y0=6, x0=6, W=208); f = lambda m, h=0: things([k] * n, sp, z=33, col={i: YE for i in range(m)}, num={i: i + 1 for i in range(m)}, post=hoop(sp, c) if h else ''); return chart('Count out a group', f'Circle {c} {W}.', [('Start to count', 'Touch 1. Say {r:1}.', f(1)), (f'Stop at {c}', f'Say {{r:{one2(c)}}}. {{r:Stop!}}', f(c)), ('Circle them', f'Draw 1 circle around the {{y:{c}}}.', f(c, 1))], f'Do not count them all. <b>Stop</b> at {c}.', f'“{one2(c)}. Stop. I have {c}.”')
def chNot(k, c, n):
    W = pls(k); m = n - c; return chart('Count the others', f'How many {W} are not in the circle?', [('Look at the circle', f'{{y:{c}}} {W} are in it.', loop(k, c, n, col={i: YE for i in range(c)}, ring=GR)), ('Look outside', f'Count the others: {{o:{one2(m)}}}.', loop(k, c, n, col={i: LO for i in range(c, n)}, num={i: i - c + 1 for i in range(c, n)})), ('Write the number', f'{{o:{m}}} are not in the circle.', big(m, 130, 54))], 'Do not count the ones <b>in</b> the circle.', f'“{c} in the circle. {m} not in the circle.”')
def chNeed(k, n): W = pls(k); q = lambda a, b: svg(136, ''.join(ic(k, x, y, 27, LB if i < a else '#fff') + (nb(x + 11, y + 9, i + 1) if not b else '') for i, (x, y) in enumerate(rows([k] * n, 0, 58 if n > 5 else 40, y0=0))) + fr10(b, 45, 72 if n > 5 else 60, 26, LB)); return chart('Show with counters', f'We need 1 counter for each {k}. How many counters?', [('Count them', f'Say {{r:{one2(n)}}}. There are {n} {W}.', q(n, 0)), ('Take 1 for each', f'{{b:1 counter}} for each {k}.', q(n, n)), ('Write the number', f'{n} {W} need {{y:{n}}} counters. {{g:✓}}', big(n, 136, 54))], f'1 {k}, <b>1</b> counter. Not 2.', f'“{n} {W}. {n} counters.”')
def chShow(k, want, G, w): j = G.index(want); f = lambda c: svg(118, ''.join((f'<rect x="{2 + i * 109}" y="26" width="107" height="50" rx="6" fill="{YE}"/>' if i == c else '') + tx(55 + i * 110, 20, 'AB'[i], 19) + fr10(n, 5 + i * 110, 30, 20, LB) + (tx(55 + i * 110, 98, n, 20, RE) if i <= c or c == j else '') for i, n in enumerate(G))); return chart('Find the ten frame', f'{w} has {want} {pls(k)}. Which ten frame shows {want}?', [('Count A', f'5 and {G[0] - 5} is {{r:{G[0]}}}.', f(0)), ('Count B', f'5 and {G[1] - 5} is {{r:{G[1]}}}.', f(1)), (f'Find {want}', f'{{y:{"AB"[j]}}} shows {want}.', f(j))], 'A full top row is <b>5</b>. Start to count at 5.', f'“{"AB"[j]} shows {want}.”')
def chEnough(a, ka, b, kb): d = a - b; return chart('Are there enough?', f'Can each {ka} have {an(kb)}?', [('Draw lines', f'Join {{g:1 {ka} to 1 {kb}}}.', pair(a, ka, b, kb, b)), ('Look for no line', f'{{r:{pl(d, ka)}}} {"has" if d == 1 else "have"} no line and no {kb}.', pair(a, ka, b, kb, b, hot=True)), ('Write yes or no', f'Not {{r:each {ka}}} has {an(kb)}. The answer is {{y:No}}.', big('No', 130, 44))], f'Only <b>1</b> line for each {ka}.', f'“{pl(d, ka)} {"has" if d == 1 else "have"} no {kb}. There are not enough.”')
def chMore(a, ka, b, kb): return chart('Which has more?', f'More {pls(ka)} or more {pls(kb)}?', [('Draw lines', f'Join {{g:1 {ka} to 1 {kb}}}.', pair(a, ka, b, kb, min(a, b))), ('Look for no line', f'{{r:{pl(abs(a - b), ka if a > b else kb)}}} {"has" if abs(a - b) == 1 else "have"} no line.', pair(a, ka, b, kb, min(a, b), hot=True)), ('Write which has more', f'There are more {{y:{pls(ka) if a > b else pls(kb)}}}.', big(pls(ka if a > b else kb), 130, 34))], 'A long row can have <b>fewer</b>. Match 1 to 1.', f'“There are more {pls(ka if a > b else kb)}.”')
def chMiss(a, ka, b, kb): d = a - b; return chart('Find the missing ones', f'Each {ka} needs {an(kb)}.', [('Draw lines', f'Join {{g:1 {ka} to 1 {kb}}}.', pair(a, ka, b, kb, b)), ('Look for no line', f'{{r:{pl(d, ka)}}} {"has" if d == 1 else "have"} no {kb}.', pair(a, ka, b, kb, b, hot=True)), ('Draw the missing ones', f'Draw {{y:{pl(d, kb)}}}. Now each {ka} has one.', pair(a, ka, a, kb, a, ghost=range(b, a)))], f'Do not count all the {pls(kb)}. Count only the <b>missing</b> ones.', f'“{pl(d, kb)} {"is" if d == 1 else "are"} missing.”')
def chCmp(a, b): s = sg(a, b); return chart('Compare 2 groups', 'Write >, < or =.', [('Count tens and ones', f'A is {{b:{a // 10} tens}} {{o:{a % 10} ones}}: {a}. B is {{b:{b // 10} tens}} {{o:{b % 10} ones}}: {b}.', cmpbox((a, b), ('A', 'B'), col=True)), ('Compare the tens', f'{{b:{a // 10} tens}} {WD[s].replace("is", "are" ) if False else "is " + ("more" if a > b else "less") + " than"} {{b:{b // 10} tens}}.', svg(130, b10(a // 10 * 10, 4, 34, LB) + b10(b // 10 * 10, 112, 34, LB) + tx(56, 24, f'{a // 10} tens', 18, BL) + tx(164, 24, f'{b // 10} tens', 18, BL))), ('Write the sign', f'{{y:{a} {s} {b}}}. The open side looks at the greater number.', big(f'{a} {s} {b}', 130, 40))], 'Look at the <b>tens</b> first. Then look at the ones.', f'“{a} {WD[s]} {b}.”')
def chBags(A, B, a, b): return chart('Who has more?', 'Each bag has 10 cookies.', [('Count the bags', f'1 bag is {{b:1 ten}}. {A} has {{b:{a // 10}}}. {B} has {{b:{b // 10}}}.', cmpbox((a // 10 * 10, b // 10 * 10), (A, B), 'bag', col=True)), ('Add the ones', f'{A} has {{r:{a}}}. {B} has {{r:{b}}}.', cmpbox((a, b), (A, B), 'bag', col=True, foot=(a, b))), ('Compare', f'{a} {sg(a, b)} {b}. {{y:{A if a > b else B}}} has more.', cmpbox((a, b), (A, B), 'bag', col=True, foot=(a, b), hot=0 if a > b else 1))], f'{b if a > b else a} has more ones, but <b>fewer</b> tens.', f'“{max(a, b)} is more than {min(a, b)}. {A if a > b else B} has more.”')
def chClaim(a, b): return chart('Is it right?', f'Omar says {a} is greater than {b}.', [('Look at the tens', f'{{b:{pl(a // 10, "ten")}}} and {{b:{pl(b // 10, "ten")}}}.', cmpbox((a, b), (a, b), col=True)), ('Compare', f'{pl(a // 10, "ten")} is less than {b // 10} tens.', big(f'{a} {sg(a, b)} {b}', 130, 40)), ('Is Omar right?', f'No. {{r:Omar is not right.}} {b} has more tens.', svg(130, tx(110, 58, 'No', 40, RE) + tx(110, 100, 'Look at the tens.', 20, BL)))], f'Do not look only at the ones. {a % 10} is more than {b % 10}, but {a} is <b>less</b> than {b}.', f'“{a} is less than {b}. Omar is not right.”')

def lessons():
    PK[0] = 0
    try: return lessons_()
    finally: PK[0] = 1
def lessons_():
    O = {}
    s = 'k-count-objects'; r = random.Random(s); N = [5, 7, 8, 10]; r.shuffle(N); x = lambda i: N[i]
    O[s] = lesson(s, [
        ty('Count the objects', chCount('apple', 6, r), [count('star', 4, r, 1), count('ball', 7, r)], [count('car', 8, r), count('fish', 9, r), drawn('circle', 6), drawn('dot', 10)]),
        ty('Count on a ten frame', chFrame(7), [onframe(6, 1), onframe(8)], [onframe(9), onframe(10), fillframe(7), fillframe(5)]),
        ty('Find the group', chWhich('leaf', 5, (4, 5)), [which('cup', 6, (6, 5), 1), which('flower', 7, (8, 7))], [which('bear', 8, (9, 8)), which('apple', 10, (10, 9)), upto_(3, 5), upto_(5, 9)])],
        [count('flower', 10, r), drawn('circle', 8)])
    s = 'k-count-objects-from-a-larger-group'; r = random.Random(s)
    O[s] = lesson(s, [
        ty('Count only one kind', chOnly('star', 4, 'ball', 5, r), [only('car', 3, 'cup', 5, r, 1), only('apple', 5, 'leaf', 4, r)], [only('fish', 6, 'star', 5, r), only('cookie', 7, 'flower', 5, r), only('bear', 4, 'hat', 6, r, draws=True), only('ball', 8, 'apple', 4, r, draws=True)]),
        ty('Count out a group', chCirc('apple', 4, 8), [circ('ball', 3, 7, 1), circ('star', 5, 9)], [inring('car', 6, 9), inring('leaf', 7, 10), circ('fish', 6, 10), circ('cup', 8, 10)]),
        ty('Count the others', chNot('leaf', 4, 7), [notin('flower', 5, 7, 1), notin('cat', 3, 7)], [notin('cookie', 4, 9), notin('bear', 6, 9), circ('car', 5, 8, left=True), circ('apple', 4, 10, left=True)])],
        [only('hat', 5, 'cup', 6, r), circ('flower', 7, 10)])
    s = 'k-represent-objects'; r = random.Random(s); w = who(r)
    O[s] = lesson(s, [
        ty('Show with counters', chNeed('star', 4), [need('ball', 3, r, 1), need('car', 6, r)], [need('apple', 8, r), need('fish', 10, r), fillframe(5, q='Draw 1 counter for each cup.', top=('cup', r)), fillframe(9, q='Draw 1 counter for each cookie.', top=('cookie', r))]),
        ty('Count the counters', chFrame(8, 'Count the counters'), [onframe(4, 1), onframe(7)], [onframe(6), onframe(9), fillframe(8), fillframe(10)]),
        ty('Find the ten frame', chShow('car', 6, (6, 8), 'Omar'), [which('ball', 5, (5, 4), 1, frames=w()), which('cookie', 8, (9, 8), frames=w())], [which('star', 7, (6, 7), frames=w()), which('fish', 9, (9, 10), frames=w()), fillframe(6, q=f'{w()} has 6 hats. Draw 6 counters.'), fillframe(7, q=f'{w()} has 7 cups. Draw 7 counters.')])],
        [need('flower', 7, r), fillframe(4, q='Draw 4 counters on the ten frame.')])
    s = 'k-compare-groups-by-matching'
    O[s] = lesson(s, [
        ty('Are there enough?', chEnough(4, 'bear', 3, 'cookie'), [enough(3, 'cat', 3, 'ball', 1), enough(4, 'child', 2, 'hat')], [enough(5, 'bird', 4, 'leaf'), enough(4, 'child', 5, 'apple'), each1(3, 'cat', 'ball'), each1(5, 'bear', 'cookie')]),
        ty('Which has more?', chMore(3, 'cup', 5, 'spoon'), [more(4, 'cat', 3, 'fish', 1), more(2, 'child', 4, 'ball')], [more(5, 'cup', 3, 'spoon'), more(4, 'bird', 5, 'leaf'), moredraw(3, 'star', 'ball'), moredraw(4, 'car', 'ball')]),
        ty('Find the missing ones', chMiss(4, 'child', 3, 'hat'), [missing(3, 'bear', 2, 'cookie', 1), missing(5, 'child', 3, 'ball')], [missing(4, 'cup', 2, 'spoon'), missing(5, 'child', 1, 'apple'), missing(4, 'cat', 3, 'ball', draws=True), missing(5, 'child', 2, 'cookie', draws=True)])],
        [enough(5, 'child', 5, 'hat'), each1(4, 'bird', 'leaf')])
    s = 'g1-compare-objects'; r = random.Random(s); w = who(r)
    O[s] = lesson(s, [
        ty('Compare 2 groups', chCmp(34, 28), [cmpb(23, 31, 1), cmpb(26, 24)], [cmpb(42, 38), cmpb(25, 25), cmpb(19, 21, draws=True), cmpb(36, 33, draws=True)]),
        ty('Who has more?', chBags('Omar', 'Mariam', 31, 27), [bags(w(), w(), 14, 21, 'more', 1), bags(w(), w(), 32, 23, 'fewer')], [bags(w(), w(), 28, 35, 'fewer'), bags(w(), w(), 41, 39, 'more'), make(34, 'greater'), make(30, 'less')]),
        ty('Is it right?', chClaim(19, 23), [claim(w(), 18, 31, 1), claim(w(), 27, 24)], [claim(w(), 39, 42), claim(w(), 45, 37), claim(w(), 29, 30, draws=True), claim(w(), 22, 17, draws=True)])],
        [cmpb(37, 41), cmpb(28, 26, draws=True)])
    return O

# ---------------------------------------------------------------- the skill pages (skill.py): new problems for each type
def skill_more():
    PK[0] = 0
    try: return skill_more_()
    finally: PK[0] = 1
def skill_more_():
    r = random.Random('skill pages: count')
    return {
        'k-count-objects': [[count('leaf', 6, r), count('cup', 9, r), count('apple', 5, r), count('star', 10, r), count('cat', 7, r), drawn('circle', 7), drawn('dot', 9)],
                            [onframe(5), onframe(7), onframe(4), fillframe(6), fillframe(8), fillframe(9), fillframe(4)],
                            [which('star', 4, (4, 3)), which('car', 9, (10, 9)), which('fish', 6, (7, 6)), which('ball', 8, (8, 7)), upto_(4, 7), upto_(2, 6), upto_(6, 10)]],
        'k-count-objects-from-a-larger-group': [[only('leaf', 4, 'apple', 5, r), only('star', 6, 'car', 4, r), only('cup', 5, 'ball', 6, r), only('bird', 7, 'fish', 4, r)],
                                                [circ('leaf', 5, 8), circ('car', 4, 9), circ('apple', 7, 9), inring('star', 5, 8), inring('ball', 8, 10), circ('cookie', 9, 10)],
                                                [notin('apple', 3, 6), notin('fish', 5, 9), notin('star', 6, 8), circ('leaf', 4, 7, left=True), circ('ball', 5, 9, left=True), notin('car', 4, 7)]],
        'k-represent-objects': [[], [onframe(5), onframe(8), onframe(10), fillframe(9), fillframe(6), fillframe(7), fillframe(3)], []],
        'k-compare-groups-by-matching': [[enough(4, 'cat', 4, 'fish'), enough(5, 'child', 3, 'cup'), enough(3, 'bear', 4, 'spoon'), enough(4, 'bird', 3, 'apple'), each1(4, 'child', 'hat'), each1(2, 'bear', 'ball')],
                                         [more(3, 'star', 4, 'leaf'), more(5, 'child', 4, 'hat'), more(2, 'bear', 5, 'cookie'), more(4, 'car', 2, 'ball'), moredraw(2, 'cat', 'ball'), more(3, 'bird', 5, 'apple')],
                                         [missing(4, 'child', 2, 'cookie'), missing(5, 'bird', 4, 'leaf'), missing(3, 'cat', 1, 'fish'), missing(5, 'bear', 3, 'spoon'), missing(4, 'child', 1, 'cup', draws=True), missing(3, 'child', 2, 'hat', draws=True)]],
        'g1-compare-objects': [[cmpb(35, 27), cmpb(41, 44), cmpb(32, 32), cmpb(18, 29), cmpb(24, 42, draws=True), cmpb(37, 35, draws=True)], [], []]}
