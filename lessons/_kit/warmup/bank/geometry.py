"""Geometry bank (shape, position): the contract in bank/__init__.py. Owner: the Geometry strand agent (warmups-all).

Lesson skills follow the G2 lessons' own questions (lessons/_kit/defs/g2_*.py): name and describe 2D shapes by their
sides and vertices, polygons on dot paper, 3D shapes by faces, edges and vertices (hidden edges dashed), straw and clay
ball models, right angles, acute and obtuse angles, quarter, half and three-quarter turns, parallel and perpendicular
lines, measuring a line with a centimeter ruler. Long-term review (REVIEW) covers the earlier grades: 2D shapes (PK),
3D shapes (K), position and turns (PK), symmetry (G1).
Question types are adapted from our lessons and from Flashback- and 5-a-day-style questions; numbers, words and drawings
are our own (geometry_draw.py).

solve() works the answer out again from the PICTURE where it can (counts the corners of the drawn polygon, the straws and
clay balls, the cube faces; measures the drawn angles, lines and the line on the ruler; reflects a shape in its dashed
line), else from item['calc'] with its own rules.
"""
import math
import re

from .. import items as I
from . import geometry_draw as D

G = I.G_ORDER

SKILLS = {
    'sides2d': 'count the sides or vertices of a 2D shape; name it; circle the pentagon',
    'name2d': 'circle the circle, triangle, square or rectangle (PK, K)',
    'polygon': 'circle the polygon (straight sides, closed); count the vertices of a polygon on dot paper',
    'fev': 'faces, edges or vertices of a 3D shape (hidden edges dashed); flat faces of a cylinder or cone',
    'name3d': 'circle the cube, sphere, cone, cylinder or pyramid',
    'make3d': 'straws (edges) and clay balls (vertices) of a model; cubes that make a shape',
    'rightangle': 'circle the right angle; how many right angles a shape has',
    'acuteobtuse': 'acute or obtuse (compare with a right angle); circle the obtuse angle; the angle between clock hands',
    'turns': 'where the arrow faces after a quarter, half or three-quarter turn; the turn of the minute hand',
    'turnsize': 'quarter, half or three-quarter turn: before and after arrows (G1)',
    'parallel': 'circle the parallel lines; circle the perpendicular lines',
    'hv': 'circle the horizontal or vertical line; horizontal, vertical or neither',
    'ruler': 'how long is the line? (cm, mm, not starting at 0)',
    'where': 'circle the ball on, under or next to the table (PK)',
    'rel': 'the star is above, below or next to the square (K, G1)',
    'symmetry': 'circle the line of symmetry',
}
REVIEW = {'shape2d': 'PK', 'shape3d': 'K', 'position': 'PK', 'symmetry': 'G1'}
DOMAIN_NAME = {'shape2d': '2D shapes', 'shape3d': '3D shapes', 'position': 'Position and turns', 'symmetry': 'Symmetry'}

MIN_H = {   # the smallest readable print height of each skill's picture, mm (bank contract: the one-page fit)
    'sides2d': 22, 'name2d': 18, 'polygon': 24, 'fev': 26, 'name3d': 22, 'make3d': 26, 'rightangle': 20, 'acuteobtuse': 22,
    'turns': 30, 'turnsize': 22, 'parallel': 20, 'ruler': 24, 'where': 20, 'rel': 22, 'symmetry': 22, 'hv': 18,
}
CLOCK_MM = 45

FEV = {   # faces, edges, vertices (the lesson table); solve() counts them from the 3D model instead
    'cube': (6, 12, 8), 'rectangular prism': (6, 12, 8), 'square pyramid': (5, 8, 5), 'triangular prism': (5, 9, 6),
    'triangular pyramid': (4, 6, 4),
}
FLAT = {'cylinder': 2, 'cone': 1}
SIDES = {'triangle': 3, 'square': 4, 'rectangle': 4, 'pentagon': 5, 'hexagon': 6, 'octagon': 8, 'right triangle': 3,
         'thin triangle': 3, 'house': 5, 'arrow pentagon': 5, 'tall hexagon': 6, 'L hexagon': 6, 'kite': 4, 'trapezoid': 4,
         'right trapezoid': 4, 'quad': 4, 'parallelogram': 4}
RIGHT_ANGLES = {'rectangle': 4, 'square': 4, 'right triangle': 1, 'house': 2, 'right trapezoid': 2}
DOTS = {   # polygons on 7 x 5 dot paper (every vertex on a dot)
    'triangle': [(1, 0), (5, 0), (3, 3)], 'right triangle': [(1, 0), (5, 0), (1, 4)], 'rectangle': [(1, 0), (6, 0), (6, 3), (1, 3)],
    'square': [(2, 0), (5, 0), (5, 3), (2, 3)], 'house': [(1, 0), (5, 0), (5, 2), (3, 4), (1, 2)],
    'hexagon': [(1, 0), (4, 0), (5, 2), (4, 4), (1, 4), (0, 2)], 'L hexagon': [(0, 0), (4, 0), (4, 2), (2, 2), (2, 4), (0, 4)],
    'trapezoid': [(0, 0), (6, 0), (4, 3), (2, 3)], 'kite': [(3, 0), (5, 2), (3, 4), (1, 2)],
    'pentagon': [(0, 1), (3, 0), (6, 1), (5, 4), (1, 4)],
}


# ---------------------------------------------------------------- helpers
def S(text, change=''):
    return {'text': text, 'change': str(change)}


def mk(skill, grade, level, prompt, answer, picture='', focus=True, read=None, mistakes='', say='', stuck='', ell='',
       tier2='', calc=None, steps=None):
    it = I.item(skill, grade, level, prompt, answer, picture, focus, read, mistakes, say, stuck, calc)
    it['teacher'].update(ell=ell, tier2=tier2)
    it['steps'] = steps or []
    if picture or any(str(o).lstrip().startswith('<svg') for o in answer.get('options', [])):
        it['min_h_mm'] = CLOCK_MM if 'aclock' in picture else MIN_H.get(skill, 24)
    return it


def digits(v, unit=None):
    a = {'type': 'digits', 'value': str(v)}
    if unit: a['unit'] = unit
    return a


def circle(opts, right, stack=False):
    a = {'type': 'circle', 'options': opts, 'right': right}
    if stack: a['stack'] = True
    return a


def choice(opts, right):
    return {'type': 'choice', 'options': opts, 'right': right}


def gi(g):
    return G.index(g)


def shuffled(rng, xs):
    xs = list(xs); rng.shuffle(xs); return xs


# ---------------------------------------------------------------- skill from the lesson title
def skill_of(title, grade):
    t = title.lower()
    if gi(grade) > gi('G2'): raise NotImplementedError    # G3 to G5: phase 2
    rules = [('symmetr', 'symmetry'), ('parallel', 'parallel'), ('perpendicular', 'parallel'), ('right angle', 'rightangle'),
             ('horizontal', 'hv'), ('vertical', 'hv'),
             ('compare angles', 'acuteobtuse'), ('turns and angles', 'turns'), ('turn', 'turns'), ('measure and draw', 'ruler'),
             ('make 3d', 'make3d'), ('polygon', 'polygon'), ('edges', 'fev'), ('faces', 'fev'), ('vertices on 3d', 'fev'),
             ('3d', 'fev'), ('3-d', 'fev'), ('position', 'position'), ('movement', 'position'), ('above', 'position'),
             ('left and right', 'position'), ('forwards', 'position'), ('2d', 'sides2d'), ('2-d', 'sides2d'),
             ('sides', 'sides2d'), ('circles and triangles', 'sides2d'), ('4 sides', 'sides2d'), ('shapes', 'sides2d')]
    for k, v in rules:
        if k in t:
            if v == 'fev' and grade in ('PK', 'K'): return 'name3d'
            if v == 'sides2d' and grade in ('PK', 'K'): return 'name2d'
            if 'pattern' in t: break
            return v
    raise NotImplementedError     # patterns, maps, ordinal numbers: not shape questions (the pilot's fallback)


