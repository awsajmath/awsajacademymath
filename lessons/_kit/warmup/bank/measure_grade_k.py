"""Measurement bank, Kindergarten lessons (warmups-all, Phase 2, per-grade module). Contract: bank/__init__.py.

The 20 K measure lessons (lessons/_kit/defs/k_*.py). Before this module the K lessons fell to the base RULES, which
gave several of them a question from another lesson (a clock for "Before and after" and "Measure length in cm", coins
for "Sort into categories" and "Recognize notes", 2 weeks = ? days, 4 minutes = ? seconds, mL against L). Here each
lesson gets its own question, at K size:
  Before and after          event cards (wake up, breakfast, school, play, bed): circle what you do before / after / first
  Compare lengths, heights  two strips lined up, or two towers: circle the longer / shorter / taller
  Compare mass              two level balances, the object against cubes: circle the heavier / lighter one
  Heavier and lighter       one balance: circle the heavier / lighter one
  Measure mass              base rv_balance: how many cubes balance it?
  Measure length (objects)  base rv_cubes: how many cubes long?
  Measure length in cm      base ruler_cm: how long is it? (a ruler from 0)
  Compare capacity          two containers, each with the cups that fill it: circle the greater / smaller capacity
  Measure capacity          a container = cups: how many cups fill it?
  Compare volume            glass A and glass B: A has more or less water? (Support: circle the glass with more)
  Full and empty            circle the full / nearly full / nearly empty / empty glass
  Count in coins            coins of one value: count in 1s, 5s or 10s, how many dirhams?
  Recognize coins           same-size coins: circle the 10 dh coin (the coin worth the most)
  Recognize notes           same-size notes: circle the QR 50 note (the note worth more)
  Days of the week          the day after / before, tomorrow / yesterday (Support: with a week strip)
  Months of the year        the month after / before, the first or last month (Support: with a month strip)
  Hours, minutes, seconds   an activity: circle the unit; circle the longer time
  Tell the time (hour)      what time is it? __ o'clock (Support: circle the clock)
  Tell the time (half hour) what time is it? half past __ (Support: circle the clock)
  Sort into categories      a mixed row of two kinds: how many in all, how many of one kind (Support: already sorted)
Pictures are our own (measure_draw.py, addsub_grade_k_pics.py, and the cards below); clocks only through clock_svg.
solve() works each answer out again, from the picture where it can, else from item['calc'].
"""
import re

from . import addsub_grade_k_pics as KP
from . import measure as base
from . import measure_draw as D

SKILLS = {
    'k_events': 'event cards: circle what you do before, after or first',
    'k_cmplen': 'two strips or towers lined up: circle the longer, shorter or taller',
    'k_cmpmass': 'two level balances (object and cubes): circle the heavier or lighter one',
    'k_heavy': 'a balance: circle the heavier or lighter one',
    'k_cmpcap': 'two containers and the cups that fill them: circle the greater or smaller capacity',
    'k_cups': 'a container and the cups that fill it: how many cups?',
    'k_cmpvol': 'two glasses: more or less water',
    'k_full': 'full, nearly full, nearly empty, empty',
    'k_coinsum': 'coins of one value: count in 1s, 5s or 10s',
    'k_coinrec': 'circle the coin with a value',
    'k_notes': 'circle the QR note with a value',
    'k_days': 'days of the week: after, before, tomorrow, yesterday',
    'k_months': 'months of the year: after, before, first, last',
    'k_hms': 'seconds, minutes or hours: circle the unit, the longer time',
    'k_hour': "what time is it? (o'clock)",
    'k_half': 'what time is it? (half past)',
    'k_sortcount': 'sort two kinds: how many in all, how many of one kind',
}
READ = 'The instructional assistant reads the question aloud and points to the picture.'

RULES = [('before and after', 'k_events'), ('compare capacity', 'k_cmpcap'), ('compare lengths', 'k_cmplen'),
         ('compare mass', 'k_cmpmass'), ('compare volume', 'k_cmpvol'), ('count in coins', 'k_coinsum'),
         ('days of the week', 'k_days'), ('full and empty', 'k_full'), ('heavier and lighter', 'k_heavy'),
         ('hours, minutes', 'k_hms'), ('measure capacity', 'k_cups'), ('length in centi', 'ruler_cm'),
         ('using objects', 'rv_cubes'), ('measure mass', 'rv_balance'), ('months', 'k_months'), ('notes', 'k_notes'),
         ('coins', 'k_coinrec'), ('categories', 'k_sortcount'), ('half hour', 'k_half'), ('to the hour', 'k_hour')]


def skill_of(title, grade):
    t = title.lower()
    for k, v in RULES:
        if k in t: return v
    return base.skill_of(title, grade)


# ---------------------------------------------------------------- helpers
INK = '#222'
F = D.F


def sup(lv): return lv == 'Support'


def svg(w, h, body): return D.svg(w, h, body)


def T(x, y, t, fs=24, bold=True, fill=INK): return D.T(x, y, t, fs, bold=bold, fill=fill)


def vb(s):
    w, h = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s).groups()
    return float(w), float(h)


