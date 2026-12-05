"""Multiplication and Division bank, Pre-K 4 lessons (warmups-all, phase 2). Contract: bank/__init__.py.

The 8 PK lessons (WRM Reception Summer Blocks 4 and 6): Explore sharing, Sharing, Explore grouping, Grouping, Even
and odd sharing, Play with and build doubles, Deepen understanding, Patterns and relationships. As in the lessons: no
÷ or × signs and no number sentences; plates to share onto, equal groups to count, sharing between 2 plates (even or
odd), dominoes and towers for doubles, boats of marbles and bowls of fish, small rods that match a long rod.
Four-year-olds do not read: every question is a picture to count and a numeral (or a picture, or even / odd) to
circle; the instructional assistant reads each prompt aloud. Core: numbers within 10 (as the lessons), 3 choices.
Support: within 5 or 6, 2 choices.

Drawings: bank/muldiv_pics.py (plates, sharing, double rows) and the PK pictures (addsub_grade_pk_pics.py), plus the
dominoes, rods, boats and bowls drawn here. Every counted thing is tagged (data-grp, data-obj, data-plate, data-half,
data-rod), and solve() counts the picture again; it never reuses the generator's answer.
Long-term review of PK content stays with bank/muldiv.py (this module defines no REVIEW).
"""
import re

from .. import items as I
from . import addsub_grade_pk_pics as PK
from . import muldiv_pics as P

SKILLS = {
    'pk_groups': 'equal groups on plates: count the groups; circle the equal groups (PK)',
    'pk_share': 'share onto plates: how many on each plate; circle the fair plates (PK)',
    'pk_oddeven': 'counters shared between 2 plates: even or odd (PK)',
    'pk_doubles': 'circle the double domino; double a row of counters: how many in all (PK)',
    'pk_problem': 'the boat with the most marbles; all the fish in 2 bowls (PK)',
    'pk_rods': 'how many small rods match the long rod (PK)',
}
TITLES = {'Explore grouping': 'pk_groups', 'Grouping': 'pk_groups', 'Explore sharing': 'pk_share', 'Sharing': 'pk_share',
          'Even and odd sharing': 'pk_oddeven', 'Play with and build doubles': 'pk_doubles',
          'Deepen understanding': 'pk_problem', 'Patterns and relationships': 'pk_rods'}
INK = '#222'


def skill_of(title, grade):
    if title in TITLES: return TITLES[title]
    raise NotImplementedError(title)


def make(skill, grade, level, rng, title=''):
    if skill not in FN: raise NotImplementedError(skill)
    return FN[skill](grade, level, rng, title)


# ---------------------------------------------------------------- helpers
def S(text, change=''):
    return {'text': text, 'change': str(change)}


def mk(skill, grade, level, prompt, answer, pic, read, calc, mistakes, say, stuck, ell, tier2, steps, min_h):
    it = I.item(skill, grade, level, prompt, answer, pic, bool(pic), read, mistakes, say, stuck, calc)
    it['teacher'].update(ell=ell, tier2=tier2)
    it['steps'] = steps
    it['min_h_mm'] = min_h
    return it


def nums(rng, right, wrongs, k):
    """k numerals to circle (1 to 10): the right one and the first distinct wrong ones, shuffled."""
    opts = [right]
    for w in wrongs:
        if len(opts) == k: break
        if 1 <= w <= 10 and w not in opts: opts.append(w)
    x = 1
    while len(opts) < k:
        if x not in opts: opts.append(x)
        x += 1
    rng.shuffle(opts)
    return {'type': 'circle', 'options': [PK.num(o) for o in opts], 'right': opts.index(right)}


def pics(rng, right, wrongs):
    opts = [right] + list(wrongs)
    rng.shuffle(opts)
    return {'type': 'circle', 'options': opts, 'right': opts.index(right)}


def vb_h(s):
    return float(re.search(r'viewBox="[-0-9.]+ [-0-9.]+ [0-9.]+ ([0-9.]+)"', s).group(1))