def make(skill, grade, level, rng, title=''):
    sup = level == 'Support'
    t = title.lower()
    if skill == 'position': return review('position', grade, level, rng)
    if skill == 'symmetry': return symmetry(grade, level, rng)
    if skill == 'name2d': return name2d(grade, level, rng)
    if skill == 'name3d': return name3d(grade, level, rng)
    if skill == 'sides2d':
        if grade in ('PK', 'K'): return name2d(grade, level, rng)
        if grade == 'G1': return sides2d(grade, 'Support', rng, what='vertices' if 'vertices' in t else 'sides')
        return sides2d(grade, level, rng)
    if skill == 'fev':
        if grade in ('PK', 'K'): return name3d(grade, level, rng)
        if grade == 'G1':
            what = 'edges' if 'edges' in t else 'vertices' if 'vertices' in t else 'faces'
            return fev(grade, level, rng, what=what, kinds=['cube', 'square pyramid'] if sup else ['cube', 'rectangular prism', 'square pyramid', 'triangular prism'])
        return fev(grade, level, rng) if not sup else (name3d(grade, level, rng) if rng.random() < .5 else fev(grade, level, rng, kinds=['cube']))
    if skill == 'turns':
        if grade in ('PK', 'K', 'G1'): return turnsize(grade, level, rng)
        return turns(grade, level, rng)
    fn = {'polygon': polygon, 'make3d': make3d, 'rightangle': rightangle, 'acuteobtuse': acuteobtuse, 'parallel': parallel,
          'ruler': ruler, 'hv': hv, 'turnsize': turnsize, 'where': where, 'rel': rel}[skill]
    return fn(grade, level, rng)


# ---------------------------------------------------------------- 2D shapes
def sides2d(grade, level, rng, what=None):
    sup = level == 'Support'
    r = rng.random()
    if sup or r < .4:
        kinds = ['triangle', 'square', 'pentagon', 'hexagon'] if sup else ['house', 'arrow pentagon', 'tall hexagon', 'L hexagon', 'kite',
                                                                         'trapezoid', 'quad', 'octagon', 'right trapezoid', 'thin triangle']
        k = rng.choice(kinds)
        what = what or rng.choice(['sides', 'vertices'])
        n = SIDES[k]
        pic = D.shape(k, 300, 210, fill=rng.choice(D.FILLS), rot=0 if sup else rng.choice([0, 0, 15, -12]))
        one = 'side' if what == 'sides' else 'vertex'
        return mk('sides2d', grade, level, f'How many {what}?', digits(n), pic,
                  mistakes=f'{n + 1} or {n - 1}: counted a {one} twice or missed one.',
                  say='Touch each side and count.' if what == 'sides' else 'A vertex is a corner. Touch each corner and count.',
                  stuck=f'Put a finger on one {one} and mark it. Count round to it again. Reteach: count sides and vertices on 2D shapes (G1).',
                  ell=f'Point: "side" (run a finger along it), "vertex" (tap the corner). Say: "It has ___ {what}."',
                  tier2='Trace the shape with a finger. Make a tally mark for each one.',
                  calc=dict(what=what),
                  steps=[S(f'Start at one {one}. Mark it.', ''), S(f'Touch each {one} as you count.', f'1, 2, … {n}'),
                         S(f'It has {n} {what}.', n)])
    if r < .7:
        n = rng.choice([4, 5, 6])
        k = rng.choice([x for x in ('kite', 'trapezoid', 'quad', 'parallelogram', 'right trapezoid', 'house', 'arrow pentagon',
                                    'tall hexagon', 'L hexagon') if SIDES[x] == n])
        opts = shuffled(rng, ['quadrilateral', 'pentagon', 'hexagon'])
        name = D.NAME[n]
        return mk('sides2d', grade, level, 'Which is the name of the shape?', choice(opts, opts.index(name)),
                  D.shape(k, 300, 210, fill=rng.choice(D.FILLS)), read='Which is the name of the shape? Count the sides.',
                  mistakes='Named it by how it looks (a house, an arrow), not by its sides. A shape that is not regular keeps its name.',
                  say='Count the straight sides. The number of sides gives the name.',
                  stuck='4 sides: quadrilateral. 5 sides: pentagon. 6 sides: hexagon. Count with the student. Reteach: name 2D shapes by their sides.',
                  ell='Say the names with the student: "quad: 4", "penta: 5", "hexa: 6". Accept pointing to the name.',
                  tier2='Make tally marks for the sides first, then match the number to the name.',
                  calc=dict(),
                  steps=[S('Count the straight sides.', f'1 … {n}'), S(f'{n} sides: a {name}.', f'{n} → {name}'), S(f'The answer is {name}.', name)])
    want = rng.choice(['quadrilateral', 'pentagon', 'hexagon'])
    pool = {4: ['kite', 'trapezoid', 'quad', 'square', 'parallelogram'], 5: ['house', 'pentagon', 'arrow pentagon'],
            6: ['hexagon', 'tall hexagon', 'L hexagon']}
    ks = [rng.choice(pool[n]) for n in (4, 5, 6)]
    ks = shuffled(rng, ks)
    fill = rng.choice(D.FILLS)
    opts = [D.shape(k, 200, 170, fill=fill) for k in ks]
    n = {'quadrilateral': 4, 'pentagon': 5, 'hexagon': 6}[want]
    right = [SIDES[k] for k in ks].index(n)
    return mk('sides2d', grade, level, f'Circle the {want}.', circle(opts, right), '', focus=False,
              mistakes='Picked the shape that looks most like the usual picture; did not count the sides.',
              say=f'A {want} has {n} straight sides. Count the sides of each shape.',
              stuck=f'Count the sides of each shape with the student. Find the one with {n}. Reteach: name 2D shapes by their sides.',
              ell=f'Say: "{want}: {n} sides." Hold up {n} fingers. Accept pointing.',
              tier2='Number the sides of each shape with a pencil.',
              calc=dict(want=want),
              steps=[S(f'A {want} has {n} sides.', n), S('Count the sides of each shape.', ', '.join(str(SIDES[k]) for k in ks)),
                     S(f'Circle the shape with {n} sides.', want)])


