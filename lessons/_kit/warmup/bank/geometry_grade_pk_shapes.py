"""Geometry, Pre-K 4: the 2D shape, 3D shape and position lessons (geometry_grade_pk.py hands these to this module).

bank/geometry.py made these 19 lessons a generic "Circle the circle / triangle / square" or "Circle the cube" question:
"Identify and name shapes with 4 sides" asked for the circle, "Combine", "Compose", "Decompose", "Copy", "Manipulate",
"Rotate" and "Select shapes" all asked to name a shape, "Find 2-D shapes within 3-D shapes" asked to name the solid,
and Support was not easier (3 choices). Here each lesson asks what it teaches, from its own questions
(lessons/_kit/defs/pk_*.py), as pictures to circle:
  name2d      circles and triangles (turned and thin ones on Core); squares and rectangles (shapes with 4 sides);
              circles or triangles: the one of the other kind
  real        things shaped like a circle, triangle, square, rectangle (a plate, a tent, a window, a door)
  combine     a rectangle made of squares: how many squares?
  compose     a house or a tree made of shapes: how many shapes (triangles)?
  decompose   the square cut into 2 triangles (2 rectangles, 4 squares)
  copy        the card where the copy is the same as the picture
  fit         the card where the shape fits its hole (turned)
  turned      a turned square (rectangle, triangle) is still a square: circle it
  wheels      the car with wheels that roll (circles)
  name3d      cube, sphere, cone, cylinder; things shaped like them (a ball, a can, a gift box, a party hat)
  face        the solid with a circle (square) face
  roll        the solid that rolls (cannot roll)
  where       the ball on, under, next to the table;  front   the ball in front of, behind, next to the box
A question never has both a picture and picture choices (the printed card draws only the choices when every choice is
a picture), so a thing to compare goes inside each choice. Core: 3 choices; Support: 2.

Every choice carries data attributes, and solve() reads the answer again from the drawing.
"""
import math
import re

from .. import items as I
from . import geometry as G
from . import geometry_draw as GD
from . import geometry_grade_pk_draw as PD
from . import addsub_grade_pk_pics as PK

INK = '#222'
svg = PD.svg
FILLS = GD.FILLS
ST = f'stroke="{INK}" stroke-width="3.4" stroke-linejoin="round"'

SKILLS = {
    'pk_name2d': 'circle the circle, triangle, square or rectangle (turned and thin ones on Core) (PK)',
    'pk_real2d': 'circle the thing shaped like a circle, triangle, square or rectangle (PK)',
    'pk_combine': 'a rectangle made of squares: circle how many squares (PK)',
    'pk_compose': 'a picture made of shapes: circle how many shapes (triangles) (PK)',
    'pk_decompose': 'circle the square cut into 2 triangles (2 rectangles, 4 squares) (PK)',
    'pk_copy': 'circle the card where the copy is the same (PK)',
    'pk_fit': 'circle the card where the shape fits its hole (PK)',
    'pk_turned': 'a turned shape is still the same shape: circle the square (triangle, rectangle) (PK)',
    'pk_wheels': 'circle the car with wheels that roll (PK)',
    'pk_name3d': 'circle the cube, sphere, cone or cylinder (PK)',
    'pk_real3d': 'circle the thing shaped like a cube, sphere, cone or cylinder (PK)',
    'pk_face': 'circle the solid with a circle (square) face (PK)',
    'pk_roll': 'circle the solid that rolls (cannot roll) (PK)',
    'pk_where': 'circle the ball on, under or next to the table (PK)',
    'pk_front': 'circle the ball in front of, behind or next to the box (PK)',
}
TITLES = {
    'Identify and name circles and triangles': 'pk_name2d', 'Compare circles and triangles': 'pk_name2d',
    'Identify and name shapes with 4 sides': 'pk_name2d', 'Shapes in the environment': 'pk_real2d',
    'Combine shapes with 4 sides': 'pk_combine', 'Compose shapes': 'pk_compose', 'Decompose shapes': 'pk_decompose',
    'Copy 2-D shape pictures': 'pk_copy', 'Manipulate shapes': 'pk_fit', 'Rotate shapes': 'pk_turned',
    'Select shapes for a purpose': 'pk_wheels', 'Recognize and name 3-D shapes': 'pk_name3d',
    '3-D shapes in the environment': 'pk_real3d', 'Find 2-D shapes within 3-D shapes': 'pk_face',
    'Use 3-D shapes for tasks': 'pk_roll', 'Describe position': 'pk_where', 'Describe positions': 'pk_where',
    'Visualise from different positions': 'pk_front',
}
MIN_H = {'pk_name2d': 18, 'pk_real2d': 20, 'pk_combine': 22, 'pk_compose': 28, 'pk_decompose': 20, 'pk_copy': 34,
         'pk_fit': 34, 'pk_turned': 18, 'pk_wheels': 22, 'pk_name3d': 22, 'pk_real3d': 22, 'pk_face': 22, 'pk_roll': 22,
         'pk_where': 20, 'pk_front': 20}


def S(text, change=''):
    return {'text': text, 'change': str(change)}


def mk(skill, grade, level, prompt, answer, pic, read, calc, mistakes, say, stuck, ell, tier2, steps):
    it = I.item(skill, grade, level, prompt, answer, pic, bool(pic), read, mistakes, say, stuck, calc)
    it['teacher'].update(ell=ell, tier2=tier2)
    it['steps'] = steps
    it['min_h_mm'] = MIN_H[skill]
    return it