def mh(s, unit, mm=6.5):
    """mm: the print height that keeps one object (unit drawing units tall) at least mm tall."""
    return int(max(16, min(44, -(-mm * vb_h(s) // unit))))


# ---------------------------------------------------------------- drawings (dominoes, rods, boats, bowls)
DOTS = {1: [(1, 1)], 2: [(0, 0), (2, 2)], 3: [(0, 0), (1, 1), (2, 2)], 4: [(0, 0), (2, 0), (0, 2), (2, 2)],
        5: [(0, 0), (2, 0), (1, 1), (0, 2), (2, 2)], 6: [(0, 0), (2, 0), (0, 1), (2, 1), (0, 2), (2, 2)]}


def domino(a, b, s=46):
    """a domino lying down: a dots on the left half, b on the right (every domino the same size)."""
    W, H = 2 * 3 * s * .62 + 30, 3 * s * .62 + 20
    half = (W - 10) / 2
    body = f'<rect x="3" y="3" width="{W - 6:.1f}" height="{H - 6:.1f}" rx="12" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    body += f'<line x1="{W / 2:.1f}" y1="8" x2="{W / 2:.1f}" y2="{H - 8:.1f}" stroke="{INK}" stroke-width="3"/>'
    g = s * .62
    for j, n in enumerate((a, b)):
        x0 = 5 + j * half + (half - 3 * g) / 2
        body += f'<g data-half="{j}">'
        for cx, cy in DOTS[n]:
            body += f'<circle data-dot="1" cx="{x0 + g / 2 + cx * g:.1f}" cy="{10 + g / 2 + cy * g:.1f}" r="{g * .32:.1f}" fill="{INK}"/>'
        body += '</g>'
    return PK.svg(W, H, body)


ROD_COL = {1: '#f4f4f4', 2: '#d62828', 3: '#8cc63f', 4: '#8e5bc5', 5: '#f2c300', 6: '#2e7d32', 7: '#222222', 8: '#8a5a2b',
           9: '#2f6fd1', 10: '#ef8a1d'}


def rods(L, m, u=40):
    """a long rod L units long, and under it small rods of m units that line up with it (the rods' own colors)."""
    W, h = L * u + 12, u
    b = f'<rect data-rod="long" x="6" y="6" width="{L * u}" height="{h}" rx="4" fill="{ROD_COL[L]}" stroke="{INK}" stroke-width="2.4"/>'
    for i in range(L // m):
        b += f'<rect data-rod="small" x="{6 + i * m * u}" y="{h + 16}" width="{m * u}" height="{h}" rx="4" fill="{ROD_COL[m]}" stroke="{INK}" stroke-width="2.4"/>'
    return PK.svg(W, 2 * h + 22, b)


def boat(n, W=230, H=150):
    """a boat with n marbles on it (every boat the same size)."""
    deck = H - 62
    b = (f'<path d="M10,{deck:.0f} L{W - 10},{deck:.0f} L{W - 40},{H - 8} L40,{H - 8} Z" fill="#b07a45" stroke="{INK}" stroke-width="3"/>'
         f'<path d="M10,{H - 4} q20,-10 40,0 q20,10 40,0 q20,-10 40,0 q20,10 40,0 q20,-10 40,0" fill="none" stroke="#2f6fd1" stroke-width="3"/>')
    r = 13
    per = 5
    for i in range(n):
        row, col = divmod(i, per)
        in_row = min(per, n - row * per)
        cx = W / 2 - (in_row - 1) * (2 * r + 6) / 2 + col * (2 * r + 6)
        cy = deck - r - 2 - row * (2 * r + 4)
        b += f'<g data-obj="marble"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="#2f6fd1" stroke="{INK}" stroke-width="1.8"/><circle cx="{cx - 4:.1f}" cy="{cy - 4:.1f}" r="3.5" fill="#fff"/></g>'
    return PK.svg(W, H, b)


def bowls(a, b, s=40):
    """2 fish bowls: a fish in one, b in the other."""
    R = 80
    W, H = 2 * (2 * R + 10) + 30, 2 * R + 14
    out = ''
    for j, n in enumerate((a, b)):
        cx = R + 8 + j * (2 * R + 40)
        cy = R + 6
        out += (f'<g data-bowl="{j}"><path d="M{cx - R * .55:.1f},{cy - R * .78:.1f} A{R:.0f},{R:.0f} 0 1 0 {cx + R * .55:.1f},{cy - R * .78:.1f} Z" '
                f'fill="#dff1fb" stroke="{INK}" stroke-width="3"/>')
        cols = 2 if n > 1 else 1
        for i in range(n):
            r_, c_ = divmod(i, cols)
            rows = -(-n // cols)
            out += PK.obj('fish', cx - (cols - 1) * s * .6 + c_ * s * 1.2, cy - (rows - 1) * s * .45 + r_ * s * .9 + 8, s)
        out += '</g>'
    return PK.svg(W, H, out)


# ---------------------------------------------------------------- equal groups (Explore grouping, Grouping)
def groups(grade, level, rng, title):
    sup = level == 'Support'
    kind = rng.choice(['apple', 'cookie', 'star'])
    one, many = P.NOUN[kind]
    if not sup and title == 'Explore grouping' and rng.random() < .45:
        n = rng.randint(2, 3)
        good = [n] * 3
        bad1 = list(good); bad1[rng.randrange(3)] += 1
        bad2 = list(good); bad2[rng.randrange(3)] -= 1
        cell = (2, 2)
        ans = pics(rng, P.groups(good, kind, s=40, per_row=3, cell=cell, frame=True),
                   [P.groups(x, kind, s=40, per_row=3, cell=cell, frame=True) for x in (bad1, bad2)])
        return mk('pk_groups', grade, level, 'Circle the equal groups.', ans, '',
                  'Look at the plates. Which plates have the same number on each plate? Circle them.', dict(v='equal'),
                  mistakes='Plates that look alike, but one plate has 1 more or 1 fewer.',
                  say='Equal groups: every plate has the same number. Count each plate.',
                  stuck=f'Put {n} real {many} on each of 3 plates. Count each plate. Reteach: {title} (PK).',
                  ell='Say "equal: the same". Point to each plate and count with the student.',
                  tier2='Count each plate with the student and say the numbers out loud.',
                  steps=[S('Count each plate.', ''), S('Equal groups: every plate is the same.', '-'.join(map(str, good))), S('Circle those plates.', '')],
                  min_h=30)
    g = 2 if sup else rng.choice([2, 3] if title == 'Explore grouping' else [2, 3, 4])
    k = rng.randint(2, 3) if sup else rng.randint(2, max(2, min(4, 10 // g)))
    pic = P.groups([g] * k, kind, s=40)
    ans = nums(rng, k, [k * g, g, k + 1], 2 if sup else 3)
    return mk('pk_groups', grade, level, f'Groups of {g}. Circle how many groups.', ans, pic,
              f'Look at the plates. There are {g} {many} on each plate. How many groups of {g}? Circle the number.', dict(v='groups'),
              mistakes=f'{k * g}: counted the {many}, not the groups. {g}: said how many in one group.',
              say='Touch each plate once. Count the plates.',
              stuck=f'Make groups of {g} with real {many}. Put each group on a plate. Count the plates. Reteach: {title} (PK).',
              ell=f'Say "group" and point to a plate. "{k} groups of {g}."', tier2='Draw a loop round each group with a finger, then count the loops.',
              steps=[S(f'Each plate has {g}.', g), S('Count the plates.', ', '.join(str(i) for i in range(1, k + 1))), S(f'{k} groups. Circle {k}.', k)],
              min_h=mh(pic, 40))


# ---------------------------------------------------------------- sharing (Explore sharing, Sharing)
def share(grade, level, rng, title):
    sup = level == 'Support'
    if title == 'Explore sharing' or rng.random() < .3:
        k = 2
        n = rng.choice([2, 4]) if sup else rng.choice([4, 6, 8])
        q = n // 2
        good = [q, q]
        bads = [[q - 1, q + 1], [q + 1, q - 1], [q - 2, q + 2] if q > 2 else [n, 0]]
        bads = [b for i, b in enumerate(bads) if min(b) >= 0 and b not in bads[:i]]
        rng.shuffle(bads)
        kind = rng.choice(['apple', 'cookie'])
        ans = pics(rng, P.groups(good, kind, s=38, per_row=2, cell=(2, 2), frame=True),
                   [P.groups(b, kind, s=38, per_row=2, cell=(2, 2), frame=True) for b in bads[:1 if sup else 2]])
        return mk('pk_share', grade, level, 'Circle the fair plates.', ans, '',
                  'Look at the plates. Fair means each plate has the same. Circle the fair plates.', dict(v='fair'),
                  mistakes='Plates with the same number in all, but more on one plate.',
                  say='Count each plate. Fair: both plates have the same.',
                  stuck=f'Share real {P.NOUN[kind][1]} onto 2 plates: one for you, one for me. Count each plate. Reteach: {title} (PK).',
                  ell='Say "fair: the same". Show 2 plates that are the same and 2 that are not.', tier2='Count each plate with the student.',
                  steps=[S('Count each plate.', ''), S('Fair: the plates have the same.', f'{q} and {q}'), S('Circle the fair plates.', '')],
                  min_h=30)
    k = 2 if sup else rng.choice([2, 2, 3])
    q = rng.randint(1, 3) if sup else rng.randint(2, 10 // k)
    if not sup and k == 3: q = min(q, 3)
    n = k * q
    pic = P.share(n, k)
    ans = nums(rng, q, [n, k + 1 if k == q else k, q + 1], 2 if sup else 3)
    return mk('pk_share', grade, level, f'Share {n} on {k} plates. Circle how many on each.', ans, pic,
              f'Share the {n} counters on the {k} plates. Give one to each plate, again and again. How many on each plate? Circle the number.',
              dict(v='share'),
              mistakes=f'{n}: counted all the counters. {k}: counted the plates.',
              say='One for this plate, one for that plate. Again and again.',
              stuck=f'Give out {n} real counters onto {k} plates, one at a time. Count one plate. Reteach: {title} (PK).',
              ell='Say "share: one each". Act it out with the student.', tier2='Use real counters and plates first. Then point to the picture.',
              steps=[S(f'There are {n} counters and {k} plates.', ''), S('Give one to each plate, again and again.', ''),
                     S(f'Each plate gets {q}. Circle {q}.', q)],
              min_h=mh(pic, 40))


# ---------------------------------------------------------------- even and odd
def oddeven(grade, level, rng, title):
    sup = level == 'Support'
    n = rng.randint(2, 6) if sup else rng.randint(3, 10)
    a, b = (n + 1) // 2, n // 2
    pic = P.groups([a, b], 'counter', s=40, per_row=2, cell=(2, 3) if a > 4 else (2, 2) if a > 2 else (a, 1))
    word = 'even' if n % 2 == 0 else 'odd'
    opts = ['even', 'odd']
    ans = {'type': 'circle', 'options': [PK.num(o, 36) for o in opts], 'right': opts.index(word)}
    return mk('pk_oddeven', grade, level, 'Count each plate. Circle even or odd.', ans, pic,
              f'{n} counters are shared on 2 plates. Count each plate. Are they the same? The same is even. One more is odd. Circle even or odd.',
              dict(v='oddeven'),
              mistakes='Even: missed the extra counter on one plate.' if word == 'odd' else 'Odd: counted a plate wrong.',
              say='Count each plate. The same on both: even. One plate has 1 more: odd.',
              stuck=f'Share {n} real counters between 2 plates, one at a time. Is one left over? Reteach: {title} (PK).',
              ell='Say "even: the same", "odd: 1 more". Point to the words.', tier2='Line up the counters in pairs. Is one alone?',
              steps=[S('Count each plate.', f'{a} and {b}'), S('The same, or 1 more?', 'the same' if a == b else '1 more'), S(f'{n} is {word}. Circle {word}.', word)],
              min_h=mh(pic, 40))


# ---------------------------------------------------------------- doubles
def doubles(grade, level, rng, title):
    sup = level == 'Support'
    if rng.random() < .5:
        top = 3 if sup else 5
        a = rng.randint(1, top)
        others = [(x, y) for x in range(1, top + 1) for y in range(1, top + 1) if x != y]
        rng.shuffle(others)
        bad = []
        for x, y in others:
            if (y, x) not in bad: bad.append((x, y))
            if len(bad) == (1 if sup else 2): break
        ans = pics(rng, domino(a, a), [domino(x, y) for x, y in bad])
        return mk('pk_doubles', grade, level, 'Circle the double.', ans, '',
                  'A double has the same on both sides. Circle the domino that shows a double.', dict(v='domino'),
                  mistakes='A domino with nearly the same on both sides: count both sides.',
                  say='Count the dots on each side. A double: both sides are the same.',
                  stuck=f'Use real dominoes. Count each side. Find the one with the same on both sides. Reteach: {title} (PK).',
                  ell='Say "double: the same again". Show it with 2 hands.', tier2='Cover one side, count, then count the other side.',
                  steps=[S('Count the dots on each side.', ''), S('Find the domino with the same on both sides.', f'{a} and {a}'), S('Circle it.', '')],
                  min_h=22)
    n = rng.randint(1, 3) if sup else rng.randint(2, 5)
    pic = P.double_rows(n)
    ans = nums(rng, 2 * n, [n, 2 * n + 1, 2 * n - 1], 2 if sup else 3)
    return mk('pk_doubles', grade, level, f'Double {n}. Circle how many in all.', ans, pic,
              f'{n} red counters and {n} yellow counters. Double {n}. How many in all? Circle the number.', dict(v='double'),
              mistakes=f'{n}: counted one row only. {2 * n + 1}: counted one twice.',
              say=f'Double {n} is {n} and {n} more. Count them all.',
              stuck=f'Show {n} fingers on each hand. Count all the fingers. Reteach: {title} (PK).',
              ell=f'Say "double {n} is {2 * n}". Show {n} and {n} with fingers.', tier2='Touch each counter as you count, red first, then yellow.',
              steps=[S(f'{n} red and {n} yellow.', f'{n} and {n}'), S('Count them all.', ', '.join(str(i) for i in range(1, 2 * n + 1))),
                     S(f'Double {n} is {2 * n}. Circle {2 * n}.', 2 * n)],
              min_h=mh(pic, 40))


# ---------------------------------------------------------------- Deepen understanding
def problem(grade, level, rng, title):
    sup = level == 'Support'
    if rng.random() < .5:
        k = 2 if sup else 3
        counts = rng.sample(range(1, 6 if sup else 9), k)
        most = max(counts)
        boats = {c: boat(c) for c in counts}
        ans = pics(rng, boats[most], [boats[c] for c in counts if c != most])
        return mk('pk_problem', grade, level, 'Circle the boat with the most marbles.', ans, '',
                  'Count the marbles on each boat. Which boat has the most? Circle it.', dict(v='most'),
                  mistakes='A boat that looks full but has fewer marbles: count each boat.',
                  say='Count the marbles on each boat. The most is the biggest number.',
                  stuck=f'Put marbles in real cups and count each cup. Reteach: {title} (PK).',
                  ell='Say "most: the biggest number". Count each boat with the student.', tier2='Write the count under each boat with a finger, then compare.',
                  steps=[S('Count the marbles on each boat.', ', '.join(map(str, counts))), S('Find the most.', most), S('Circle that boat.', '')],
                  min_h=26)
    t = rng.randint(3, 5) if sup else rng.randint(5, 9)
    a = rng.randint(1, min(4, t - 1)); b = t - a
    if b > 4: a, b = t - 4, 4
    pic = bowls(a, b)
    ans = nums(rng, t, [a, b, t + 1, t - 1], 2 if sup else 3)
    return mk('pk_problem', grade, level, 'Count all the fish. Circle the number.', ans, pic,
              'Look at the 2 bowls. Count all the fish. How many in all? Circle the number.', dict(v='fish'),
              mistakes=f'{a} or {b}: counted one bowl only.',
              say=f'Count the fish in this bowl: {a}. Count on in the other bowl.',
              stuck=f'Use 2 cups and real counters. Count one cup, then count on. Reteach: {title} (PK).',
              ell='Say "in all: every one". Sweep your hand round both bowls.', tier2='Touch each fish as you count. Start in the first bowl.',
              steps=[S('Count the first bowl.', a), S('Count on in the other bowl.', ', '.join(str(a + i) for i in range(1, b + 1))),
                     S(f'{t} fish in all. Circle {t}.', t)],
              min_h=mh(pic, 40))


# ---------------------------------------------------------------- Patterns and relationships (rods)
def rodsq(grade, level, rng, title):
    sup = level == 'Support'
    m = 1 if sup else rng.choice([1, 2, 2])
    L = rng.randint(2, 5) if sup else (rng.randint(3, 8) if m == 1 else 2 * rng.randint(2, 5))
    k = L // m
    pic = rods(L, m)
    small = 'small rods' if m == 1 else 'red rods'
    ans = nums(rng, k, [L, k + 1, k - 1] if m == 2 else [k + 1, k - 1], 2 if sup else 3)
    return mk('pk_rods', grade, level, f'Count the {small}. Circle the number.', ans, pic,
              f'The {small} match the long rod. How many {small}? Circle the number.', dict(v='rods'),
              mistakes=(f'{L}: counted the steps of the long rod, not the red rods. ' if m == 2 else '') + f'{k + 1}: counted a rod twice.',
              say=f'Touch each {small[:-1]} once and count.',
              stuck=f'Use real rods. Line up {small} under the long rod until they match. Count them. Reteach: {title} (PK).',
              ell='Say "the same length". Run a finger along both.', tier2='Move a counter along the small rods as you count.',
              steps=[S(f'The {small} line up with the long rod.', ''), S('Count them.', ', '.join(str(i) for i in range(1, k + 1))),
                     S(f'{k} {small} match the long rod. Circle {k}.', k)],
              min_h=mh(pic, 40, 7))


FN = {'pk_groups': groups, 'pk_share': share, 'pk_oddeven': oddeven, 'pk_doubles': doubles, 'pk_problem': problem, 'pk_rods': rodsq}


# ---------------------------------------------------------------- solve: count the picture again
def P_grp(s):
    """objects on each plate (data-grp) of a picture."""
    parts = re.split(r'data-grp="', s)[1:]
    return [len(re.findall(r'data-obj="', p)) for p in parts]


def _unique(flags):
    hits = [i for i, f in enumerate(flags) if f]
    return hits[0] if len(hits) == 1 else -1


def solve(it):
    v, pic, opts = it['calc']['v'], it.get('picture') or '', it['answer']['options']
    val = [re.sub(r'<[^>]+>', '', str(o)).strip() for o in opts]
    def num_index(x):
        return _unique([o == str(x) for o in val])
    if v == 'equal' or v == 'fair':
        return _unique([len(set(P_grp(o))) == 1 for o in opts])
    if v == 'groups':
        return num_index(len(P_grp(pic)))
    if v == 'share':
        plates = len(re.findall(r'data-plate=', pic)); n = len(re.findall(r'data-obj=', pic))
        return num_index(n // plates if n % plates == 0 else None)
    if v == 'oddeven':
        a, b = P_grp(pic)
        return _unique([o == ('even' if a == b else 'odd') for o in val])
    if v == 'domino':
        def dbl(o):
            halves = re.split(r'data-half="', o)[1:]
            c = [h.count('data-dot=') for h in halves]
            return c[0] == c[1]
        return _unique([dbl(o) for o in opts])
    if v == 'double':
        return num_index(len(re.findall(r'data-obj=', pic)))
    if v == 'most':
        c = [len(re.findall(r'data-obj="marble"', o)) for o in opts]
        return _unique([x == max(c) for x in c])
    if v == 'fish':
        return num_index(len(re.findall(r'data-obj="fish"', pic)))
    if v == 'rods':
        w = lambda kind: [float(x) for x in re.findall(rf'data-rod="{kind}" x="[\d.]+" y="[\d.]+" width="([\d.]+)"', pic)]
        long_, small = w('long'), w('small')
        return num_index(round(long_[0] / small[0]) if abs(sum(small) - long_[0]) < .5 else None)
    raise KeyError(v)