def mk(skill, lv, prompt, answer, pic='', calc=None, mistakes='', say='', stuck='', ell='', tier2='', steps=(), min_h=None):
    it = base.mk(skill, 'K', lv, prompt, answer, pic, calc=calc, mistakes=mistakes, say=say, stuck=stuck, ell=ell, tier2=tier2,
                 steps=steps, read=READ + ' ' + prompt, min_h=min_h)
    if pic or any('<svg' in str(o) for o in answer.get('options', [])):
        it['min_h_mm'] = min_h or 25
    return it


def opts_of(rng, right, wrong):
    o = [right] + list(wrong)
    rng.shuffle(o)
    return o, o.index(right)


def parts(s):
    """the nested pictures of a side-by-side drawing (D.side), in order."""
    return re.findall(r'<svg x="[-\d.]+" y="[-\d.]+".*?</svg>', s, flags=re.S)


# ---------------------------------------------------------------- Before and after
EVENTS = ['wake up', 'breakfast', 'school', 'play', 'bed']


def ev_card(ev):
    k = f'stroke="{INK}" stroke-width="3" stroke-linejoin="round"'
    if ev == 'wake up':
        icon = (f'<line x1="22" y1="82" x2="128" y2="82" {k}/>'
                f'<path d="M47,82 A28,28 0 0 1 103,82 Z" fill="#f9a825" {k}/>'
                + ''.join(f'<line x1="{75 + 38 * c:.1f}" y1="{82 - 38 * s_:.1f}" x2="{75 + 50 * c:.1f}" y2="{82 - 50 * s_:.1f}" {k}/>'
                          for c, s_ in ((-1, 0.02), (-.7, .7), (0, 1), (.7, .7), (1, 0.02))))
    elif ev == 'breakfast':
        icon = (f'<path d="M36,56 L114,56 Q110,96 75,96 Q40,96 36,56 Z" fill="#ffcc80" {k}/>'
                f'<line x1="92" y1="66" x2="122" y2="22" {k}/>'
                f'<path d="M60,46 Q54,36 60,26 M78,46 Q72,36 78,26" fill="none" {k}/>')
    elif ev == 'school':
        icon = (f'<rect x="38" y="48" width="74" height="50" fill="#ffe082" {k}/>'
                f'<path d="M30,50 L75,18 L120,50 Z" fill="#e57373" {k}/>'
                f'<rect x="66" y="70" width="18" height="28" fill="#8d6e63" {k}/>')
    elif ev == 'play':
        icon = (f'<circle cx="75" cy="60" r="34" fill="#4fa3e0" {k}/>'
                f'<path d="M41,60 Q75,40 109,60 M75,26 Q58,60 75,94" fill="none" {k}/>')
    else:   # bed
        icon = (f'<rect x="24" y="66" width="102" height="26" rx="4" fill="#90caf9" {k}/>'
                f'<rect x="30" y="54" width="34" height="16" rx="6" fill="#ffffff" {k}/>'
                f'<line x1="24" y1="92" x2="24" y2="102" {k}/><line x1="126" y1="92" x2="126" y2="102" {k}/>'
                f'<path d="M104,14 A20,20 0 1 0 122,44 A15,15 0 1 1 104,14 Z" fill="#fdd835" {k}/>')
    return svg(150, 140, f'<g data-ev="{ev}"><rect x="3" y="3" width="144" height="134" rx="12" fill="#fafafa" stroke="#9e9e9e" stroke-width="2"/>'
                         f'{icon}{T(75, 128, ev, 22)}</g>')


def k_events(lv, rng):
    if sup(lv):
        i, j = sorted(rng.sample(range(5), 2))
        while j - i < 2: i, j = sorted(rng.sample(range(5), 2))
        want = 'first'
        o, r = opts_of(rng, EVENTS[i], [EVENTS[j]])
        p = 'Circle what you do first.'
    else:
        want = rng.choice(['before', 'after', 'before', 'after', 'last'])
        if want == 'last':
            pick = rng.sample(range(5), 3)
            o, r = opts_of(rng, EVENTS[max(pick)], [EVENTS[x] for x in pick if x != max(pick)])
            p = 'Circle what you do last.'
        else:
            x = rng.randint(1, 3)
            before, after = list(range(x)), list(range(x + 1, 5))
            right = EVENTS[rng.choice(before if want == 'before' else after)]
            wrong = EVENTS[rng.choice(after if want == 'before' else before)]
            o, r = opts_of(rng, right, [wrong])
            p = f'Circle what you do {want} {EVENTS[x]}.'
            want = f'{want}:{EVENTS[x]}'
    ans = {'type': 'circle', 'options': [ev_card(e) for e in o], 'right': r}
    return mk('k_events', lv, p, ans, calc=dict(want=want), min_h=26,
              mistakes='Circled the other card: mixed up before (earlier) and after (later).',
              say='Wake up, breakfast, school, play, bed. Say the day in order.', stuck='Act out the morning: what comes first?',
              ell='Say: "First I wake up. Then I eat breakfast."', tier2='Put photo cards of the day in order.',
              steps=[('Say the day in order.', 'wake up, breakfast, school, play, bed'), ('Find the card.', o[r]), ('Circle it.', '')])