def name2d(grade, level, rng):
    sup = level == 'Support'
    pool = ['circle', 'triangle', 'square'] if grade == 'PK' or sup else ['circle', 'triangle', 'square', 'rectangle']
    want = rng.choice(pool)
    others = [k for k in pool if k != want]
    if want == 'square' and 'rectangle' in pool: others = ['rectangle'] + [k for k in others if k != 'rectangle']
    if want == 'rectangle': others = ['square'] + [k for k in others if k != 'square']
    ks = shuffled(rng, [want] + (others[:1] + rng.sample(others[1:], 1) if len(others) > 2 else others[:2]))
    fills = shuffled(rng, D.FILLS[:4])
    rots = {k: (rng.choice([0, 25, 180]) if k == 'triangle' and not sup and grade != 'PK' else 0) for k in ks}
    opts = [D.shape(k, 200, 170, fill=fills[i], rot=rots[k]) for i, k in enumerate(ks)]
    desc = {'circle': 'round, no corners', 'triangle': '3 sides', 'square': '4 sides, all the same length',
            'rectangle': '4 sides: 2 long and 2 short'}[want]
    return mk('name2d', grade, level, f'Circle the {want}.', circle(opts, ks.index(want)), '', focus=False,
              mistakes={'square': 'The rectangle: it has 4 sides too, but 2 are longer.', 'rectangle': 'The square: all 4 sides are the same length.',
                        'triangle': 'A shape with more sides, or a turned triangle missed.', 'circle': 'A shape with corners.'}[want],
              say=f'A {want}: {desc}.', stuck=f'Trace each shape with a finger. Say what you feel: sides, corners, round. Reteach: name 2D shapes ({grade}).',
              ell=f'Hold up a {want} shape. Say "{want}". Student points to the same shape.',
              tier2='Use real shape blocks. Match the block to the picture.',
              calc=dict(want=want),
              steps=[S(f'A {want} is {desc}.', ''), S('Look at each shape.', ''), S(f'Circle the {want}.', want)])


def polygon(grade, level, rng):
    sup = level == 'Support'
    if sup or rng.random() < .5:
        p = D.shape(rng.choice(['triangle', 'square']) if sup else rng.choice(['house', 'L hexagon', 'kite', 'quad', 'arrow pentagon']),
                    200, 170, fill=D.FILLS[2])
        n1 = 'open' if sup else 'open tri'
        n2 = rng.choice(['curved', 'circle']) if sup else rng.choice(['semicircle', 'curved'])
        ks = shuffled(rng, ['poly', n1, n2])
        opts = [p if k == 'poly' else D.not_polygon(k, 200, 170, fill=D.FILLS[2]) for k in ks]
        return mk('polygon', grade, level, 'Circle the polygon.', circle(opts, ks.index('poly')), '', focus=False,
                  mistakes='The open shape: a polygon is closed. The curved shape: a polygon has only straight sides.',
                  say='A polygon is closed and has only straight sides.',
                  stuck='Run a finger round each shape. Does it close? Is every side straight? Reteach: recognize 2D shapes (sides).',
                  ell='Say: "closed" (finger goes all the way round), "straight" (use a ruler). Accept pointing.',
                  tier2='Lay a ruler on each side. Curved sides do not fit the ruler.',
                  calc=dict(kinds=ks),
                  steps=[S('Is it closed? Follow the sides all the way round.', ''), S('Are all the sides straight?', ''),
                         S('Closed and straight: circle the polygon.', '')])
    k = rng.choice(list(DOTS))
    pts = DOTS[k]
    what = rng.choice(['vertices', 'sides'])
    n = len(pts)
    return mk('polygon', grade, level, f'How many {what} does the polygon have?', digits(n), D.dot_polygon(pts, 7, 5, 360, 250),
              mistakes=f'{n + 1}: counted the first {"vertex" if what == "vertices" else "side"} again; or counted the dots, not the {what}.',
              say='Each vertex is on a dot. Count the corners of the shape.' if what == 'vertices' else 'Count the straight sides, from dot to dot.',
              stuck='Put a counter on the first one. Go round until you get back to it. Reteach: draw polygons on dot paper.',
              ell=f'Say "{what}" and point. Student says the count: "___ {what}."',
              tier2='Trace the polygon with a colored pencil, one side at a time.',
              calc=dict(what=what),
              steps=[S(f'Start at one {"vertex" if what == "vertices" else "side"}.', ''), S('Count round the shape.', f'1 … {n}'),
                     S(f'The polygon has {n} {what}.', n)])


# ---------------------------------------------------------------- 3D shapes
def name3d(grade, level, rng):
    sup = level == 'Support'
    pool = ['cube', 'sphere', 'cone', 'cylinder'] if gi(grade) <= gi('K') or sup else ['cube', 'sphere', 'cone', 'cylinder', 'square pyramid', 'rectangular prism']
    want = rng.choice(pool)
    conf = {'cube': 'rectangular prism', 'rectangular prism': 'cube', 'cone': 'square pyramid', 'square pyramid': 'cone',
            'cylinder': 'cone', 'sphere': 'cylinder'}
    other = [k for k in pool if k != want]
    first = conf[want] if conf[want] in pool else rng.choice(other)
    ks = shuffled(rng, [want, first, rng.choice([k for k in other if k != first])])
    cols = shuffled(rng, list(D.SOLID))
    opts = [D.solid(k, 200, 180, color=cols[i]) for i, k in enumerate(ks)]
    desc = {'cube': '6 square faces', 'sphere': 'round like a ball', 'cone': 'a circle face and a point',
            'cylinder': '2 circle faces and a curved surface', 'square pyramid': 'a square face and 4 triangle faces',
            'rectangular prism': '6 rectangle faces, like a box'}[want]
    return mk('name3d', grade, level, f'Circle the {want}.', circle(opts, ks.index(want)), '', focus=False,
              mistakes=f'The {first}: it looks like a {want} in one way. Check the faces.',
              say=f'A {want} has {desc}.', stuck=f'Hold up the real shapes. Feel the faces. Reteach: recognize and name 3D shapes ({grade}).',
              ell=f'Show a real {want} (a ball, a can, a box ...). Say "{want}". Student points.',
              tier2='Match real shapes from the shape box to the pictures first.',
              calc=dict(want=want),
              steps=[S(f'A {want}: {desc}.', ''), S('Look at the faces of each shape.', ''), S(f'Circle the {want}.', want)])


def fev(grade, level, rng, what=None, kinds=None):
    sup = level == 'Support'
    if not kinds and not sup and rng.random() < .2:
        k = rng.choice(['cylinder', 'cone'])
        n = FLAT[k]
        return mk('fev', grade, level, f'How many flat faces does the {k} have?', digits(n), D.solid(k, 260, 220, color=rng.choice(list(D.SOLID))),
                  mistakes=f'{n - 1 if n > 1 else 2}: missed the hidden face, or counted the curved surface as flat.',
                  say='A flat face is flat like a table. The curved surface is not flat.',
                  stuck=f'Stand a real {k} on the table. Which faces sit flat? Reteach: count faces on 3D shapes (G1).',
                  ell='Say "flat" (hand flat) and "curved" (hand round). Student touches each flat face.',
                  tier2=f'Use a real {k}. Put a sticker on each flat face.',
                  calc=dict(kind=k, what='flat'),
                  steps=[S('Find the flat faces. The dashed line shows a hidden one.', ''), S('Count them.', f'1 … {n}'),
                         S(f'The {k} has {n} flat face{"s" if n > 1 else ""}.', n)])
    kinds = kinds or (['cube'] if sup else ['cube', 'rectangular prism', 'square pyramid', 'triangular prism'])
    k = rng.choice(kinds)
    what = what or rng.choice(['faces'] if sup else ['faces', 'edges', 'vertices'])
    n = FEV[k][['faces', 'edges', 'vertices'].index(what)]
    seen = {'faces': {'cube': 3, 'rectangular prism': 3, 'square pyramid': 2, 'triangular prism': 3},
            'edges': {'cube': 9, 'rectangular prism': 9, 'square pyramid': 5, 'triangular prism': 8},
            'vertices': {'cube': 7, 'rectangular prism': 7, 'square pyramid': 4, 'triangular prism': 6}}[what].get(k, n - 1)
    one = {'faces': 'face', 'edges': 'edge', 'vertices': 'vertex'}[what]
    word = {'faces': 'A face is a flat surface.', 'edges': 'An edge is where 2 faces meet.', 'vertices': 'A vertex is a corner, where edges meet.'}[what]
    return mk('fev', grade, level, f'How many {what} does the {k} have?', digits(n), D.solid(k, 280, 220, color=rng.choice(list(D.SOLID))),
              mistakes=f'{seen}: counted only the {what} you can see. Count the hidden ones too (dashed lines).' if seen != n else f'{n + 1}: counted one twice.',
              say=f'{word} Count the hidden ones too.',
              stuck=f'Hold a real {k}. Touch each {one} and count. Reteach: count {what} on 3D shapes (G1).',
              ell=f'Point and say "{one}". Student says: "It has ___ {what}."',
              tier2=f'Use a real {k}. Put a sticker on each {one} as you count.',
              calc=dict(kind=k, what=what),
              steps=[S(word, ''), S(f'Count the {what} you can see.', f'{seen}' if seen != n else f'{n}'),
                     S('Add the hidden ones (dashed lines, the back).', f'{seen} + {n - seen} = {n}' if seen != n else ''),
                     S(f'The {k} has {n} {what}.', n)])


