"""Mastery Practice, Kindergarten: sort things, count the groups, and before and after. 3 lessons."""
import random
from qg_kit import *
from draw import HH
from qg_shape import ty_ as ty
from qg_count import ic, IC, spots, things, nb, one2, rows, CV

# ---------------------------------------------------------------- sort and count
def gbox(G, titles, col=False, foot=None, h=130, hot=None, y0=0, letters=None, bh=None):
    """2 boxes with a title; G = 2 lists of things (name, size, black)"""
    o = ''; k = 0; bh = bh or h - 8
    zz = lambda n: min(30 if n > 4 else 36, (bh - (32 if titles[0] else 10) - (20 if foot else 0)) / (-(-n // (3 if n > 4 else 2)) or 1) - (4 if not letters else 20)); zm = min(zz(len(L)) for L in G)      # the same size in both boxes: big stays big
    for j, L in enumerate(G):
        x = 4 + j * 108; o += f'<rect x="{x}" y="{y0 + 4}" width="104" height="{bh}" rx="10" fill="{YE if hot == j else "#fff"}" stroke="#222" stroke-width="1.8"/>' + (tx(x + 52, y0 + 24, titles[j], 17) if titles[j] else '')
        n = len(L); per = 3 if n > 4 else 2; R = -(-n // per) or 1; ht = bh - (32 if titles[j] else 10) - (20 if foot else 0)
        for i, t in enumerate(L):
            t = t if isinstance(t, tuple) else (t, 1, 0); m = min(per, n - i // per * per); X, Y = x + 52 + (i % per - (m - 1) / 2) * (32 if per == 3 else 46), y0 + (30 if titles[j] else 9) + ht * (i // per + .5) / R; z = zm * (1 if t[1] else .5)
            f = '#333' if t[2] else ((LB if j == 0 else LO) if col is True else col[k] if isinstance(col, dict) and k in col else '#fff')
            o += ic(t[0], round(X, 1), round(Y - (7 if letters else 0), 1), z, f) + (tx(round(X, 1), round(Y - 7 + zm / 2 + 17, 1), LET[k], 16, RE if isinstance(col, dict) and k in col else '#111') if letters else ''); k += 1
        if foot: o += tx(x + 52, y0 + bh - 2, foot[j], 19, RE)
    return svg(h, o)
def adds(a, b): return [dict(k='partwhole', whole='?', parts=[a, b]), dict(k='tenframe', count=a, count2=b), dict(k='numberline', min=0, max=10)][:2]
def scount(ka, a, kb, b, r, done=0, draws=False):
    """2 kinds in a mess: count each kind, find the total"""
    L = [ka] * a + [kb] * b; r.shuffle(L); A, B = pls(ka), pls(kb); sp = spots(a + b, r); n = a + b; col = {i: LB if x == ka else LO for i, x in enumerate(L)}; num = {}; c = {ka: 0, kb: 0}
    for i, x in enumerate(L): c[x] += 1; num[i] = c[x]
    p1, p2 = things(L, sp), things(L, sp, col=col, num=num); q = f'Count the {A}. Count the {B}. How many in all?'
    if draws:
        in_ = lambda s: s.split('>', 1)[1].rsplit('</svg>', 1)[0]; q = f'Draw 1 dot for each thing in its group. How many in all?'
        f = lambda c: svg(204, in_(p2 if c else p1) + in_(gbox([['dot'] * a, ['dot'] * b] if c else [[], []], (cap(A), cap(B)), col=c, y0=130, bh=68, h=204))); p1, p2 = f(0), f(1)
    return mk(q, [f'Group 1: [[{a}]] {pl(a, ka).split(" ", 1)[1]}', f'Group 2: [[{b}]] {pl(b, kb).split(" ", 1)[1]}', f'In all: [[{n}]]'], f'{pl(a, ka)} and {pl(b, kb)}. {n} in all', adds(a, b), (f'I count the {A}. Then I count the {B}.', f'{a} and {b} make [{n}].'), ([f'Sort them into 2 groups.', 'Count each group.', f'Count all: {n}.'], [f'Put a check on the {A}.', f'Circle the {B}.', 'Count each group. Count all.']), (p1, p2), things(L, sp, col={i: LB for i, x in enumerate(L) if x == ka}) if done else p1, p2, str(n), sum_=(f'{a} + {b} = ?', str(n), f'{n} in all.'), done=done)
def total(ka, a, kb, b, done=0, draws=False):
    A, B = pls(ka), pls(kb); n = a + b; G = [[ka] * a, [kb] * b]; T = (cap(A), cap(B)); p1, p2 = gbox(G if not draws else [[], []], T), gbox(G, T, col=True, foot=(a, b))
    q = f'Draw {a} {A} and {b} {B}. How many in all?' if draws else f'Count each group. How many in all?'
    return mk(q, [f'Group 1: [[{a}]] {pl(a, ka).split(" ", 1)[1]}' if not draws else f'Draw [[{a}]] {A}.', f'Group 2: [[{b}]] {pl(b, kb).split(" ", 1)[1]}' if not draws else f'Draw [[{b}]] {B}.', f'In all: [[{n}]]'], f'{pl(a, ka)} and {pl(b, kb)}. {n} in all', adds(a, b), ('I count each group. / Then I count all.', f'{a} and {b} make [{n}].'), ([f'Put out {a} counters.', f'Put out {b} more.', f'Count all: {n}.'], [f'Draw {a} dots.', f'Draw {b} more dots.', f'Count all: {n}.']), (p1, p2), gbox(G, T, foot=(a, ''), col={i: LB for i in range(a)}) if done else p1, p2, str(n), sum_=(f'{a} + {b} = ?', str(n), f'{n} in all.'), done=done)
def smore(ka, a, kb, b, r, done=0):
    L = [ka] * a + [kb] * b; r.shuffle(L); A, B = pls(ka), pls(kb); sp = spots(a + b, r); j = 0 if a > b else 1; W = (A, B)[j]; hi, lo = max(a, b), min(a, b); num = {}; c = {ka: 0, kb: 0}
    for i, x in enumerate(L): c[x] += 1; num[i] = c[x]
    p1, p2 = things(L, sp), things(L, sp, col={i: YE if x == (ka, kb)[j] else '#fff' for i, x in enumerate(L)}, num=num)
    t = [boxtool([(f'{n} dots', 0 if i == j else 1, f'{n} {w}', w) for i, (n, w) in enumerate(((a, A), (b, B)))], ['more', 'fewer'], 'Count [each group].', f'There are more [{W}].', f'{hi} is more than {lo}.', f'<b>{hi}</b> is more than {lo}.', ('More:', W)), dict(k='matchline', a=a, b=b, kind_a=ka, kind_b=kb)]
    return mk(f'Count each kind. Are there more {A} or more {B}?', [f'Group 1: [[{a}]] {A}', f'Group 2: [[{b}]] {B}', f'Compare: more [[w|{W}]]'], f'more {W}. {hi} is more than {lo}.', t, ('I count each kind. / I look for the bigger number.', f'There are more [{W}].'), ([f'Sort them into 2 rows.', 'Count each row.', 'Which row has more?'], ['Put a check on each one.', 'Write the 2 numbers.', 'Circle the bigger number.']), (p1, p2), things(L, sp, col={i: LB for i, x in enumerate(L) if x == ka}) if done else p1, p2, W, sum_=(f'{pl(a, ka)}. {pl(b, kb)}. Which has more?', W), done=done)
def onemore(ka, a, kb, d, done=0):
    A, B = pls(ka), pls(kb); n = a + d; w = 'more' if d > 0 else 'fewer'; T = (cap(A), cap(B)); p1, p2 = gbox([[ka] * a, []], T), gbox([[ka] * a, [kb] * n], T, col=True, foot=(a, n))
    t = [boxtool([(f'{m} dots', (0 if d > 0 else 1) if i else (1 if d > 0 else 0), f'{m} {x}', x) for i, (m, x) in enumerate(((a, A), (n, B)))], ['more', 'fewer'], 'Count [each group].', f'There are {w} {B}: [{n}].', f'{n} is {w if d > 0 else "less"} than {a}.' if d > 0 else f'{n} is less than {a}.', f'<b>{n}</b> {B}.', (f'{cap(B)}:', str(n))), dict(k='tenframe', count=n), dict(k='counters', n=n)][:2 if d > 0 else 1]
    return mk(f'Draw {B}. Make {w} {B} than {A}.', [f'{cap(A)}: [[{a}]]', f'Think of a number that is {"more" if d > 0 else "less"} than [[{a}]].', f'Draw. Count: [[{n}]] {B}'], f'Any number {"more" if d > 0 else "less"} than {a}. {n} {B} is one way.', t, (f'There are {a} {A}. / I draw {"1 more" if d > 0 else "1 less"}.', f'I draw [{n}] {B}.'), ([f'Put out {a} counters.', f'Make a new group with {w}.', 'Count both groups.'], [f'Draw {a} dots.', f'Draw a group with {w}.', 'Write the 2 numbers.']), (p1, p2), p1, p2, str(n), sum_=(f'Draw {n} counters.', str(n)), done=done)

# ---------------------------------------------------------------- sort by a rule. A thing = (name, big?, black?)
TT_ = {'size': ('Big', 'Small'), 'color': ('White', 'Black')}
def side(rule, t, ks=None): return (0 if t[1] else 1) if rule == 'size' else (1 if t[2] else 0) if rule == 'color' else ks.index(t[0])
def ttl(rule, ks): return TT_.get(rule) or tuple(cap(pls(k)) for k in ks)
def desc(t): return f'{"big" if t[1] else "small"} {"black" if t[2] else "white"} {t[0]}'
def word(rule, t): return ('big' if t[1] else 'small') if rule == 'size' else ('black' if t[2] else 'white') if rule == 'color' else t[0]
def same(rule, G): j = {'size': 1, 'color': 2, 'shape': 0, 'kind': 0}[rule]; return all(len({t[j] for t in g}) == 1 for g in G)
def shows(L): return [f'word {t}' for t in L]
def cards(L, rule, ks, col=False, h=130, letters=True):
    n = len(L); per = -(-n // 2) if n > 4 else n; o = ''; R = -(-n // per); rh = h / R
    for i, t in enumerate(L):
        m = min(per, n - i // per * per); X = 110 + (i % per - (m - 1) / 2) * (220 / per if per > 3 else 66); Y = rh * (i // per) + rh / 2 - (8 if letters else 0); z = (38 if R > 1 else 44) * (1 if t[1] else .5)
        o += (f'<rect x="{X - 26:g}" y="{Y - 24:g}" width="52" height="{48 + 18}" rx="6" fill="{LB if side(rule, t, ks) == 0 else LO}"/>' if col is True or col is not False and col == side(rule, t, ks) else '') + ic(t[0], round(X, 1), round(Y, 1), z, '#333' if t[2] else '#fff') + (tx(round(X, 1), round(Y + 38, 1), LET[i], 17) if letters else '')
    return svg(h, o)
def findrule(G, rule, done=0):
    """what is the rule: size, shape or color?"""
    L = G[0] + G[1]; ks = None if rule != 'shape' else [G[0][0][0], G[1][0][0]]; assert same(rule, G) and not any(same(x, G) for x in ('size', 'color', 'shape') if x != rule and len({t[{'size': 1, 'color': 2, 'shape': 0}[x]] for t in L}) > 1), G
    T = ttl(rule, ks); p1 = gbox(G, ('', '')); p2 = gbox(G, T, col=True); w = [word(rule, g[0]) for g in G]; a, b = (w if rule != 'shape' else [pls(x) for x in w]); f = f'Group 1 is {a}. Group 2 is {b}.' if rule != 'shape' else f'Group 1 has {a}. Group 2 has {b}.'
    t = [boxtool([(f'word {word(rule, x)}', 0 if i < len(G[0]) else 1, f'It is {word(rule, x)}' if rule != 'shape' else f'It is a {x[0]}', str(i + 1)) for i, x in enumerate(L)][:4] if len(L) < 5 else [(f'word {word(rule, g[0])}', j, f'All are {w[j]}' if rule != 'shape' else f'All are {pls(g[0][0])}', f'group {j + 1}') for j, g in enumerate(G)], ['group 1', 'group 2'], 'What is [the same] in each group?', f'The rule is [{rule}].', f, f'We sort by <b>{rule}</b>.', ('Rule:', rule)),
         asktool('Is this the rule?', ['word size', 'word shape', 'word color'], [['size', 'shape', 'color'].index(rule)], ['yes', 'no'], f'The rule is [{rule}].', f, f'We sort by <b>{rule}</b>.', ('Rule:', rule), names=['size', 'shape', 'color'])]
    return mk('What is the rule? Write size, shape or color.', [f'Group 1: all [[w|{a}]]', f'Group 2: all [[w|{b}]]', f'Write the rule: [[w|{rule}]]'], f'{rule}. {f}', t, ('I look at each group. / What is the same?', f'The rule is [{rule}].'), (['Point to group 1. What is the same?', 'Point to group 2. What is the same?', 'Say the rule.'], ['Write 1 word for group 1.', 'Write 1 word for group 2.', 'Write the rule.']), (p1, p2), p1, p2, rule, done=done)
def addone(G, rule, new, ks=None, done=0):
    """the rule is given: draw 1 more in each group"""
    T = ttl(rule, ks); p1 = gbox(G, T); p2 = gbox([G[0] + [new[0]], G[1] + [new[1]]], T, col={len(G[0]): YE, len(G[0]) + len(G[1]) + 1: YE}); w = [word(rule, x) for x in new]; w0 = [f'a {x} shape' if rule != 'shape' else an(x) for x in w]
    t = [boxtool([(f'word {word(rule, x)}', j, f'It is {word(rule, x)}' if rule != 'shape' else f'It is {an(x[0])}', ('A', 'B', 'C', 'D')[i]) for i, (j, x) in enumerate([(j, x) for j in (0, 1) for x in (G[j][0], new[j])])], [x.lower() for x in T], f'The rule is [{rule}]. Look at each one.', f'I draw 1 [{w[0]}] and 1 [{w[1]}].', f'We sort by {rule}.', f'The rule is <b>{rule}</b>.', ('Rule:', rule)), asktool(f'Does it go with {T[0].lower()}?', [f'word {word(rule, x)}' for x in new], [0], [T[0].lower(), T[1].lower()], f'The rule is [{rule}].', 'Each new one fits its group.', f'We sort by <b>{rule}</b>.', ('Rule:', rule), names=w)]
    return mk(f'The rule is {rule}. Draw 1 more in each group.', [f'Group 1: draw [[w|{w0[0]}]].', f'Group 2: draw [[w|{w0[1]}]].', f'Check the rule: [[w|{rule}]]'], f'{cap(w0[0])} in group 1 and {w0[1]} in group 2. The rule is {rule}.', t, (f'I read the names: {T[0].lower()} and {T[1].lower()}.', f'I sort by [{rule}].'), (['Say the rule.', 'Find 1 more thing for each group.', 'Check the rule.'], ['Read the 2 names.', 'Draw 1 in each group.', 'Check the rule.']), (p1, p2), p1, p2, rule, done=done)
def sortby(L, rule, ks=None, done=0, draws=False):
    T = ttl(rule, ks); A = [[i for i, t in enumerate(L) if side(rule, t, ks) == j] for j in (0, 1)]; a = [', '.join(LET[i] for i in x) for x in A]; X = [[L[i] for i in x] for x in A]
    t0 = lambda e, f: [boxtool([(f'word {word(rule, x)}', side(rule, x, ks), f'It is {word(rule, x)}' if rule not in ('shape', 'kind') else f'It is {an(x[0])}', LET[i]) for i, x in enumerate(L)], [x.lower() for x in T], f'Sort by [{rule}]. Look at each one.', f, 'Each one has a group.', f'We sort by <b>{rule}</b>.', (f'{T[0]}:', e))]
    if not draws:
        p1, p2 = cards(L, rule, ks), cards(L, rule, ks, col=True); f = f'{T[0]}: [{a[0]}]. {T[1]}: [{a[1]}].'
        ask = asktool(f'Is it {word(rule, X[0][0])}?' if rule not in ('shape', 'kind') else f'Is it {an(ks[0])}?', [f'word {word(rule, x)}' for x in L], A[0], ['yes', 'no'], f, 'Each one has a group.', f'We sort by <b>{rule}</b>.', (f'{T[0]}:', a[0]), names=[LET[i] for i in range(len(L))])
        return mk(f'Sort by {rule}: {T[0].lower()} and {T[1].lower()}. Write the letters.', [f'Group 1, {T[0].lower()}: [[{a[0]}]]', f'Group 2, {T[1].lower()}: [[{a[1]}]]', f'Check: [[{len(L)}]] in all'], f'{T[0]}: {a[0]}. {T[1]}: {a[1]}.', t0(a[0], f) + [ask], (f'I look at the {rule}. / I put each one in a group.', f), (['Point to each one.', f'Say its {rule}.', 'Put it in a group.'], ['Touch each one.', f'Say its {rule}.', 'Write its letter.']), (p1, p2), cards(L, rule, ks, col=0) if done else p1, p2, a[0], done=done)
    in_ = lambda s: s.split('>', 1)[1].rsplit('</svg>', 1)[0]; g = lambda c: svg(168, in_(cards(L, rule, ks, h=56, letters=False)) + in_(gbox(X if c else [[], []], T, y0=56, bh=104, h=168, col=c or False))); n = len(L); e = f'{T[0]}: {len(X[0])}. {T[1]}: {len(X[1])}.'; f = f'{T[0]}: [{len(X[0])}]. {T[1]}: [{len(X[1])}].'
    ask = asktool(f'Is it {word(rule, X[0][0])}?' if rule not in ('shape', 'kind') else f'Is it {an(ks[0])}?', [f'word {word(rule, x)}' for x in L], A[0], ['yes', 'no'], f, 'Each one has a group.', f'We sort by <b>{rule}</b>.', (f'{T[0]}:', str(len(X[0]))), names=[str(i + 1) for i in range(n)])
    return mk(f'Sort by {rule}. Draw each shape in its group.', [f'Group {T[0]}: [[{len(X[0])}]] shapes', f'Group {T[1]}: [[{len(X[1])}]] shapes', f'Check: [[{n}]] in all.'], e, t0(str(len(X[0])), f) + [ask], (f'I look at the {rule}. / I draw each one in its group.', f), (['Take the shapes.', f'Say the {rule}.', 'Put each one in its group.'], ['Touch a shape.', 'Draw it in its group.', 'Put a check on it.']), (g(0), g(1)), g(0), g(1), f'{T[0]}: {len(X[0])}', done=done)
def wrong1(G, rule, ks=None, done=0, draws=False):
    """1 thing is in the wrong group"""
    T = ttl(rule, ks); L = G[0] + G[1]; n0 = len(G[0]); bad = [i for i, t in enumerate(L) if side(rule, t, ks) != (0 if i < n0 else 1)]; assert len(bad) == 1; b = bad[0]; home = T[side(rule, L[b], ks)]; it = f'It is {word(rule, L[b])}.' if rule not in ('shape', 'kind') else f'It is {an(L[b][0])}.'
    p1 = gbox(G, T, letters=1, h=166); p2 = gbox(G, T, letters=1, h=166, col={b: OO})
    if draws: ok = [[t for t in L if side(rule, t, ks) == j] for j in (0, 1)]; p2 = gbox(ok, T, col={(len(ok[0]) - 1 if side(rule, L[b], ks) == 0 else len(L) - 1): YE}) ; ok[side(rule, L[b], ks)].remove(L[b]); ok[side(rule, L[b], ks)].append(L[b]); p2 = gbox(ok, T, col={(len(ok[0]) - 1 if side(rule, L[b], ks) == 0 else len(L) - 1): YE})
    t = [asktool('Is it in the right group?', [f'word {word(rule, x)}' for x in L], [i for i in range(len(L)) if i != b], ['yes', 'no'], f'[{LET[b]}] is in the wrong group. {it}', f'It goes in the group {home}.', f'<b>{LET[b]}</b> is in the wrong group.', ('Wrong group:', LET[b]), names=[LET[i] for i in range(len(L))], hot=1),
         boxtool([(f'word {word(rule, x)}', side(rule, x, ks), f'It is {word(rule, x)}' if rule not in ('shape', 'kind') else f'It is {an(x[0])}', LET[i]) for i, x in enumerate(L)], [x.lower() for x in T], 'Sort them again. Look at [each one].', f'[{LET[b]}] goes in the group {home}.', 'Now each one fits.', f'<b>{LET[b]}</b> was in the wrong group.', ('Wrong group:', LET[b]))]
    q = '1 thing is in the wrong group. ' + ('Cross it out. Draw it in the right group.' if draws else 'Write its letter.')
    return mk(q, [f'Check group 1: all {T[0].lower()}? [[{"No" if b < n0 else "Yes"}]]', f'Check group 2: all {T[1].lower()}? [[{"Yes" if b < n0 else "No"}]]', f'Say why: [[{LET[b]}]] is [[w|{it[6:-1]}]]'], f'{LET[b]}. {it}' + (f' It goes in the group {home}.' if draws else ''), t, ('I check each one.', f'[{LET[b]}] is in the wrong group. / {it}'), (['Say the name of the group.', 'Point to each one. Does it fit?', 'Find the wrong one.'], ['Put a check if it fits.', 'Put an X if it does not fit.', 'Write the letter.']), (p1, p2), p1, p2, LET[b], done=done)

# ---------------------------------------------------------------- before and after
DAY = ['wake up', 'breakfast', 'school', 'play', 'dinner', 'bed']
SAY = {'wake up': 'I wake up', 'breakfast': 'I eat breakfast', 'school': 'I go to school', 'play': 'I play', 'dinner': 'I eat dinner', 'bed': 'I go to bed'}
P2 = lambda d, f='none': f'<path d="{d}" fill="{f}"/>'
EV = {'wake up': P2('M-24 18V2M24 18V8M-24 12H24V6C10 2 2 2 -6 6H-24', '#fff') + '<circle cx="-14" cy="-1" r="6.5" fill="#fff"/>' + P2('M-17 -1h1M-12 -1h1') + '<circle cx="14" cy="-14" r="6" fill="#fff"/>' + P2('M14 -24V-27M4 -14H1M24 -14H27M7 -21L5 -23M21 -21L23 -23'),
      'breakfast': P2('M-20 0H12C12 16 -20 16 -20 0Z', '#fff') + P2('M-12 0C-10 -8 2 -8 4 0', '#fff') + P2('M20 17V-2') + '<ellipse cx="20" cy="-8" rx="4.5" ry="7" fill="#fff"/>' + P2('M-9 -13C-12 -17 -6 -19 -9 -23M1 -13C-2 -17 4 -19 1 -23'),
      'school': P2('M-24 18V-2H24V18Z', '#fff') + P2('M-10 -2L0 -12L10 -2Z', '#fff') + P2('M0 -12V-25L10 -21L0 -18') + P2('M-5 18V6H5V18') + P2('M-19 4H-11V11H-19ZM11 4H19V11H11Z'),
      'play': '<circle cx="-8" cy="-14" r="6.5" fill="#fff"/>' + P2('M-8 -7V5L-15 18M-8 5L2 14M-8 -3L-19 3M-8 -3L3 -6') + '<circle cx="15" cy="12" r="7" fill="#fff"/>' + P2('M9 9C13 12 18 12 21 9'),
      'dinner': '<circle cx="0" cy="0" r="15" fill="#fff"/><circle cx="0" cy="0" r="9" fill="#fff"/>' + P2('M-24 16V-2M-27 -14V-6C-27 -2 -21 -2 -21 -6V-14M-24 -14V-4M24 16V-14C19 -10 19 -2 24 0'),
      'bed': P2('M-24 18V2M24 18V8M-24 12H24V6C10 2 2 2 -6 6H-24', '#fff') + '<circle cx="-14" cy="-1" r="6.5" fill="#fff"/>' + P2('M-17 -2C-16 0 -15 0 -14.500 -2M-13 -2C-12 0 -11 0 -10.500 -2') + P2('M17 -26C8 -24 8 -10 18 -9C10 -5 2 -13 6 -21C8 -25 12 -27 17 -26Z', '#fff')}
def ev(k, x, y, w=66, h=72, fill='#fff', lab=True, top='', ink='#222'):
    """a card with 1 thing we do"""
    s = min(w / 60, (h - (20 if lab else 4)) / 50); o = f'<rect x="{x - w / 2:g}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{ink}" stroke-width="1.8"/>'
    if k: o += f'<g transform="translate({x:g} {y + (h - (18 if lab else 0)) / 2 + 2:g}) scale({s:.2f})" stroke="#111" stroke-width="{2 / s:.2f}" stroke-linejoin="round" stroke-linecap="round" fill="none">{EV[k]}</g>' + (tx(x, y + h - 6, k, 14 if w > 75 or len(k) < 8 else 13.2, w=700 if w > 75 else 600) if lab else '')
    return o + (tx(x, y - 5, top, 17) if top else '')
def row3(E, nums=None, blank=True, hot=None, c=None, mode=1):
    """3 cards; under them a box for the number"""
    o = ''
    for i, k in enumerate(E):
        x = 37 + 73 * i; o += ev(k, x, 6, 71, 76, fill=(c or {}).get(i, '#fff'))
        if mode: o += f'<rect x="{x - 14}" y="90" width="28" height="30" fill="#fff" stroke="#222" stroke-width="1.8"/>' + (tx(x, 113, nums[i], 22, RE) if nums else '')
        else: o += tx(x, 106, ('first', 'next', 'last')[i], 18)
    return svg(128, o)
def seq(E3, slots=('First', 'Next', 'Last')): o = sorted(range(len(E3)), key=lambda i: DAY.index(E3[i])); return dict(k='sequencecards', cards=[SAY[e] for e in E3], slots=list(slots), order=o)
def order(E, done=0):
    rk = sorted(E, key=DAY.index); nums = [rk.index(e) + 1 for e in E]; p1, p2 = row3(E), row3(E, nums, c={i: (LB, LO, HH)[n - 1] for i, n in enumerate(nums)}); W = ', '.join(f'{e} {i + 1}' for i, e in enumerate(rk)); a = ', '.join(map(str, nums))
    t = [boxtool([(f'word {e}', i, ('It is first', 'It is next', 'It is last')[i], e) for i, e in enumerate(rk)], ['1', '2', '3'], 'What do I do [first]?', f'{cap(rk[0])} is 1. {cap(rk[1])} is 2. [{cap(rk[2])}] is [3].', 'We go from morning to night.', f'First, {SAY[rk[0]]}. Last, {SAY[rk[2]]}.', ('Order:', f'{rk[0]}, {rk[1]}, {rk[2]}'))]
    return mk('What is first, next and last? Write 1, 2, 3.', [f'First: [[w|{rk[0]}]]', f'Next: [[w|{rk[1]}]]', f'Last: [[w|{rk[2]}]]'], W, t, ('I think of my day. / What do I do first?', f'{cap(rk[0])} is first. [{cap(rk[2])}] is last.'), (['Cut out the 3 pictures.', 'Put them in a row.', 'Say: first, next, last.'], ['Find what is first. Write 1.', 'Find what is next. Write 2.', 'Find what is last. Write 3.']), (p1, p2), row3(E, [1 if n == 1 else '' for n in nums], c={nums.index(1): LB}) if done else p1, p2, rk[2], done=done)
def gap(E, i, done=0):
    """3 cards in order, 1 is empty: draw it"""
    w = ('first', 'next', 'last')[i]; p1 = row3([None if j == i else e for j, e in enumerate(E)], mode=0); p2 = row3(E, mode=0, c={i: YE}); q = {0: 'What do you do first? Draw it.', 1: 'What do you do next? Draw it.', 2: 'What do you do last? Draw it.'}[i]
    t = [boxtool([(f'word {e}', j, ('It is first', 'It is next', 'It is last')[j], e) for j, e in enumerate(E)], ['first', 'next', 'last'], 'Look at the pictures. Which one is [empty]?', f'I can draw: [{SAY[E[i]]}].', 'It fits in the order of the day.', 'This is one way.', (f'{cap(w)}:', SAY[E[i]]))]
    o = [e for j, e in enumerate(E) if j != i]; m = {0: f'It is before [[w|{E[1]}]].', 1: f'It is after [[w|{E[0]}]].', 2: f'It is after [[w|{E[1]}]].'}[i]
    return mk(q, [f'I see [[w|{o[0]}]] and [[w|{o[1]}]].', m, f'I can draw: [[w|{SAY[E[i]]}]]'], f'Anything that fits. One way: {SAY[E[i]]}.', t, ('I look at the other pictures.', f'One way: [{SAY[E[i]]}].'), (['Say the 2 things you see.', f'Think: what do I do {w}?', 'Act it out.'], ['Say the 2 things you see.', f'Think: what do I do {w}?', 'Draw it.']), (p1, p2), p1, p2, SAY[E[i]], done=done)
def two(A, B, hot=None, mid=None): return svg(112, ev(A, 56, 26, 100, 82, top='A', fill=YE if hot == 0 else '#fff') + ev(B, 164, 26, 100, 82, top='B', fill=YE if hot == 1 else '#fff'))
def line3(L, z=None, col=None, note=''):
    """the day in order: small cards on a line"""
    n = len(L); w = 210 / n - 4; o = f'<path d="M8 104H212M205 99L212 104L205 109" stroke="#222" stroke-width="2" fill="none"/>'
    for i, k in enumerate(L): o += ev(k, 110 + (i - (n - 1) / 2) * (w + 4), 20, w, 74, fill=(col or {}).get(i, '#fff'))
    return svg(116, o)
def pick2(A, B, ref, w, done=0):
    """what do I do before (after) ref: A or B?"""
    f = (lambda e: DAY.index(e) < DAY.index(ref)) if w == 'before' else (lambda e: DAY.index(e) > DAY.index(ref)); hit = [f(A), f(B)]; assert sum(hit) == 1; j = hit.index(True); L = 'AB'[j]; X = (A, B)[j]; O_ = sorted([A, B, ref], key=DAY.index); R = {'wake up': 'I wake up', 'bed': 'I go to bed', 'school': 'school', 'breakfast': 'breakfast', 'dinner': 'dinner', 'play': 'I play'}[ref]
    p1, p2 = two(A, B), line3(O_, col={O_.index(X): YE, O_.index(ref): LB}); g = lambda e: SAY[e]
    t = [asktool(f'Is it {w} {R}?', [f'word {A}', f'word {B}'], [j], ['yes', 'no'], f'[{L}]: {SAY[X]} {w} {R}.', 'We go from morning to night.', f'{SAY[X]} <b>{w}</b> {R}.', (f'{cap(w)}:', L), names=['A', 'B']), boxtool([(f'word {e}', 0 if f(e) else 1, f'It is {w if f(e) else ("after" if w == "before" else "before")} {R}', 'AB'[i]) for i, e in enumerate((A, B))], [w, 'after' if w == 'before' else 'before'], f'Think of [{R}]. Look at each card.', f'[{L}] is {w} {R}.', 'We go from morning to night.', f'{SAY[X]} <b>{w}</b> {R}.', (f'{cap(w)}:', L))]
    return mk(f'Which comes {w} {R}? Write A or B.', [f'Look: [[w|{A}]] or [[w|{B}]]', f'Think: [[w|{X}]] is {w} {R}', f'Write: [[{L}]]'], f'{L}. {SAY[X]} {w} {R}.', t, (f'I think of my day. / {cap(w)} means {"earlier" if w == "before" else "later"}.', f'[{L}]: {SAY[X]} {w} {R}.'), (['Put the pictures in order.', f'Point to {ref}.', f'Look {w} it.'], [f'Say the 2 things.', f'Think: {w} {R}.', 'Write A or B.']), (p1, p2), p1, p2, L, done=done)
def drawone(ref, w, X, done=0):
    R = {'wake up': 'you wake up', 'bed': 'you go to bed', 'school': 'school', 'breakfast': 'breakfast', 'dinner': 'dinner'}[ref]; f = w == 'before'; e = (None, ref) if f else (ref, None); q = f'Draw 1 thing you do {w} {R}.'
    pc = lambda c: svg(112, ev(e[0] or (X if c else None), 56, 26, 100, 82, top='before', fill=YE if c and not e[0] else '#fff') + ev(e[1] or (X if c else None), 164, 26, 100, 82, top='after', fill=YE if c and not e[1] else '#fff')) if False else svg(112, ev(e[0] or (X if c else None), 56, 26, 100, 82, top='first', fill=YE if c and not e[0] else '#fff') + ev(e[1] or (X if c else None), 164, 26, 100, 82, top='next', fill=YE if c and not e[1] else '#fff')); p1, p2 = pc(0), pc(1); R2 = R.replace('you', 'I'); sx = SAY[X]
    no = 'bed' if f else 'wake up'; no = no if no != ref else 'dinner'
    t = [asktool(f'Is it {w} {R2}?', [f'word {X}', f'word {no}'], [0], ['yes', 'no'], f'One way: [{sx}] {w} {R2}.', 'We go from morning to night.', f'{sx} <b>{w}</b> {R2}.', (f'{cap(w)}:', sx), names=[X, no])]
    return mk(q, [f'I see [[w|{ref}]].', f'{cap(w)} means [[w|{"earlier" if f else "later"}]].', f'I can draw: [[w|{sx}]]'], f'Anything you do {w} {R}. One way: {sx}.', t, (f'I think of my day. / What is {w} {R2}?', f'One way: [{sx}].'), (['Act out your day.', f'Stop at {ref}.', f'Say what is {w} it.'], ['Think of your day.', f'Find {ref}.', f'Draw 1 thing {w} it.']), (p1, p2), p1, p2, sx, done=done)

# ---------------------------------------------------------------- the charts
def chSort(ka, a, kb, b, r):
    L = [ka] * a + [kb] * b; r.shuffle(L); sp = spots(a + b, r); A, B = pls(ka), pls(kb); f = lambda k, c: things(L, sp, col={i: c for i, x in enumerate(L) if x == k}); return chart('Sort and count', f'Count the {A} and the {B}.', [('Group 1', f'Count the {A}: {{b:{a}}}.', f(ka, LB)), ('Group 2', f'Count the {B}: {{o:{b}}}.', f(kb, LO)), ('In all', f'{{b:{a}}} and {{o:{b}}} make {{y:{a + b}}}.', big(f'{a} + {b} = {a + b}', 130, 36))], 'Count each thing <b>1 time</b>. Put a check on it.', f'“{a} {A} and {b} {B}. {a + b} in all.”')
def chTot(ka, a, kb, b): G = [[ka] * a, [kb] * b]; T = (cap(pls(ka)), cap(pls(kb))); return chart('Find the total', 'How many in all?', [('Group 1', f'Count: {{b:{a}}} {pls(ka)}.', gbox(G, T, foot=(a, ''), col={i: LB for i in range(a)})), ('Group 2', f'Count: {{o:{b}}} {pls(kb)}.', gbox(G, T, foot=('', b), col={a + i: LO for i in range(b)})), ('In all', f'{{b:{a}}} and {{o:{b}}} make {{y:{a + b}}}.', big(f'{a} + {b} = {a + b}', 130, 36))], 'The total is <b>all</b> the things, not only 1 group.', f'“{a} and {b} make {a + b}.”')
def chMore(ka, a, kb, b, r):
    L = [ka] * a + [kb] * b; r.shuffle(L); sp = spots(a + b, r); A, B = pls(ka), pls(kb); W = A if a > b else B; f = lambda k, c: things(L, sp, col={i: c for i, x in enumerate(L) if x == k}); return chart('Which group has more?', f'More {A} or more {B}?', [('Group 1', f'Count the {A}: {{b:{a}}}.', f(ka, LB)), ('Group 2', f'Count the {B}: {{o:{b}}}.', f(kb, LO)), ('Compare', f'{max(a, b)} is more than {min(a, b)}. There are more {{y:{W}}}.', big(W, 130, 34))], 'Big things can be <b>fewer</b>. Count them.', f'“{max(a, b)} is more than {min(a, b)}. There are more {W}.”')
def chRule(G, rule): ks = [G[0][0][0], G[1][0][0]]; T = ttl(rule, ks); return chart('Find the rule', 'What is the rule?', [('Group 1', f'They are all {{b:{T[0].lower()}}}.', gbox(G, ('', ''), col={i: LB for i in range(len(G[0]))})), ('Group 2', f'They are all {{o:{T[1].lower()}}}.', gbox(G, ('', ''), col={len(G[0]) + i: LO for i in range(len(G[1]))})), ('Write the rule', f'{{b:{T[0]}}} and {{o:{T[1].lower()}}}. The rule is {{y:{rule}}}.', gbox(G, T, col=True))], 'The rule must fit <b>all</b> the things.', f'“I sort by {rule}.”')
def chBy(L, rule, ks): T = ttl(rule, ks); X = [[i for i, t in enumerate(L) if side(rule, t, ks) == j] for j in (0, 1)]; a = [ands([LET[i] for i in x]) for x in X]; return chart('Sort by a rule', f'Sort by {rule}.', [('Group 1', f'Look at the {rule}. {{b:{a[0]}}} are {T[0].lower()}.', cards(L, rule, ks, col=0)), ('Group 2', f'{{o:{a[1]}}} are {T[1].lower()}.', cards(L, rule, ks, col=1)), ('Check', f'{len(L)} in all. Each one has a group. {{g:✓}}', gbox([[L[i] for i in x] for x in X], T))], f'Look only at the {rule}. Do <b>not</b> look at the shape.' if rule != 'shape' else 'Look only at the shape. Do <b>not</b> look at the size.', f'“{T[0]} here. {T[1]} there.”')
def chWr(G, rule, ks=None):
    T = ttl(rule, ks); L = G[0] + G[1]; n0 = len(G[0]); b = [i for i, t in enumerate(L) if side(rule, t, ks) != (0 if i < n0 else 1)][0]; ok = 1 if b < n0 else 0; w = word(rule, L[b]); R = lambda j: range(n0) if j == 0 else range(n0, len(L)); w = an(w) if rule in ('shape', 'kind') else w
    return chart('Find the mistake', '1 thing is in the wrong group.', [*((f'Check group {j + 1}', f'All {T[j].lower()}? ' + ('{g:Yes}.' if j == ok else f'{{r:No}}. {{r:{LET[b]}}} does not fit.'), gbox(G, T, letters=1, h=160, col={i: HH for i in R(j)} if j == ok else {b: OO})) for j in (0, 1)), ('Say why', f'{LET[b]} is {{o:{w}}}. It goes in the group {{y:{T[ok]}}}.', big(cap(w), 130, 34))], 'Check <b>each</b> one, not only the first one.', f'“{LET[b]} is in the wrong group. It is {w}.”')
def chOrd(E): rk = sorted(E, key=DAY.index); f = lambda m: row3(E, [(rk.index(e) + 1 if rk.index(e) < m else '') for e in E], c={i: (LB, LO, HH)[rk.index(e)] for i, e in enumerate(E) if rk.index(e) < m}); return chart('Put in order', 'What do I do first?', [('First', f'{cap(SAY[rk[0]])} {{b:first}}. Write 1.', f(1)), ('Next', f'{cap(SAY[rk[1]])} {{o:next}}. Write 2.', f(2)), ('Last', f'{cap(SAY[rk[2]])} {{g:last}}. Write 3.', f(3))], 'The first picture is <b>not</b> always number 1.', f'“First, {SAY[rk[0]]}. Next, {SAY[rk[1]]}. Last, {SAY[rk[2]]}.”')
def chBA(L, ref, w):
    i = L.index(ref); X = L[i - 1] if w == 'before' else L[i + 1]; R = {'school': 'school', 'dinner': 'dinner', 'breakfast': 'breakfast'}[ref]; k = L.index(X); C = [e for e in L if e != ref]; ab = 'AB'[C.index(X)]; return chart(cap(w), f'Which comes {w} {R}?', [('Look', f'A is {C[0]}. B is {C[1]}.', two(*C)), ('Think', f'Think of your day. {SAY[X]} {{y:{w}}} {{b:{R}}}.', line3(L, col={i: LB, k: YE})), ('Write', f'{cap(X)} is {{y:{ab}}}. Write {ab}.', two(*C, hot=C.index(X)))], f'<b>{cap(w)}</b> means {"earlier" if w == "before" else "later"}. Do not mix up before and after.', f'“{SAY[X]} {w} {R}.”')

def lessons():
    O = {}; B, b, K, k_ = (lambda n: (n, 1, 0)), (lambda n: (n, 0, 0)), (lambda n: (n, 1, 1)), (lambda n: (n, 0, 1))
    s = 'k-sort-into-categories-count-each-group-and-find-the-total'; r = random.Random(s)
    O[s] = lesson(s, [
        ty('Sort and count', chSort('apple', 3, 'leaf', 2, r), [scount('car', 2, 'ball', 2, r, 1), scount('star', 4, 'cup', 2, r)], [scount('fish', 3, 'flower', 5, r), scount('bear', 5, 'cat', 4, r), scount('ball', 4, 'star', 3, r, draws=True), scount('apple', 2, 'cookie', 6, r, draws=True)]),
        ty('Find the total', chTot('star', 4, 'ball', 3), [total('leaf', 2, 'apple', 3, 1), total('cup', 5, 'spoon', 1)], [total('cookie', 6, 'bear', 3), total('car', 4, 'fish', 6), total('circle', 4, 'square', 4, draws=True), total('circle', 2, 'square', 5, draws=True)]),
        ty('Which group has more?', chMore('cup', 3, 'star', 5, r), [smore('cat', 4, 'ball', 2, r, 1), smore('car', 3, 'apple', 4, r)], [smore('flower', 6, 'leaf', 4, r), smore('fish', 4, 'cookie', 5, r), onemore('star', 3, 'ball', 1), onemore('circle', 5, 'square', -1)])],
        [scount('cup', 3, 'hat', 4, r), total('square', 6, 'circle', 2, draws=True)])
    s = 'k-sort-objects'
    O[s] = lesson(s, [
        ty('Find the rule', chRule([[B('circle'), B('star'), B('square')], [b('star'), b('circle'), b('circle')]], 'size'), [findrule([[B('star'), b('star')], [b('square'), B('square')]], 'shape', 1), findrule([[B('car'), b('ball')], [K('ball'), k_('car')]], 'color')], [findrule([[B('ball'), B('cup'), B('apple')], [b('apple'), b('cup'), b('ball')]], 'size'), findrule([[B('circle'), b('circle'), K('circle')], [k_('star'), b('star'), B('star')]], 'shape'), addone([[B('star'), B('circle')], [b('circle'), b('star')]], 'size', (B('square'), b('square'))), addone([[B('circle'), b('circle')], [b('square'), B('square')]], 'shape', (B('circle'), b('square')), ['circle', 'square'])]),
        ty('Sort by a rule', chBy([B('star'), b('circle'), B('circle'), b('star')], 'size', None), [sortby([B('circle'), K('circle'), k_('star'), b('star')], 'color', None, 1), sortby([b('car'), B('apple'), b('apple'), B('car')], 'size')], [sortby([B('star'), b('square'), b('star'), B('square'), K('star'), k_('square')], 'shape', ['star', 'square']), sortby([b('cup'), K('ball'), B('ball'), k_('cup'), b('ball'), K('cup')], 'color'), sortby([B('circle'), b('square'), b('circle'), B('square')], 'size', draws=True), sortby([b('square'), B('circle'), B('square'), b('circle'), B('circle')], 'shape', ['circle', 'square'], draws=True)]),
        ty('Find the mistake', chWr([[B('apple'), b('leaf'), B('leaf')], [b('apple'), b('leaf')]], 'size'), [wrong1([[B('ball'), B('ball'), B('car')], [B('car'), B('car')]], 'shape', ['ball', 'car'], 1), wrong1([[B('star'), B('circle')], [K('star'), B('star'), K('circle')]], 'color')], [wrong1([[B('cup'), B('spoon')], [b('cup'), B('cup'), b('spoon')]], 'size'), wrong1([[B('fish'), b('fish'), B('leaf')], [b('leaf'), B('leaf'), K('leaf')]], 'shape', ['fish', 'leaf']), wrong1([[B('circle'), b('square'), B('square')], [b('circle'), b('square')]], 'size', draws=True), wrong1([[B('circle'), b('circle')], [B('square'), B('circle'), b('square')]], 'shape', ['circle', 'square'], draws=True)])],
        [findrule([[B('fish'), b('star')], [K('star'), k_('fish')]], 'color'), sortby([B('star'), b('star'), b('circle'), B('circle'), b('circle')], 'size', draws=True)])
    s = 'k-before-and-after'
    O[s] = lesson(s, [
        ty('Put in order', chOrd(['school', 'wake up', 'bed']), [order(['wake up', 'breakfast', 'bed'], 1), order(['school', 'dinner', 'breakfast'])], [order(['bed', 'play', 'wake up']), order(['dinner', 'wake up', 'school']), gap(['wake up', 'breakfast', 'school'], 2), gap(['wake up', 'school', 'bed'], 0)]),
        ty('Before', chBA(['breakfast', 'school', 'bed'], 'school', 'before'), [pick2('dinner', 'wake up', 'school', 'before', 1), pick2('breakfast', 'bed', 'dinner', 'before')], [pick2('wake up', 'school', 'breakfast', 'before'), pick2('bed', 'school', 'dinner', 'before'), drawone('school', 'before', 'breakfast'), drawone('bed', 'before', 'dinner')]),
        ty('After', chBA(['wake up', 'school', 'dinner'], 'school', 'after'), [pick2('breakfast', 'bed', 'school', 'after', 1), pick2('wake up', 'school', 'breakfast', 'after')], [pick2('dinner', 'breakfast', 'school', 'after'), pick2('school', 'bed', 'dinner', 'after'), drawone('school', 'after', 'play'), drawone('wake up', 'after', 'breakfast')])],
        [order(['breakfast', 'bed', 'school']), pick2('wake up', 'dinner', 'breakfast', 'before')])
    return O

# ---------------------------------------------------------------- the skill pages (skill.py): new problems for each type
def skill_more():
    B, b, K, k_ = (lambda n: (n, 1, 0)), (lambda n: (n, 0, 0)), (lambda n: (n, 1, 1)), (lambda n: (n, 0, 1))
    return {
        'k-sort-into-categories-count-each-group-and-find-the-total': [[], [total('ball', 5, 'car', 2), total('apple', 4, 'cup', 4), total('flower', 3, 'leaf', 6), total('fish', 5, 'star', 5), total('circle', 3, 'square', 3, draws=True), total('circle', 5, 'square', 4, draws=True)], []],
        'k-sort-objects': [[findrule([[B('leaf'), B('fish')], [b('fish'), b('leaf')]], 'size'), findrule([[B('cup'), K('cup')], [b('apple'), B('apple')]], 'shape'), findrule([[b('star'), B('circle')], [K('circle'), k_('star')]], 'color'), findrule([[B('car'), B('star'), B('cup')], [b('star'), b('cup'), b('car')]], 'size')],
                           [sortby([B('ball'), b('car'), B('car'), b('ball')], 'size'), sortby([K('star'), B('circle'), b('star'), k_('circle')], 'color'), sortby([B('cup'), b('leaf'), b('cup'), B('leaf')], 'shape', ['cup', 'leaf']), sortby([b('circle'), B('star'), B('circle'), b('star')], 'size', draws=True)],
                           [wrong1([[B('leaf'), B('cup'), b('leaf')], [b('cup'), b('leaf')]], 'size'), wrong1([[B('apple'), b('apple')], [b('ball'), B('apple'), B('ball')]], 'shape', ['apple', 'ball']), wrong1([[B('fish'), K('star'), b('star')], [k_('fish'), K('star')]], 'color'), wrong1([[B('square'), B('circle')], [b('circle'), B('circle'), b('square')]], 'size', draws=True)]],
        'k-before-and-after': [[order(['breakfast', 'school', 'wake up']), order(['bed', 'dinner', 'play']), order(['play', 'bed', 'breakfast']), order(['wake up', 'play', 'dinner']), gap(['breakfast', 'school', 'bed'], 1), gap(['wake up', 'breakfast', 'dinner'], 0)],
                               [pick2('school', 'bed', 'play', 'before'), pick2('dinner', 'wake up', 'breakfast', 'before'), pick2('play', 'bed', 'dinner', 'before'), pick2('bed', 'breakfast', 'school', 'before'), drawone('dinner', 'before', 'play'), drawone('breakfast', 'before', 'wake up')],
                               [pick2('bed', 'breakfast', 'dinner', 'after'), pick2('wake up', 'play', 'school', 'after'), pick2('breakfast', 'dinner', 'play', 'after'), pick2('dinner', 'wake up', 'breakfast', 'after'), drawone('dinner', 'after', 'bed'), drawone('breakfast', 'after', 'school')]]}
