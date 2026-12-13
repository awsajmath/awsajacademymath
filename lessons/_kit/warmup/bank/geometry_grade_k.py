"""Geometry bank, Kindergarten lessons (warmups-all, Phase 2, per-grade module). Contract: bank/__init__.py.

The 13 K lessons (lessons/_kit/defs/k_*.py). The base module (geometry.py) already makes the shape and position
questions, so the two Recognize and name lessons reuse it (name2d, name3d). This module adds the K lessons the base
could not make, or made a question for another lesson:
  Above and below           a star and a square: the star is above or below? (the base also asked "next to")
  Describe turns            a start arrow and an end arrow: quarter, half or full turn? (the base asked for a direction)
  Sort 2D shapes            a group of one kind: circle the label (the base asked to name one shape)
  Sort 3D shapes (both)     two of one kind and one other: circle the odd one out (the base asked to name one shape)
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
import re

from . import addsub_grade_k_pics as KP
from . import geometry as base
from . import geometry_draw as GD
from . import muldiv_pics as MP

SKILLS = {
    'k_ordinal': 'a line of shapes from the front: which place is the shape in (1st, 2nd, 3rd ...)',
    'k_compose': 'a big shape made of small shapes: how many small shapes',
    'k_fwdback': 'a car on a track: forwards or backwards to the dot, and how many squares',
    'k_leftright': 'two shapes side by side: is the shape on the left or the right',
    'k_pattern': 'a repeating shape pattern: circle what comes next',
    'k_build': 'how many sides does the shape have (Support: circle the shape)',
    'k_rel': 'a star and a square: the star is above or below the square',
    'k_turn': 'a start arrow and an end arrow: circle the turn (quarter, half, full)',
    'k_sort2d': 'a group of one kind of 2D shape: circle the label for the group',
    'k_sort3d': 'three 3D shapes: circle the odd one out',
    'k_equalparts': 'equal parts: circle the shape with equal parts (the same size), or 2 groups: equal or not equal',
}
READ = 'The instructional assistant reads the question aloud and points to the picture.'
ORD = ['1st', '2nd', '3rd', '4th', '5th']
FLAT = ['circle', 'triangle', 'square', 'star', 'heart']


def skill_of(title, grade):
    t = title.lower()
    for k, v in [('equal parts', 'k_equalparts'), ('sort 2d', 'k_sort2d'), ('sort 2-d', 'k_sort2d'), ('sort 3', 'k_sort3d'), ('ordinal', 'k_ordinal'), ('compose', 'k_compose'), ('forwards', 'k_fwdback'), ('left and right', 'k_leftright'),
                 ('pattern', 'k_pattern'), ('build and draw', 'k_build'), ('above', 'k_rel'), ('turn', 'k_turn'),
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


# ---------------------------------------------------------------- above and below
def _star_square(rel_):
    return GD.two_shapes(rel_, 240, 220)


def rel(level, rng):
    """above or below only (the K lesson has no "next to")."""
    s = level == 'Support'
    want = rng.choice(['above', 'below'])
    if s or rng.random() < .5:
        opts = ['above', 'below']
        return mk('k_rel', level, 'The star is ___ the square.', circle(opts, opts.index(want)), _star_square(want),
                  read='Look at the star and the square. Is the star above or below the square?',
                  mistakes='Mixed up above and below: above is higher, below is lower.',
                  say='Find the square. Is the star higher or lower?', stuck='Hold a book. Put a pencil above it, then below it. Say the words.',
                  ell='Point up: "above". Point down: "below". Student copies.', calc=dict(v='relword'),
                  steps=[S('Find the square.'), S('Is the star higher or lower?', 'higher' if want == 'above' else 'lower'),
                         S(f'The star is {want} the square.', want)])
    rels = ['above', 'below']
    rng.shuffle(rels)
    return mk('k_rel', level, f'Circle the star {want} the square.', circle([_star_square(r_) for r_ in rels], rels.index(want)),
              read=f'Look at each picture. Circle the one where the star is {want} the square.',
              mistakes='Mixed up above and below: above is higher, below is lower.',
              say=f'Find the square in each picture. Is the star {want} it?', stuck='Hold a book. Put a pencil above it, then below it.',
              ell='Point up: "above". Point down: "below". Student copies, then points.', calc=dict(v='relpic', want=want),
              steps=[S('Find the square in each picture.'), S('Look where the star is.', 'higher' if want == 'above' else 'lower'),
                     S(f'Circle the star {want} the square.', want)])


def star_above(pic):
    """True when the star is higher (smaller y) than the square."""
    sq = re.search(r'class="sq" x="[-\d.]+" y="([-\d.]+)" width="[\d.]+" height="([\d.]+)"', pic)
    pts = re.search(r'class="star" points="([^"]+)"', pic).group(1).split()
    sy = sum(float(p.split(',')[1]) for p in pts) / len(pts)
    return sy < float(sq.group(1)) + float(sq.group(2)) / 2


# ---------------------------------------------------------------- describe turns
TURN = {1: 'quarter turn', 2: 'half turn', 0: 'full turn'}


def _inner(s): return re.sub(r'^<svg[^>]*>|</svg>$', '', s)


def lab_arrow(d, lab):
    return GD.svg(170, 206, f'<svg x="0" y="0" width="170" height="170" viewBox="0 0 170 170">{_inner(GD.arrow_only(d, 170, 170))}</svg>'
                            f'<text x="85" y="200" font-family="Andika, sans-serif" font-size="26" font-weight="700" fill="#222" '
                            f'text-anchor="middle">{lab}</text>')


def turn(level, rng):
    """start and end arrows: quarter, half or full turn (no three-quarter: without a direction it reads as a quarter turn)."""
    s = level == 'Support'
    q = rng.choice([1, 2] if s else [1, 2, 0])
    start = rng.choice(GD.DIRS)
    end = GD.DIRS[(GD.DIRS.index(start) + q) % 4]
    pic = GD.svg(400, 206, f'<svg x="0" y="0" width="170" height="206" viewBox="0 0 170 206">{_inner(lab_arrow(start, "start"))}</svg>'
                           f'<line x1="180" y1="85" x2="210" y2="85" stroke="#222" stroke-width="4"/>'
                           f'<polygon points="222,85 206,75 206,95" fill="#222"/>'
                           f'<svg x="230" y="0" width="170" height="206" viewBox="0 0 170 206">{_inner(lab_arrow(end, "end"))}</svg>')
    opts = ['quarter turn', 'half turn'] + ([] if s else ['full turn'])
    w = TURN[q]
    return mk('k_turn', level, 'Look at the start and the end. Circle the turn.', {'type': 'choice', 'options': opts, 'right': opts.index(w)}, pic,
              read='Look where the arrow starts and where it ends. Is it a quarter turn, a half turn' + ('' if s else ' or a full turn') + '?',
              mistakes='Mixed up the turns: a quarter turn points to the side, a half turn points the other way, a full turn ends where it started.',
              say='Put your arm where the arrow starts. Turn it to the end. How far did you turn?',
              stuck='Stand up. Face the front. Make a quarter turn, a half turn and a full turn together.',
              ell='Turn your body: "quarter", "half", "full". Student copies and says the word.', calc=dict(v='turn'),
              steps=[S('Look at the start.', base.UP[start]), S('Look at the end.', base.UP[end]), S(f'It is a {w}.', w)])


def turn_of(pic):
    ds = re.findall(r'class="arw" data-d="(\w)"', pic)
    return TURN[(GD.DIRS.index(ds[1]) - GD.DIRS.index(ds[0])) % 4]


# ---------------------------------------------------------------- sort 2D shapes: the label for a group
GROUP = {'circle': 'circles', 'triangle': 'triangles', 'square': 'squares'}


def sort2d(level, rng):
    """a group of one kind of shape (sizes, colors and turns differ): circle its label."""
    s = level == 'Support'
    kind = rng.choice(list(GROUP))
    fills = rng.sample(GD.FILLS, 3)
    sizes = [rng.choice([110, 130, 150]) for _ in range(3)]
    body, x = '', 12
    for i in range(3):
        rot = rng.choice([0, 20, 180]) if kind == 'triangle' else rng.choice([0, 20]) if kind == 'square' and not s else 0
        sh = _inner(GD.shape(kind, sizes[i], sizes[i], fill=fills[i], rot=rot))
        body += f'<svg x="{x}" y="{(170 - sizes[i]) / 2 + 10:.0f}" width="{sizes[i]}" height="{sizes[i]}" viewBox="0 0 {sizes[i]} {sizes[i]}">{sh}</svg>'
        x += sizes[i] + 12
    pic = GD.svg(x + 12, 190, f'<rect x="3" y="3" width="{x + 6}" height="184" rx="40" fill="none" stroke="#9aa6b2" stroke-width="3" '
                              f'stroke-dasharray="10 6"/>{body}')
    labs = [GROUP[kind]] + rng.sample([v for k, v in GROUP.items() if k != kind], 1 if s else 2)
    rng.shuffle(labs)
    return mk('k_sort2d', level, 'Circle the label for this group.', circle(labs, labs.index(GROUP[kind])), pic,
              read='Look at the shapes in the group. Circle the label that fits all of them.',
              mistakes='Looked at the color or the size: count the sides to name the shape.',
              say='Count the sides of each shape. Size, color and turn do not change the name.',
              stuck='Trace each shape with a finger and count the sides.', ell=f'Say "{GROUP[kind]}". Student points to each one.',
              calc=dict(v='group'),
              steps=[S('Look at each shape.'), S('Count the sides.', {'circle': 'no sides', 'triangle': '3 sides', 'square': '4 equal sides'}[kind]),
                     S(f'They are all {GROUP[kind]}.', GROUP[kind])])


def kind_of2d(inner):
    if 'class="shp-c"' in inner: return 'circle'
    pts = [tuple(map(float, p.split(','))) for p in re.search(r'class="shp" points="([^"]+)"', inner).group(1).split()]
    if len(pts) == 3: return 'triangle'
    sides = [((pts[i][0] - pts[i - 1][0]) ** 2 + (pts[i][1] - pts[i - 1][1]) ** 2) ** .5 for i in range(len(pts))]
    return 'square' if len(pts) == 4 and max(sides) - min(sides) < 1 else 'other'


# ---------------------------------------------------------------- sort 3D shapes: the odd one out
def sort3d(level, rng):
    """two shapes of one kind and one of another (colors all differ): circle the odd one out."""
    s = level == 'Support'
    if s: same, odd = rng.choice([('cube', 'sphere'), ('sphere', 'cube'), ('cylinder', 'cube'), ('cube', 'cylinder')])
    else: same, odd = rng.sample(['cube', 'sphere', 'cone', 'cylinder'], 2)
    ks = [same, same, odd]
    rng.shuffle(ks)
    cols = rng.sample(list(GD.SOLID), 3)
    opts = [GD.solid(k, 200, 180, color=cols[i]) for i, k in enumerate(ks)]
    return mk('k_sort3d', level, 'Circle the odd one out.', circle(opts, ks.index(odd)),
              read='Two shapes are the same kind. One is different. Circle the one that is different.',
              mistakes='Looked at the color: look at the faces and the shape.',
              say=f'Two are {same}s. Which one is not?', stuck='Hold the real shapes. Feel the faces. Which one is different?',
              ell=f'Say "{same}" for each {same}. Student points to the other one.', calc=dict(v='odd'),
              steps=[S('Name each shape.', ', '.join(ks)), S('Two are the same.', same), S(f'The {odd} is the odd one out.', odd)])


# ---------------------------------------------------------------- equal parts (the K lesson before the half lessons)
EQ_KIND = {'rect': 'rectangle', 'square': 'square', 'circle': 'circle'}


def _plates(o):
    return [len(re.findall(r'data-obj="', p)) for p in re.split(r'data-grp="', o)[1:]]


def equalparts(level, rng):
    """the lesson's two ideas: equal parts are the same size (a shape cut on a line), equal groups have the same number
    (2 plates). The word "half" is never used: that is the next lesson."""
    s = level == 'Support'
    if rng.random() < .5:
        kind = rng.choice(['rect', 'square', 'circle'])
        W, H = (150, 100) if kind == 'rect' else (110, 110)
        four = not s and kind != 'circle' and rng.random() < .4
        d = 4 if four else 2
        opts = [KP.cut_shape(kind, d, 0, True, W, H), KP.cut_shape(kind, d, 0, False, W, H)]
        if not s: opts.append(KP.cut_shape(kind, 2, 0, True, W, H) if four else KP.cut_shape(kind, 4, 0, False, W, H))   # Core: 3 to choose from
        order = list(range(len(opts))); rng.shuffle(order)
        opts, right = [opts[i] for i in order], order.index(0)
        name = EQ_KIND[kind]
        it = mk('k_equalparts', level, f'Circle the {name} with 4 equal parts.' if four else 'Circle the shape with equal parts.', circle(opts, right),
                read=(f'Look at each {name}. Circle the one with 4 equal parts: 4 parts the same size.' if four else
                      'Look at the parts of each shape. Circle the shape with equal parts: parts the same size.'),
                mistakes=('Picked 4 parts that are not the same size, or the shape with 2 parts: count the parts, then check the size.' if four else
                          'Picked a shape with parts that are not the same size: look at the size of each part.'),
                say='Equal parts are the same size. Is one part bigger?',
                stuck='Cut a paper shape on its line. Lay one part on the other. Do they match?',
                ell='Say "equal: the same size". Point to each part. Student says "equal" or "not equal".',
                tier2='Fold and cut paper shapes. Lay the parts on top of each other.',
                calc=dict(v='eqshape', d=d),
                steps=[S('Look at the parts of each shape.'), S('Are the parts the same size?', 'same size = equal'), S('Circle the shape with equal parts.')])
        it['min_h_mm'] = 26 if s else 30
        return it
    thing = rng.choice(['apple', 'cookie', 'star'])
    a = rng.randint(1, 3) if s else rng.randint(2, 5)
    b_ = a if rng.random() < .5 else a + rng.choice([-1, 1, 2] if a > 1 else [1, 2])
    pair = [a, b_]; rng.shuffle(pair)
    eq = pair[0] == pair[1]
    pic = MP.groups(pair, thing, s=40, cell=(2, max(1, -(-max(pair) // 2))))
    opts = ['equal', 'not equal']
    many = KP.NOUN[thing][1]
    it = mk('k_equalparts', level, 'Are the groups equal?', circle(opts, 0 if eq else 1), pic,
            read=f'Count the {many} on each plate. Are the groups equal or not equal?',
            mistakes='Counted all the ' + many + ', not each plate. Equal groups have the same number.',
            say='Count each plate. Is it the same number?',
            stuck='Put real counters on 2 plates. Count each plate.',
            ell='Say "equal: the same number". Count each plate with the student.',
            tier2='Share real counters onto 2 paper plates, then count each plate.',
            calc=dict(v='eqgroups'),
            steps=[S('Count each plate.', f'{pair[0]} and {pair[1]}'), S('The same number?', 'yes' if eq else 'no'),
                   S('The groups are equal.' if eq else 'The groups are not equal.', opts[0 if eq else 1])])
    it['min_h_mm'] = 24
    return it


def _mix(it, rng):
    """the base's Support turn has its right arrow always in the middle: put the choices in a random order."""
    a = it['answer']
    order = list(range(len(a['options']))); rng.shuffle(order)
    a['options'], a['right'] = [a['options'][i] for i in order], order.index(a['right'])
    return it


