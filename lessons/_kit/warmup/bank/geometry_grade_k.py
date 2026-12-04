"""Geometry bank, Kindergarten lessons (warmups-all, Phase 2, per-grade module). Contract: bank/__init__.py.

The 13 K lessons (lessons/_kit/defs/k_*.py). The base module (geometry.py) already makes the shape and position
questions, so these lessons reuse it: name 2D shapes (Recognize and name, Sort 2D shapes), name 3D shapes (Recognize
and name, both Sort 3D lessons), above and below (rel) and turns (turnsize). This module adds the K lessons the base
could not make, or made a question for another lesson:
  Ordinal numbers           a line of shapes from the front: the star is 1st, 2nd, 3rd ...
  Compose shapes            a big shape made of small shapes: how many triangles (squares)?
  Forwards and backwards    a car on a track and a dot: forwards or backwards? how many squares?
  Left and right            2 shapes side by side: the heart is on the left or the right?
  Patterns                  a repeating shape pattern: circle what comes next
  Build and draw shapes     how many sides (Core); circle the shape (Support)
Kindergarten children barely read: the picture carries the question, the words are few, and the instructional
assistant reads each one aloud. Pictures are our own (addsub_grade_k_pics.py, geometry_draw.py). solve() reads the
picture again (positions, pieces, the pattern) and works the answer out from it.
"""
from . import addsub_grade_k_pics as KP
from . import geometry as base

SKILLS = {
    'k_ordinal': 'a line of shapes from the front: which place is the shape in (1st, 2nd, 3rd ...)',
    'k_compose': 'a big shape made of small shapes: how many small shapes',
    'k_fwdback': 'a car on a track: forwards or backwards to the dot, and how many squares',
    'k_leftright': 'two shapes side by side: is the shape on the left or the right',
    'k_pattern': 'a repeating shape pattern: circle what comes next',
    'k_build': 'how many sides does the shape have (Support: circle the shape)',
}
READ = 'The instructional assistant reads the question aloud and points to the picture.'
ORD = ['1st', '2nd', '3rd', '4th', '5th']
FLAT = ['circle', 'triangle', 'square', 'star', 'heart']


def skill_of(title, grade):
    t = title.lower()
    for k, v in [('ordinal', 'k_ordinal'), ('compose', 'k_compose'), ('forwards', 'k_fwdback'), ('left and right', 'k_leftright'),
                 ('pattern', 'k_pattern'), ('build and draw', 'k_build'), ('above', 'rel'), ('turn', 'turnsize'),
                 ('3d', 'name3d'), ('3-d', 'name3d'), ('2d', 'name2d'), ('2-d', 'name2d')]:
        if k in t: return v
    raise NotImplementedError(f'geometry K: {title!r}')


def S(text, change=''): return {'text': text, 'change': str(change)}


def mk(skill, level, prompt, answer, pic='', read=None, mistakes='', say='', stuck='', ell='', tier2='', calc=None, steps=None):
    it = base.mk(skill, 'K', level, prompt, answer, pic, bool(pic), read or prompt, mistakes, say, stuck, READ + ' ' + ell,
                 tier2 or 'Act it out with real shapes, toys or children first, then answer.', calc, steps)
    svgs = [pic] + [o for o in answer.get('options', []) if str(o).lstrip().startswith('<svg')]
    if any(svgs): it['min_h_mm'] = max(KP.minh(x) for x in svgs if x)
    return it


def circle(opts, right): return {'type': 'circle', 'options': opts, 'right': right}


def digits(v): return {'type': 'digits', 'value': str(v)}


# ---------------------------------------------------------------- ordinal numbers
def ordinal(level, rng):
    s = level == 'Support'
    n = 3 if s else 5
    kinds = rng.sample(FLAT, n)
    p = rng.randint(1, n)                                         # place, 1 = front
    want = kinds[p - 1]
    if s: near = [q for q in (p - 1, p + 1) if 1 <= q <= n]; opts = sorted([p, rng.choice(near)])
    else: lo = rng.randint(max(1, p - 2), min(p, n - 2)); opts = [lo, lo + 1, lo + 2]
    return mk('k_ordinal', level, f'The {want} is', circle([ORD[q - 1] for q in opts], opts.index(p)), KP.line_up(kinds),
              read=f'The line starts at the front. Count from the front. Is the {want} ' + ' or '.join(ORD[q - 1] for q in opts) + '?',
              mistakes=f'{ORD[n - p]}: counted from the back, not the front.' if n - p + 1 != p else 'Started counting at the wrong end.',
              say='Start at the front. Point and say: 1st, 2nd, 3rd ...', stuck='Line up toys (or children) at a door. Count them from the front: 1st, 2nd, 3rd.',
              ell='Point and say "1st, 2nd, 3rd". Student points to each and repeats.',
              calc=dict(v='ord', want=want),
              steps=[S('Find the front.'), S('Count from the front: 1st, 2nd, 3rd ...'), S(f'The {want} is {ORD[p - 1]}.', ORD[p - 1])])