def make3d(grade, level, rng):
    sup = level == 'Support'
    if sup or rng.random() < .4:
        cols = rng.randint(2, 3) if sup else rng.randint(3, 4)
        while True:
            hs = [rng.randint(1, 2 if sup else 3) for _ in range(cols)]
            if (3 <= sum(hs) <= 6) if sup else (5 <= sum(hs) <= 9): break
        n = sum(hs)
        return mk('make3d', grade, level, 'How many cubes make this shape?', digits(n), D.cubes(hs, 330, 230),
                  mistakes=f'{n + max(hs) - 1}: counted a side face as another cube.' if max(hs) > 1 else f'{n + 1}: counted a cube twice.',
                  say='Count the front faces: one front face is one cube.',
                  stuck='Build it with real cubes. Take them off one at a time and count. Reteach: count cubes in a shape.',
                  ell='Say "cube" and point to one. Student counts aloud.', tier2='Build the shape with cubes, then count.',
                  calc=dict(),
                  steps=[S('One front face is one cube.', ''), S('Count column by column.', ' + '.join(str(h) for h in hs)),
                         S(f'{n} cubes make the shape.', n)])
    k = rng.choice(['cube', 'rectangular prism', 'square pyramid', 'triangular prism', 'triangular pyramid'])
    what = rng.choice(['straws', 'clay balls'])
    f, e, v = FEV[k]
    n = e if what == 'straws' else v
    return mk('make3d', grade, level, f'How many {what} make this {k}?', digits(n), D.skeleton(k, 320, 230),
              mistakes=(f'{v}: counted the clay balls (vertices), not the straws (edges).' if what == 'straws'
                        else f'{e}: counted the straws (edges), not the clay balls (vertices).'),
              say='Straws make the edges. Clay balls make the vertices.',
              stuck=f'Build the {k} with straws and clay. Count as you build. Reteach: edges and vertices of 3D shapes.',
              ell='Point: "straw" is an edge, "clay ball" is a vertex. Student counts aloud.',
              tier2='Cross off each one with a pencil as you count.',
              calc=dict(kind=k, what=what),
              steps=[S('Straws are edges. Clay balls are vertices.', ''), S(f'Count the {what}. Cross each one off.', f'1 … {n}'),
                     S(f'{n} {what} make the {k}.', n)])


# ---------------------------------------------------------------- angles
def rightangle(grade, level, rng):
    sup = level == 'Support'
    if sup or rng.random() < .55:
        if sup:
            degs = [rng.randint(35, 55), 90, rng.randint(125, 145)]
            rots = [0, 0, 0]
        else:
            degs = [90, rng.choice([rng.randint(65, 75), rng.randint(105, 115)]), rng.choice([rng.randint(30, 50), rng.randint(130, 150)])]
            rots = [rng.randint(20, 60), rng.randint(0, 40), rng.randint(0, 40)]
        order = shuffled(rng, range(3))
        degs = [degs[i] for i in order]; rots = [rots[i] for i in order]
        opts = [D.angle(d, r, 200, 160) for d, r in zip(degs, rots)]
        return mk('rightangle', grade, level, 'Circle the right angle.', circle(opts, degs.index(90)), '', focus=False,
                  mistakes='A turned right angle is still a right angle. An angle close to a square corner is not one.',
                  say='A right angle is a square corner, a quarter turn. Check with the corner of a piece of paper.',
                  stuck='Fold a paper corner to make a right-angle checker. Put it on each angle. Reteach: right angles.',
                  ell='Say "right angle" and show a square corner (book, paper). Student points.',
                  tier2='Use the paper checker on each angle: does it fit exactly?',
                  calc=dict(),
                  steps=[S('Make a right-angle checker: a square corner.', ''), S('Put the checker on each angle.', ''),
                         S('It fits exactly: circle that right angle.', '90°')])
    k = rng.choice(list(RIGHT_ANGLES))
    n = RIGHT_ANGLES[k]
    return mk('rightangle', grade, level, f'How many right angles does the shape have?', digits(n),
              D.shape(k, 300, 210, fill=rng.choice(D.FILLS), rot=rng.choice([0, 0, 12, -15])),
              mistakes=f'{len(D.SHAPES[k])}: counted every corner, not only the square corners.' if len(D.SHAPES[k]) != n else f'{n - 1}: missed a turned corner.',
              say='Check each corner with the right-angle checker.',
              stuck='Put the paper checker in each corner. Mark the corners where it fits. Reteach: right angles.',
              ell='Say "right angle" and show a square corner. Student taps each one and counts.',
              tier2='Mark each square corner with a small square, then count the marks.',
              calc=dict(kind=k),
              steps=[S('Check each corner with the checker.', f'{len(D.SHAPES[k])} corners'), S('Mark the corners where it fits.', ''),
                     S(f'The shape has {n} right angle{"s" if n != 1 else ""}.', n)])