# ---------------------------------------------------------------- Compare lengths and heights
def k_cmplen(lv, rng):
    towers = rng.random() < .5
    gap = 3 if sup(lv) else 1
    if towers:
        want = 'taller' if sup(lv) else rng.choice(['taller', 'shorter'])
        a, b = rng.sample(range(2, 8), 2)
        while abs(a - b) < gap: a, b = rng.sample(range(2, 8), 2)
        opts = [D.tower(a), D.tower(b)]
        r = [a, b].index(max(a, b) if want == 'taller' else min(a, b))
        p, noun, mh = f'Circle the {want} tower.', 'tower', 35
    else:
        kind = rng.choice(['pencil', 'ribbon', 'straw', 'crayon'])
        want = 'longer' if sup(lv) else rng.choice(['longer', 'shorter'])
        a, b = rng.sample([4, 6, 8, 10, 12, 13], 2)
        while abs(a - b) < 2 * gap: a, b = rng.sample([4, 6, 8, 10, 12, 13], 2)
        opts = [D.strip_opt(a, 14, 0, kind), D.strip_opt(b, 14, 0, kind)]
        r = [a, b].index(max(a, b) if want == 'longer' else min(a, b))
        p, noun, mh = f'Circle the {want} {kind}.', kind, 30
    ans = {'type': 'circle', 'options': opts, 'right': r}
    if not towers: ans['stack'] = True
    end = 'the tops' if towers else 'the other ends'
    return mk('k_cmplen', lv, p, ans, calc=dict(want=want, towers=towers), min_h=mh,
              mistakes='Circled the other one: looked at the start, not the end.',
              say=f'They start at the same line. Look at {end}.', stuck='Line up two real things and compare.',
              ell=f'Say: "This {noun} is {want}."', tier2='Compare real pencils and towers of cubes.',
              steps=[('They start at the same line.', ''), (f'Look at {end}.', ''), (f'Circle the {want} {noun}.', '')])


# ---------------------------------------------------------------- Compare mass (cubes on two balances)
MASS_THINGS = ['apple', 'ball', 'book', 'melon', 'brick']


def k_cmpmass(lv, rng):
    x, y = rng.sample(MASS_THINGS, 2)
    gap = 3 if sup(lv) else 1
    a, b = rng.sample(range(2, 10), 2)
    while abs(a - b) < gap: a, b = rng.sample(range(2, 10), 2)
    want = 'heavier' if sup(lv) else rng.choice(['heavier', 'lighter'])
    pic = D.side(D.balance(x, 'cubes', 'level', cubes=a), D.balance(y, 'cubes', 'level', cubes=b), gap=30)
    r = [a, b].index(max(a, b) if want == 'heavier' else min(a, b))
    ans = {'type': 'choice', 'options': [f'the {x}', f'the {y}'], 'right': r}
    w = [x, y][r]
    return mk('k_cmpmass', lv, f'Circle the {want} one.', ans, pic, calc=dict(want=want, things=[x, y]), min_h=40,
              mistakes='Circled the other one: more cubes is heavier, fewer cubes is lighter.',
              say='Count the cubes on each balance. More cubes is heavier.', stuck='Touch and count the cubes on each side.',
              ell=f'Say: "The {w} is {want}."', tier2='Balance real things with cubes.',
              steps=[(f'Count the cubes for the {x}.', str(a)), (f'Count the cubes for the {y}.', str(b)),
                     (f'The {w} is {want}.', f'the {w}')])


# ---------------------------------------------------------------- Heavier and lighter (one balance)
PAIRS = [('melon', 'apple'), ('brick', 'feather'), ('book', 'leaf'), ('ball', 'feather'), ('brick', 'ball'), ('melon', 'leaf'),
         ('book', 'feather'), ('apple', 'leaf')]


def k_heavy(lv, rng):
    heavy, light = rng.choice(PAIRS)
    left_heavy = rng.random() < .5
    L, R = (heavy, light) if left_heavy else (light, heavy)
    pic = D.balance(L, R, 'left' if left_heavy else 'right')
    want = 'heavier' if sup(lv) else rng.choice(['heavier', 'lighter'])
    w = heavy if want == 'heavier' else light
    ans = {'type': 'choice', 'options': [f'the {L}', f'the {R}'], 'right': [L, R].index(w)}
    return mk('k_heavy', lv, f'Circle the {want} one.', ans, pic, calc=dict(want=want, sides=[L, R]), min_h=35,
              mistakes='Circled the other one: the heavier side goes down, the lighter side goes up.',
              say='The heavier side goes down. The lighter side goes up.', stuck='Show it with your hands: heavy goes down.',
              ell=f'Say: "The {w} is {want}."', tier2='Hold one thing in each hand. Which hand goes down?',
              steps=[('Look at the balance.', ''), ('The heavier side is down.', f'the {heavy}'), (f'Circle the {want} one.', f'the {w}')])


# ---------------------------------------------------------------- Capacity in cups
def cup_icon(x, y):
    return (f'<g data-cup="1"><path d="M{x},{y} L{x + 4},{y + 28} L{x + 22},{y + 28} L{x + 26},{y} Z" fill="#ffe0b2" '
            f'stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/></g>')


