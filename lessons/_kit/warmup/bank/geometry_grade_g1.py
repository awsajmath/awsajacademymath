"""Geometry bank, Grade 1 lessons (warmups-all, phase 2). The contract is in bank/__init__.py.

The base module (geometry.py) already makes the G1 items for 16 of the 18 lessons (sides and vertices of 2D shapes,
faces, edges and vertices of 3D shapes, position, turns, lines of symmetry), so skill_of and make hand those to it.
Two lessons are new here (WRM Year 2 Summer Block 1, defs/g1_make_patterns_with_2d_and_3d_shapes.py and
g1_shape_patterns_with_turns.py):
  shapepattern  a repeating pattern of 2D or 3D shapes: the next shape, or the missing shape (AB, ABB, AAB, ABC)
  turnpattern   a pattern of arrows that turn the same amount each time: where the next arrow points, or the turn
Support: an AB pattern of flat shapes, a quarter turn clockwise, 2 choices. The pattern is the picture and the choices
are words circled in place (the shape's name, up / down / left / right, quarter turn / half turn), as in the lessons
("Circle its name."). Pictures are our own SVG (geometry_draw.py shapes and solids); every slot of the pattern carries
data-k (the shape or the arrow's direction) and the empty slot data-q, so solve() works the answer out from the picture.
"""
import re

from .. import items as I
from . import geometry as base
from . import geometry_draw as D

SKILLS = {
    'shapepattern': 'a repeating pattern of 2D or 3D shapes: circle the name of the next (or the missing) shape',
    'turnpattern': 'arrows that turn the same each time: circle where the next arrow points, or the turn',
}
NEW = {'make patterns with 2d and 3d shapes': 'shapepattern', 'shape patterns with turns': 'turnpattern'}
S, mk = base.S, base.mk

FLAT = ['circle', 'square', 'triangle', 'rectangle']
SOLIDS = ['cube', 'sphere', 'cone', 'cylinder']
COL = {'circle': D.FILLS[1], 'square': D.FILLS[0], 'triangle': D.FILLS[2], 'rectangle': D.FILLS[3],
       'cube': 'blue', 'sphere': 'red', 'cone': 'yellow', 'cylinder': 'green'}
WORD = {'N': 'up', 'E': 'right', 'S': 'down', 'W': 'left'}
QN = {1: 'quarter turn', 2: 'half turn'}
SLOT = 96


def skill_of(title, grade):
    t = title.lower()
    for k, v in NEW.items():
        if k in t: return v
    return base.skill_of(title, grade)


def make(skill, grade, level, rng, title=''):
    if skill == 'shapepattern': return shape_pattern(grade, level, rng)
    if skill == 'turnpattern': return turn_pattern(grade, level, rng)
    return base.make(skill, grade, level, rng, title)


# ---------------------------------------------------------------- drawing
def _nest(s, x, y):
    """put a whole <svg> at (x, y) inside another svg."""
    return s.replace('<svg ', f'<svg x="{x:.1f}" y="{y:.1f}" ', 1)


def _qslot(x, y, w):
    return (f'<g data-q="1"><rect x="{x + 6:.1f}" y="{y + 6:.1f}" width="{w - 12}" height="{w - 12}" rx="10" fill="#fff" stroke="{D.INK}" '
            f'stroke-width="3" stroke-dasharray="8 6"/>' + D.text(x + w / 2, y + w / 2 + 17, '?', fs=48) + '</g>')


def _one(kind, w):
    if kind in SOLIDS: return D.solid(kind, w, w, color=COL[kind], pad=8)
    if kind == 'rectangle': return D.shape('rectangle', w, w * .78, fill=COL[kind], pad=6).replace('<svg ', f'<svg preserveAspectRatio="xMidYMid meet" ', 1)
    return D.shape(kind, w, w, fill=COL[kind], pad=8)


