"""Mastery Practice for Pre-K: balance with cubes, what is a set, small rods and a long rod. See pn_kit.py."""
from pn_kit import *
from qf_count import balance
from qf_base import rect_

inner = lambda s: s.split('>', 1)[1].rsplit('</svg>', 1)[0]
# ------------------------------------------------------------------ balance
def bal(k, n, c=0, num_=0): return inner(balance(k, n, 0, bool(c)))
def cubesOn(k, n, nums, done=0):
    f = lambda c: svg(190, bal(k, n, c) + choose(nums, n if c else None, 168)); a, b = f(0), f(1)
    return mk('Count the cubes. Circle the number.', [f'Count: [[{cn(n)}]]', f'Circle [[{n}]].'], str(n), [dict(k='counters', n=n), dict(k='tenframe', count=n), dict(k='fingers', n=n)], ('The scale is level. / I count the cubes.', f'The {k} balances with [{n}] cubes.'), CV(n, 'cubes'), (a, b), a, b, str(n), done=done)
def cubesDraw(k, n, done=0):
    f = lambda c: svg(146, bal(k, n if c else None, c)); a, b = f(0), f(1)
    return mk(f'Draw {pl(n, "cube")} to balance the {k}.', [f'Count: [[{cn(n)}]]', f'Stop at [[{n}]].'], pl(n, 'cube'), [dict(k='counters', n=n), dict(k='tenframe', count=n)], (f'I draw {n} cubes. Then I stop.', f'The {k} balances with [{n}] cubes.'), CV(n, 'cubes'), (a, b), a, b, str(n), done=done)
def chBal(k, n, nums): S_ = lambda c: svg(146, bal(k, n, c)); return chart('Count the cubes', f'How many cubes balance the {k}?', [('Look', 'The 2 sides are {b:level}.', S_(0)), ('Count', f'{{r:{cn(n)}}}', S_(1)), ('Circle', f'{{y:{n}}} cubes.', svg(146, choose(nums, n, 73)))], 'Count only when the scale is <b>level</b>.', f'“The {k} balances with {n} cubes.”')
def scales(L, hit=None, H=172):
    """L = [(thing, cubes, tilt)] under each other"""
    n = len(L); h = (H - 8 * (n - 1)) / n; o = ''
    for i, (k, c, t) in enumerate(L):
        y = 2 + i * (h + 8); on = i == hit; s = (h - 6) / 110; o += f'<rect x="4" y="{y:g}" width="212" height="{h:g}" rx="10" fill="{YE if on else "#fff"}" stroke="{GR if on else "#222"}" stroke-width="{3.6 if on else 1.8}"/><g transform="translate({110 - 110 * s:.1f} {y + 3 - 34 * s:.1f}) scale({s:.3f})">{inner(balance(k, c, t))}</g>'
    return svg(H + 4, o)
def level(L, done=0):
    j = [t for _, _, t in L].index(0); w = ['top', 'bottom']; sh = f'the {w[j]} scale'; a, b = scales(L), scales(L, j)
    return mk('Circle the scale that is balanced.', ['Look for a [[level]] scale.', f'Circle [[{sh}]].'], sh, yes_('Is it level?', [(f'word {w[i]}', f'the {w[i]} scale') for i in (0, 1)], [j], f'I circle [{sh}].', sh, 'Balanced means level.'), ('Balanced means level.', f'I circle [{sh}].'), (['Hold out your 2 arms.', 'Make them level.', 'Find the level scale.'], ['Look at each scale.', 'Is it level?', 'Circle it.']), (a, b), a, b, sh, done=done)
def heavy(A, B, tilt, want='heavier', done=0):
    j = (0 if tilt < 0 else 1) if want == 'heavier' else (1 if tilt < 0 else 0); w = (A, B)[j]; dn = 'down' if want == 'heavier' else 'up'; x = 110 - 62 if j == 0 else 172
    f = lambda c: svg(150, inner(balance(A, B, tilt, False)) + (f'<ellipse cx="{x}" cy="{(48 - 62 * math.sin(tilt * .16) * (1 if j == 0 else -1)) + 42:.1f}" rx="37" ry="30" fill="none" stroke="{GR}" stroke-width="4"/>' if c else '')); a, b = f(0), f(1)
    return mk(f'Circle the {want} thing.', [f'The {want} side goes [[{dn}]].', f'Circle the [[{w}]].'], f'the {w}', yes_(f'Is it {want}?', [(f'word {k}', f'the {k}') for k in (A, B)], [j], f'The [{w}] is {want}.', w, f'The {want} side goes {dn}.'), (f'The {want} side goes {dn}.', f'The [{w}] is {want}.'), (['Hold 1 thing in each hand.', f'Which hand goes {dn}?', 'Say its name.'], ['Look at the scale.', f'Find the side that is {dn}.', 'Circle it.']), (a, b), a, b, w, done=done)