def pics(rng, right, wrongs, stack=False):
    opts = [right] + list(wrongs)
    rng.shuffle(opts)
    a = {'type': 'circle', 'options': opts, 'right': opts.index(right)}
    if stack: a['stack'] = True
    return a


def nums(rng, right, wrongs, k):
    opts = [right] + [w for w in dict.fromkeys(wrongs) if w != right and w > 0][:k - 1]
    rng.shuffle(opts)
    return {'type': 'circle', 'options': [PK.num(o) for o in opts], 'right': opts.index(right)}


def _a(w):
    return ('an ' if w[0] in 'aeiou' else 'a ') + w


# ================================================================ drawings
def shape2d(kind, fill, rot=0.0):
    """one 2D shape in a 180 x 150 box (bank/geometry_draw.shape: polygon.shp or circle.shp-c)."""
    return GD.shape(kind, 180, 150, fill=fill, rot=rot)


def _real(like, b):
    """a thing shaped like a 2D shape, in a b x b box."""
    if like == 'circle':      # a plate
        return (f'<circle cx="{b / 2}" cy="{b / 2}" r="{b * .4}" fill="#f4f4f4" {ST}/>'
                f'<circle cx="{b / 2}" cy="{b / 2}" r="{b * .27}" fill="none" stroke="#9aa6b2" stroke-width="3"/>')
    if like == 'triangle':    # a tent
        return (f'<polygon points="{b * .5},{b * .12} {b * .9},{b * .84} {b * .1},{b * .84}" fill="#f28c28" {ST}/>'
                f'<polygon points="{b * .5},{b * .42} {b * .62},{b * .84} {b * .38},{b * .84}" fill="#7a3e10" {ST}/>')
    if like == 'square':      # a window
        return (f'<rect x="{b * .14}" y="{b * .14}" width="{b * .72}" height="{b * .72}" fill="#cfe8f7" stroke="#8a5a2b" stroke-width="7"/>'
                f'<line x1="{b / 2}" y1="{b * .14}" x2="{b / 2}" y2="{b * .86}" stroke="#8a5a2b" stroke-width="5"/>'
                f'<line x1="{b * .14}" y1="{b / 2}" x2="{b * .86}" y2="{b / 2}" stroke="#8a5a2b" stroke-width="5"/>')
    return (f'<rect x="{b * .3}" y="{b * .06}" width="{b * .4}" height="{b * .86}" fill="#b5651d" {ST}/>'      # a door
            f'<circle cx="{b * .62}" cy="{b * .52}" r="{b * .035}" fill="#f2c300" stroke="{INK}" stroke-width="1.5"/>')


REAL2D = {'circle': 'a plate', 'triangle': 'a tent', 'square': 'a window', 'rectangle': 'a door'}


def real2d_pic(like, b=150):
    return svg(b, b, f'<g data-like="{like}">{_real(like, b)}</g>')


def squares_rect(k, cell=70):
    """k squares side by side, making a rectangle (the lines between them drawn)."""
    W, H = 16 + k * cell, 16 + cell
    b = ''.join(f'<g data-part="square"><rect x="{8 + i * cell}" y="8" width="{cell}" height="{cell}" fill="{FILLS[0]}" {ST}/></g>'
                for i in range(k))
    return svg(W, H, b)


def _part(kind, body):
    return f'<g data-part="{kind}">{body}</g>'


def tree(k, W=220):
    """a tree: k triangles stacked and a rectangle trunk."""
    th = 52
    H = 20 + k * th * .75 + th * .4 + 46
    b = _part('rectangle', f'<rect x="{W / 2 - 16}" y="{H - 52}" width="32" height="46" fill="#8a5a2b" {ST}/>')
    for i in range(k):
        y0 = 12 + i * th * .75
        w = 70 + i * 22
        b += _part('triangle', f'<polygon points="{W / 2},{y0} {W / 2 + w / 2},{y0 + th} {W / 2 - w / 2},{y0 + th}" fill="#3f9a4a" {ST}/>')
    return svg(W, H, b)


def house(door, windows, W=220, H=210):
    """a house: a square, a triangle roof, maybe a rectangle door and square windows."""
    b = _part('triangle', f'<polygon points="{W / 2},10 {W - 22},86 22,86" fill="#d62828" {ST}/>')
    b += _part('square', f'<rect x="38" y="86" width="{W - 76}" height="{W - 76}" fill="#fde08a" {ST}/>')
    if door: b += _part('rectangle', f'<rect x="{W / 2 - 18}" y="{86 + W - 76 - 64}" width="36" height="64" fill="#8a5a2b" {ST}/>')
    for i in range(windows):
        x = 50 if i == 0 else W - 50 - 34
        b += _part('square', f'<rect x="{x}" y="104" width="34" height="34" fill="#cfe8f7" {ST}/>')
    return svg(W, max(H, 86 + W - 76 + 10), b)


CUTS = {'diag': ('triangle', 2), 'vert': ('rectangle', 2), 'horiz': ('rectangle', 2), 'cross': ('square', 4)}