def acuteobtuse(grade, level, rng):
    sup = level == 'Support'
    r = rng.random()
    WORDS3 = ['acute', 'right angle', 'obtuse']
    if sup or r < .4:
        d = rng.choice([rng.randint(30, 60), rng.randint(120, 150)] if sup else [rng.randint(25, 75), rng.randint(105, 160), 90] if rng.random() < .2
                       else [rng.randint(25, 75), rng.randint(105, 160)])
        opts = ['acute', 'obtuse'] if sup else WORDS3
        name = 'acute' if d < 90 else 'obtuse' if d > 90 else 'right angle'
        pic = D.angle(d, 0 if sup else rng.randint(0, 50), 300, 210, checker=sup, L=(1, 1) if sup else (rng.choice([1, .7]), 1))
        return mk('acuteobtuse', grade, level, 'Is the angle acute or obtuse?' if sup else 'Which word is right for this angle?', choice(opts, opts.index(name)), pic,
                  read='Is the angle acute or obtuse?' if sup else 'Is the angle acute, a right angle or obtuse?',
                  mistakes='Mixed up the words: acute is smaller than a right angle, obtuse is greater.',
                  say='Compare with a right angle. Smaller: acute. Greater: obtuse.',
                  stuck='Put the right-angle checker on the angle (the dashed corner). Does the line go inside or outside it? Reteach: right angles.',
                  ell='Show with arms: acute (small, "a cute little angle"), obtuse (wide open). Student copies and says the word.',
                  tier2='Use a paper corner as a checker. Inside the corner: acute. Outside: obtuse.',
                  calc=dict(),
                  steps=[S('Put a right angle on the angle.', '90°'),
                         S('The second line is inside the right angle.' if d < 90 else 'The second line is outside the right angle.' if d > 90 else 'The lines fit the right angle.',
                           'smaller' if d < 90 else 'greater' if d > 90 else 'the same'),
                         S(f'The angle is {name}.' if name != 'right angle' else 'It is a right angle.', name)])
    if r < .7:
        want = rng.choice(['acute', 'obtuse'])
        tgt = rng.randint(30, 70) if want == 'acute' else rng.randint(110, 150)
        oth = [90, rng.randint(110, 150) if want == 'acute' else rng.randint(30, 70)]
        degs = [tgt] + oth
        lens = [(.55, .55), (1, 1), (1, 1)] if want == 'obtuse' else [(1, 1), (.55, .55), (.55, .55)]
        order = shuffled(rng, range(3))
        degs = [degs[i] for i in order]; lens = [lens[i] for i in order]
        opts = [D.angle(d, rng.randint(0, 40), 200, 160, L=l) for d, l in zip(degs, lens)]
        return mk('acuteobtuse', grade, level, f'Circle the {want} angle.', circle(opts, degs.index(tgt)), '', focus=False,
                  mistakes='Picked by the length of the lines. Longer lines do not make a bigger turn.',
                  say=f'{"Acute: smaller than a right angle." if want == "acute" else "Obtuse: greater than a right angle."} Look at the turn, not the lines.',
                  stuck='Put the right-angle checker on each angle. Reteach: right angles.',
                  ell=f'Show "{want}" with your arms. Student copies, then points.',
                  tier2='Use a paper corner as a checker on each angle.',
                  calc=dict(want=want),
                  steps=[S('Put a right angle on each angle.', ''), S('Long or short lines do not matter: look at the turn.', ''),
                         S(f'Circle the {want} angle.', f'{tgt}°' if False else want)])
    h = rng.choice([1, 2, 4, 5, 7, 8, 10, 11])
    a = min(30 * h, 360 - 30 * h)
    name = 'acute' if a < 90 else 'obtuse'
    return mk('acuteobtuse', grade, level, 'Is the angle between the hands acute or obtuse?', choice(WORDS3, WORDS3.index(name)), D.shared_clock(h, 0, 240),
              read=f"It is {h} o'clock. Is the angle between the hands acute, a right angle or obtuse?",
              mistakes="Right angle: thought every o'clock time makes a square corner (only 3:00 and 9:00 do).",
              say=f"{h} o'clock. Look at the angle between the 2 hands. Compare it with a right angle.",
              stuck="Show 3 o'clock on a clock: a right angle. Is this angle smaller or greater? Reteach: right angles.",
              ell='Trace the 2 hands with a finger. Say "small" or "wide". Then the word.',
              tier2='Put a paper corner between the hands.',
              calc=dict(),
              steps=[S("3 o'clock makes a right angle.", '90°'), S(f'The hands at {h}:00 make a {"smaller" if a < 90 else "greater"} angle.', f'{"<" if a < 90 else ">"} right angle'),
                     S(f'The angle is {name}.', name)])


# ---------------------------------------------------------------- turns
QNAME = {1: 'quarter turn', 2: 'half turn', 3: 'three-quarter turn'}


def turns(grade, level, rng):
    sup = level == 'Support'
    if not sup and rng.random() < .4:
        end = rng.choice([3, 6, 9])
        q = end // 3
        opts = ['quarter turn', 'half turn', 'three-quarter turn']
        return mk('turns', grade, level, f'The red minute hand turned from 12 to {end}: which turn is it?', choice(opts, opts.index(QNAME[q])),
                  D.shared_clock(rng.choice([1, 2, 4, 7, 10]), end * 5, 240),
                  read=f'The minute hand turns clockwise from 12 to {end}. Is it a quarter turn, a half turn or a three-quarter turn?',
                  mistakes='Counted the numbers it passed, not the quarters: 12 to 3 is a quarter, 12 to 6 a half, 12 to 9 three quarters.',
                  say='12 to 3 is a quarter turn. Count the quarters.',
                  stuck='Fold a paper circle into quarters. Turn a pencil round it. Reteach: turns and angles (quarter, half, full).',
                  ell='Turn your body with the student: quarter, half, three-quarter. Say each word.',
                  tier2='Use a clock with a moving hand. Stop at 3, 6 and 9.',
                  calc=dict(end=end),
                  steps=[S('12 to 3 is 1 quarter turn.', '¼'), S(f'12 to {end} is {q} quarter{"s" if q > 1 else ""}.', f'{q} × ¼'),
                         S(f'It is a {QNAME[q]}.', QNAME[q])])
    start = rng.choice(D.DIRS)
    q = 1 if sup else rng.choice([1, 2, 3])
    cw = rng.random() < .6
    i0 = D.DIRS.index(start)
    right = D.DIRS[(i0 + (q if cw else -q)) % 4]
    if q == 1: wrong = [D.DIRS[(i0 + (-1 if cw else 1)) % 4], start if sup else D.DIRS[(i0 + 2) % 4]]
    elif q == 2: wrong = [D.DIRS[(i0 + 1) % 4], D.DIRS[(i0 - 1) % 4]]
    else: wrong = [D.DIRS[(i0 + (-3 if cw else 3)) % 4], D.DIRS[(i0 + 2) % 4]]
    opts = sorted([right] + wrong, key=D.DIRS.index)
    way = 'clockwise' if cw else 'counterclockwise'
    full = {'N': 'N (north)', 'E': 'E (east)', 'S': 'S (south)', 'W': 'W (west)'}
    return mk('turns', grade, level, f'The arrow makes a {QNAME[q]} {way}: where does it face now?',
              choice([full[o] for o in opts], opts.index(right)), D.compass(start, 300, 250, turn=True, cw=cw),
              read=f'The arrow faces {start}. It makes a {QNAME[q]} {way}. Where does it face now?',
              mistakes=f'{wrong[0]}: turned the wrong way.' + (f' {wrong[1]}: did not turn.' if wrong[1] == start else f' {wrong[1]}: turned the wrong amount.'),
              say=f'Start at {start}. {"Clockwise: the way clock hands go." if cw else "Counterclockwise: the other way to the clock hands."} Count {q} quarter{"s" if q > 1 else ""}.',
              stuck='Stand up and face the N sign in the room. Turn with the student. Reteach: describe turns (quarter, half).',
              ell='Act it out: point, turn your body, say "quarter turn", "clockwise".',
              tier2='Put a pencil on the compass. Turn it one quarter at a time.',
              calc=dict(start=start, q=q, cw=cw),
              steps=[S(f'The arrow starts at {start}.', start), S(f'Turn {way}, {q} quarter{"s" if q > 1 else ""}.',
                                                                 ' → '.join(D.DIRS[(i0 + (j if cw else -j)) % 4] for j in range(q + 1))),
                     S(f'It faces {right} now.', right)])