# ------------------------------------------------------------------ a set
def setcards(q, L, j, wh, stack=True, done=0, short='', names=None):
    a, b = cards(L, stack=stack), cards(L, [j], stack); w = names or (['top', 'bottom'] if len(L) == 2 else ['first', 'second', 'third']); sh = f'the {w[j]} box'
    return mk(q, ['Look at each box.', f'Circle [[{sh}]].'], sh, yes_('Is it the set?', [(f'word {w[i]}', f'the {w[i]} box') for i in range(len(L))], [j], f'I circle [{sh}].', sh, wh), (wh, f'I circle [{sh}].'), (['Say what is in each box.', 'Do they go together?', 'Point to the set.'], ['Look at each box.', 'Is it all there?', 'Circle the set.']), (a, b), a, b, sh, done=done)
LB3 = ['sandwich', 'apple', 'juice']
def odd(L, j, grp, done=0):
    n = len(L); w = 212 / n; f = lambda c: svg(110, ''.join(ic(k, 4 + w * (i + .5), 55, 46) + (f'<circle cx="{4 + w * (i + .5):g}" cy="55" r="{min(27, w / 2 - 1):g}" fill="none" stroke="{GR}" stroke-width="4"/>' if c and i == j else '') for i, k in enumerate(L))); a, b = f(0), f(1); k = L[j]
    N = list(dict.fromkeys(L)); return mk('Circle the one that does not belong.', [f'The others are [[{grp}]].', f'Circle the [[{k}]].'], f'the {k}', yes_(f'Does it belong?', [(f'word {x}', f'the {x}') for x in N], [N.index(k)], f'The [{k}] does not belong.', k, f'The others are {grp}.') if 0 else [boxtool([(f'word {x}', 1 if x == k else 0, 'It belongs' if x != k else 'It does not belong', x) for x in N], [grp, 'other'], 'Look at [each one].', f'The [{k}] does not belong.', f'The others are {grp}.', f'It is the <b>{k}</b>.', ('Circle:', k)), asktool(f'Is it {grp}?', [f'word {x}' for x in N], [i for i, x in enumerate(N) if x != k], ['yes', 'no'], f'The [{k}] does not belong.', f'The others are {grp}.', f'It is the <b>{k}</b>.', ('Circle:', k), names=N)], (f'The others are {grp}.', f'The [{k}] does not belong.'), (['Say the name of each one.', 'What is the same?', 'Find the other one.'], ['Look at each one.', 'What is the same?', 'Circle the other one.']), (a, b), a, b, k, done=done)
def missone(k, done=0, top=LB3):
    """the top box is a set; draw what is missing in the box below"""
    h = 60; i = top.index(k)
    def f(c, st=9):
        o = ''
        for r in (0, 1): o += f'<rect x="4" y="{4 + r * 72}" width="212" height="64" rx="10" fill="#fff" stroke="#222" stroke-width="1.8"/>' + ''.join(ic(x, 40 + q * 70, 36 + r * 72, 46, YE if r and x == k and c else '#fff') for q, x in enumerate(top) if not (r and x == k and not c))
        return svg(144, o)
    a, b = f(0), f(1)
    return mk('Draw what is missing.', ['Look at the top box.', f'Draw the [[{k}]].'], f'{an(k)}', yes_('Is it missing?', [(f'word {x}', f'the {x}') for x in top], [i], f'The [{k}] is missing.', k, 'The 2 boxes must be the same.'), ('I look at the top box. / The 2 boxes must be the same.', f'The [{k}] is missing.'), (['Point to the top box.', 'Find the same thing below.', 'What is not there?'], ['Look at the top box.', 'Look at the box below.', f'Draw the {k}.']), (a, b), a, b, k, done=done)