def cut_square(cut, s=120, fill=None):
    """a square cut into pieces along dashed lines; each piece is its own polygon, tagged with its shape."""
    fill = fill or FILLS[1]
    o, a, m = 12, s, s / 2
    P = {'diag': [('triangle', [(o, o), (o + a, o), (o + a, o + a)]), ('triangle', [(o, o), (o + a, o + a), (o, o + a)])],
         'vert': [('rectangle', [(o, o), (o + m, o), (o + m, o + a), (o, o + a)]), ('rectangle', [(o + m, o), (o + a, o), (o + a, o + a), (o + m, o + a)])],
         'horiz': [('rectangle', [(o, o), (o + a, o), (o + a, o + m), (o, o + m)]), ('rectangle', [(o, o + m), (o + a, o + m), (o + a, o + a), (o, o + a)])],
         'cross': [('square', [(o + i * m, o + j * m), (o + i * m + m, o + j * m), (o + i * m + m, o + j * m + m), (o + i * m, o + j * m + m)])
                   for j in range(2) for i in range(2)]}[cut]
    b = ''.join(f'<g data-piece="{k}"><polygon points="{PD._pp(q)}" fill="{fill}" stroke="{INK}" stroke-width="3" stroke-dasharray="9 6"/></g>' for k, q in P)
    b += f'<rect x="{o}" y="{o}" width="{a}" height="{a}" fill="none" stroke="{INK}" stroke-width="4"/>'
    return svg(s + 2 * o, s + 2 * o, b)


def design(toks, s=50):
    """a little picture of 3 shapes: toks is [(shape, (col, row))] in a 2 x 2 grid; returns the body, s*2+ wide."""
    return ''.join(PD.token(k, s * .6 + c * s * 1.1, s * .6 + r * s * 1.1, s) for k, (c, r) in toks)


def copy_card(left, right, s=50):
    """the picture (left) and a copy (right) on one card, a line between them."""
    w = s * 2.3
    W, H = 2 * w + 40, w + 10
    b = (f'<rect x="3" y="3" width="{W - 6:.0f}" height="{H - 6:.0f}" rx="12" fill="#fff" stroke="#9aa6b2" stroke-width="2"/>'
         f'<line x1="{W / 2:.0f}" y1="12" x2="{W / 2:.0f}" y2="{H - 12:.0f}" stroke="#9aa6b2" stroke-width="2"/>'
         f'<g data-half="0" transform="translate(10,6)">{design(left, s)}</g>'
         f'<g data-half="1" transform="translate({w + 30:.0f},6)">{design(right, s)}</g>')
    return svg(W, H, b)


def _hole_shape(kind, cx, cy, r, rot, fill, dashed):
    if kind == 'circle':
        el = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}"'
    else:
        base = {'square': [(-1, -1), (1, -1), (1, 1), (-1, 1)], 'triangle': [(0, -1.15), (1.15, .85), (-1.15, .85)],
                'rectangle': [(-1.35, -.75), (1.35, -.75), (1.35, .75), (-1.35, .75)]}[kind]
        c, s_ = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        P = [(cx + r * (x * c - y * s_), cy + r * (x * s_ + y * c)) for x, y in base]
        el = f'<polygon points="{PD._pp(P)}"'
    sty = (f' fill="#e9edf2" stroke="#555" stroke-width="3" stroke-dasharray="8 5"/>' if dashed else
           f' fill="{fill}" stroke="{INK}" stroke-width="3.4" stroke-linejoin="round"/>')
    return el + sty


def fit_card(hole, piece, rot, fill, s=46):
    """a hole (dashed) and a piece (turned) on one card."""
    W, H = 2 * s * 3 + 30, s * 3
    b = (f'<rect x="3" y="3" width="{W - 6:.0f}" height="{H - 6:.0f}" rx="12" fill="#fff" stroke="#9aa6b2" stroke-width="2"/>'
         f'<g data-hole="{hole}">{_hole_shape(hole, s * 1.5 + 6, H / 2, s, 0, fill, True)}</g>'
         f'<g data-pc="{piece}">{_hole_shape(piece, W - s * 1.5 - 6, H / 2, s, rot, fill, False)}</g>')
    return svg(W, H, b)


def car(wheel, W=220, H=140):
    """a car with 2 wheels of one shape (circle, square or triangle)."""
    b = (f'<path d="M14,96 L14,66 L52,62 L74,30 L150,30 L176,62 L206,68 L206,96 Z" fill="#2f6fd1" {ST}/>'
         f'<rect x="84" y="38" width="56" height="24" fill="#cfe8f7" stroke="{INK}" stroke-width="2"/>')
    for cx in (56, 166):
        r = 24
        if wheel == 'circle': w = f'<circle cx="{cx}" cy="{104}" r="{r}" fill="#333" {ST}/>'
        elif wheel == 'square': w = f'<rect x="{cx - r}" y="{104 - r}" width="{2 * r}" height="{2 * r}" fill="#333" {ST}/>'
        else: w = f'<polygon points="{cx},{104 - r * 1.1} {cx + r * 1.15},{104 + r * .9} {cx - r * 1.15},{104 + r * .9}" fill="#333" {ST}/>'
        b += f'<g data-wheel="{wheel}">{w}</g>'
    return svg(W, H, b)


SOLID_COL = list(GD.SOLID)


def solid(kind, col):
    return GD.solid(kind, 200, 180, color=col)