def turnsize(grade, level, rng):
    sup = level == 'Support'
    q = rng.choice([1, 2] if sup else [1, 2, 3])
    cw = True if sup else rng.random() < .6
    start = 'N' if sup else rng.choice(D.DIRS)
    end = D.DIRS[(D.DIRS.index(start) + (q if cw else -q)) % 4]
    opts = ['quarter turn', 'half turn'] if sup else ['quarter turn', 'half turn', 'three-quarter turn']
    return mk('turnsize', grade, level, 'Which turn does the arrow make?', choice(opts, opts.index(QNAME[q])),
              D.arrow_turn(start, end, cw, 380, 190),
              read=f'The arrow turns {"clockwise" if cw else "counterclockwise"}. Is it a quarter turn{"" if sup else ", a half turn or a three-quarter turn"}{" or a half turn" if sup else ""}?',
              mistakes='Half turn and quarter turn mixed up: a half turn faces the other way.',
              say='Look at the first arrow, then the second. Count the quarter turns.',
              stuck='Stand up. Face the front. Turn with the student: a quarter turn, a half turn. Reteach: describe turns.',
              ell='Turn your body: "quarter", "half". Student copies and says the word.', tier2='Turn a pencil on the table, one quarter at a time.',
              calc=dict(start=start, end=end, cw=cw),
              steps=[S('Look at where the arrow starts and ends.', f'{start} → {end}'), S('Count the quarter turns.', f'{q}'),
                     S(f'It is a {QNAME[q]}.', QNAME[q])])


# ---------------------------------------------------------------- lines
def parallel(grade, level, rng):
    sup = level == 'Support'
    want = 'parallel' if sup or rng.random() < .55 else 'perpendicular'
    if sup:
        ks = ['parallel', rng.choice(['perp', 'perpT']), rng.choice(['meet', 'cross'])]
        rots = [0, 0, 0]; lens = [(1, 1)] * 3
    elif want == 'parallel':
        ks = ['parallel', 'close', rng.choice(['perp', 'perpT', 'cross'])]
        rots = [rng.randint(15, 60), rng.randint(-20, 20), rng.randint(0, 30)]
        lens = [(1, rng.choice([.55, .7])), (1, 1), (1, 1)]
    else:
        ks = [rng.choice(['perp', 'perpT']), 'cross', 'parallel']
        rots = [rng.randint(20, 45), rng.randint(0, 30), rng.randint(0, 40)]
        lens = [(1, 1), (1, 1), (1, .7)]
    order = shuffled(rng, range(3))
    ks = [ks[i] for i in order]; rots = [rots[i] for i in order]; lens = [lens[i] for i in order]
    opts = [D.line_pair(k, r, 200, 160, lens=l) for k, r, l in zip(ks, rots, lens)]
    right = [i for i, k in enumerate(ks) if (k == 'parallel') == (want == 'parallel') and (want == 'parallel' or k in ('perp', 'perpT'))][0]
    rule = ('Parallel lines are always the same distance apart. They never meet.' if want == 'parallel'
            else 'Perpendicular lines meet at a right angle.')
    return mk('parallel', grade, level, f'Circle the {want} lines.', circle(opts, right), '', focus=False,
              mistakes=('The lines that nearly match would meet if they were longer. Different lengths can still be parallel.'
                        if want == 'parallel' else 'Lines that cross are not always perpendicular: check for a right angle.'),
              say=rule,
              stuck=('Lay 2 pencils side by side. Slide one along the other: the gap stays the same. Reteach: parallel lines.'
                     if want == 'parallel' else 'Put the right-angle checker where the lines meet. Reteach: right angles.'),
              ell='Show with 2 arms: parallel (side by side, like train tracks), perpendicular (a plus sign, square corner).',
              tier2='Use 2 pencils or straws to copy each pair, then check.',
              calc=dict(want=want),
              steps=[S(rule, ''), S('Check each pair of lines.' if want == 'parallel' else 'Check where each pair meets.', ''),
                     S(f'Circle the {want} lines.', want)])


def hv(grade, level, rng):
    sup = level == 'Support'
    if sup or rng.random() < .6:
        want = rng.choice(['horizontal', 'vertical'])
        ks = shuffled(rng, ['horizontal', 'vertical', 'slant'])
        slope = rng.choice([30, 40, 55, 125, 140])
        opts = [D.one_line(k, slope, 180, 150) for k in ks]
        return mk('hv', grade, level, f'Circle the {want} line.', circle(opts, ks.index(want)), '', focus=False,
                  mistakes=('The slanted line: it slopes, so it is neither. ' if not sup else '') + 'Horizontal and vertical mixed up.',
                  say='Horizontal: straight across, like the horizon. Vertical: straight up and down, like a flagpole.',
                  stuck='Lay a pencil flat on the table (horizontal), then stand it up (vertical). Reteach: horizontal and vertical lines.',
                  ell='Arms out flat: "horizontal". Arms up: "vertical". Student copies and says the word.',
                  tier2='Hold a ruler along the paper edges: across is horizontal, up and down is vertical.',
                  calc=dict(want=want),
                  steps=[S('Horizontal goes straight across. Vertical goes straight up and down.', ''), S('Check each line.', ''),
                         S(f'Circle the {want} line.', want)])
    k = rng.choice(['horizontal', 'vertical', 'slant'])
    opts = ['horizontal', 'vertical', 'neither']
    name = 'neither' if k == 'slant' else k
    return mk('hv', grade, level, 'Is the line horizontal, vertical or neither?', choice(opts, opts.index(name)),
              D.one_line(k, rng.choice([25, 35, 50, 130, 145]), 260, 200),
              mistakes='A slanted line is neither: it is not straight across and not straight up and down. Length does not matter.',
              say='Straight across: horizontal. Straight up and down: vertical. Sloping: neither.',
              stuck='Line up a pencil with the edge of the paper. Reteach: horizontal and vertical lines.',
              ell='Arms out flat: "horizontal". Arms up: "vertical". Arms sloping: "neither".',
              tier2='Put a ruler along the bottom edge of the page, then along the side edge. Does the line match either?',
              calc=dict(),
              steps=[S('Compare with the edges of the page.', ''), S({'horizontal': 'It goes straight across.', 'vertical': 'It goes straight up and down.',
                                                                    'slant': 'It slopes.'}[k], ''), S(f'The line is {name}.', name)])