# ------------------------------------------------------------------ rods
RC = {2: '#F29B94', 4: '#D9B8EC', 6: '#A9D8A5', 8: '#D9B48F', 10: '#FBC987'}; U = 21
def rod(x, y, n, c=0): return f'<rect x="{x:g}" y="{y:g}" width="{n * U:g}" height="30" fill="{RC[n] if c else "#fff"}" stroke="#111" stroke-width="2.2"/>'
mid = lambda n, o: f'<g transform="translate({(210 - n * U) / 2:g} 0)">{o}</g>'
def rods(n, k=None, c=0, nums=False, slots=False): return mid(n, rod(5, 20, n, c) + ''.join(rod(5 + i * 2 * U, 54, 2, c) + (tx(5 + i * 2 * U + U, 76, i + 1, 20) if nums else '') for i in range(n // 2 if k is None else k)))
def rodn(k, nums, done=0):
    f = lambda c: svg(176, rods(2 * k, None, c, c) + choose(nums, k if c else None)); a, b = f(0), f(1)
    return mk('Count the small rods. Circle the number.', [f'Count: [[{cn(k)}]]', f'Circle [[{k}]].'], str(k), [dict(k='counters', n=k), dict(k='tenframe', count=k)], ('The rods are the same length. / I count the small rods.', f'[{k}] small rods match the long rod.'), CV(k, 'rods'), (a, b), a, b, str(k), done=done)
def rodd(k, have, done=0):
    f = lambda c: svg(110, rods(2 * k, k if c else have, c, c)); d = k - have
    return dr('Draw more small rods to match.', f(0), f(1), d, 'rod', [f'There {BE(have)} [[{have}]].', f'Draw [[{d}]] more.'], (f'I start with {have}. / I draw rods to the end.', f'I draw [{d}] more.'), [dict(k='partwhole', whole=k, parts=[have, '?']), dict(k='numberline', **{'from': have}, to=k, step=1, jumps=[[have, k, f'+{d}']])], done, f'{d} more small {"rod" if d == 1 else "rods"}. Now there are {k}.', (f'{have} + ___ = {k}', str(d), f'I draw {d} more.'))
def rodcol(k, tot, done=0):
    f = lambda c: svg(110, rod(5, 20, 2 * k, c) + ''.join(rod(5 + i * 2 * U, 54, 2, c and i < k) for i in range(tot))); return dr('Count and color the small rods that match.', f(0), f(1), k, 'rod', [f'Go to the end of the long rod.', f'Color [[{k}]] small rods.'], ('I stop at the end of the long rod.', f'I color [{k}] small rods.'), done=done)
def rodm(k, G, done=0):
    """which row of small rods matches the long rod?"""
    j = G.index(k); w = ['top', 'middle', 'bottom'] if len(G) == 3 else ['top', 'bottom']; sh = pl(G[j], 'rod')
    def f(c):
        o = rod(5, 6, 2 * k, c)
        for i, g in enumerate(G): y = 50 + i * 42; o += ''.join(rod(5 + q * 2 * U, y, 2, c and i == j) for q in range(g)) + (f'<rect x="1" y="{y - 4}" width="{g * 2 * U + 8}" height="38" rx="8" fill="none" stroke="{GR}" stroke-width="3.6"/>' if c and i == j else '')
        return svg(52 + 42 * len(G), o)
    return mk('Circle the rods that match.', ['Look at the [[end]].', f'Circle [[{sh}]].'], f'the row with {sh}', yes_('Does it match the long rod?', [(f'word {g}', pl(g, 'rod')) for g in G], [j], f'I circle [{sh}].', sh, 'They are the same length.'), ('The same length ends at the same place.', f'I circle [{sh}].'), (['Take a long rod.', 'Put small rods under it.', 'Stop at the end.'], ['Look at the long rod.', 'Look at each row.', 'Circle the same length.']), (f(0), f(1)), f(0), f(1), sh, done=done)
def chRod(k, nums): g = lambda o: svg(110, o); return chart('Count the small rods', 'How many small rods?', [('Look', 'They are the {b:same length}.', g(rods(2 * k, None, 1))), ('Count', f'{{r:{cn(k)}}}', g(rods(2 * k, None, 1, True))), ('Circle', f'{{y:{k}}} small rods.', g(choose(nums, k, 56)))], 'The rods must <b>end</b> at the same place.', f'“{k} small rods match the long rod.”')
def chRodM(k, have): g = lambda m, e='': svg(110, rods(2 * k, m, 1) + e); ln_ = f'<path d="M{5 + 2 * k * U:g} 10V96" stroke="{GR}" stroke-width="3" stroke-dasharray="6 4"/>'; return chart('Match the long rod', 'Put small rods under it.', [('Start', 'Start at the {b:same place}.', g(1)), ('Go on', 'Leave {r:no gap}.', g(k - 1)), ('Stop!', 'Stop at the {g:end}.', g(k, mid(2 * k, ln_)))], 'Do not go past the <b>end</b>.', f'“{k} small rods match.”')

def lessons():
    O = {}
    def L(s, a, b, ex): O[s] = pk(s, [ty(*a), ty(*b)], [ex])
    L('pk-find-a-balance', ('Count the cubes', chBal('apple', 3, [2, 3, 4]), [cubesOn('ball', 4, [3, 4, 5], 1)], [cubesOn('can', 5, [4, 5, 6]), cubesDraw('cup', 2)]),
      ('Is it balanced?', chart('Look at the scale', 'Is it balanced?', [('Look', '{r:1 side} is down. No.', svg(146, inner(balance('apple', 1, -1)))), ('Find level', 'The 2 sides are {b:level}. {g:Yes!}', svg(146, inner(balance('apple', 3, 0)))), ('Circle', 'Circle the {y:balanced} scale.', scales([('apple', 1, -1), ('apple', 3, 0)], 1, 142))], '<b>Level</b> means balanced.', '“This scale is balanced.”'), [level([('ball', 4, 0), ('ball', 2, -1)], 1)], [level([('apple', 5, 1), ('apple', 3, 0)]), heavy('ball', 'feather', -1)]), cubesOn('apple', 3, [2, 3, 4]))
    S3 = lambda *x: ('s', list(x))
    L('pk-identify-a-set', ('Find the set', chart('A lunch set', 'Which box is a lunch set?', [('Look', 'A set {b:goes together}.', cards([S3(*LB3)], stack=True, H=66)), ('Is it all there?', 'The {r:drink} is missing.', cards([S3('sandwich', 'apple')], stack=True, H=66)), ('Circle', 'This is a {y:set}.', cards([S3(*LB3)], [0], stack=True, H=66))], 'Look for the <b>sandwich</b>, the <b>apple</b> and the <b>drink</b>.', '“This is a set. They go together.”'), [setcards('Circle the lunch set.', [S3(*LB3), S3('sandwich', 'pencil', 'juice')], 0, 'The pencil is not food.', done=1)], [setcards('Circle the lunch set.', [S3('shoe', 'apple', 'juice'), S3('juice', 'sandwich', 'apple')], 1, 'The shoe is not food.'), missone('apple')]),
      ('Does it belong?', chart('Does it belong?', 'Circle the one that does not belong.', [('Look', 'What do you see?', svg(110, ''.join(ic(k, 38 + i * 72, 55, 50) for i, k in enumerate(['cat', 'pencil', 'bird'])))), ('The same', 'These are {b:animals}.', svg(110, ''.join(ic(k, 38 + i * 72, 55, 50, LB if i != 1 else '#fff') for i, k in enumerate(['cat', 'pencil', 'bird'])))), ('Circle', 'The {y:pencil} is not an animal.', svg(110, ''.join(ic(k, 38 + i * 72, 55, 50, LB if i != 1 else YE) for i, k in enumerate(['cat', 'pencil', 'bird'])) + f'<circle cx="110" cy="55" r="32" fill="none" stroke="{GR}" stroke-width="4"/>'))], 'Look at <b>all</b> of them first.', '“The pencil does not belong.”'), [odd(['apple', 'banana', 'car'], 2, 'food', 1)], [odd(['shoe', 'fish', 'bird', 'cat'], 0, 'animals'), missone('ball', top=['car', 'ball', 'bear'])]), odd(['sandwich', 'hat', 'cookie', 'apple'], 1, 'food'))
    L('pk-patterns-and-relationships', ('Count the small rods', chRod(3, [2, 3, 4]), [rodn(2, [1, 2, 3], 1)], [rodn(4, [3, 4, 5]), rodd(3, 1)]),
      ('Match the long rod', chRodM(3, 1), [rodm(3, [3, 2], 1)], [rodm(4, [3, 5, 4]), rodcol(2, 5)]), rodn(5, [3, 4, 5]))
    # the skill page (skill.py): new problems for each type
    new(O, 'pk-find-a-balance', [cubesOn('cup', 2, [1, 2, 3]), cubesDraw('ball', 3)], [level([('can', 3, -1), ('can', 5, 0)]), level([('cup', 2, 0), ('cup', 4, 1)])])
    new(O, 'pk-identify-a-set', [setcards('Circle the lunch set.', [S3('apple', 'juice', 'sandwich'), S3('apple', 'ball', 'juice')], 0, 'The ball is not food.'), missone('sandwich')], [odd(['banana', 'cat', 'cookie', 'apple'], 1, 'food'), missone('cup', top=['hat', 'spoon', 'cup'])])
    new(O, 'pk-patterns-and-relationships', [rodn(3, [2, 3, 4]), rodd(4, 2)], [rodm(5, [4, 5, 3]), rodcol(3, 5)])
    return O