# ---------------------------------------------------------------- compose shapes from smaller shapes
COMPOSED = {'square2': ('triangle', 'a square'), 'rect2': ('square', 'a rectangle'), 'rect3': ('square', 'a rectangle'),
            'square4': ('square', 'a big square'), 'hex6': ('triangle', 'a hexagon'), 'tri4': ('triangle', 'a big triangle')}


def compose(level, rng):
    s = level == 'Support'
    kind = rng.choice(['square2', 'rect2', 'rect3'] if s else ['square4', 'hex6', 'tri4', 'rect3'])
    small, big = COMPOSED[kind]
    pic = KP.composed(kind)
    n = KP.pieces(pic, small)
    return mk('k_compose', level, f'How many {small}s?', digits(n), pic,
              read=f'This is {big}. It is made of small {small}s. How many {small}s?',
              mistakes=f'{n + 1} or {n - 1}: counted one twice or missed one.' + ('' if s else ' Or counted the big shape as 1.'),
              say=f'Touch each small {small} and count.', stuck='Build the shape with real pattern blocks. Count the blocks.',
              ell=f'Say "{small}". Student touches each one and counts.',
              calc=dict(v='pieces', small=small),
              steps=[S(f'Find the small {small}s.'), S('Touch and count each one.', f'1 … {n}'), S(f'{n} {small}s.', n)])


# ---------------------------------------------------------------- forwards and backwards
def fwdback(level, rng):
    s = level == 'Support'
    n = 5 if s else 7
    car = rng.randint(1, n)
    dot = rng.choice([d for d in range(1, n + 1) if d != car and abs(d - car) <= (3 if s else 5)])
    pic = KP.track(n, car, dot)
    way = 'forwards' if dot > car else 'backwards'
    if s or rng.random() < .4:
        opts = ['forwards', 'backwards']
        return mk('k_fwdback', level, 'To the dot:', circle(opts, opts.index(way)), pic,
                  read='The car faces this way. To get to the dot, does it go forwards or backwards?',
                  mistakes='Mixed up forwards and backwards: forwards is the way the car faces.',
                  say='Which way does the car face? Forwards is that way.', stuck='Walk forwards and backwards with the student. Then push a toy car.',
                  ell='Walk and say "forwards", step back and say "backwards". Student copies.',
                  calc=dict(v='way'),
                  steps=[S('The car faces this way.'), S('Where is the dot?'), S(f'The car goes {way}.', way)])
    m = abs(dot - car)
    return mk('k_fwdback', level, f'How many squares {way}?', digits(m), pic,
              read=f'The car goes {way} to the dot. How many squares does it move?',
              mistakes=f'{m + 1}: counted the square the car is on.',
              say='Move one square at a time. Do not count the square the car is on.', stuck='Push a toy car along squares on the floor. Count each move.',
              ell=f'Say "{way}". Student moves a finger one square at a time and counts.',
              calc=dict(v='moves', way=way),
              steps=[S(f'The car goes {way}.', way), S('Count the moves, one square at a time.', f'1 … {m}'), S(f'{m} squares {way}.', m)])


# ---------------------------------------------------------------- left and right
def leftright(level, rng):
    s = level == 'Support'
    a, b = rng.sample(['circle', 'square', 'triangle'] if s else FLAT, 2)
    want = rng.choice([a, b])
    side = 'left' if want == a else 'right'
    opts = ['left', 'right']
    return mk('k_leftright', level, f'The {want} is on the', circle(opts, opts.index(side)), KP.side_by_side(a, b),
              read=f'Look at the 2 shapes. Is the {want} on the left or on the right?',
              mistakes='Mixed up left and right.',
              say='Hold up your left hand. Your thumb and finger make an L. Left is that side.',
              stuck='Put 2 toys on the table in front of the student. Touch the one on the left, then the right.',
              ell='Wave the left hand: "left". Wave the right hand: "right". Student copies.',
              calc=dict(v='side', want=want),
              steps=[S(f'Find the {want}.'), S('Left hand side or right hand side?'), S(f'It is on the {side}.', side)])