def _row(cells, draw):
    """a row of pattern slots; cells: kinds (or directions) with None for the empty slot."""
    gap = 8
    W = len(cells) * (SLOT + gap) - gap + 8
    b = ''
    for i, c in enumerate(cells):
        x = 4 + i * (SLOT + gap)
        if c is None:
            b += _qslot(x, 4, SLOT)
        else:
            inner = draw(c, SLOT)
            if c == 'rectangle': inner = _nest(inner, x, 4 + SLOT * .11)
            else: inner = _nest(inner, x, 4)
            b += f'<g class="slot" data-i="{i}" data-k="{c}">{inner}</g>'
    return D.svg(W, SLOT + 8, b)


def _words(opts, right):
    tot = sum(len(o) for o in opts)
    big = [I.big(o, 30 if tot > 18 else 36) for o in opts]
    return {'type': 'circle', 'options': big, 'right': right, 'stack': tot > 18}


# ---------------------------------------------------------------- make patterns with 2D and 3D shapes
UNITS = {'AB': [0, 1], 'ABB': [0, 1, 1], 'AAB': [0, 0, 1], 'ABC': [0, 1, 2]}


def shape_pattern(grade, level, rng):
    sup = level == 'Support'
    unit = 'AB' if sup else rng.choice(['ABB', 'AAB', 'ABC', 'AB'])
    pool = FLAT[:3] if sup else rng.choice([FLAT, SOLIDS])
    ks = rng.sample(pool, 3)
    seq = [ks[j] for j in UNITS[unit]]
    n = 6
    full = [seq[i % len(seq)] for i in range(n)]
    gap = n - 1 if sup or rng.random() < .55 else rng.randint(len(seq), n - 2)
    cells = list(full); cells[gap] = None
    right = full[gap]
    in_pat = sorted(set(seq), key=seq.index)
    others = [k for k in in_pat if k != right] + [k for k in pool if k not in in_pat]
    opts = [right] + others[:1 if sup else 2]
    rng.shuffle(opts)
    what = 'next' if gap == n - 1 else 'missing'
    rep = ', '.join(seq)
    pic = _row(cells, _one)
    ask = 'What comes next?' if what == 'next' else 'What is missing?'
    it = mk('shapepattern', grade, level, f'{ask} Circle its name.', _words(opts, opts.index(right)), pic,
            read=f'Look at the pattern. Circle the name of the {what} shape: ' + ', '.join(opts) + '.',
            mistakes=('Picked the shape that came just before: did not find the repeating part.' if what == 'next'
                      else 'Picked a shape from the wrong place in the repeating part.'),
            say=f'Find the part that repeats: {rep}. Say the pattern aloud.',
            stuck=f'Point and say each shape: "{rep}, {rep} ...". Ring the repeating part. Reteach: make patterns with shapes.',
            ell='Point to each shape and say its name. Students echo, then say the next one.',
            tier2='Build the pattern with real shapes. Say it aloud, then add the next one.',
            calc=dict(kind='shape'),
            steps=[S('Say the shapes in order.', ''), S('Find the part that repeats.', rep),
                   S(f'The {what} shape is a {right}. Circle it.', right)])
    it['min_h_mm'] = 14
    return it


# ---------------------------------------------------------------- shape patterns with turns
def _arrow(d, w):
    return D.arrow_only(d, w, w)


