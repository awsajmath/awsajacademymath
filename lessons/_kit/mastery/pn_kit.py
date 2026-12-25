"""Mastery Practice for Pre-K, numbers: the pictures and the problem makers (lessons: pn_num.py). A picture = a tuple, drawn by disp():
('t', thing, n) things here and there, ('r', thing, n) 1 row, ('p', n) dots on a plate, ('f', n) five frame, ('F', n) ten frame,
('G', n) 2 ten frames, ('c', n) cubes in rows of 10, ('d', a, b) a domino, ('b', n) marbles in a boat, ('s', [things]) different things."""
import random
from qg_kit import *
from qg_count import *
from qg_shape import ty_ as ty
from pa_count import pk, choose, begun
from qg_count import count as count_

IC.update(
    sandwich=P_('M-18 2V-6C-18 -16 18 -16 18 -6V2Z') + P_('M-19 2C-14 9 -10 2 -6 6C-2 10 3 2 7 6C11 9 14 3 19 2Z', '#fff') + P_('M-18 8H18V13C18 16 -18 16 -18 13Z'),
    juice=P_('M-11 -10H11V18H-11Z') + P_('M3 -10L7 -20H12', 'none') + C_(0, 5, 6, '#fff'),
    pencil=P_('M-19 -5H9L19 0L9 5H-19Z') + P_('M9 -5V5M-13 -5V5', 'none'),
    banana=P_('M-15 -10C-12 10 4 14 18 3C17 0 15 -1 14 -2C5 4 -5 2 -9 -12Z'),
    shoe=P_('M-17 -10H-5L2 0C10 2 18 3 18 11H-17Z') + P_('M-3 -4L-8 -1M1 0L-4 4', 'none'),
    chick=P_('M-6 13V20H-10M5 13V20H1', 'none') + P_('M-13 -3C-10 -14 4 -14 6 -3L19 -7C17 10 4 15 -4 13C-12 11 -15 4 -13 -3Z') + P_('M-13 -5L-20 -2L-13 0Z', '#fff') + E_((-6, -5, 2)),
    box=IC['square'], marble=C_(0, 0, 14) + P_('M-6 -7C-3 -10 1 -10 4 -8', 'none'))
g_ = lambda x, y, s: f'<g transform="translate({x:g} {y:g})">{s}</g>'
NM = {'t': None, 'p': 'dot', 'f': 'counter', 'F': 'counter', 'G': 'counter', 'c': 'cube', 'd': 'dot', 'b': 'marble'}
def noun(s):
    """over 10 the Steps window turns "cubes" and "counters" into long place value steps: say blocks and dots"""
    return s[1] if s[0] in 'tro' else {'c': 'block', 'G': 'dot'}.get(s[0], NM[s[0]]) if len(s) > 1 and s[1] > 10 else NM[s[0]]
def num(s): return s[1] + s[2] if s[0] == 'd' else len(s[1]) if s[0] == 's' else s[2] if s[0] in 'tro' else s[1]
def nw(s): return pl(num(s), noun(s))
PT = {0: [], 1: [(0, 0)], 2: [(-.45, -.45), (.45, .45)], 3: [(0, -.5), (-.5, .4), (.5, .4)], 4: [(x, y) for y in (-.45, .45) for x in (-.45, .45)], 5: [(-.5, -.5), (.5, -.5), (0, 0), (-.5, .5), (.5, .5)],
      6: [(x, y) for y in (-.52, 0, .52) for x in (-.4, .4)], 7: [(-.4, -.55), (.4, -.55), (-.4, 0), (.4, 0), (-.6, .52), (0, .52), (.6, .52)], 8: [(x, y) for y in (-.35, .35) for x in (-.66, -.22, .22, .66)]}
PV = {2: [(-.45, 0), (.45, 0)], 3: [(-.55, -.5), (0, 0), (.55, .5)], 4: [(0, -.55), (-.55, 0), (.55, 0), (0, .55)], 5: [(0, -.6), (-.57, -.18), (.57, -.18), (-.36, .5), (.36, .5)], 1: [(0, 0)]}
def dots_(P, cx, cy, R, m, c=LB, start=0, nums=True, r=None):
    r = r or (max(6.5, R * .19) if R > 30 else R * .2); o = ''
    for i, (x, y) in enumerate(P): X, Y = cx + x * R, cy + y * R; o += f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{r:.1f}" fill="{c if i < m else "#111"}" stroke="#111" stroke-width="1.6"/>' + (tx(round(X, 1), round(Y + r * .52, 1), start + i + 1, round(r * 1.45, 1)) if i < m and nums and r > 8 else '')
    return o