MAKERS = {'k_ordinal': ordinal, 'k_compose': compose, 'k_fwdback': fwdback, 'k_leftright': leftright, 'k_pattern': pattern,
          'k_build': build, 'k_rel': rel, 'k_turn': turn, 'k_sort2d': sort2d, 'k_sort3d': sort3d, 'k_equalparts': equalparts,
          'rel': lambda l, r: base.rel('K', l, r), 'turnsize': lambda l, r: _mix(base.turnsize('K', l, r), r),
          'name2d': lambda l, r: base.name2d('K', l, r), 'name3d': lambda l, r: base.name3d('K', l, r)}


def make(skill, grade, level, rng, title=''):
    if skill not in MAKERS: raise NotImplementedError(f'geometry K skill {skill}')
    it = MAKERS[skill](level, rng)
    if skill in MIN_H: it['min_h_mm'] = MIN_H[skill]
    return it


MIN_H = {'k_rel': 24, 'k_turn': 26, 'k_sort2d': 22, 'k_sort3d': 24}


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
    if v == 'relword':
        return a['options'].index('above' if star_above(pic) else 'below')
    if v == 'relpic':
        good = [i for i, o in enumerate(a['options']) if star_above(o) == (c['want'] == 'above')]
        if len(good) != 1: raise ValueError('options')
        return good[0]
    if v == 'turn':
        return a['options'].index(turn_of(pic))
    if v == 'group':
        ks = {kind_of2d(x) for x in re.findall(r'<svg x=.*?</svg>', pic, flags=re.S)}
        if len(ks) != 1: raise ValueError('group')
        return a['options'].index(GROUP[ks.pop()])
    if v == 'odd':
        ks = [re.search(r'data-solid="([^"]+)"', o).group(1) for o in a['options']]
        odd = [i for i, k in enumerate(ks) if ks.count(k) == 1]
        if len(odd) != 1: raise ValueError('odd')
        return odd[0]
    if v == 'eqshape':
        good = [i for i, o in enumerate(a['options']) if len(KP.parts_of(o)) == c['d'] and KP.equal_parts(KP.parts_of(o))]
        if len(good) != 1: raise ValueError(f'{len(good)} shapes have {c["d"]} equal parts')
        return good[0]
    if v == 'eqgroups':
        g = _plates(pic)
        if len(g) != 2: raise ValueError('not 2 plates')
        return a['options'].index('equal' if g[0] == g[1] else 'not equal')
    raise KeyError(v)