def turn_pattern(grade, level, rng):
    sup = level == 'Support'
    q, cw = (1, True) if sup else rng.choice([(1, True), (1, True), (1, False), (2, True)])
    start = rng.choice(D.DIRS)
    step = q if cw else -q
    dirs = [D.DIRS[(D.DIRS.index(start) + i * step) % 4] for i in range(5)]
    cells = dirs[:4] + [None]
    pic = _row(cells, _arrow)
    way = 'clockwise' if cw else 'counterclockwise'
    if sup or rng.random() < .6:
        right = dirs[4]
        if sup: wrong = [dirs[3]]
        else: wrong = [dirs[3], D.DIRS[(D.DIRS.index(right) + 2) % 4] if q == 1 else D.DIRS[(D.DIRS.index(right) + 1) % 4]]
        ds = sorted([right] + wrong, key=D.DIRS.index)
        opts = [WORD[x] for x in ds]
        it = mk('turnpattern', grade, level, 'Where does the next arrow point?', _words(opts, ds.index(right)), pic,
                read='The arrow turns the same way each time. Where does the next arrow point? ' + ', '.join(opts) + '.',
                mistakes=f'{WORD[dirs[3]]}: copied the last arrow; it turns again.' + ('' if sup else ' Or turned the wrong way.'),
                say=f'Each arrow makes a {QN[q]}{"" if q == 2 else " " + way}. Turn the last arrow once more.',
                stuck='Hold a pencil like the last arrow. Turn it the same amount. Reteach: describe turns.',
                ell='Turn your arm: "quarter turn", "half turn". Students copy and say "up", "down", "left" or "right".',
                tier2='Turn a paper arrow on the table, one turn at a time.',
                calc=dict(kind='next'),
                steps=[S('Look at 2 arrows next to each other.', f'{WORD[dirs[0]]}, {WORD[dirs[1]]}'),
                       S('Find the turn.', f'{QN[q]}{"" if q == 2 else " " + way}'),
                       S('Turn the last arrow the same way.', WORD[right])])
    else:
        opts = [QN[1], QN[2]]
        it = mk('turnpattern', grade, level, 'What turn does the arrow make each time?', _words(opts, opts.index(QN[q])), pic,
                read='What turn does the arrow make each time? Quarter turn or half turn?',
                mistakes='Half turn and quarter turn mixed up: a half turn points the opposite way.',
                say='A quarter turn: up to right. A half turn: up to down.', stuck='Stand and turn with the student: a quarter turn, a half turn. Reteach: describe turns.',
                ell='Turn your body: "quarter", "half". Students copy and say the word.', tier2='Turn a paper arrow from one picture to the next.',
                calc=dict(kind='turn'),
                steps=[S('Look at the first 2 arrows.', f'{WORD[dirs[0]]}, {WORD[dirs[1]]}'),
                       S('How far did it turn?', QN[q]), S(f'Circle {QN[q]}.', QN[q])])
    it['min_h_mm'] = 14
    return it


# ---------------------------------------------------------------- solve: from the pattern in the picture
def _slots(pic):
    cells = {int(i): k for i, k in re.findall(r'<g class="slot" data-i="(\d+)" data-k="([^"]+)"', pic)}
    n = len(cells) + pic.count('data-q="1"')
    assert pic.count('data-q="1"') == 1
    gap = [i for i in range(n) if i not in cells][0]
    return cells, n, gap


def _plain(o): return re.sub(r'<[^>]+>', '', o).strip()


def solve(it):
    sk, c, a, pic = it['skill'], it['calc'], it['answer'], it.get('picture', '')
    if sk not in SKILLS: return base.solve(it)
    cells, n, gap = _slots(pic)
    opts = [_plain(o) for o in a['options']]
    if sk == 'shapepattern':
        for p in range(1, n):
            ok = all(cells[i] == cells[j] for i in cells for j in cells if i % p == j % p)
            fill = [cells[j] for j in cells if j % p == gap % p]
            if ok and fill:
                ans = fill[0]; break
        good = [i for i, o in enumerate(opts) if o == ans]
        assert len(good) == 1
        return good[0]
    idx = {i: D.DIRS.index(d) for i, d in cells.items()}
    steps = {(idx[i + 1] - idx[i]) % 4 for i in idx if i + 1 in idx}
    assert len(steps) == 1 and gap == n - 1
    st = steps.pop()
    if c['kind'] == 'turn':
        return opts.index({1: QN[1], 3: QN[1], 2: QN[2]}[st])
    ans = WORD[D.DIRS[(idx[gap - 1] + st) % 4]]
    return opts.index(ans)