# ---------------------------------------------------------------- patterns
def pattern(level, rng):
    s = level == 'Support'
    unit_kind = 'AB' if s else rng.choice(['AB', 'ABB', 'ABC', 'AAB'])
    ks = rng.sample(FLAT, len(set(unit_kind)))
    unit = [ks['ABC'.index(ch)] for ch in unit_kind]
    shown = (unit * 4)[:max(5, 2 * len(unit) + (1 if s else rng.choice([0, 1])))]
    nxt = unit[len(shown) % len(unit)]
    others = [k for k in ks if k != nxt] + [k for k in FLAT if k not in ks]
    opt_k = [nxt] + others[:1 if s else 2]
    rng.shuffle(opt_k)
    return mk('k_pattern', level, 'What comes next?', circle([KP.shape_alone(k) for k in opt_k], opt_k.index(nxt)), KP.pattern(shown),
              read='Say the pattern. Which shape goes in the empty box? Circle it.',
              mistakes='Picked the shape that came last again: say the pattern out loud.',
              say='Say the pattern: ' + ', '.join(shown) + ', ...', stuck='Make the pattern with real shapes or colored blocks. Say it. What comes next?',
              ell='Point and say each shape name. Clap on each one.',
              calc=dict(v='next'),
              steps=[S('Say the pattern.'), S('Find the part that repeats.', ', '.join(unit)), S(f'Next: {nxt}.', nxt)])


# ---------------------------------------------------------------- build and draw shapes
def build(level, rng):
    if level == 'Support':
        return base.name2d('K', level, rng)
    it = base.sides2d('K', 'Support', rng, what='sides')                     # simple shapes, drawn plain, sides only
    it['level'] = level
    it['skill'] = 'sides2d'
    return it


def _mix(it, rng):
    """the base's Support turn has its right arrow always in the middle: put the choices in a random order."""
    a = it['answer']
    order = list(range(len(a['options']))); rng.shuffle(order)
    a['options'], a['right'] = [a['options'][i] for i in order], order.index(a['right'])
    return it


MAKERS = {'k_ordinal': ordinal, 'k_compose': compose, 'k_fwdback': fwdback, 'k_leftright': leftright, 'k_pattern': pattern,
          'k_build': build, 'rel': lambda l, r: base.rel('K', l, r), 'turnsize': lambda l, r: _mix(base.turnsize('K', l, r), r),
          'name2d': lambda l, r: base.name2d('K', l, r), 'name3d': lambda l, r: base.name3d('K', l, r)}


def make(skill, grade, level, rng, title=''):
    if skill not in MAKERS: raise NotImplementedError(f'geometry K skill {skill}')
    return MAKERS[skill](level, rng)


# ---------------------------------------------------------------- solve: read the picture again
def solve(it):
    c = it.get('calc') or {}
    if it['skill'] not in SKILLS: return base.solve(it)
    a, pic = it['answer'], it.get('picture', '') or ''
    v = c['v']
    if v == 'ord':
        sh = KP.shapes_of(pic)
        xs = sorted(x for _, x in sh)                      # the front is on the left
        x = [x for k, x in sh if k == c['want']]
        if len(x) != 1: raise ValueError('shape not once in the line')
        return a['options'].index(ORD[xs.index(x[0])])
    if v == 'pieces':
        return str(KP.pieces(pic, c['small']))
    if v in ('way', 'moves'):
        import re
        car = int(re.search(r'data-car="(\d+)"', pic).group(1)); dot = int(re.search(r'data-dot="(\d+)"', pic).group(1))
        way = 'forwards' if dot > car else 'backwards'     # the car faces right
        if v == 'way': return a['options'].index(way)
        if way != c['way']: raise ValueError('direction')
        return str(abs(dot - car))
    if v == 'side':
        sh = KP.shapes_of(pic)
        x = dict(sh)[c['want']]
        other = [xx for k, xx in sh if k != c['want']][0]
        return a['options'].index('left' if x < other else 'right')
    if v == 'next':
        seq = [k for k, _ in KP.shapes_of(pic)]
        per = next(p for p in range(1, len(seq)) if all(seq[i] == seq[i % p] for i in range(len(seq))) and len(seq) >= 2 * p)
        want = seq[len(seq) % per]
        good = [i for i, o in enumerate(a['options']) if [k for k, _ in KP.shapes_of(o)] == [want]]
        if len(good) != 1: raise ValueError('options')
        return good[0]
    raise KeyError(v)