# ---------------------------------------------------------------- measuring
def ruler(grade, level, rng):
    sup = level == 'Support'
    r = rng.random()
    if sup or r < .65:
        if sup or r < .3:
            start, L = 0, rng.randint(2, 5 if sup else 6)
        else:
            start = rng.randint(1, 3); L = rng.randint(2, 6 - start)
        pic = D.ruler(start, L * 10, 6, 360, 150, mm=False)
        return mk('ruler', grade, level, 'How long is the line?' if start == 0 else 'The line does not start at 0: how long is it?',
                  digits(L, 'cm'), pic,
                  read='How long is the line?' if start == 0 else 'The line does not start at 0. How long is the line?',
                  mistakes=(f'{start + L}: read the number at the end. The line starts at {start}, not 0.' if start else f'{L + 1}: counted the marks, not the spaces.'),
                  say='Line up the end of the line with 0. Read the number at the other end.' if not start else f'The line starts at {start}. Count the centimeters from {start}.',
                  stuck='Put cubes along the line: 1 cube is 1 cm. Reteach: measure in centimeters.',
                  ell='Say "centimeter" and point to one space on the ruler. Student counts the spaces.',
                  tier2='Count the jumps from mark to mark with a finger.',
                  calc=dict(unit='cm'),
                  steps=[S('Find where the line starts.', start), S('Find where it ends.', start + L),
                         S('Count the centimeters between.' if start else 'Read the number at the end.', f'{start + L} − {start} = {L}' if start else f'{L}'),
                         S(f'The line is {L} cm long.', f'{L} cm')])
    mm = rng.randint(21, 57)
    if mm % 10 == 0: mm += 3
    return mk('ruler', grade, level, 'How long is the line in millimeters?', digits(mm, 'mm'), D.ruler(0, mm, 6, 360, 150, mm=True),
              mistakes=f'{mm // 10}: read only the centimeters. {mm // 10 * 10 + 10 - mm % 10}: counted the small marks the wrong way.',
              say='1 cm is 10 mm. Count the whole centimeters, then the small marks.',
              stuck='Count in 10s for each centimeter, then count on the small marks in 1s. Reteach: centimeters and millimeters.',
              ell='Say "millimeter": the small spaces. Point and count with the student.',
              tier2='Count 10, 20, 30 ... along the big marks, then 1s.',
              calc=dict(unit='mm'),
              steps=[S('Whole centimeters: 1 cm = 10 mm.', f'{mm // 10} cm = {mm // 10 * 10} mm'), S('Count on the small marks.', f'+ {mm % 10} mm'),
                     S(f'The line is {mm} mm long.', f'{mm} mm')])


# ---------------------------------------------------------------- position (PK to G1) and symmetry
def where(grade, level, rng):
    pos = shuffled(rng, ['on', 'under', 'next to'])
    want = rng.choice(pos)
    opts = [D.table_ball(p, 220, 170) for p in pos]
    return mk('where', grade, level, f'Circle the ball {want} the table.', circle(opts, pos.index(want)), '', focus=False,
              mistakes={'on': 'Under: mixed up on and under.', 'under': 'On: mixed up on and under.', 'next to': 'On or under: not beside it.'}[want],
              say=f'Where is the ball? Find the ball {want} the table.',
              stuck=f'Put a real ball {want} a table or chair. Say the word together. Reteach: describe position ({grade}).',
              ell=f'Act it out with a ball and a chair: "{want}". Student points.', tier2='Move a toy to each place and say the word.',
              calc=dict(want=want),
              steps=[S(f'Look for the ball {want} the table.', ''), S('Check each picture.', ''), S(f'Circle the ball {want} the table.', want)])


def rel(grade, level, rng):
    r_ = rng.choice(['above', 'below', 'next to'])
    opts = ['above', 'below', 'next to']
    return mk('rel', grade, level, 'The star is ___ the square: which word?', choice(opts, opts.index(r_)), D.two_shapes(r_, 300, 220),
              read='Look at the star and the square. The star is above, below or next to the square?',
              mistakes='Above and below mixed up.', say='Find the square. Is the star higher, lower or beside it?',
              stuck='Hold a book. Put a pencil above it, below it, next to it. Say the words. Reteach: describe position above and below (K).',
              ell='Point up: "above". Point down: "below". Point beside: "next to". Student copies.',
              tier2='Use 2 real blocks to copy the picture, then say the word.',
              calc=dict(),
              steps=[S('Find the square.', ''), S('Look where the star is.', {'above': 'higher', 'below': 'lower', 'next to': 'beside'}[r_]),
                     S(f'The star is {r_} the square.', r_)])


def symmetry(grade, level, rng):
    sup = level == 'Support'
    k = rng.choice(['triangle', 'house', 'arrow', 'kite'] if sup or grade in ('PK', 'K') else ['rectangle', 'hexagon', 'house', 'arrow', 'kite'])
    d = D.SYM[k]
    lines = [rng.choice(d['right'])] + d['wrong'][:2]
    order = shuffled(rng, range(3))
    lines = [lines[i] for i in order]
    fill = rng.choice(D.FILLS)
    opts = [D.sym_shape(k, ln, 200, 180, fill=fill) for ln in lines]
    right = order.index(0)
    return mk('symmetry', grade, level, 'Circle the shape with a line of symmetry.', circle(opts, right), '', focus=False,
              read='Each dashed line cuts the shape. Circle the one where the dashed line is a line of symmetry.',
              mistakes=('The diagonal of a rectangle cuts it in 2 equal halves, but they do not match when you fold.'
                        if k == 'rectangle' else 'A line that cuts the shape into 2 parts that do not match when folded.'),
              say='Fold on the dashed line. Do the 2 halves match exactly?',
              stuck='Cut out the shape, fold it on the line and look. Use a mirror on the line. Reteach: lines of symmetry (G1).',
              ell='Say "the same" and "match". Fold a paper with the student.', tier2='Use a mirror on each dashed line.',
              calc=dict(kind=k),
              steps=[S('Imagine folding on each dashed line.', ''), S('The 2 halves must match exactly.', ''), S('Circle that shape.', '')])


def review(domain, grade, level, rng):
    sup = level == 'Support'
    g = gi(grade)
    if domain == 'shape2d':
        if g <= gi('K'): return name2d(grade, level, rng)
        if g == gi('G1'): return sides2d(grade, 'Support', rng) if sup or rng.random() < .5 else name2d(grade, level, rng)
        return sides2d(grade, level, rng)
    if domain == 'shape3d':
        if g <= gi('K') or (g == gi('G1') and sup): return name3d(grade, level, rng)
        if g == gi('G1'): return fev(grade, level, rng, what='faces', kinds=['cube', 'square pyramid', 'rectangular prism'])
        return fev(grade, level, rng) if not sup else fev(grade, level, rng, kinds=['cube'])
    if domain == 'position':
        if g == gi('PK'): return where(grade, level, rng)
        if g == gi('K'): return rel(grade, level, rng) if rng.random() < .6 else where(grade, level, rng)
        if g == gi('G1'): return turnsize(grade, level, rng) if not sup or rng.random() < .5 else rel(grade, level, rng)
        return turns(grade, level, rng)
    if domain == 'symmetry':
        return symmetry(grade, level, rng)
    raise ValueError(domain)


# ---------------------------------------------------------------- solve: the answer again, from the picture
def _attr(el, name):
    m = re.search(rf'\b{name}="([^"]*)"', el)
    return m.group(1) if m else None


def _els(s, tag, cls):
    return [m.group(0) for m in re.finditer(rf'<{tag}\b[^>]*class="{cls}"[^>]*>', s or '')]


def _pts(s):
    """Corners of the polygon.shp in an SVG (screen units)."""
    el = _els(s, 'polygon', 'shp')
    if not el: return None
    return [tuple(map(float, p.split(','))) for p in _attr(el[0], 'points').split()]


def _corner_angles(P):
    out = []
    n = len(P)
    for i in range(n):
        a, b, c = P[i - 1], P[i], P[(i + 1) % n]
        u, v = (a[0] - b[0], a[1] - b[1]), (c[0] - b[0], c[1] - b[1])
        out.append(math.degrees(math.acos(max(-1, min(1, (u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v)))))))
    return out