def cups(n, per=5, W=None):
    rows = -(-n // per)
    w = W or 8 + min(n, per) * 34
    x0 = (w - min(n, per) * 34) / 2 + 4
    b = ''.join(cup_icon(x0 + (i % per) * 34, 6 + (i // per) * 38) for i in range(n))
    return svg(w, 10 + rows * 38, b)


def ncups(s): return s.count('data-cup="1"')


def holder(kind, n):
    """the container over the row of cups that fill it (one size for every option)."""
    c = D.container(kind)
    ci = re.sub(r'^<svg[^>]*>|</svg>$', '', c)
    cp = cups(n, 6, 220)
    cpi = re.sub(r'^<svg[^>]*>|</svg>$', '', cp)
    ch = vb(cp)[1]
    return svg(220, 180 + 86, f'<svg x="10" y="0" width="200" height="170" viewBox="0 0 200 170">{ci}</svg>'
                              f'<line x1="10" y1="176" x2="210" y2="176" stroke="#9e9e9e" stroke-width="2"/>'
                              f'<svg x="0" y="182" width="220" height="{ch:.0f}" viewBox="0 0 220 {ch:.0f}">{cpi}</svg>')


def k_cmpcap(lv, rng):
    order = ['bottle', 'jug', 'bucket']
    i, j = sorted(rng.sample(range(3), 2))
    lo = rng.randint(2, 4 if sup(lv) else 5)
    hi = lo + (rng.randint(3, 5) if sup(lv) else rng.randint(1, 4))
    things = [(order[i], lo), (order[j], hi)]
    rng.shuffle(things)
    want = 'greater' if sup(lv) else rng.choice(['greater', 'smaller'])
    n = [t[1] for t in things]
    r = n.index(max(n) if want == 'greater' else min(n))
    ans = {'type': 'circle', 'options': [holder(k, c) for k, c in things], 'right': r}
    return mk('k_cmpcap', lv, f'Circle the one with the {want} capacity.', ans, calc=dict(want=want), min_h=40,
              mistakes='Circled the other one: more cups is a greater capacity.',
              say='Count the cups under each one. More cups: greater capacity.', stuck='Touch and count the cups.',
              ell=f'Say: "{max(n)} cups is more than {min(n)} cups."', tier2='Fill two containers with the same cup.',
              steps=[('Count the cups under each one.', f'{n[0]} and {n[1]}'), (f'Find the {want} capacity.', str(n[r])), ('Circle it.', '')])


def k_cups(lv, rng):
    n = rng.randint(2, 5) if sup(lv) else rng.randint(3, 8)
    kind = 'bottle' if n <= 3 else 'jug' if n <= 6 else 'bucket'
    c = re.sub(r'^<svg[^>]*>|</svg>$', '', D.container(kind))
    cp = cups(n, 4)
    cw, ch = vb(cp)
    H = max(170, ch)
    pic = svg(200 + 50 + cw, H, f'<svg x="0" y="{(H - 170) / 2:.0f}" width="200" height="170" viewBox="0 0 200 170">{c}</svg>'
                                f'{T(225, H / 2 + 14, "=", 44)}'
                                f'<svg x="250" y="{(H - ch) / 2:.0f}" width="{cw:.0f}" height="{ch:.0f}" viewBox="0 0 {cw:.0f} {ch:.0f}">'
                                + re.sub(r'^<svg[^>]*>|</svg>$', '', cp) + '</svg>')
    return mk('k_cups', lv, f'How many cups fill the {kind}?', base.dig(n), pic, calc=dict(n=n), min_h=30,
              mistakes=f'{n - 1} or {n + 1}: missed a cup or counted one twice.',
              say='Count the full cups.', stuck='Touch each cup as you count.',
              ell=f'Say: "{n} cups fill the {kind}."', tier2='Fill a real pitcher with cups of water or sand.',
              steps=[('Touch and count each cup.', f'1 … {n}'), (f'{n} cups fill the {kind}.', str(n))])


# ---------------------------------------------------------------- Volume: glasses
def water_y(s):
    m = re.search(r'<path d="M[-\d.]+,([-\d.]+) [^"]*" fill="#8cc8f0"', s)
    return float(m.group(1)) if m else 1e9      # no water: lowest of all


def lab_glass(level, lab):
    g = re.sub(r'^<svg[^>]*>|</svg>$', '', D.glass(level))
    return svg(138, 214, f'<svg x="0" y="0" width="138" height="174" viewBox="0 0 138 174">{g}</svg>{T(69, 206, lab, 28)}')


def k_cmpvol(lv, rng):
    if sup(lv):
        a, b = rng.sample([.2, .3, .8, .9, 1], 2)
        while abs(a - b) < .5: a, b = rng.sample([.2, .3, .8, .9, 1], 2)
        r = [a, b].index(max(a, b))
        ans = {'type': 'circle', 'options': [D.glass(a), D.glass(b)], 'right': r}
        return mk('k_cmpvol', lv, 'Circle the glass with more water.', ans, calc=dict(form='circle'), min_h=30,
                  mistakes='Circled the glass with less water.', say='Look at the water. Which glass has more?',
                  stuck='Pour water into two same cups and compare.', ell='Say: "This glass has more water."',
                  tier2='Pour and compare water in two same cups.',
                  steps=[('Look at the water in each glass.', ''), ('Find the one with more.', ''), ('Circle it.', '')])
    a, b = rng.sample([.2, .35, .5, .65, .8, .95], 2)
    pic = D.side(lab_glass(a, 'A'), lab_glass(b, 'B'), gap=40)
    w = 'more' if a > b else 'less'
    o = ['more', 'less']
    return mk('k_cmpvol', lv, 'Glass A has ___ water than glass B. Circle the word.', {'type': 'circle', 'options': o, 'right': o.index(w)},
              pic, calc=dict(form='word'), min_h=30, mistakes='Mixed up more and less: compared B with A.',
              say='Look at glass A first. Does it have more water than B?', stuck='Point to the water line in A, then in B.',
              ell=f'Say: "Glass A has {w} water than glass B."', tier2='Pour water into two same glasses.',
              steps=[('Look at the water in glass A.', ''), ('Look at the water in glass B.', ''), (f'A has {w} water.', w)])


FULL = {'full': 1, 'nearly full': .8, 'nearly empty': .15, 'empty': 0}


def k_full(lv, rng):
    if sup(lv):
        want = rng.choice(['full', 'empty'])
        names = ['full', 'empty']
    else:
        want = rng.choice(list(FULL))
        names = [want] + rng.sample([k for k in FULL if k != want], 2)
    rng.shuffle(names)
    levels = [FULL[k] for k in names]
    ans = {'type': 'circle', 'options': [D.glass(x) for x in levels], 'right': names.index(want)}
    return mk('k_full', lv, f'Circle the {want} glass.', ans, calc=dict(want=want, levels=levels), min_h=30,
              mistakes='Mixed up full, nearly full, nearly empty and empty.',
              say='Full: to the top. Nearly full: close to the top. Nearly empty: a little at the bottom. Empty: none.',
              stuck='Fill a real cup a little at a time.', ell=f'Say: "This glass is {want}."',
              tier2='Fill and empty real cups with water or sand.',
              steps=[('Look at the water in each glass.', ''), (f'Find the {want} one.', ''), ('Circle it.', '')])


# ---------------------------------------------------------------- Money
def coin_same(v, r=40):
    """a coin with its value; every coin the same size, so only the number tells them apart."""
    c = r + 6
    return svg(2 * c, 2 * c, f'<circle cx="{c}" cy="{c}" r="{r}" fill="#e0e0e0" stroke="#333" stroke-width="2.6"/>'
                             f'<circle cx="{c}" cy="{c}" r="{r - 6}" fill="none" stroke="#9e9e9e" stroke-width="1.4"/>'
                             f'<text class="cn" x="{c}" y="{c + 8}" {F} font-size="24" font-weight="700" fill="{INK}" text-anchor="middle">{v} dh</text>')


def note_same(v):
    return svg(140, 82, D.note(7, 7, v))


def val(s):
    t = re.search(r'class="cn"[^>]*>(?:QR )?(\d+)', s)
    return int(t.group(1))


def k_coinsum(lv, rng):
    if sup(lv):
        v = rng.choice([1, 1, 10])
        n = rng.randint(2, 6) if v == 1 else rng.randint(2, 3)
    else:
        v = rng.choice([5, 10])
        n = rng.randint(2, 5)
    pic = D.money(coins=[v] * n)
    tot = v * n
    seq = ', '.join(str(v * (i + 1)) for i in range(n))
    return mk('k_coinsum', lv, f'Count in {v}s. How much money?', base.dig(tot, 'dh'), pic, calc=dict(v=v, n=n), min_h=22,
              mistakes=f'{n}: counted the coins, not their value.',
              say=f'Each coin is {v} dh. Count in {v}s.', stuck=f'Touch each coin and say {seq}.',
              ell=f'Say: "{tot} dirhams."', tier2='Count real coins or play coins.',
              steps=[(f'Each coin is {v} dh.', str(v)), (f'Count in {v}s.', seq), (f'{tot} dirhams.', f'{tot} dh')])


def k_coinrec(lv, rng):
    vals = rng.sample([1, 5, 10, 25, 50], 2 if sup(lv) else 3)
    if not sup(lv) and rng.random() < .3:
        want = max(vals); p = 'Circle the coin worth the most.'
        calc = dict(want='most')
    else:
        want = vals[0]; p = f'Circle the {want} dh coin.'
        calc = dict(want=want)
    rng.shuffle(vals)
    ans = {'type': 'circle', 'options': [coin_same(x) for x in vals], 'right': vals.index(want)}
    return mk('k_coinrec', lv, p, ans, calc=calc, min_h=20,
              mistakes='Circled another coin: read the number on each coin.',
              say='Read the number on each coin. That is its value.', stuck='Point to each coin and read its number.',
              ell=f'Say: "This is a {want} dirham coin."', tier2='Sort real or play coins by value.',
              steps=[('Read the number on each coin.', ', '.join(f'{x} dh' for x in vals)), (f'Find {want} dh.', f'{want} dh'), ('Circle it.', '')])


def k_notes(lv, rng):
    vals = rng.sample([1, 5, 10, 50, 100], 2 if sup(lv) else 3)
    if not sup(lv) and rng.random() < .35:
        vals = vals[:2]
        want = max(vals); p = 'Circle the note worth more.'
        calc = dict(want='most')
    else:
        want = vals[0]; p = f'Circle the QR {want} note.'
        calc = dict(want=want)
    rng.shuffle(vals)
    ans = {'type': 'circle', 'options': [note_same(x) for x in vals], 'right': vals.index(want)}
    return mk('k_notes', lv, p, ans, calc=calc, min_h=20,
              mistakes='Circled another note: read the number on each note.',
              say='Read the number on each note. A greater number is worth more.', stuck='Point to each note and read its number.',
              ell=f'Say: "This is a QR {want} note."', tier2='Sort play notes from least to most.',
              steps=[('Read the number on each note.', ', '.join(f'QR {x}' for x in vals)), (f'Find QR {want}.', f'QR {want}'), ('Circle it.', '')])


# ---------------------------------------------------------------- Days and months
DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November',
          'December']


def strip(names, per, cw=96, fs=24):
    rows = -(-len(names) // per)
    b = ''
    for i, nm in enumerate(names):
        x, y = 4 + (i % per) * cw, 4 + (i // per) * 58
        b += (f'<rect x="{x}" y="{y}" width="{cw - 6}" height="50" rx="8" fill="#e3f2fd" stroke="#333" stroke-width="2"/>'
              + T(x + (cw - 6) / 2, y + 34, nm[:3], fs))
    return svg(8 + per * cw - 6, 8 + rows * 58 - 8, b)


def _seq_q(lv, rng, names, unit):
    n = len(names)
    if unit == 'day':
        forms = ['after', 'before', 'tomorrow', 'yesterday']
    else:
        forms = ['after', 'before', 'after', 'before', 'first', 'last']
    f = rng.choice(forms)
    i = rng.randrange(n)
    if f in ('first', 'last'):
        k = 0 if f == 'first' else n - 1
        p = f'Circle the {f} month of the year.'
    else:
        k = (i + (1 if f in ('after', 'tomorrow') else -1)) % n
        if f in ('after', 'before'): p = f'Circle the {unit} {f} {names[i]}.'
        else: p = f'Today is {names[i]}. Circle {f}.'
    right = names[k]
    near = [names[(k + 2) % n], names[(k - 2) % n]] if f in ('first', 'last') else [names[i], names[(2 * k - i) % n]]
    wrong = [w for w in dict.fromkeys(near) if w != right][:1 if sup(lv) else 2]
    o, r = opts_of(rng, right, wrong)
    return p, o, r, dict(form=f, i=i, unit=unit), right


def k_days(lv, rng):
    p, o, r, calc, right = _seq_q(lv, rng, DAYS, 'day')
    pic = strip(DAYS, 7) if sup(lv) else ''
    return mk('k_days', lv, p, {'type': 'choice', 'options': o, 'right': r}, pic, calc=calc, min_h=16,
              mistakes='Circled the day on the other side: mixed up before (yesterday) and after (tomorrow).',
              say='Sunday, Monday, Tuesday, Wednesday, Thursday, Friday, Saturday. Then Sunday again.',
              stuck='Sing the days and point along the week.', ell=f'Say: "{right}."', tier2='Move a peg along a week chart each day.',
              steps=[('Say the days in order.', 'Sunday … Saturday'), ('Find the day.', right), ('Circle it.', '')])


def k_months(lv, rng):
    p, o, r, calc, right = _seq_q(lv, rng, MONTHS, 'month')
    pic = strip(MONTHS, 6) if sup(lv) else ''
    return mk('k_months', lv, p, {'type': 'choice', 'options': o, 'right': r}, pic, calc=calc, min_h=20,
              mistakes='Circled the month on the other side: mixed up before and after.',
              say='January is first. December is last. Say them in order.', stuck='Sing the months and point along the year.',
              ell=f'Say: "{right}."', tier2='Find each child\'s birthday month on a class chart.',
              steps=[('Say the months in order.', 'January … December'), ('Find the month.', right), ('Circle it.', '')])


# ---------------------------------------------------------------- Hours, minutes and seconds
ACTS = {'Blink': 'seconds', 'Clap 1 time': 'seconds', 'Jump 1 time': 'seconds',
        'Brush your teeth': 'minutes', 'Wash your hands': 'minutes', 'Eat a snack': 'minutes',
        'Sleep at night': 'hours', 'A school day': 'hours'}
UNITS = ['seconds', 'minutes', 'hours']
ICON_ACT = {'Blink': 'eye', 'Brush your teeth': 'brush', 'Sleep at night': 'bed'}


def act_icon(kind):
    k = f'stroke="{INK}" stroke-width="3" stroke-linejoin="round"'
    if kind == 'eye':
        b = (f'<path d="M20,60 Q80,10 140,60 Q80,110 20,60 Z" fill="#ffffff" {k}/>'
             f'<circle cx="80" cy="60" r="20" fill="#6d4c41" {k}/><circle cx="80" cy="60" r="8" fill="{INK}"/>')
    elif kind == 'brush':
        b = (f'<rect x="20" y="64" width="120" height="14" rx="7" fill="#4fa3e0" {k}/>'
             f'<rect x="96" y="40" width="40" height="24" rx="4" fill="#ffffff" {k}/>'
             + ''.join(f'<line x1="{102 + 8 * i}" y1="42" x2="{102 + 8 * i}" y2="62" stroke="#9e9e9e" stroke-width="2"/>' for i in range(4)))
    else:
        b = (f'<rect x="20" y="66" width="120" height="28" rx="4" fill="#90caf9" {k}/>'
             f'<rect x="26" y="52" width="38" height="18" rx="6" fill="#ffffff" {k}/>'
             f'<path d="M112,10 A20,20 0 1 0 130,40 A15,15 0 1 1 112,10 Z" fill="#fdd835" {k}/>')
    return svg(160, 110, b)


def k_hms(lv, rng):
    if sup(lv):
        act = rng.choice(list(ICON_ACT))
        u = ACTS[act]
        o, r = opts_of(rng, u, [rng.choice([x for x in UNITS if x != u])])
        return mk('k_hms', lv, f'{act}. Circle the unit.', {'type': 'choice', 'options': o, 'right': r}, act_icon(ICON_ACT[act]),
                  calc=dict(act=act), min_h=20, mistakes='Picked a unit that is much too long or too short.',
                  say='A second is very short. A minute is longer. An hour is very long.', stuck='Act it out and count.',
                  ell=f'Say: "{act}: {u}."', tier2='Time real things with a sand timer.',
                  steps=[('Think: is it very quick, or very long?', ''), ('Choose the unit.', u), ('Circle it.', '')])
    if rng.random() < .3:
        a, b = sorted(rng.sample(range(3), 2))
        o = [f'1 {UNITS[a][:-1]}', f'1 {UNITS[b][:-1]}']
        rng.shuffle(o)
        r = o.index(f'1 {UNITS[b][:-1]}')
        return mk('k_hms', lv, 'Circle the longer time.', {'type': 'choice', 'options': o, 'right': r}, calc=dict(pair=o),
                  mistakes='Circled the shorter time.', say='A second is shorter than a minute. A minute is shorter than an hour.',
                  stuck='Clap for 1 second. Then wait 1 minute.', ell=f'Say: "{o[r]} is longer."', tier2='Use a sand timer.',
                  steps=[('Second, minute, hour: shortest to longest.', ''), ('Find the longer one.', o[r]), ('Circle it.', '')])
    act = rng.choice(list(ACTS))
    u = ACTS[act]
    return mk('k_hms', lv, f'{act}. Circle the unit.', {'type': 'choice', 'options': list(UNITS), 'right': UNITS.index(u)},
              calc=dict(act=act), mistakes='Picked a unit that is much too long or too short.',
              say='A second is very short. A minute is longer. An hour is very long.', stuck='Act it out and count.',
              ell=f'Say: "{act}: {u}."', tier2='Time real things with a sand timer.',
              steps=[('Think: is it very quick, or very long?', ''), ('Choose the unit.', u), ('Circle it.', '')])


# ---------------------------------------------------------------- Clocks
def k_hour(lv, rng):
    h = rng.randint(1, 12)
    if sup(lv):
        h2 = rng.choice([x for x in range(1, 13) if min(abs(x - h), 12 - abs(x - h)) >= 2 and x != 12 - h % 12])
        hs = [h, h2]; rng.shuffle(hs)
        ans = {'type': 'circle', 'options': [D.clock(x, 0, key=True) for x in hs], 'right': hs.index(h)}
        return mk('k_hour', lv, f"Circle {h} o'clock.", ans, calc=dict(want=[h, 0]), min_h=45,
                  mistakes='Circled the other clock: read the short hand for the hour.',
                  say="O'clock: the long hand points to 12. The short hand points to the hour.", stuck="Show o'clock on a geared clock.",
                  ell=f'Say: "{h} o\'clock."', tier2="Make o'clock times on a clock.",
                  steps=[('The long hand points to 12.', '12'), (f'Find the short hand on {h}.', str(h)), ('Circle that clock.', '')])
    return mk('k_hour', lv, 'What time is it?', base.dig(str(h), "o'clock"), D.clock(h, 0), calc=dict(), min_h=45,
              mistakes='12: read the long hand. Read the short hand for the hour.',
              say="The short hand shows the hour. The long hand is on 12: o'clock.", stuck="Show the time on a geared clock.",
              ell=f'Say: "It is {h} o\'clock."', tier2="Make o'clock times on a clock.",
              steps=[('The long hand points to 12.', "o'clock"), ('Read the short hand.', str(h)), (f"It is {h} o'clock.", str(h))])


def k_half(lv, rng):
    h = rng.randint(1, 12)
    nxt = h % 12 + 1
    if sup(lv):
        other = rng.choice([(h, 0), (nxt, 30)])
        ts = [(h, 30), other]; rng.shuffle(ts)
        ans = {'type': 'circle', 'options': [D.clock(a, b, key=True) for a, b in ts], 'right': ts.index((h, 30))}
        return mk('k_half', lv, f'Circle half past {h}.', ans, calc=dict(want=[h, 30]), min_h=45,
                  mistakes='Circled the other clock: half past has the long hand on 6.',
                  say=f'Half past: the long hand points to 6. The short hand is between {h} and {nxt}.',
                  stuck='Show half past on a geared clock.', ell=f'Say: "half past {h}."', tier2='Make half past times on a clock.',
                  steps=[('The long hand points to 6.', '6'), (f'The short hand is just past {h}.', str(h)), ('Circle that clock.', '')])
    return mk('k_half', lv, 'What time is it?', base.dig(str(h), prefix='half past'), D.clock(h, 30), calc=dict(), min_h=45,
              mistakes=f'{nxt}: read the next number. The short hand has just passed {h}.',
              say='The long hand is on 6: half past. The short hand has just passed the hour.', stuck='Show half past on a geared clock.',
              ell=f'Say: "It is half past {h}."', tier2='Make half past times on a clock.',
              steps=[('The long hand points to 6.', 'half past'), (f'The short hand is between {h} and {nxt}.', str(h)),
                     (f'It is half past {h}.', str(h))])


# ---------------------------------------------------------------- Sort into categories
SORT_KINDS = ['apple', 'star', 'cookie', 'banana']


def k_sortcount(lv, rng):
    ka, kb = rng.sample(SORT_KINDS, 2)
    if sup(lv):
        a, b = rng.randint(1, 4), rng.randint(1, 4)
        pic = KP.groups2(a, b, ka, kb)
        q = 'all'
    else:
        a, b = rng.randint(2, 5), rng.randint(2, 5)
        ks = [ka] * a + [kb] * b
        rng.shuffle(ks)
        pic = KP.row_mixed(ks)
        q = rng.choice(['all', 'all', ka])
    n = a + b if q == 'all' else a
    p = 'How many in all?' if q == 'all' else f'How many {KP.NOUN[q][1]}?'
    pa, pb = KP.NOUN[ka][1], KP.NOUN[kb][1]
    return mk('k_sortcount', lv, p, base.dig(n), pic, calc=dict(q=q), min_h=KP.minh(pic),
              mistakes=f'{a} or {b}: counted only one group.' if q == 'all' else f'{a + b}: counted both kinds.',
              say=f'Sort them: {pa} and {pb}. Count each group.' + (' Then put the groups together.' if q == 'all' else ''),
              stuck='Touch and count one kind, then the other.',
              ell=f'Say: "{a} {pa}, {b} {pb}."', tier2='Sort real objects into two hoops and count.',
              steps=[(f'Count the {pa}.', str(a)), (f'Count the {pb}.', str(b))]
              + ([('Put the groups together.', f'{a} + {b} = {a + b}')] if q == 'all' else [(f'There are {a} {pa}.', str(a))]))


GEN = {k: globals()[k] for k in SKILLS}


def make(skill, grade, level, rng, title=''):
    if skill in GEN:
        it = GEN[skill](level, rng)
        it['skill'] = skill
        return it
    it = base.make(skill, grade, level, rng, title)
    if (it.get('picture') or any('<svg' in str(o) for o in it['answer'].get('options', []))) and not it.get('min_h_mm'):
        it['min_h_mm'] = 25
    return it


# ---------------------------------------------------------------- solve: work the answer out again
def _hands(s): return base._hands(s)


def solve(it):
    sk, c, a, pic = it['skill'], it['calc'], it['answer'], it.get('picture', '')
    opts = a.get('options', [])
    if sk not in GEN: return base.solve(it)
    if sk == 'k_events':
        idx = [EVENTS.index(re.search(r'data-ev="([^"]+)"', o).group(1)) for o in opts]
        w = c['want']
        if w == 'first': return idx.index(min(idx))
        if w == 'last': return idx.index(max(idx))
        rel, ev = w.split(':')
        x = EVENTS.index(ev)
        ok = [i for i, v in enumerate(idx) if (v < x if rel == 'before' else v > x)]
        return ok[0] if len(ok) == 1 else -1
    if sk == 'k_cmplen':
        if c['towers']: v = [o.count('fill="#4fa3e0"') for o in opts]
        else:
            v = []
            for o in opts:
                g = re.search(r'<g class="obj">(.*?)</g>', o, re.S).group(1)
                x0, x1 = base._xextent(g); v.append(x1 - x0)
        return v.index(max(v) if c['want'] in ('longer', 'taller') else min(v))
    if sk == 'k_cmpmass':
        v = [p.count('fill="#d62828"') for p in parts(pic)]
        return v.index(max(v) if c['want'] == 'heavier' else min(v))
    if sk == 'k_heavy':
        y1, y2 = re.search(r'<line x1="[\d.]+" y1="([\d.]+)" x2="[\d.]+" y2="([\d.]+)" stroke="#222" stroke-width="7"', pic).groups()
        down = 0 if float(y1) > float(y2) else 1
        return down if c['want'] == 'heavier' else 1 - down
    if sk == 'k_cmpcap':
        v = [ncups(o) for o in opts]
        return v.index(max(v) if c['want'] == 'greater' else min(v))
    if sk == 'k_cups': return str(ncups(pic))
    if sk == 'k_cmpvol':
        if c['form'] == 'circle':
            y = [water_y(o) for o in opts]; return y.index(min(y))
        ya, yb = [water_y(p) for p in parts(pic)]
        return opts.index('more' if ya < yb else 'less')
    if sk == 'k_full':
        return c['levels'].index(FULL[c['want']])
    if sk == 'k_coinsum':
        return f'{sum(int(x) for x in re.findall(r">(\d+) dh</text>", pic)):,}'
    if sk in ('k_coinrec', 'k_notes'):
        v = [val(o) for o in opts]
        return v.index(max(v) if c['want'] == 'most' else c['want'])
    if sk in ('k_days', 'k_months'):
        names = DAYS if sk == 'k_days' else MONTHS
        f, i = c['form'], c['i']
        k = 0 if f == 'first' else len(names) - 1 if f == 'last' else (i + (1 if f in ('after', 'tomorrow') else -1)) % len(names)
        return opts.index(names[k])
    if sk == 'k_hms':
        if 'pair' in c:
            mins = [{'second': 1, 'minute': 60, 'hour': 3600}[o.split()[1]] for o in opts]
            return mins.index(max(mins))
        return opts.index(ACTS[c['act']])
    if sk in ('k_hour', 'k_half'):
        if a['type'] == 'circle': return [_hands(o) for o in opts].index(tuple(c['want']))
        h, m = _hands(pic)
        return str(h)
    if sk == 'k_sortcount':
        return str(KP.count(pic) if c['q'] == 'all' else KP.count(pic, c['q']))
    raise KeyError(sk)