def _real3d(like, W=200, H=180):
    if like == 'sphere':      # a ball
        return (f'<circle cx="100" cy="90" r="72" fill="#e2574c" {ST}/>'
                f'<path d="M30,76 Q100,128 170,76" fill="none" stroke="#fff" stroke-width="8"/>'
                f'<path d="M100,18 Q72,90 100,162" fill="none" stroke="#fff" stroke-width="6"/>')
    if like == 'cylinder':    # a can
        return (f'<path d="M50,36 L50,148 A50,14 0 0 0 150,148 L150,36 Z" fill="#c9ccd1" {ST}/>'
                f'<rect x="50" y="70" width="100" height="50" fill="#3f9a4a" stroke="{INK}" stroke-width="2.4"/>'
                f'<ellipse cx="100" cy="36" rx="50" ry="14" fill="#e6e8eb" {ST}/>')
    if like == 'cube':        # a gift box
        return (f'<polygon points="40,64 130,64 130,154 40,154" fill="#8e5bc5" {ST}/>'
                f'<polygon points="40,64 72,32 162,32 130,64" fill="#b48ae0" {ST}/>'
                f'<polygon points="130,64 162,32 162,122 130,154" fill="#6c3fa0" {ST}/>'
                f'<rect x="78" y="64" width="14" height="90" fill="#f2c300" stroke="{INK}" stroke-width="2"/>'
                f'<polygon points="78,64 110,32 124,32 92,64" fill="#f2c300" stroke="{INK}" stroke-width="2"/>')
    return (f'<path d="M100,14 L156,150 A56,16 0 0 1 44,150 Z" fill="#f2c300" {ST}/>'                        # a party hat
            f'<circle cx="100" cy="14" r="11" fill="#d62828" {ST}/>'
            + ''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#2f6fd1"/>' for x, y in ((92, 70), (112, 104), (80, 124), (124, 140))))


REAL3D = {'sphere': 'a ball', 'cylinder': 'a can', 'cube': 'a gift box', 'cone': 'a party hat'}


def real3d(like):
    return svg(200, 180, f'<g data-like="{like}">{_real3d(like)}</g>')


FACES = {'cube': 'square', 'cylinder': 'circle', 'cone': 'circle', 'sphere': None, 'rectangular prism': 'rectangle'}
ROLLS = {'sphere': True, 'cylinder': True, 'cone': True, 'cube': False, 'rectangular prism': False}


def box_ball(pos, W=220, H=170):
    """a box and a ball on the floor: the ball in front of the box (it hides part of the box), behind it (the box hides
    part of the ball) or next to it."""
    floor = H - 12
    bx, bw, bh = 22, 110, 92
    box = (f'<rect x="{bx}" y="{floor - bh}" width="{bw}" height="{bh}" fill="#c98b55" {ST}/>'
           f'<line x1="{bx}" y1="{floor - bh + 20}" x2="{bx + bw}" y2="{floor - bh + 20}" stroke="{INK}" stroke-width="2.4"/>')
    r = 30
    cx, cy = {'front': (bx + bw * .62, floor - r), 'behind': (bx + bw * .5, floor - bh - r * .45), 'next to': (bx + bw + 16 + r, floor - r)}[pos]
    ball = (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="#2f6fd1" {ST}/>'
            f'<path d="M{cx - r:.1f},{cy:.1f} Q{cx:.1f},{cy + 14:.1f} {cx + r:.1f},{cy:.1f}" fill="none" stroke="#fff" stroke-width="4"/>')
    body = f'<line x1="6" y1="{floor}" x2="{W - 6}" y2="{floor}" stroke="#9aa6b2" stroke-width="3"/>'
    body += (ball + box) if pos == 'behind' else (box + ball)
    return svg(W, H, f'<g data-pos="{pos}">{body}</g>')


# ================================================================ questions
DESC = {'circle': 'round, no corners', 'triangle': '3 sides and 3 corners', 'square': '4 sides, all the same length',
        'rectangle': '4 sides: 2 long and 2 short'}


def name2d(grade, level, rng, title):
    sup = level == 'Support'
    fills = rng.sample(FILLS, 3)
    if 'circles and triangles' in title:
        if title.startswith('Compare') and not sup:              # 2 of one kind drawn differently, 1 of the other
            want = rng.choice(['circle', 'triangle'])
            if want == 'circle':
                ks = [('circle', 0), ('triangle', rng.choice([0, 180])), (rng.choice(['thin triangle', 'right triangle']), rng.choice([0, 30]))]
            else:
                ks = [(rng.choice(['triangle', 'thin triangle', 'right triangle']), rng.choice([0, 30, 180])), ('circle', 0), ('square', 0)]
        else:
            want = rng.choice(['circle', 'triangle'])
            other = 'triangle' if want == 'circle' else 'circle'
            tri = lambda: (rng.choice(['triangle', 'thin triangle', 'right triangle']) if not sup else 'triangle', 0 if sup else rng.choice([0, 25, 180]))
            ks = [tri() if want == 'triangle' else ('circle', 0), tri() if other == 'triangle' else ('circle', 0)]
            if not sup: ks.append(('square', 0))
    else:                                                          # shapes with 4 sides
        want = rng.choice(['square', 'rectangle']) if not sup else rng.choice(['square', 'rectangle'])
        other4 = 'rectangle' if want == 'square' else 'square'
        ks = [(want, 0), (rng.choice(['triangle', 'circle']), 0)] if sup else [(want, 0), (other4, 0), (rng.choice(['triangle', 'circle']), 0)]
    opts = [shape2d(k, fills[i], rot) for i, (k, rot) in enumerate(ks)]
    return mk('pk_name2d', grade, level, f'Circle the {want}.', pics(rng, opts[0], opts[1:]), '',
              f'Look at the shapes. Which one is the {want}? Circle it.', dict(v='name2d', want=want),
              mistakes={'square': 'The rectangle: it has 4 sides too, but 2 are longer.', 'rectangle': 'The square: all 4 sides are the same length.',
                        'triangle': 'A shape with more sides, or a turned or thin triangle missed.', 'circle': 'A shape with corners.'}[want],
              say=f'A {want}: {DESC[want]}.', stuck=f'Trace each shape with a finger. Feel the sides and corners. Reteach: {title} (PK).',
              ell=f'Hold up a {want} shape. Say "{want}". Student points to the same shape.', tier2='Use real shape blocks. Match the block to the picture.',
              steps=[S(f'A {want} is {DESC[want]}.', ''), S('Trace each shape with a finger.', ''), S(f'Circle the {want}.', want)])


def real2d(grade, level, rng, title):
    sup = level == 'Support'
    ks = rng.sample(list(REAL2D), 2 if sup else 3)
    want = ks[0]
    opts = [real2d_pic(k) for k in ks]
    return mk('pk_real2d', grade, level, f'Circle the one shaped like {_a(want)}.', pics(rng, opts[0], opts[1:]), '',
              f'Look at {", ".join(REAL2D[k] for k in ks[:-1])} and {REAL2D[ks[-1]]}. Which one is shaped like {_a(want)}? Circle it.', dict(v='like', want=want),
              mistakes='A thing with another shape: trace its outline.', say=f'{_a(want).capitalize()} is {DESC[want]}. Trace the outline of each thing.',
              stuck=f'Go on a shape hunt in the room: find {_a(want)}. Reteach: {title} (PK).', ell=f'Say "{want}". Draw it in the air.',
              tier2='Trace the outline of each thing with a finger.',
              steps=[S('Trace the outline of each thing.', ''), S(f'Find the one shaped like {_a(want)}.', REAL2D[want]), S('Circle it.', '')])


def combine(grade, level, rng, title):
    sup = level == 'Support'
    k = rng.randint(2, 3) if sup else rng.randint(2, 4)
    pic = squares_rect(k)
    return mk('pk_combine', grade, level, 'How many squares make it? Circle the number.', nums(rng, k, [k + 2, k + 1, k - 1] if sup else [k + 1, k - 1, k + 2], 2 if sup else 3), pic,
              'Squares make a rectangle. How many squares? Circle the number.', dict(v='parts', part='square'),
              mistakes=f'{k + 1} or {k - 1}: count each square once.', say='Count the squares inside the rectangle.',
              stuck=f'Put real square tiles side by side to make a rectangle. Count them. Reteach: {title} (PK).',
              ell=f'Say "{k} squares make a rectangle."', tier2='Touch each square as you count.',
              steps=[S('Look at the rectangle.', ''), S('Count the squares in it.', ', '.join(str(i) for i in range(1, k + 1))), S(f'Circle {k}.', k)])


def compose(grade, level, rng, title):
    sup = level == 'Support'
    if not sup and rng.random() < .5:
        k = rng.randint(2, 4)
        pic, n, what = tree(k), k, 'triangles'
        read = 'The tree is made of shapes. How many triangles? Circle the number.'
    else:
        door = rng.random() < .6 if not sup else rng.random() < .5
        win = 0 if sup else rng.randint(0, 2)
        pic, n, what = house(door, win), 2 + int(door) + win, 'shapes'
        read = 'The house is made of shapes. How many shapes? Circle the number.'
    return mk('pk_compose', grade, level, f'How many {what}? Circle the number.', nums(rng, n, [n + 2, n + 1, n - 1] if sup else [n + 1, n - 1, n + 2], 2 if sup else 3), pic,
              read, dict(v='parts', part='triangle' if what == 'triangles' else None),
              mistakes=f'{n + 1} or {n - 1}: missed a shape or counted one twice.', say='Touch each shape and count.',
              stuck=f'Build the picture with real shape blocks. Count the blocks. Reteach: {title} (PK).',
              ell=f'Name each shape. Say "{n} {what}."', tier2='Color each shape as you count it.',
              steps=[S(f'Find the {what}.', ''), S('Count them.', ', '.join(str(i) for i in range(1, n + 1))), S(f'Circle {n}.', n)])


def decompose(grade, level, rng, title):
    sup = level == 'Support'
    want = rng.choice(['triangle', 'rectangle'] if sup else ['triangle', 'rectangle', 'square'])
    cut = {'triangle': 'diag', 'rectangle': rng.choice(['vert', 'horiz']), 'square': 'cross'}[want]
    others = [c for c in ('diag', rng.choice(['vert', 'horiz']), 'cross') if CUTS[c][0] != want]
    others = others[:1] if sup else others[:2]
    fill = rng.choice(FILLS)
    n = CUTS[cut][1]
    return mk('pk_decompose', grade, level, f'Circle the square cut into {n} {want}s.', pics(rng, cut_square(cut, fill=fill), [cut_square(c, fill=fill) for c in others]), '',
              f'Each square is cut on the lines. Which square is cut into {n} {want}s? Circle it.', dict(v='cut', want=want, n=n),
              mistakes='A square cut into other shapes: look at each piece.', say=f'Look at the pieces. Are they {want}s?',
              stuck=f'Fold and cut a paper square. Look at the pieces. Reteach: {title} (PK).', ell=f'Say "{want}". Trace one piece.',
              tier2='Color one piece in each square. Name its shape.',
              steps=[S('Look at the pieces in each square.', ''), S(f'Find {n} {want}s.', ''), S('Circle that square.', '')])


def copy_q(grade, level, rng, title):
    sup = level == 'Support'
    cells = rng.sample([(0, 0), (1, 0), (0, 1), (1, 1)], 3)
    ks = [rng.choice(PD.TOKENS) for _ in range(3)]
    while len(set(ks)) < 2: ks = [rng.choice(PD.TOKENS) for _ in range(3)]
    left = list(zip(ks, cells))
    i = rng.randrange(3)
    changed = list(left)
    changed[i] = (rng.choice([t for t in PD.TOKENS if t != ks[i]]), cells[i])
    free = [c for c in [(0, 0), (1, 0), (0, 1), (1, 1)] if c not in cells][0]
    moved = list(left)
    j = rng.randrange(3)
    moved[j] = (ks[j], free)
    opts = [copy_card(left, left), copy_card(left, changed)] + ([] if sup else [copy_card(left, moved)])
    return mk('pk_copy', grade, level, 'Circle the card where the copy is the same.', pics(rng, opts[0], opts[1:], stack=True), '',
              'On each card: a picture, then a copy. Which copy is the same? Circle that card.', dict(v='copy'),
              mistakes='A copy with one shape changed or moved: check each shape and its place.',
              say='Check each shape: the same shape, the same place.', stuck=f'Copy a picture with real shape blocks. Check it shape by shape. Reteach: {title} (PK).',
              ell='Say "the same" and "not the same". Point to each shape and its copy.', tier2='Cover all but one card. Check shape by shape.',
              steps=[S('Look at the picture and the copy.', ''), S('Check each shape and its place.', ''), S('Circle the card that is the same.', '')])


def fit(grade, level, rng, title):
    sup = level == 'Support'
    kinds = ['circle', 'square', 'triangle', 'rectangle']
    hole = rng.choice(kinds)
    wrong = rng.sample([k for k in kinds if k != hole], 1 if sup else 2)
    fill = rng.choice(FILLS)
    rot = lambda: 0 if sup else rng.choice([20, 35, 45, 60])
    opts = [fit_card(hole, hole, rot(), fill)] + [fit_card(hole, k, rot(), fill) for k in wrong]
    return mk('pk_fit', grade, level, 'Circle the shape that fits its hole.', pics(rng, opts[0], opts[1:], stack=True), '',
              f'On each card: a hole and a shape. The hole is {_a(hole)}. Which shape fits the hole? Circle that card.', dict(v='fit'),
              mistakes='A shape with other sides or corners: it will not fit, even turned.', say='Turn the shape in your head. Does it match the hole?',
              stuck=f'Use a shape sorter. Turn each shape until it fits. Reteach: {title} (PK).', ell=f'Say "{hole}" and "it fits". Act out turning.',
              tier2='Trace the hole, then trace each shape.',
              steps=[S(f'The hole is {_a(hole)}.', ''), S(f'Find the {hole}: it may be turned.', ''), S('Circle that card.', '')])


def turned(grade, level, rng, title):
    sup = level == 'Support'
    want = rng.choice(['square', 'triangle', 'rectangle'] if not sup else ['square', 'triangle'])
    pool = {'square': ['rectangle', 'triangle'], 'triangle': ['square', 'rectangle'], 'rectangle': ['square', 'triangle']}[want]
    if sup: pool = [k for k in pool if k != 'rectangle'][:1] or ['triangle']
    ks = [want] + pool
    fills = rng.sample(FILLS, 3)
    rots = [rng.choice([30, 45, 60]) if not sup else 45] + [rng.choice([0, 20, 40]) for _ in pool]
    opts = [shape2d(k, fills[i], rots[i]) for i, k in enumerate(ks)]
    return mk('pk_turned', grade, level, f'Circle the {want}.', pics(rng, opts[0], opts[1:]), '',
              f'The shapes are turned. Which one is the {want}? Circle it.', dict(v='name2d', want=want),
              mistakes='Thought a turned shape changed its name: a turned square is still a square.',
              say=f'Turning does not change the shape. Count the sides: {DESC[want]}.',
              stuck=f'Turn a real {want} block on the table. Is it still a {want}? Reteach: {title} (PK).',
              ell=f'Turn a {want} block. Say "still a {want}".', tier2='Turn the paper so the shape sits flat.',
              steps=[S('The shapes are turned.', ''), S(f'Find the one with {DESC[want]}.', ''), S(f'Circle the {want}.', want)])


def wheels(grade, level, rng, title):
    sup = level == 'Support'
    others = rng.sample(['square', 'triangle'], 1 if sup else 2)
    opts = [car('circle')] + [car(k) for k in others]
    return mk('pk_wheels', grade, level, 'Circle the car with wheels that roll.', pics(rng, opts[0], opts[1:]), '',
              'Look at the wheels on each car. Which wheels roll? Circle that car.', dict(v='wheels'),
              mistakes='Wheels with corners: corners stop a wheel rolling.', say='A wheel needs to be round to roll. Look for circles.',
              stuck=f'Try to roll a circle, a square and a triangle block. Reteach: {title} (PK).', ell='Say "round" and "roll". Roll a ball.',
              tier2='Trace each wheel. Does it have corners?',
              steps=[S('Look at the wheels.', ''), S('Round wheels roll. Corners do not.', 'circle'), S('Circle that car.', '')])


DESC3 = {'cube': '6 square faces, like a box', 'sphere': 'round like a ball', 'cone': 'a circle face and a point',
         'cylinder': '2 circle faces, like a can'}


def name3d(grade, level, rng, title):
    sup = level == 'Support'
    pool = ['cube', 'sphere', 'cone', 'cylinder']
    ks = rng.sample(pool, 2 if sup else 3)
    want = ks[0]
    cols = rng.sample(SOLID_COL, 3)
    opts = [solid(k, cols[i]) for i, k in enumerate(ks)]
    return mk('pk_name3d', grade, level, f'Circle the {want}.', pics(rng, opts[0], opts[1:]), '',
              f'Look at the shapes. Which one is the {want}? Circle it.', dict(v='solid', want=want),
              mistakes='A shape with other faces: look at the faces and the curved parts.', say=f'A {want}: {DESC3[want]}.',
              stuck=f'Hold the real shapes. Feel the faces. Reteach: {title} (PK).', ell=f'Show a real {want}. Say "{want}". Student points.',
              tier2='Match real shapes to the pictures first.',
              steps=[S(f'A {want}: {DESC3[want]}.', ''), S('Look at each shape.', ''), S(f'Circle the {want}.', want)])


def real3d_q(grade, level, rng, title):
    sup = level == 'Support'
    ks = rng.sample(list(REAL3D), 2 if sup else 3)
    want = ks[0]
    opts = [real3d(k) for k in ks]
    return mk('pk_real3d', grade, level, f'Circle the one shaped like {_a(want)}.', pics(rng, opts[0], opts[1:]), '',
              f'Look at {", ".join(REAL3D[k] for k in ks[:-1])} and {REAL3D[ks[-1]]}. Which one is shaped like {_a(want)}? Circle it.', dict(v='like', want=want),
              mistakes='A thing with another shape: look at its faces and curves.', say=f'{_a(want).capitalize()}: {DESC3[want]}.',
              stuck=f'Find real things in the room shaped like {_a(want)}. Reteach: {title} (PK).', ell=f'Say "{want}". Hold up {REAL3D[want]}.',
              tier2='Name each thing first.',
              steps=[S('Name each thing.', ''), S(f'Find the one shaped like {_a(want)}.', REAL3D[want]), S('Circle it.', '')])


def face(grade, level, rng, title):
    sup = level == 'Support'
    want = rng.choice(['circle', 'square'])
    right = rng.choice(['cylinder', 'cone']) if want == 'circle' else 'cube'
    wrong = [k for k in ('sphere', 'cube', 'rectangular prism') if FACES[k] != want and k != right] if want == 'circle' else ['sphere', rng.choice(['cylinder', 'cone'])]
    wrong = rng.sample(wrong, 1 if sup else 2)
    cols = rng.sample(SOLID_COL, 3)
    opts = [solid(right, cols[0])] + [solid(k, cols[i + 1]) for i, k in enumerate(wrong)]
    return mk('pk_face', grade, level, f'Circle the shape with {_a(want)} face.', pics(rng, opts[0], opts[1:]), '',
              f'A face is a flat side. Which shape has {_a(want)} face? Circle it.', dict(v='face', want=want),
              mistakes=f'A shape with no flat {want}: look at each flat side.', say=f'Find the flat sides. Is one {_a(want)}?',
              stuck=f'Print with real solids in paint. Look at the shape it prints. Reteach: {title} (PK).',
              ell=f'Say "face: a flat side". Trace a {want} face on a real solid.', tier2='Touch the flat sides of a real solid.',
              steps=[S('Find the flat sides.', ''), S(f'Find {_a(want)} face.', right), S('Circle that shape.', '')])


def roll(grade, level, rng, title):
    sup = level == 'Support'
    want = rng.choice(['rolls', 'stays'])
    if want == 'rolls':
        right, wrong = rng.choice(['sphere', 'cylinder']), ['cube', 'rectangular prism']
    else:
        right, wrong = rng.choice(['cube', 'rectangular prism']), ['sphere', 'cylinder']
    wrong = rng.sample(wrong, 1 if sup else 2)
    if right in wrong: wrong.remove(right)
    cols = rng.sample(SOLID_COL, 3)
    opts = [solid(right, cols[0])] + [solid(k, cols[i + 1]) for i, k in enumerate(wrong)]
    p = 'rolls' if want == 'rolls' else 'cannot roll'
    return mk('pk_roll', grade, level, f'Circle the shape that {p}.', pics(rng, opts[0], opts[1:]), '',
              f'Look at the shapes. Which one {p}? Circle it.', dict(v='roll', want=want),
              mistakes='Curved shapes roll; shapes with only flat faces do not.' if want == 'rolls' else 'A curved shape: it rolls.',
              say='A curved surface rolls. Flat faces stay still.', stuck=f'Try to roll real solids down a ramp. Reteach: {title} (PK).',
              ell='Say "roll" and roll a ball. Say "stay" and put down a block.', tier2='Look for a curved side on each shape.',
              steps=[S('Look for curved sides.', ''), S(f'Find the one that {p}.', right), S('Circle it.', '')])


def where(grade, level, rng, title):
    sup = level == 'Support'
    pos = rng.sample(['on', 'under'], 2) if sup else rng.sample(['on', 'under', 'next to'], 3)
    want = pos[0]
    opts = [GD.table_ball(p, 220, 170) for p in pos]
    return mk('pk_where', grade, level, f'Circle the ball {want} the table.', pics(rng, opts[0], opts[1:]), '',
              f'Where is the ball? Circle the ball {want} the table.', dict(v='where', want=want),
              mistakes={'on': 'Under: mixed up on and under.', 'under': 'On: mixed up on and under.', 'next to': 'On or under: not beside it.'}[want],
              say=f'Find the ball {want} the table.', stuck=f'Put a real ball {want} a table. Say the word together. Reteach: {title} (PK).',
              ell=f'Act it out with a ball and a chair: "{want}". Student points.', tier2='Move a toy to each place and say the word.',
              steps=[S(f'Look for the ball {want} the table.', ''), S('Check each picture.', ''), S('Circle it.', want)])


def front(grade, level, rng, title):
    sup = level == 'Support'
    pos = rng.sample(['front', 'behind'], 2) if sup else rng.sample(['front', 'behind', 'next to'], 3)
    want = pos[0]
    word = {'front': 'in front of', 'behind': 'behind', 'next to': 'next to'}[want]
    opts = [box_ball(p) for p in pos]
    return mk('pk_front', grade, level, f'Circle the ball {word} the box.', pics(rng, opts[0], opts[1:]), '',
              f'Look at the ball and the box. Circle the ball {word} the box.', dict(v='front', want=want),
              mistakes={'front': 'Behind: the box hides part of a ball behind it.', 'behind': 'In front: a ball in front hides part of the box.',
                        'next to': 'In front or behind: not beside it.'}[want],
              say='In front: you see all of the ball. Behind: the box hides part of the ball.',
              stuck=f'Put a real ball in front of, behind and next to a box. Look from your seat. Reteach: {title} (PK).',
              ell=f'Act it out: "{word}". Student points.', tier2='Ask: which one can you see all of?',
              steps=[S('Look at the ball and the box.', ''), S(f'Find the ball {word} the box.', ''), S('Circle it.', word)])


FN = {'pk_name2d': name2d, 'pk_real2d': real2d, 'pk_combine': combine, 'pk_compose': compose, 'pk_decompose': decompose,
      'pk_copy': copy_q, 'pk_fit': fit, 'pk_turned': turned, 'pk_wheels': wheels, 'pk_name3d': name3d,
      'pk_real3d': real3d_q, 'pk_face': face, 'pk_roll': roll, 'pk_where': where, 'pk_front': front}


# ================================================================ solve: read the drawing again
def _unique(flags):
    hits = [i for i, f in enumerate(flags) if f]
    return hits[0] if len(hits) == 1 else -1


def _a1(s, name):
    m = re.search(rf'data-{name}="([^"]*)"', s)
    return m.group(1) if m else None


def _shape_of(o):
    return G._classify2d(o)


def _half(o, i):
    """the shapes of one half of a copy card: [(shape, its place)] in drawing order."""
    part = o.split(f'data-half="{i}"', 1)[1]
    if i == 0: part = part.split('data-half="1"', 1)[0]
    return re.findall(r'<g data-k="([a-z]+)"><[a-z]+ (?:cx="([\d.]+)" cy="([\d.]+)"|x="([\d.]+)" y="([\d.]+)"|points="([^"]+)")', part)


def solve(it):
    c, pic, opts = it['calc'], it.get('picture') or '', it['answer']['options']
    v, want = c['v'], c.get('want')
    num = lambda x: _unique([re.sub(r'<[^>]+>', '', o).strip() == str(x) for o in opts])
    if v == 'name2d': return _unique([_shape_of(o) == want for o in opts])
    if v == 'like': return _unique([_a1(o, 'like') == want for o in opts])
    if v == 'parts':
        parts = re.findall(r'data-part="([a-z]+)"', pic)
        return num(sum(1 for p in parts if c['part'] is None or p == c['part']))
    if v == 'cut':
        return _unique([re.findall(r'data-piece="([a-z]+)"', o) == [want] * c['n'] for o in opts])
    if v == 'copy':
        return _unique([_half(o, 0) == _half(o, 1) for o in opts])
    if v == 'fit': return _unique([_a1(o, 'hole') == _a1(o, 'pc') for o in opts])
    if v == 'wheels': return _unique([set(re.findall(r'data-wheel="([a-z]+)"', o)) == {'circle'} for o in opts])
    if v == 'solid': return _unique([_a1(o, 'solid') == want for o in opts])
    if v == 'face': return _unique([FACES[_a1(o, 'solid')] == want for o in opts])
    if v == 'roll': return _unique([ROLLS[_a1(o, 'solid')] == (want == 'rolls') for o in opts])
    if v == 'where': return _unique([G._table_pos(o) == want for o in opts])
    if v == 'front': return _unique([_a1(o, 'pos') == want for o in opts])
    raise KeyError(v)