def _classify2d(s):
    if 'class="shp-c"' in s: return 'circle'
    P = _pts(s)
    n = len(P)
    if n == 4:
        L = [math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]) for i in range(4)]
        right = all(abs(a - 90) < 1 for a in _corner_angles(P))
        if right and max(L) - min(L) < 1: return 'square'
        if right: return 'rectangle'
        return 'quadrilateral'
    return {3: 'triangle', 5: 'pentagon', 6: 'hexagon', 8: 'octagon'}.get(n, str(n))


def _lines(s, cls):
    return [tuple(float(_attr(e, k)) for k in ('x1', 'y1', 'x2', 'y2')) for e in _els(s, 'line', cls)]


def _ray_angle(s):
    (x1, y1, x2, y2), (u1, v1, u2, v2) = _lines(s, 'ray')
    a, b = (x2 - x1, y2 - y1), (u2 - u1, v2 - v1)
    return math.degrees(math.acos((a[0] * b[0] + a[1] * b[1]) / (math.hypot(*a) * math.hypot(*b))))


def _pair_kind(s):
    (x1, y1, x2, y2), (u1, v1, u2, v2) = _lines(s, 'ln')
    a, b = (x2 - x1, y2 - y1), (u2 - u1, v2 - v1)
    c = abs(math.degrees(math.atan2(a[0] * b[1] - a[1] * b[0], a[0] * b[0] + a[1] * b[1])))
    c = min(c, 180 - c)
    if c < 1: return 'parallel'
    if abs(c - 90) < 1: return 'perpendicular'
    return 'other'


def _edges(kind):
    V, F = D.model(kind)
    return len({frozenset((f[i], f[(i + 1) % len(f)])) for f in F for i in range(len(f))})


def _reflect_ok(s):
    P = _pts(s)
    (x1, y1, x2, y2), = _lines(s, 'mirror')
    dx, dy = x2 - x1, y2 - y1
    L2 = dx * dx + dy * dy
    def refl(p):
        t = ((p[0] - x1) * dx + (p[1] - y1) * dy) / L2
        fx, fy = x1 + t * dx, y1 + t * dy
        return (2 * fx - p[0], 2 * fy - p[1])
    return all(min(math.hypot(q[0] - r[0], q[1] - r[1]) for r in P) < 1.0 for q in map(refl, P))


def _table_pos(s):
    c = _els(s, 'circle', 'obj')[0]; t = _els(s, 'rect', 'top')[0]
    cx, cy = float(_attr(c, 'cx')), float(_attr(c, 'cy'))
    tx, ty, tw = float(_attr(t, 'x')), float(_attr(t, 'y')), float(_attr(t, 'width'))
    if not tx <= cx <= tx + tw: return 'next to'
    return 'on' if cy < ty else 'under'


def solve(it):
    sk, c, a, pic = it['skill'], it['calc'], it['answer'], it.get('picture', '')
    opts = a.get('options', [])
    plain = lambda o: re.sub(r'<[^>]+>', '', o).strip()
    if sk == 'sides2d':
        if a['type'] == 'digits': return str(len(_pts(pic)))
        if a['type'] == 'choice':
            n = len(_pts(pic)); return opts.index({4: 'quadrilateral', 5: 'pentagon', 6: 'hexagon'}[n])
        n = {'quadrilateral': 4, 'pentagon': 5, 'hexagon': 6}[c['want']]
        return [len(_pts(o)) for o in opts].index(n)
    if sk == 'name2d':
        return [_classify2d(o) for o in opts].index(c['want'])
    if sk == 'polygon':
        if a['type'] == 'digits': return str(len(_pts(pic)))
        return ['class="shp"' in o and '<path' not in o and '<polyline' not in o for o in opts].index(True)
    if sk == 'name3d':
        return [_attr(o, 'data-solid') for o in opts].index(c['want'])
    if sk == 'fev':
        k = _attr(pic, 'data-solid')
        if c['what'] == 'flat': return str(pic.count('class="flat"'))
        V, F = D.model(k)
        return str({'faces': len(F), 'vertices': len(V), 'edges': _edges(k)}[c['what']])
    if sk == 'make3d':
        if 'class="cf"' in pic: return str(pic.count('class="cf"'))
        return str(pic.count('class="straw"') if c['what'] == 'straws' else pic.count('class="ball"'))
    if sk == 'rightangle':
        if a['type'] == 'digits': return str(sum(abs(x - 90) < 1 for x in _corner_angles(_pts(pic))))
        return [abs(_ray_angle(o) - 90) < 1 for o in opts].index(True)
    if sk == 'acuteobtuse':
        word = lambda d: 'acute' if d < 89.5 else 'obtuse' if d > 90.5 else 'right angle'
        if a['type'] == 'circle': return [word(_ray_angle(o)) for o in opts].index(c['want'])
        if 'aclock' in pic:
            h = int(re.search(r'clock showing (\d+):00', pic).group(1)); d = 30 * h % 360; d = min(d, 360 - d)
        else:
            d = _ray_angle(pic)
        return opts.index(word(d))
    if sk == 'turns':
        if 'aclock' in pic:
            q = int(re.search(r'clock showing \d+:(\d+)', pic).group(1)) // 15
            return opts.index({1: 'quarter turn', 2: 'half turn', 3: 'three-quarter turn'}[q])
        dirs = ['N', 'E', 'S', 'W']
        start = _attr(_els(pic, 'line', 'arrow')[0], 'data-face')
        end = dirs[(dirs.index(start) + (c['q'] if c['cw'] else -c['q'])) % 4]
        return [plain(o)[0] for o in opts].index(end)
    if sk == 'turnsize':
        dirs = ['N', 'E', 'S', 'W']
        d0, d1 = [_attr(e, 'data-d') for e in _els(pic, 'line', 'arw')]
        q = (dirs.index(d1) - dirs.index(d0)) % 4
        if not c['cw']: q = (4 - q) % 4
        return opts.index({1: 'quarter turn', 2: 'half turn', 3: 'three-quarter turn'}[q])
    if sk == 'hv':
        def kind(o):
            x1, y1, x2, y2 = _lines(o, 'ln')[0]
            return 'horizontal' if abs(y2 - y1) < 1 else 'vertical' if abs(x2 - x1) < 1 else 'neither'
        return [kind(o) for o in opts].index(c['want']) if a['type'] == 'circle' else opts.index(kind(pic))
    if sk == 'parallel':
        return [_pair_kind(o) for o in opts].index(c['want'])
    if sk == 'ruler':
        e = _els(pic, 'line', 'meas')[0]
        u = float(_attr(e, 'data-u'))
        L = (float(_attr(e, 'x2')) - float(_attr(e, 'x1'))) / u
        return str(round(L * 10) if c['unit'] == 'mm' else round(L))
    if sk == 'where':
        return [_table_pos(o) for o in opts].index(c['want'])
    if sk == 'rel':
        sq = _els(pic, 'rect', 'sq')[0]; st = _attr(_els(pic, 'polygon', 'star')[0], 'points').split()
        sy = float(_attr(sq, 'y')); sh = float(_attr(sq, 'height'))
        ys = [float(p.split(',')[1]) for p in st]
        r_ = 'above' if max(ys) < sy else 'below' if min(ys) > sy + sh else 'next to'
        return opts.index(r_)
    if sk == 'symmetry':
        return [_reflect_ok(o) for o in opts].index(True)
    raise KeyError(sk)