def cube_(x, y, s, f='#fff'): return f'<rect x="{x:g}" y="{y:g}" width="{s:g}" height="{s:g}" fill="{f}" stroke="#111" stroke-width="1.8"/>'
def disp(s, W=220, H=122, m=0, nums=True):
    """the picture in a box W by H; m = so many are counted (blue, with their number)"""
    t, n = s[0], num(s); o = ''; pre = ''
    if t == 'o':
        R = min(W, H) / 2 - 2; q = PT[n]; z = min(R * .62, 40); return f'<circle cx="{W / 2:g}" cy="{H / 2:g}" r="{R:g}" fill="#fff" stroke="#111" stroke-width="2.2"/>' + ''.join(ic(s[1], round(W / 2 + x * R, 1), round(H / 2 + y * R, 1), round(z, 1), LB if i < m else '#fff') for i, (x, y) in enumerate(q))
    if t in 'tr' or t == 's':
        L = [s[1]] * n if t != 's' else s[1]
        if t == 'r': w = min(W / max(n, 1), W / (s[3] if len(s) > 3 else 6)); sp = [(w * (i + .5), H / 2) for i in range(n)]; z = min(w - 2, H - 6, 40)
        elif W > 200 and t == 't':
            big_ = n < 6; sp = spots(n, random.Random(str(s)), W, H, *((3, 2) if big_ else (4, 3))) if n > 3 else [(W / n * (i + .5), H / 2) for i in range(n)]; z = 50 if big_ else 36
            if n > 8: sp = [(W / 5 * (i % 5 + .5), H / 2 * (i // 5 + .5)) for i in range(n)]; z = 38
        else:
            per = n if n < 3 and W > 60 or n < 2 or t == 's' else 2 if n < 5 else 3; R = -(-n // per) if n else 1; z = min(44, W / per - 3, H / max(R, 1) - 3); sp = [(W / 2 + (i % per - (min(per, n - i // per * per) - 1) / 2) * (W / per), H / max(R, 1) * (i // per + .5)) for i in range(n)]
        for i, (k, (x, y)) in enumerate(zip(L, sp)): o += ic(k, round(x, 1), round(y, 1), round(z, 1), fill=LB if i < m else '#fff')
        if W > 200:
            for i in range(min(m, n)): o += nb(sp[i][0] + z * .3, sp[i][1] + z * .27, i + 1) if z > 25 else ''
        return pre + o
    if t == 'p':
        R = min(W, H) / 2 - 2; P = (PV if len(s) > 2 else PT)[n]; return f'<circle cx="{W / 2:g}" cy="{H / 2:g}" r="{R:g}" fill="#fff" stroke="#111" stroke-width="2.2"/><circle cx="{W / 2:g}" cy="{H / 2:g}" r="{R * .86:.1f}" fill="none" stroke="#999" stroke-width="1"/>' + dots_(P, W / 2, H / 2, R * .82, m, nums=nums)
    if t == 'd':
        h = min(H - 4, (W - 8) / 2); x, y = W / 2 - h, (H - h) / 2; a, b = s[1:]; r = max(3.4, h * .085); return f'<rect x="{x:g}" y="{y:g}" width="{2 * h:g}" height="{h:g}" rx="12" fill="#fff" stroke="#111" stroke-width="2.2"/><path d="M{W / 2:g} {y:g}v{h:g}" stroke="#111" stroke-width="2.2"/>' + dots_(PT[a], x + h / 2, H / 2, h * .42, m, r=r) + dots_(PT[b], x + h * 1.5, H / 2, h * .42, m - a, LO, a, r=r)
    if t in 'fF':
        r = 1 if t == 'f' else 2; z = min((W - 4) / 5, (H - 4) / r, 40); x, y = (W - 5 * z) / 2, (H - r * z) / 2
        for i in range(5 * r): o += cube_(x + i % 5 * z, y + i // 5 * z, z)
        return o + dots_([(i % 5 + .5, i // 5 + .5) for i in range(n)], x, y, z, m, r=z * .34)
    if t == 'G':
        if H > 100 or W < 150: z = min((H - 8) / 4, (W - 4) / 5, 30); x, y = (W - 5 * z) / 2, (H - 4 * z - 6) / 2; pos = lambda i: (x + i % 5 * z, y + i // 5 * z + i // 10 * 6)      # the 2nd frame under the 1st
        else: z = min((W - 12) / 10, H / 2 - 2); x, y = (W - 10 * z - 6) / 2, (H - 2 * z) / 2; pos = lambda i: (x + (i % 5 + i // 10 * 5) * z + i // 10 * 6, y + i // 5 % 2 * z)
        for i in range(20): o += cube_(*pos(i), z)
        a = [((pos(i)[0] + z / 2) / z, (pos(i)[1] + z / 2) / z) for i in range(n)]; return o + dots_(a[:10], 0, 0, z, m, LB, r=z * .36) + dots_(a[10:], 0, 0, z, m - 10, LO, 10, nums=z > 20, r=z * .36)
    if t == 'c':
        tot = s[2] if len(s) > 2 else n; R = -(-tot // 10); z = min((W - 8) / 10, (H - 6 * R) / R, 22); y0 = (H - R * z - (R - 1) * 8) / 2; x0 = (W - 10 * z) / 2
        return ''.join(cube_(round(x0 + i % 10 * z, 1), round(y0 + i // 10 * (z + 8), 1), z, (LB, B5, LO)[i // 10] if R > 2 and i < m else ('#fff' if i >= m else LB if i < 10 else LO)) for i in range(tot))
    if t == 'b':
        q = 5; R = -(-n // q) if n else 0; z = min(26, (W - 20) / 5, (H - 34) / max(R, 1)); hw = min(W - 6, z * 5 + 36); y = H - 30; x = (W - hw) / 2
        o = f'<path d="M{x:g} {y:g}H{x + hw:g}L{x + hw - 22:g} {y + 26:g}H{x + 22:g}Z" fill="#fff" stroke="#111" stroke-width="2.2" stroke-linejoin="round"/>'
        for i in range(n): k = min(q, n - i // q * q); X, Y = W / 2 + (i % q - (k - 1) / 2) * z, y - z * (i // q + .5) - 1; o += f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{z / 2 - 1:.1f}" fill="{LB if i < m else "#fff"}" stroke="#111" stroke-width="1.8"/>' + (tx(round(X, 1), round(Y + 5, 1), i + 1, 14) if i < m and z > 22 else '')
        return o
def cn(n): return one2(n) if n and n <= 10 else '0' if not n else ', '.join(map(str, range(10, n + 1))) if n <= 20 else ', '.join(map(str, [10, 20] + list(range(21, n + 1))))
def yes_(q, L, hit, fin, short, wh, unit='dots', names=None):
    """2 tools: ask it for each card, and sort the cards. L = [(picture, why)]"""
    N = names or [w for _, w in L]
    return [boxtool([(p, 0 if i in hit else 1, cap(w), N[i]) for i, (p, w) in enumerate(L)], ['yes', 'no'], f'{q} Look at [each one].', fin, wh, f'It is <b>{short}</b>.', ('Circle:', short)),
            asktool(q, [p for p, _ in L], list(hit), ['yes', 'no'], fin, wh, f'It is <b>{short}</b>.', ('Circle:', short), names=N)]
def over20(n): return [dict(k='numbertrack', **{'from': 21}, to=max(n, 25), hide=[n]), dict(k='numberline', **{'from': 20}, to=30, step=1, jumps=[[20, n, f'+{n - 20}']])]
def ctools(s):
    n = num(s); k = noun(s)
    if n == 0: return yes_('Is this how many?', [(f'word {i}', f'{i} {pls(k)}') for i in (0, 1, 2)], [0], 'I see nothing. That is [0].', '0', 'Zero means nothing.')
    if n <= 10: return [ob(k, n), dict(k='tenframe', count=n), dict(k='fingers', n=n)] if s[0] in 'tro' else [dict(k='counters', n=n), dict(k='tenframe', count=n), dict(k='fingers', n=n)]
    return over20(n) if n > 20 else [dict(k='tenframe', count=n), dict(k='counters', n=n), dict(k='rekenrek', n=n)]
def CVn(s):
    n, W = num(s), pls(noun(s))
    if not n: return ['Put out no counters.', 'Look. There is nothing.', 'Say: zero.'], [f'Look for {W}.', 'There is nothing.', 'Point to 0.']
    if n > 10: return [f'Make {n // 10 * 10} first.', f'Add the others. Count on to {n}.', f'Say: {n}.'], ['Look at the full rows.', f'Count on to {n}.', f'Point to {n}.']
    return [f'Take {n} counters.', f'Touch and count: 1 to {n}.', f'Say: {pl(n, noun(s))}.'], [f'Draw {pl(n, "dot")}.', 'Put a check mark on each dot.', f'Point to {n}.']
BE = lambda n: 'is' if n == 1 else 'are'
VB = {'p': 'Look at', 'd': 'Find the parts of'}

# ------------------------------------------------------------------ how many? circle the number
def pick(s, nums, q='', done=0, see=False):
    """see = look and say it, no counting one by one"""
    n = num(s); W = pls(noun(s)); f = lambda c: svg(176, disp(s, m=n if c else 0, nums=not see) + choose(nums, n if c else None)); a, b = f(0), f(1)
    if s[0] == 'd': how = [f'I see [[{s[1]}]] and [[{s[2]}]].', f'Circle [[{n}]].']; t1 = f'I see {s[1]} and {s[2]}.'
    elif not n: how = ['I see [[nothing]].', 'Circle [[0]].']; t1 = 'I see nothing.'
    elif see: how = ['Look. Do not count.', f'I see [[{n}]]. Circle [[{n}]].']; t1 = 'I look at the dots. I see how many.'
    elif n > 10: how = [f'Say: [[{cn(n) if n not in range(14, 21) else f"10, 11 ... {n}"}]]', f'Circle [[{n}]].']; t1 = f'Each full row is {5 if s[0] == "G" else 10}. / I count on to {n}.' if s[0] == 'c' else f'The first frame has 10. / I count on to {n}.'
    else: how = [f'Count: [[{cn(n) if n < 8 else f"1, 2 ... {n}"}]]', f'Circle [[{n}]].']; t1 = f'I touch each {noun(s)} one time. / I count to {n}.'
    return mk(q or f'Count the {W}. Circle the number.', how, str(n), ([dict(k='partwhole', whole='?', parts=[s[1], s[2]], answer=n)] if s[0] == 'd' else []) + ctools(s)[:3 if s[0] != 'd' else 2], (t1, f'There {BE(n)} [{n}] {W if n != 1 else noun(s)}.'), CVn(s), (a, b), a, b, str(n), done=done)
def chPick(s, nums, title='', see=False):
    n = num(s); W = pls(noun(s)); f = lambda m: svg(130, g_(0, 4, disp(s, m=m))); last = ('Circle', f'{"The last number" if not see and s[0] != "d" and n else "It"} is {{y:{n}}}.', svg(130, choose(nums, n, 65)))
    T = title or f'Count the {W}'; Q = f'How many {W}?'; S_ = f'“There {BE(n)} {pl(n, noun(s))}.”'
    if s[0] == 'd': return chart(title or 'Find the parts', Q, [('See 1 part', f'I see {{b:{s[1]}}}.', f(s[1])), ('See 2 parts', f'I see {{b:{s[1]}}} and {{o:{s[2]}}}.', f(n)), ('Circle', f'It is {{y:{n}}} in all.', last[2])], 'Look at <b>all</b> the dots.', f'“{s[1]} and {s[2]} make {n}.”')
    if not n: return chart(T, Q, [('Look', f'Can you see {W}?', f(0)), ('Say it', '{b:Nothing} is there.', svg(130, tx(110, 78, 'zero', 40, BL))), ('Circle', 'Nothing is {y:0}.', last[2])], 'Zero is a number too.', f'“There are zero {W}.”')
    if see: return chart(T, Q, [('Look', 'Do not count.', f(0)), ('Say it', f'I see {{b:{n}}}.', svg(130, g_(0, 4, disp(s, m=n, nums=False)))), last], 'Look at <b>all</b> the dots.', f'“I see {n}.”')
    if n > 10: k = n // 10 * 10; return chart(T, Q, [('See ' + str(k), f'The full {"rows are" if k > 10 else "frame is" if s[0] == "G" else "row is"} {{b:{k}}}.', f(k)), ('Count on', f'{{o:{", ".join(map(str, range(k + 1, n + 1)))}}}', f(n)), last], f'Start at {k}. Do not start at 1.', f'“{k} and {n - k} make {n}.”')
    return chart(T, Q, [('Touch', 'Say {r:1}.', f(1)), ('Count', f'{{r:{cn(n)}}}', f(n)), last], 'Touch each one <b>1 time</b>.', S_)

# ------------------------------------------------------------------ circle the card
def cards(L, hit=(), stack=False, H=172, lab=False, col=()):
    n = len(L); o = ''
    if stack: W, h, B = 212, (H - 8 * (n - 1)) / n, [(4, 2 + i * ((H - 8 * (n - 1)) / n + 8)) for i in range(n)]
    elif n == 4: W, h, B = 102, (H - 8) / 2, [(4 + i % 2 * 110, 2 + i // 2 * ((H - 8) / 2 + 8)) for i in range(4)]
    else: W = (212 - 8 * (n - 1)) / n; h = min(H, W * 1.45 if n == 2 else W * 1.7); B = [(4 + i * (W + 8), 2 + (H - h) / 2) for i in range(n)]
    for i, (s, (x, y)) in enumerate(zip(L, B)):
        on = i in hit; o += f'<rect x="{x:.1f}" y="{y:.1f}" width="{W:.1f}" height="{h:.1f}" rx="10" fill="{YE if on else "#fff"}" stroke="{GR if on else "#222"}" stroke-width="{3.6 if on else 1.8}"/>'; e = 26 if lab is not False and stack and s[0] != 'r' else 28 if lab is not False and stack else 0
        o += g_(round(x + 5, 1), round(y + 5, 1), disp(s, W - 10 - (30 if stack else 0), h - 10 - (18 if lab is not False and not stack else 0), num(s) if i in col else 0))
        if lab is not False and (lab is True or i in lab): o += tx(round(x + W - 17, 1), round(y + h / 2 + 7, 1), num(s), 20, RE) if stack else tx(round(x + W / 2, 1), round(y + h - 6, 1), num(s), 18, RE)
    return svg(H + 4, o)
def toolpic(s): return f'{num(s)} dots' if num(s) > 1 else '1 dot' if num(s) else 'word 0'
def ring(q, L, n, stack=False, done=0, word='has'):
    """circle the card that shows n"""
    hit = [i for i, s in enumerate(L) if num(s) == n]; assert hit; a = cards(L, stack=stack); b = cards(L, hit, stack, lab=True); k = noun(L[hit[0]]); W = pls(k) if n != 1 else k; sh = f'{n} {W}'; O = [str(num(s)) for s in L]
    two_ = len(hit) > 1; fin = f'{len(hit)} pictures have [{sh}].' if two_ else f'I circle [{sh}].'
    names = [f'{num(s)} {pls(noun(s)) if num(s) != 1 else noun(s)}' for s in L]
    if len(set(names)) < len(names): names = [f'picture {i + 1}' for i in range(len(L))]
    t = yes_(f'Does it show {n}?', [(f'word {num(s)}', w) for s, w in zip(L, names)], hit, fin, sh, f'I look for {n}.' if n else 'Zero means nothing.')
    return mk(q, [f'I see [[{ands(O)}]].', f'Circle [[{sh}]]' + ('. There are 2.' if two_ else '.')], (f'the {len(hit)} pictures with ' if two_ else 'the picture with ') + sh, t, ('I look at each one.', fin), (['Point to each picture.', 'Say how many.', f'Find {n}.'], ['Point to each picture.', 'Say how many.', f'Circle {n}.']), (a, b), a, b, sh, done=done)
def chRing(title, ex, L, n, stack=False):
    j = [num(s) for s in L].index(n); o = 1 if j == 0 else 0; W = pls(noun(L[j])) if n != 1 else noun(L[j]); C = lambda **k: cards(L, stack=stack, H=140, **k)
    return chart(title, ex, [('Look', f'This is {{b:{num(L[o])}}}. No.', C(lab=[o], col=[o])), ('Find ' + str(n), f'This is {{o:{n}}}. {{g:Yes!}}' if n else 'This has {o:nothing}. {g:Yes!}', C(lab=[j], col=[j])), ('Circle', f'Circle {{y:{n} {W}}}.', C(hit=[j]))], 'Look at <b>every</b> picture first.', f'“This one has {n if n else "zero"}.”')

# ------------------------------------------------------------------ more, fewer
def cmp_(L, want='more', q='', stack=True, done=0, lines=False):
    N = [num(s) for s in L]; j = N.index(max(N) if want == 'more' else min(N)); K = [noun(s) for s in L]; same = len(set(K)) < len(K); sh = f'{N[j]} {pls(K[j]) if N[j] != 1 else K[j]}'; u = 'ten frame' if L[0][0] == 'F' else 'group'
    a = cards(L, stack=stack); b = cards(L, [j], stack, lab=True); fin = f'I circle [{sh}].'; most = 'most' if len(L) > 2 else want; o = [n for i, n in enumerate(N) if i != j]
    nm = [f'{n} {pls(k) if n != 1 else k}' for n, k in zip(N, K)]; wh = f'{N[j]} is {want} than {" and ".join(map(str, o))}.' if want == 'more' else f'{N[j]} is less than {" and ".join(map(str, o))}.'
    return mk(q or f'Circle the {u} with {most}.', [f'Count: [[{" and ".join(map(str, N)) if len(N) < 3 else ands(list(map(str, N)))}]]', f'Circle [[{sh}]].'], f'the {u} with {sh}', yes_(f'Is it {most}?', [(f'word {n}', w) for n, w in zip(N, nm)], [j], fin, sh, wh), (wh[:-1] + '.', fin), (['Put counters on each group.', 'Match them 1 to 1.', f'Which has {most}?'], ['Count each group.', 'Say the numbers.', f'Circle the one with {most}.']), (a, b), a, b, sh, done=done)
def chCmp_(L, want='more', stack=True, title=''):
    N = [num(s) for s in L]; j = N.index(max(N) if want == 'more' else min(N)); C = lambda **k: cards(L, stack=stack, H=140, **k); W = lambda i: pls(noun(L[i])) if N[i] != 1 else noun(L[i]); u = 'frame' if L[0][0] == 'F' else 'group'
    return chart(title or f'Find {want}', f'Which {u} has {want}?', [('Count', f'{{b:{N[0]}}} here.', C(lab=[0], col=[0])), ('Count again', f'{{b:{N[1]}}} here.', C(lab=[0, 1], col=[1])), ('Circle', f'{{y:{N[j]}}} is {want if want == "more" else "less"}.', C(lab=True, hit=[j]))], 'Count. Big things are not always <b>more</b>.' if want == 'more' else '<b>Fewer</b> means not so many.', f'“{N[j]} is {want if want == "more" else "less"} than {N[1 - j]}.”')

# ------------------------------------------------------------------ draw and color
def dr(q, e, k, n, what, how=None, say=None, tools=None, done=0, ans='', sum_=None, short=''):
    """e, k = the empty and the finished picture"""
    return mk(q, how or [f'Count: [[{cn(n)}]]', f'Stop at [[{n}]].'], ans or pl(n, what), tools or ([dict(k='counters', n=n), dict(k='tenframe', count=n)] if n <= 20 else over20(n)), say or (f'I count to {n}. / Then I stop.', f'I have [{n}] {pls(what) if n != 1 else what}.'), CV(n, pls(what)), (e, k), e, k, short or str(n), sum_=sum_, done=done)
def plate(n, done=0, q='', v=0):
    s = ('p', n, 1) if v else ('p', n); return dr(q or f'Draw {pl(n, "dot")} on the plate.', svg(150, disp(('p', 0), H=150)), svg(150, disp(s, H=150, m=n)), n, 'dot', done=done)
def frame_(n, t='F', a=0, done=0, q=''):
    """draw n counters on a five frame, a ten frame or 2 ten frames; a = so many are there"""
    F_ = dict(f='five frame', F='ten frame', G='2 ten frames')[t]; e = svg(130, g_(0, 4, disp((t, a)))); b = svg(130, g_(0, 4, disp((t, n), m=n))); d = n - a
    how = [f'There are [[{a}]].', f'Count on: [[{", ".join(map(str, range(a + 1, n + 1)))}]]', f'I draw [[{d}]] more.'] if a else (['Fill the top row: [[5]]', f'Draw [[{n - 5}]] more below.'] if n > 5 and t == 'F' else [f'Draw 1 in each box.', f'Stop at [[{n}]].'])
    if not a: return begun(dr(q or f'Draw {pl(n, "counter")}.', e, b, n, 'counter', how, ('I fill the top row. That is 5. / Then I go on.' if n > 5 else 'I draw 1 counter in each box.', f'I have [{n}] counters.'), done=done), svg(130, g_(0, 4, disp((t, 5 if n > 5 else 1), m=5))), done)
    return dr(q or f'Draw more counters. Make {n}.', e, b, n, 'counter', how, (f'I start at {a}. / I count on to {n}.', f'I draw [{d}] more.'), [dict(k='partwhole', whole=n, parts=[a, '?']), dict(k='numberline', **{'from': a}, to=n, step=1, jumps=[[a, n, f'+{d}']])], done, f'{d} more. Now there are {n}.', (f'{a} + ___ = {n}', str(d), f'I draw {d} more.'), str(d))
def color(k, c, n, done=0, q='', z=0):
    """color c of n things"""
    W = pls(k) if c != 1 else k; per = 5 if n in (5, 9, 10) else n if n < 5 else -(-n // 2); sp = rows([k] * n, 0, 118, per=per, x0=6, y0=4, W=208); zz = z or (36 if per == 5 else 46); f = lambda m: things([k] * n, sp, z=zz, col={i: LB for i in range(m)}, num={i: i + 1 for i in range(m)})
    return dr(q or f'Color {c} {W}.', f(0), f(c), c, k, [f'Color and count: [[{cn(c)}]]', f'Stop at [[{c}]].'], (f'I color {c}. Then I stop.', f'I color [{c}] {W}.'), done=done, ans=f'any {c} {W}')
def chColor(k, c, n):
    W = pls(k) if c != 1 else k; per = 5 if n in (5, 9, 10) else n if n < 5 else -(-n // 2); sp = rows([k] * n, 0, 118, per=per, x0=6, y0=4, W=208); f = lambda m, g=0: things([k] * n, sp, z=36 if per == 5 else 46, col={i: YE if g else LB for i in range(m)}, num={i: i + 1 for i in range(m)})
    return chart(f'Color {c}', f'Color {c} {W}.', [('Color 1', 'Say {r:1}.', f(1)), ('Count', f'{{r:{cn(c)}}}', f(c)), ('Stop!', f'I have {{y:{c}}}.', f(c, 1))], f'Do not color them all. <b>Stop</b> at {c}.', f'“Stop. I have {c}.”')
def chDraw(k, n, title=''):
    W = pls(k) if n != 1 else k; f = lambda m: svg(130, FR() + ''.join(ic(k, x, y, 40, LB) + nb(x + 13, y + 11, i + 1) for i, (x, y) in enumerate([(110 + (i % 3 - (min(3, n - i // 3 * 3) - 1) / 2) * 62, 65 if n < 4 else 36 + i // 3 * 56) for i in range(n)][:m])))
    return chart(title or f'Draw {n}', f'Draw {n} {W}.', [('Draw 1', 'Say {r:1}.', f(1)), ('Draw more', f'{{r:{cn(n)}}}' if n > 1 else 'No more.', f(n)), ('Stop!', f'I have {{y:{n}}}.', svg(130, choose([n], n, 65)))], f'<b>Stop</b> at {n}.', f'“I have {n} {W}.”')
def chFill(n, t='F', a=0):
    f = lambda m: svg(130, g_(0, 4, disp((t, m), m=m)))
    if a: d = n - a; return chart(f'Make {n}', f'Draw more. Make {n}.', [('See', f'There are {{b:{a}}}.', f(a)), ('Count on', f'{{o:{", ".join(map(str, range(a + 1, n + 1)))}}}', svg(130, g_(0, 4, disp((t, n), m=n)))), ('Stop!', f'I draw {{y:{d}}} more.', svg(130, tx(110, 58, f'{a} and {d}', 34) + tx(110, 104, f'make {n}', 30, GR)))], f'Start at {a}. Do not start at 1.', f'“{a} and {d} make {n}.”')
    k = 5 if n > 5 else 1
    return chart(f'Show {n}', f'Draw {n} counters.', [('Top row', 'Fill it. That is {b:5}.', f(5)) if n > 5 else ('Draw 1', '1 in {b:1 box}.', f(1)), ('Go on', f'{{o:{", ".join(map(str, range(k + 1, n + 1)))}}}', f(n)), ('Stop!', f'I have {{y:{n}}}.', svg(130, choose([n], n, 65)))], 'Put <b>1</b> counter in each box.', f'“{n} counters.”')
def match_(L, R, done=0, q='Match the same number.', text='to its number'):
    """join each picture to its number (or to a picture with the same number). R = numbers or pictures, in another order"""
    n = len(L); H = 176; h = H / n; wl = 112 if isinstance(R[0], int) else 84; v = lambda r: r if isinstance(r, int) else num(r)
    def f(c, k=9):
        o = ''
        for i, s in enumerate(L): y = i * h; o += f'<rect x="4" y="{y + 3:g}" width="{wl}" height="{h - 8:g}" rx="9" fill="#fff" stroke="#222" stroke-width="1.8"/>' + g_(9, round(y + 7, 1), disp(s, wl - 10, h - 16, num(s) if c else 0)) + f'<circle cx="{wl + 12}" cy="{y + h / 2 - 1:g}" r="4" fill="#111"/>'
        for i, r in enumerate(R):
            y = i * h; o += f'<circle cx="{160 if isinstance(r, int) else 124}" cy="{y + h / 2 - 1:g}" r="4" fill="#111"/>' + (tx(190, round(y + h / 2 + 11, 1), r, 34) if isinstance(r, int) else f'<rect x="132" y="{y + 3:g}" width="84" height="{h - 8:g}" rx="9" fill="#fff" stroke="#222" stroke-width="1.8"/>' + g_(137, round(y + 7, 1), disp(r, 74, h - 16)))
        if c:
            for i, s in enumerate(L[:k]): j = [v(r) for r in R].index(num(s)); o += f'<path d="M{wl + 12} {i * h + h / 2 - 1:g}L{160 if isinstance(R[j], int) else 124} {j * h + h / 2 - 1:g}" stroke="{GR}" stroke-width="4" stroke-linecap="round"/>'
        return svg(H, o)
    if done is None: return f
    a, b = f(0), f(1); N = [num(s) for s in L]; pr = [f'{nw(s)} to {num(s)}' if isinstance(R[0], int) else f'{num(s)} to {num(s)}' for s in L]; ans = '. '.join(pr) + '.'; sh = pr[-1]
    t = [boxtool([(f'word {nw(s) if isinstance(R[0], int) else num(s)}', i, f'It shows {num(s)}', nw(s)) for i, s in enumerate(L)], [str(x) for x in N], 'Look at [each picture]. How many?', '. '.join(pr[:-1]) + f'. [{sh}].', 'The same number goes together.', f'<b>{sh}</b>.', ('Match:', sh))]
    if N[-1]: t.append(yes_(f'Is this {N[-1]}?', [(f'word {x}', f'the number {x}') for x in map(v, R)], [[v(r) for r in R].index(N[-1])], f'I match [{sh}].', sh, 'The same number goes together.')[1])
    return mk(q, [f'I see [[{" and ".join(map(str, N)) if n < 3 else ands(list(map(str, N)))}]].', 'Draw a line to the [[same]] number.'], ans, t, ('I look at each picture. / I find the same number.', '. '.join(pr[:-1]) + f'. [{sh}].'), (['Point to a picture.', 'Say how many.', 'Find the same number.'], ['Point to a picture.', 'Say how many.', 'Draw a line.']), (a, b), a, b, sh, done=done)

# ------------------------------------------------------------------ 1 more, 1 less
def one_(k, n, d, go='', done=0, nums=None):
    """d = 1: 1 more comes; d = -1: 1 goes away (cross it out)"""
    a_ = n + d; W = pls(k); nums = nums or [n - 1, n, n + 1]; w = 220 / max(n, a_, 4); z = min(w - 6, 46); X = lambda i: w * (i + .5) + (220 - w * max(n, a_)) / 2
    def f(c):
        o = ''.join(ic(k, X(i), 56, z, LB if c and not (d < 0 and i == n - 1) else '#fff') for i in range(n))
        if c and d < 0: x = X(n - 1); o += f'<path d="M{x - z / 2:g} {56 - z / 2:g}L{x + z / 2:g} {56 + z / 2:g}M{x + z / 2:g} {56 - z / 2:g}L{x - z / 2:g} {56 + z / 2:g}" stroke="{RE}" stroke-width="5" stroke-linecap="round"/>'
        if c and d > 0: o += ic(k, X(n), 56, z, LO)
        if c: o += ''.join(nb(X(i) + z * .3, 56 + z * .3, i + 1) for i in range(a_))
        return svg(176, o + choose(nums, a_ if c else None))
    a, b = f(0), f(1); mo = 'more' if d > 0 else 'less'; q = f'{pl(n, k)}. ' + (go or ('Draw 1 more.' if d > 0 else 'Cross out 1.')) + ' How many now?'; T = '+' if d > 0 else '−'
    t = [dict(k='numberline', **{'from': 0}, to=6 if max(n, a_) < 7 else 10, step=1, jumps=[[n, a_, f'{T}1']]), dict(k='partwhole', whole='?', parts=[n, 1], answer=a_) if d > 0 else dict(k='partwhole', whole=n, parts=[1, '?'], answer=a_)]
    if d > 0: t.append(dict(k='tenframe', count=n, count2=1))
    return mk(q, [('Draw' if d > 0 else 'Cross out') + ' [[1]].', f'Count: [[{cn(a_)}]]', f'Circle [[{a_}]].'], str(a_), t, (f'I have {n}. / ' + ('1 more comes.' if d > 0 else '1 goes away.'), f'1 {mo} is [{a_}].'), ([f'Put out {pl(n, "counter")}.', 'Add 1.' if d > 0 else 'Take 1 away.', f'Count: {a_}.'], [f'Draw {pl(n, "dot")}.', 'Draw 1 more.' if d > 0 else 'Cross out 1 dot.', f'Count: {a_}.']), (a, b), a, b, str(a_), sum_=(f'{n} {T} 1 = ?', str(a_), f'There are {a_} now.' if a_ != 1 else 'There is 1 now.'), done=done), f
def chOne(k, n, d, go=''):
    f = one_(k, n, d, go)[1]; a_ = n + d; cut = lambda s: s.split('>', 1)[1].rsplit('</svg>', 1)[0]; w = 220 / max(n, a_, 4); z = min(w - 6, 46); X = lambda i: w * (i + .5) + (220 - w * max(n, a_)) / 2; nums = [n - 1, n, n + 1]; strip = lambda s: svg(112, cut(s).replace(choose(nums), '').replace(choose(nums, a_), ''))
    return chart(f'1 {"more" if d > 0 else "less"}', f'{pl(n, k)}. {go or ("1 more." if d > 0 else "Take 1 away.")} How many now?', [('Look', f'I have {{b:{n}}}.', strip(f(0))), ('Draw 1' if d > 0 else 'Cross out 1', '{o:1 more} comes.' if d > 0 else '{r:1} goes away.', strip(f(1))), ('Circle', f'Now I have {{y:{a_}}}.', svg(112, choose(nums, a_, 56)))], '1 more is the <b>next</b> number.' if d > 0 else 'Do not count the one you <b>crossed out</b>.', f'“1 {"more" if d > 0 else "less"} than {n} is {a_}.”')
def onedots(n, d, done=0):
    """a plate with n dots; draw 1 more or 1 less on the empty plate"""
    a_ = n + d; mo = 'more' if d > 0 else 'fewer'; f = lambda c: svg(130, g_(0, 10, disp(('p', n), 106, 106)) + g_(114, 10, disp(('p', a_ if c else 0), 106, 106, a_))); T = '+' if d > 0 else '−'
    return mk(f'Draw 1 {mo} dot.' if d > 0 else 'Draw 1 less than this.', [f'I see [[{n}]] ' + ('dot.' if n == 1 else 'dots.'), f'1 {"more" if d > 0 else "less"}: draw [[{a_}]].'], pl(a_, 'dot'), [dict(k='numberline', **{'from': 0}, to=6 if n < 6 else 10, step=1, jumps=[[n, a_, f'{T}1']]), dict(k='partwhole', whole='?', parts=[n, 1], answer=a_) if d > 0 else dict(k='partwhole', whole=n, parts=[1, '?'], answer=a_)], (f'I see {n}.', f'1 {"more" if d > 0 else "less"} is [{a_}].'), CV(a_, 'dots'), (f(0), f(1)), f(0), f(1), str(a_), sum_=(f'{n} {T} 1 = ?', str(a_), f'I draw {a_}.'), done=done)
def chDots(n, d):
    """the chart for onedots: the same number on the empty plate, and 1 more; or cross out 1 and draw the others"""
    a_ = n + d; X = lambda c: (lambda x, y: f'<path d="M{x - 13:.1f} {y - 13:.1f}l26 26m0 -26l-26 26" stroke="{RE}" stroke-width="5" stroke-linecap="round"/>')(53 + PT[n][-1][0] * 51 * .82, 53 + PT[n][-1][1] * 51 * .82) if c else ''
    f = lambda m, c=0, o=0: svg(126, g_(0, 10, disp(('p', n), 106, 106, n) + X(c)) + g_(114, 10, (new_ if m > n else str)(disp(('p', m), 106, 106, m))))
    new_ = lambda s: f'{LO}"'.join(s.rsplit(f'{LB}"', 1))      # the new dot is orange
    if d > 0: return chart('Draw 1 more', f'Draw 1 more than {n}.', [('Look', f'I see {{b:{n}}}.', f(0)), ('Draw the same', f'Draw {{b:{n}}} too.', f(n)), ('Draw 1 more', f'Now I have {{y:{a_}}}.', f(a_))], '1 more is the <b>next</b> number.', f'“1 more than {n} is {a_}.”')
    return chart('Draw 1 less', f'Draw 1 less than {n}.', [('Look', f'I see {{b:{n}}}.', f(0)), ('Cross out 1', '{r:1} goes away.', f(0, 1)), ('Draw the others', f'I draw {{y:{a_}}}.', f(a_, 1))], 'Do not draw the one you <b>crossed out</b>.', f'“1 less than {n} is {a_}.”')
def oneof(n, d, G, done=0):
    """here are n: which card has 1 more or 1 less?"""
    a_ = n + d; j = G.index(a_); mo = 'more' if d > 0 else 'less'
    def f(c):
        o = g_(70, 0, disp(('p', n), 80, 80, n if c else 0))
        for i, m in enumerate(G): x = 6 + i * 72; o += f'<rect x="{x}" y="94" width="64" height="78" rx="9" fill="{YE if c and i == j else "#fff"}" stroke="{GR if c and i == j else "#222"}" stroke-width="{3.6 if c and i == j else 1.8}"/>' + g_(x + 4, 98, disp(('p', m), 56, 56 if c else 70)) + (tx(x + 32, 168, m, 16, RE) if c else '')
        return svg(176, o)
    sh = pl(a_, 'dot'); fin = f'I circle [{sh}].'
    return mk(f'Here {BE(n)} {pl(n, "dot")}. Circle 1 {mo}.', [f'1 {mo} than {n} is [[{a_}]].', f'Circle [[{sh}]].'], f'the plate with {sh}', yes_(f'Is it 1 {mo} than {n}?', [(f'word {m}', pl(m, 'dot')) for m in G], [j], fin, sh, f'1 {mo} than {n} is {a_}.'), (f'1 {mo} than {n} is {a_}.', fin), (['Count the top plate.', f'{"Add" if d > 0 else "Take away"} 1.', 'Find the same number.'], ['Count the top plate.', f'Say 1 {mo}.', 'Circle it.']), (f(0), f(1)), f(0), f(1), sh, done=done)

# ------------------------------------------------------------------ what comes next, a missing number
def path(L, hide, c=0, lit=None):
    """numbers on a path of boxes; hide = the empty box"""
    n = len(L); w = min(56, 212 / n); o = ''
    for i, v in enumerate(L):
        x = 110 + (i - n / 2) * w; e = v == hide; o += f'<rect x="{x:.1f}" y="36" width="{w:.1f}" height="50" fill="{YE if e and c else LB if lit == v else "#fff"}" stroke="#222" stroke-width="2.2"/>' + (tx(round(x + w / 2, 1), 70, v, 30 if w > 50 else 26 if w > 40 else 24, RE if e else '#111') if not e or c else '')
    return o
def track_(L, x, nums=None, q='', done=0, col=False):
    """col = all the numbers are there: color the one that comes after"""
    i = L.index(x); last = i == len(L) - 1; q = q or ('What comes next? Circle it.' if last else 'Find the missing number. Circle it.'); nums = nums or [x - 1, x, x + 1]
    f = (lambda c: svg(176, path(L, x, c) + choose(nums, x if c else None))) if not col else (lambda c: svg(120, path(L, x, 1) if c else path(L, None)))
    lo = L[0]; b4 = L[:i] if not col else [x - 1]
    return mk(q, [f'Say: {", ".join(map(str, b4))}, [[{x}]]', f'{"Color" if col else "Circle"} [[{x}]].'], str(x), [dict(k='numbertrack', **{'from': lo}, to=L[-1], hide=[x]), dict(k='numberline', **{'from': lo}, to=L[-1], step=1, jumps=[[x - 1, x, '+1']])], (f'I count: {", ".join(map(str, b4))}.', f'The next number is [{x}].'), (['Use a number path.', f'Point to {x - 1}.', 'Go 1 more.'], ['Point to each number.', 'Say the numbers.', f'{"Color" if col else "Circle"} {x}.']), (f(0), f(1)), f(0), f(1), str(x), sum_=(f'{x - 1} + 1 = ?', str(x), f'{x} comes after {x - 1}.'), done=done)
def before_(L, x, done=0):
    p = track_(L, x, q=f'What comes before {x + 1}? Circle it.', done=done); return p
def chTrack(L, x, title='', nums=None):
    i = L.index(x); last = i == len(L) - 1; g = lambda o: svg(116, o); X = lambda j: 110 + (j + .5 - len(L) / 2) * min(56, 212 / len(L)); hop = f'<path d="M{X(i - 1):.1f} 32Q{(X(i - 1) + X(i)) / 2:.1f} 4 {X(i):.1f} 30" fill="none" stroke="{OR}" stroke-width="3.4"/><path d="M{X(i) - 7:.1f} 23L{X(i):.1f} 32L{X(i) + 5:.1f} 21" fill="none" stroke="{OR}" stroke-width="3.4"/>'
    return chart(title or ('What comes next?' if last else 'Find the missing number'), f'{", ".join(str(v) if v != x else "?" for v in L)}', [('Point', f'Say {{b:{", ".join(map(str, L[:i]))}}}.', g(path(L, x, 0, L[i - 1]))), ('Go 1 more', f'After {x - 1} is {{o:{x}}}.', g(path(L, x, 1) + hop)), ('Circle', f'It is {{y:{x}}}.', g(choose(nums or [x - 1, x, x + 1], x, 58)))], 'Go only <b>1</b> more. Do not skip.', f'“{x - 1}, {x}. {x} comes after {x - 1}.”')
def draw1(k, n, done=0):
    p = drawn(k, n, done)
    return begun(p, things([k], rows([k] * n, 0, 122, y0=4, x0=4, W=212), z=34, col={0: LB}, num={0: 1}, pre=FR()), done) if n > 1 else {**p, 'prompt': f'Draw 1 {k}.', 'ans': f'1 {k}', 'say': (f'I draw 1 {k}. / Then I stop.', f'I drew [1] {k}.')}
def lessons(): return {}
