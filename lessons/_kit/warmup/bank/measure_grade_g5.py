"""Measurement bank, Grade 5 lessons (warmups-all, phase 2): the contract and PER-GRADE MODULES are in bank/__init__.py.

The skills follow the G5 lessons' own pages (lessons/_kit/defs/g5_*.py; WRM Y5 and Y6 blocks; CCSS 5.MD.A.1,
5.MD.C.3 to 5.MD.C.5, with 3.MD, 4.MD.A.3 and 6.G.A.1 where a lesson reaches them): area and perimeter, the area of a
parallelogram, of a right triangle, of any triangle and of a triangle by counting squares, shapes with the same area,
volume by counting cubes, of a rectangular prism and of composite solids, metric units (the best unit, converting with decimals,
calculating), customary and customary units, and miles and kilometers (5 miles ≈ 8 km).
Core and Support (Support: smaller numbers, a picture that shows the numbers, fewer words, 2 choices).

Pictures are our own SVG (measure_grade_g4_draw.py). Areas and volumes are worked out again in solve() from the
DRAWING: a shape's corners and scale (shoelace), the squares on a grid, the cubes of a solid, the labeled edges of a
box; conversions and word problems from item['calc'].
US spelling in everything printed (meters, liters); "lb" for pounds. Money is riyals (QR), as bank/measure.py does.

REVIEW: the base domains (length, mass, capacity, time, money) at Grade 5 come here (no new domains).
"""
import math
import re
from fractions import Fraction

from . import measure as base
from . import measure_grade_g4 as G4
from . import measure_grade_g4_draw as D

NAMES = base.NAMES
sup = base.sup
mk, dg, nf, q, un, UN, spoken, conv, choice, circ, shuf = (G4.mk, G4.dg, G4.nf, G4.q, G4.un, G4.UN, G4.spoken, G4.conv,
                                                         G4.choice, G4.circ, G4.shuf)
rect_pts, lshape, _scale = G4.rect_pts, G4.lshape, G4._scale

TRIPLES = [(3, 4, 5), (4, 3, 5), (6, 8, 10), (8, 6, 10), (5, 12, 13), (12, 5, 13), (9, 12, 15), (12, 9, 15)]


def half(v):
    return Fraction(v, 2)


# ---------------------------------------------------------------- area and perimeter
def g5_area_perim(g, lv, rng, title=''):
    if sup(lv):
        w, h = rng.randint(3, 8), rng.randint(2, 5)
        if w == h: w += 1
        what = rng.choice(['area', 'perimeter'])
        pic = D.shape(rect_pts(w, h), _scale(w, h), [w, h, w, h], ra=[0])
        ans, unit = (w * h, 'cm²') if what == 'area' else (2 * (w + h), 'cm')
        p = f'Find the {what}.'
        return mk('g5_area_perim', g, lv, p, dg(ans, unit), pic, calc=dict(what=what), read=p,
                  mistakes=f'{2 * (w + h) if what == "area" else w * h}: found the {"perimeter" if what == "area" else "area"}.',
                  say='Area is inside: length × width. Perimeter is around: add every side.', stuck='Area: square units inside. Perimeter: walk around.',
                  ell='Say: "area inside, perimeter around".', tier2='Shade the inside for area; trace the edge for perimeter.',
                  steps=[('Area: length × width.' if what == 'area' else 'Perimeter: add all 4 sides.',
                          f'{w} × {h} = {w * h}' if what == 'area' else f'{w} + {h} + {w} + {h} = {2 * (w + h)}'), ('Write the unit.', f'{ans} {unit}')], min_h=28)
    form = rng.choice(['shape', 'shape', 'word', 'cmp'])
    if form == 'shape':
        W, H = rng.randint(8, 13), rng.randint(6, 9)
        cw, ch = rng.randint(3, W - 4), rng.randint(2, H - 3)
        what = rng.choice(['area', 'perimeter'])
        pic = D.shape(lshape(W, H, cw, ch, rng.random() < .5), _scale(W, H), [W - cw, None, None, H - ch, W, H])
        ans, unit = (W * H - cw * ch, 'cm²') if what == 'area' else (2 * (W + H), 'cm')
        p = f'Find the {what} of the shape.'
        st = [(f'Whole {W} × {H} = {W * H}. Cut-out {cw} × {ch} = {cw * ch}.', f'{W * H} − {cw * ch} = {ans}')] if what == 'area' else \
             [(f'Missing sides: {cw} and {ch}.', f'{W - cw} + {ch} + {cw} + {H - ch} + {W} + {H} = {ans}')]
        return mk('g5_area_perim', g, lv, p, dg(ans, unit), pic, calc=dict(what=what), read=spoken(p),
                  mistakes=f'{W * H if what == "area" else W + H + W - cw + H - ch}: ' + ('forgot the cut-out.' if what == 'area' else 'added only the labeled sides.'),
                  say='Find the missing sides first.', stuck=f'{W} − {W - cw} = {cw}; {H} − {H - ch} = {ch}.',
                  ell=f'Say: "{what}".', tier2='Write every side length on the shape first.', steps=st + [('Write the unit.', f'{ans} {unit}')], min_h=30)
    if form == 'word':
        L, w = rng.randint(4, 12), rng.randint(2, 9)
        if L == w: L += 1
        p = f'A rectangle has an area of {L * w} cm². It is {L} cm long. Find the perimeter.'
        return mk('g5_area_perim', g, lv, p, dg(2 * (L + w), 'cm'), calc=dict(A=L * w, L=L), read=spoken(p),
                  mistakes=f'{L * w}: wrote the area. {w}: stopped at the width.', say='Find the width first: area ÷ length.',
                  stuck=f'{L * w} ÷ {L} = ?', ell='Say: "width, then perimeter".', tier2='Draw the rectangle and label it.',
                  steps=[('Width = area ÷ length.', f'{L * w} ÷ {L} = {w}'), ('Perimeter.', f'{L} + {w} + {L} + {w} = {2 * (L + w)}'), ('Write the unit.', f'{2 * (L + w)} cm')])
    while True:
        a, b, c, d = rng.randint(2, 9), rng.randint(2, 9), rng.randint(2, 9), rng.randint(2, 9)
        if a + b != c + d and a * b != c * d and {a, b} != {c, d}: break
    want = rng.choice(['longer perimeter', 'greater area'])
    p = f'A is {a} cm by {b} cm. B is {c} cm by {d} cm. Which has the {want}?'
    va, vb = (2 * (a + b), 2 * (c + d)) if 'perim' in want else (a * b, c * d)
    return mk('g5_area_perim', g, lv, p, circ(['A', 'B'], 0 if va > vb else 1), calc=dict(A=[a, b], B=[c, d], want=want), read=p,
              mistakes='Compared only one side, or found the area for the perimeter.', say='Work out both, then compare.',
              stuck='Sketch A and B and label them.', ell=f'Say: "{want}".', tier2='Build both on squared paper.',
              steps=[('A.', str(va)), ('B.', str(vb)), ('Compare.', 'A' if va > vb else 'B')])


def g5_para(g, lv, rng, title=''):
    if sup(lv):
        b, h = rng.randint(3, 8), rng.randint(2, 5)
        o = rng.randint(1, 2)
        slant = None
    else:
        o, h, sl = rng.choice(TRIPLES[:5])
        b = rng.randint(o + 2, 13)
        slant = sl
    P = [(o, 0), (o + b, 0), (b, h), (0, h)]
    u = _scale(o + b, h)
    back = not sup(lv) and rng.random() < .3
    hl = '?' if back else f'{h} cm'
    pic = D.shape(P, u, [None, None, b, slant], height=((o, 0), (o, h), hl))
    if back:
        p = f'Area: {b * h} cm². Find the height.'
        return mk('g5_para', g, lv, p, dg(h, 'cm'), pic, calc=dict(q='h'), read=spoken(p),
                  mistakes=f'{b * h - b}: subtracted. {slant}: used the slant side.', say='Area = base × height, so height = area ÷ base.',
                  stuck=f'{b} × ? = {b * h}', ell='Say: "perpendicular height".', tier2='Count in the base to the area.',
                  steps=[('Area ÷ base.', f'{b * h} ÷ {b} = {h}'), ('The height.', f'{h} cm')], min_h=30)
    A = b * h
    p = 'Find the area.' if sup(lv) else 'Find the area of the parallelogram.'
    return mk('g5_para', g, lv, p, dg(A, 'cm²'), pic, calc=dict(b=b, h=h), read=spoken(p),
              mistakes=(f'{b * slant}: used the slant side, not the height. ' if slant else '') + f'{A // 2 if A % 2 == 0 else A}: halved it (that is for a triangle).',
              say='Move the triangle from one end to the other: it makes a rectangle. Area = base × height.',
              stuck='Use the dashed perpendicular height, not the slanted side.', ell='Say: "base times perpendicular height".',
              tier2='Cut a paper parallelogram and move the triangle.',
              steps=[('Base × perpendicular height.', f'{b} × {h}'), ('Multiply.', f'= {A}'), ('Write the unit.', f'{A} cm²')], min_h=30)


def g5_rtri(g, lv, rng, title=''):
    if sup(lv):
        b, h = rng.randint(2, 8), rng.randint(2, 6)
        if b * h % 2: b += 1
        hyp = None
    elif rng.random() < .6:
        b, h, hyp = rng.choice(TRIPLES)
    else:
        b, h, hyp = rng.randint(3, 12), rng.randint(3, 10), None
    P = [(0, 0), (0, h), (b, h)]
    dashed = [((0, 0), (b, 0)), ((b, 0), (b, h))] if sup(lv) else []
    pic = D.shape(P, _scale(b, h), [h, b, hyp], ra=[1], dashed=dashed)
    A = half(b * h)
    p = 'Find the area.' if sup(lv) else 'Find the area of the triangle.'
    return mk('g5_rtri', g, lv, p, dg(A, 'cm²'), pic, calc=dict(b=b, h=h), read=spoken(p),
              mistakes=f'{b * h}: forgot to halve. ' + (f'{nf(half(hyp * b))}: used the longest side.' if hyp else ''),
              say='A right triangle is half of a rectangle. Area = base × height ÷ 2.', stuck=f'The rectangle is {b} × {h} = {b * h}. Halve it.',
              ell='Say: "half of the rectangle".', tier2='Cut a paper rectangle along its diagonal.',
              steps=[('The rectangle.', f'{b} × {h} = {b * h}'), ('Halve it.', f'{b * h} ÷ 2 = {nf(A)}'), ('Write the unit.', f'{nf(A)} cm²')], min_h=30)


def g5_tri_count(g, lv, rng, title=''):
    if sup(lv) or rng.random() < .5:
        n = rng.choice([2, 4]) if sup(lv) else rng.choice([3, 5])
        P = [(1, 1), (1, 1 + n), (1 + n, 1 + n)] if rng.random() < .5 else [(1, 1 + n), (1 + n, 1 + n), (1 + n, 1)]
        pic = D.grid(n + 2, n + 2, poly=P, c=32 if n < 5 else 28)
        full, halves = n * (n - 1) // 2, n
        A = half(n * n)
        p = 'Count the squares. Find the area.'
        return mk('g5_tri_count', g, lv, p, dg(A, 'cm²'), pic, calc=dict(n=n), read=spoken(p),
                  mistakes=f'{full}: counted only the full squares. {full + halves}: counted each half as a full square.',
                  say='Count the full squares. 2 half squares make 1 full square.', stuck='Dot the full squares. Pair up the halves.',
                  ell='Say: "full, half, 2 halves make 1".', tier2='Cut half squares and put 2 together.',
                  steps=[('Full squares.', str(full)), (f'{halves} halves.', nf(half(halves))), ('Add.', f'{full} + {nf(half(halves))} = {nf(A)}')], min_h=30)
    b = rng.choice([4, 6])
    h = rng.randint(3, 4)
    ax = rng.randint(1, b - 1)
    P = [(1, 1 + h), (1 + b, 1 + h), (1 + ax, 1)]
    pic = D.grid(b + 2, h + 2, poly=P, c=30)
    A = half(b * h)
    p = 'Find the area of the triangle.'
    return mk('g5_tri_count', g, lv, p, dg(A, 'cm²'), pic, calc=dict(b=b, h=h), read=spoken(p),
              mistakes=f'{b * h}: counted the whole rectangle around it.', say='The triangle is half of the rectangle around it.',
              stuck=f'The rectangle around it is {b} × {h}.', ell='Say: "half of the rectangle".', tier2='Draw the rectangle around the triangle.',
              steps=[('The rectangle around it.', f'{b} × {h} = {b * h}'), ('Half of it.', f'{b * h} ÷ 2 = {nf(A)}'), ('Write the unit.', f'{nf(A)} cm²')], min_h=30)


def g5_tri_any(g, lv, rng, title=''):
    if sup(lv):
        b, h = rng.randint(3, 8), rng.randint(2, 6)
        if b * h % 2: h += 1
        ax = rng.randint(1, b - 1)
        side = None
    else:
        ax, h, side = rng.choice(TRIPLES)
        out_ = rng.random() < .3
        b = rng.randint(max(3, ax - 6), ax - 1) if out_ and ax > 4 else rng.randint(ax + 2, ax + 7)
    P = [(0, h), (b, h), (ax, 0)]
    xs = [0, b, ax]
    u = _scale(max(xs) - min(xs), h)
    dashed = [((b, h), (ax, h))] if ax > b else []
    back = not sup(lv) and rng.random() < .3
    hl = '?' if back else f'{h} cm'
    pic = D.shape(P, u, [b, None, side], height=((ax, 0), (ax, h), hl), dashed=dashed)
    A = half(b * h)
    if back:
        p = f'Area: {nf(A)} cm². Find the height.'
        return mk('g5_tri_any', g, lv, p, dg(h, 'cm'), pic, calc=dict(q='h'), read=spoken(p),
                  mistakes=f'{nf(A / b)}: forgot to double the area first. {side}: used the slanted side.', say='Area × 2 ÷ base = height.',
                  stuck=f'{nf(A)} × 2 = {b * h}. Then ÷ {b}.', ell='Say: "perpendicular height".', tier2='Work back from the area.',
                  steps=[('Double the area.', f'{nf(A)} × 2 = {b * h}'), ('Divide by the base.', f'{b * h} ÷ {b} = {h}'), ('The height.', f'{h} cm')], min_h=30)
    p = 'Find the area.' if sup(lv) else 'Find the area of the triangle.'
    return mk('g5_tri_any', g, lv, p, dg(A, 'cm²'), pic, calc=dict(b=b, h=h), read=spoken(p),
              mistakes=f'{b * h}: forgot to halve. ' + (f'{nf(half(b * side))}: used the slanted side.' if side else ''),
              say='Area = base × perpendicular height ÷ 2. Do not use the slanted sides.', stuck='Find the base. Find the dashed height.',
              ell='Say: "base times height, divided by 2".', tier2='Draw the rectangle around the triangle.',
              steps=[('Base × height.', f'{b} × {h} = {b * h}'), ('Divide by 2.', f'{b * h} ÷ 2 = {nf(A)}'), ('Write the unit.', f'{nf(A)} cm²')], min_h=30)


def _shape_cells(rng, A, cols, rows):
    """a rectangle or an L of area A that fits in cols x rows (cells from (0, 0))."""
    for _ in range(200):
        if rng.random() < .5:
            fs = [(w, A // w) for w in range(1, cols + 1) if A % w == 0 and A // w <= rows]
            if fs:
                w, h = rng.choice(fs)
                return {(i, j) for i in range(w) for j in range(h)}
        W, H = rng.randint(2, cols), rng.randint(2, rows)
        cut = W * H - A
        if cut <= 0: continue
        for cw in range(1, W):
            if cut % cw == 0 and cut // cw < H:
                ch = cut // cw
                return {(i, j) for i in range(W) for j in range(H) if not (i >= W - cw and j < ch)}
    return {(i, 0) for i in range(min(A, cols))} | {(i, 1) for i in range(A - cols)}


def g5_same_area(g, lv, rng, title=''):
    cols, rows = 5, 4
    A = rng.randint(5, 9) if sup(lv) else rng.randint(6, 12)
    k = 2 if sup(lv) else 3
    areas = [A] + rng.sample([a for a in range(A - 3, A + 4) if a != A and 3 <= a <= cols * rows - 4], k - 1)
    sets = []
    for a in areas:
        cs = _shape_cells(rng, a, cols, rows)
        sets.append(sorted((c + 0, r + 0) for c, r in cs))
    order = list(range(k)); rng.shuffle(order)
    opts = [D.grid(cols, rows, sets[i], c=24, key=None) for i in order]
    right = order.index(0)
    if len(set(opts)) < k:
        return g5_same_area(g, lv, rng, title)
    p = f'Each square is 1 cm². Circle the shape with an area of {A} cm².'
    return mk('g5_same_area', g, lv, p, circ(opts, right), calc=dict(A=A), read=spoken(p),
              mistakes='Counted around the edge (the perimeter), or missed a square.', say='Count the squares in each shape.',
              stuck='Write the number of squares under each shape.', ell='Say: "the same area: the same number of squares".',
              tier2='Build each shape with square tiles.',
              steps=[('Count the squares in each shape.', ', '.join(str(len(sets[i])) for i in order)), (f'The shape with {A} squares.', f'{A} cm²')], min_h=24)


# ---------------------------------------------------------------- volume
def g5_vol_count(g, lv, rng, title=''):
    inch = not sup(lv) and rng.random() < .25
    unit, uw = ('in³', 'cubic inch') if inch else ('cm³', 'cm³')
    if sup(lv):
        l, w, h = rng.randint(2, 3), rng.randint(1, 2), rng.randint(1, 2)
        if w == 2: h = 1                  # every cube shows
        if l * w * h < 4: h = 2
    else:
        l, w, h = rng.randint(2, 5), rng.randint(2, 3), rng.randint(2, 4)
    cells = D.cuboid_cells(l, w, h)
    pic = D.cubes(cells, u=32 if sup(lv) else 28, key=f'= 1 {unit}')
    V = l * w * h
    p = 'Find the volume.' if sup(lv) or w == 1 else 'Find the volume. Some are hidden.'
    return mk('g5_vol_count', g, lv, p, dg(V, unit), pic, calc=dict(), read=spoken(p).replace('in³', 'cubic inches'),
              mistakes=f'{l * h + w * h + l * w - l - w - h + 1}: counted only the cubes you can see.',
              say='Count the cubes in 1 layer. Count the layers. Multiply.', stuck=f'1 layer: {l} × {w} = {l * w}. Layers: {h}.',
              ell='Say: "layer, layers, volume".', tier2='Build it with cubes, layer by layer.',
              steps=[('1 layer.', f'{l} × {w} = {l * w}'), (f'{h} layers.', f'{l * w} × {h} = {V}'), ('Write the unit.', f'{V} {unit}')], min_h=30)


def g5_vol_cuboid(g, lv, rng, title=''):
    if sup(lv):
        l, w, h = rng.randint(2, 4), 2, rng.randint(2, 3)
        pic = D.cubes(D.cuboid_cells(l, w, h), u=32, key='= 1 cm³')
        V = l * w * h
        p = 'Multiply to find the volume.'
        return mk('g5_vol_cuboid', g, lv, p, dg(V, 'cm³'), pic, calc=dict(), read=p,
                  mistakes=f'{l + w + h}: added the 3 lengths.', say='Volume = length × width × height.',
                  stuck=f'{l} × {w} = {l * w} in 1 layer. {h} layers.', ell='Say: "length times width times height".',
                  tier2='Build it with cubes.', steps=[('Length × width.', f'{l} × {w} = {l * w}'), ('× height.', f'{l * w} × {h} = {V}'), ('Write the unit.', f'{V} cm³')], min_h=30)
    u_ = rng.choice(['cm', 'cm', 'm'])
    if rng.random() < .3:
        l, w, h = rng.randint(3, 9), rng.randint(2, 6), rng.randint(2, 9)
        p = f'The volume is {l * w * h} {u_}³. The base is {l} {u_} by {w} {u_}. Find the height.'
        return mk('g5_vol_cuboid', g, lv, p, dg(h, u_), calc=dict(V=l * w * h, l=l, w=w), read=p,
                  mistakes=f'{l * w * h - l - w}: subtracted. {l * w * h // l}: divided by only 1 side.',
                  say='Volume = base × height, so height = volume ÷ base.', stuck=f'The base is {l} × {w} = {l * w}.',
                  ell='Say: "volume divided by the base".', tier2='Build the base layer, then count layers.',
                  steps=[('The base.', f'{l} × {w} = {l * w}'), ('Volume ÷ base.', f'{l * w * h} ÷ {l * w} = {h}'), ('The height.', f'{h} {u_}')])
    l, w, h = rng.randint(3, 12), rng.randint(2, 6), rng.randint(2, 8)
    pic = D.box(l, w, h, unit=u_)
    V = l * w * h
    p = 'Find the volume of the rectangular prism.'
    return mk('g5_vol_cuboid', g, lv, p, dg(V, f'{u_}³'), pic, calc=dict(), read=spoken(p),
              mistakes=f'{l + w + h}: added the 3 lengths. {l * w}: found only 1 layer.', say='Volume = length × width × height.',
              stuck='Length × width is 1 layer. The height is the number of layers.', ell='Say: "length times width times height".',
              tier2='Use a calculator check after estimating.',
              steps=[('Length × width.', f'{l} × {w} = {l * w}'), ('× height.', f'{l * w} × {h} = {V}'), ('Write the unit.', f'{V} {u_}³')], min_h=30)


def g5_vol_comp(g, lv, rng, title=''):
    if sup(lv):
        la, w, ha = rng.randint(3, 4), 1, 1
        lb, hb = rng.randint(1, la - 1), rng.randint(1, 2)
    else:
        if rng.random() < .35:
            a = (rng.randint(3, 8), rng.randint(2, 5), rng.randint(1, 4)); b = (rng.randint(2, 6), rng.randint(2, 5), rng.randint(2, 5))
            p = f'A is {a[0]} cm by {a[1]} cm by {a[2]} cm. B is {b[0]} cm by {b[1]} cm by {b[2]} cm. Find the total volume.'
            va, vb = a[0] * a[1] * a[2], b[0] * b[1] * b[2]
            return mk('g5_vol_comp', g, lv, p, dg(va + vb, 'cm³'), calc=dict(A=list(a), B=list(b)), read=p,
                      mistakes=f'{va}: found only A. {sum(a) + sum(b)}: added all the lengths.', say='Find each volume. Add them.',
                      stuck='A: length × width × height. Then B.', ell='Say: "volume of A plus volume of B".', tier2='Sketch both boxes.',
                      steps=[('A.', f'{a[0]} × {a[1]} × {a[2]} = {va}'), ('B.', f'{b[0]} × {b[1]} × {b[2]} = {vb}'), ('Add.', f'{va} + {vb} = {va + vb}')])
        la, w, ha = rng.randint(3, 5), 2, rng.randint(1, 2)
        lb, hb = rng.randint(1, la - 1), rng.randint(1, 3)
    A_ = D.cuboid_cells(la, w, ha)
    B_ = D.cuboid_cells(lb, w, hb, at=(0 if rng.random() < .5 else la - lb, 0, ha))
    colors = {c: 'orange' for c in B_}
    pic = D.cubes(A_ + B_, u=32 if sup(lv) else 28, colors=colors, key='= 1 cm³')
    va, vb = len(A_), len(B_)
    p = 'Blue + orange. Find the volume.' if sup(lv) else 'Find the volume of the solid.'
    return mk('g5_vol_comp', g, lv, p, dg(va + vb, 'cm³'), pic, calc=dict(), read=spoken(p),
              mistakes=f'{va}: counted only the blue part. {max(va, vb)}: counted only 1 part.',
              say='Split the solid into 2 rectangular prisms. Find each volume. Add.', stuck=f'Blue: {la} × {w} × {ha}. Orange: {lb} × {w} × {hb}.',
              ell='Say: "part A plus part B".', tier2='Build the 2 parts in 2 colors.',
              steps=[('Blue part.', f'{la} × {w} × {ha} = {va}'), ('Orange part.', f'{lb} × {w} × {hb} = {vb}'), ('Add.', f'{va} + {vb} = {va + vb} cm³')], min_h=30)


# ---------------------------------------------------------------- metric units
BEST_UNIT = [('the length of an ant', 'length', 'mm'), ('the length of a pencil', 'length', 'cm'), ('the height of a door', 'length', 'm'),
             ('the distance from Doha to Al Khor', 'length', 'km'), ('the length of a football field', 'length', 'm'),
             ('the mass of an apple', 'mass', 'g'), ('the mass of a coin', 'mass', 'g'), ('the mass of a person', 'mass', 'kg'),
             ('the mass of a bag of rice', 'mass', 'kg'), ('the mass of a bus', 'mass', 't'), ('the mass of an elephant', 'mass', 't'),
             ('the capacity of a spoon', 'cap', 'mL'), ('the capacity of a glass', 'cap', 'mL'), ('the capacity of a bath', 'cap', 'L'),
             ('the capacity of a water tank', 'cap', 'L')]
KIND_UNITS = {'length': ['mm', 'cm', 'm', 'km'], 'mass': ['g', 'kg', 't'], 'cap': ['mL', 'L']}
BEST_EST = [('the height of a classroom door', ['2 cm', '2 m', '20 m'], '2 m'), ('the mass of an apple', ['150 g', '150 kg', '15 kg'], '150 g'),
            ('the capacity of a glass', ['300 mL', '300 L', '3 mL'], '300 mL'), ('the length of a pencil', ['15 cm', '15 m', '15 mm'], '15 cm'),
            ('the mass of a bag of rice', ['5 kg', '5 g', '500 kg'], '5 kg'), ('the capacity of a bucket', ['10 L', '10 mL', '1,000 L'], '10 L')]


def g5_metric(g, lv, rng, title=''):
    if not sup(lv) and rng.random() < .45:
        thing, opts, right = rng.choice(BEST_EST)
        opts, r = shuf(rng, opts, right)
        p = f'Circle the best estimate for {thing}.'
        return mk('g5_metric', g, lv, p, choice(opts, r), calc=dict(thing=thing, est=True), read=spoken(p),
                  mistakes='Chose the right number with the wrong unit.', say='Picture 1 cm, 1 m, 1 g, 1 kg, 1 mL, 1 L.',
                  stuck='Is it bigger or smaller than 1 m (or 1 kg, or 1 L)?', ell='Say: "about".', tier2='Hold real objects: a 1 kg bag, a 1 L bottle.',
                  steps=[('Think of a benchmark.', ''), ('The best estimate.', right)])
    thing, kind, unit = rng.choice(BEST_UNIT)
    us = KIND_UNITS[kind]
    if sup(lv):
        others = [x for x in us if x != unit]
        opts = [unit, rng.choice(others)]
    else:
        opts = us if len(us) <= 3 else [unit] + rng.sample([x for x in us if x != unit], 2)
    opts = list(opts); rng.shuffle(opts)
    p = f'Circle the best unit for {thing}.'
    return mk('g5_metric', g, lv, p, base.circle(opts, opts.index(unit)), calc=dict(thing=thing), read=spoken(p),
              mistakes='Chose a unit that is far too small or far too big.', say='Small things: small units. Big things: big units.',
              stuck='Length: mm, cm, m, km. Mass: g, kg, t. Capacity: mL, L.', ell='Say the unit names: "millimeter, centimeter, meter, kilometer".',
              tier2='Sort picture cards of objects under unit headings.', steps=[('Small or big?', ''), ('The best unit.', unit)])


METRIC = [('cm', 'mm', 10), ('m', 'cm', 100), ('m', 'mm', 1000), ('km', 'm', 1000), ('kg', 'g', 1000), ('L', 'mL', 1000)]


def _dec(rng, f, up):
    """a decimal amount of the big unit with an exact small-unit value: xdown x (big), xup n (small)."""
    if f == 10:
        n = rng.randint(1, 9) * 10 + rng.randint(1, 9)
    elif f == 100:
        n = rng.randint(1, 9) * 100 + rng.choice([5, 10, 20, 25, 50, 75, 80])
    else:
        n = rng.randint(0, 9) * 1000 + rng.choice([100, 200, 250, 400, 500, 600, 750, 800])
        if n < 1000 and not up: n += 1000
    return Fraction(n, f) if not up else Fraction(n)


def g5_conv_metric(g, lv, rng, title=''):
    big, small, f = rng.choice(METRIC)
    if sup(lv):
        k = rng.randint(2, 3)
        return conv('g5_conv_metric', g, lv, rng, big, small, f, 'down', k=k, pic=G4.conv_pic(big, small, f, k))
    form = rng.choice(['xdown', 'xup', 'xdown', 'up'])
    if form == 'up':
        return conv('g5_conv_metric', g, lv, rng, big, small, f, 'up', k=rng.randint(2, 12))
    return conv('g5_conv_metric', g, lv, rng, big, small, f, form, x=_dec(rng, f, form == 'xup'))


def g5_calc_metric(g, lv, rng, title=''):
    nm = rng.choice(NAMES)
    if sup(lv):
        if rng.random() < .5:
            whole, used = rng.choice([(1000, 300), (1000, 400), (1000, 600), (1000, 250), (1000, 750)])
            p = f'{nm} drinks {used} mL of 1 L. How many mL are left?'
            pic = G4.MD.bars([(whole - used, '?'), (used, f'{used} mL')], '1 L = 1,000 mL')
            return mk('g5_calc_metric', g, lv, p, dg(whole - used, 'mL'), pic, calc=dict(kind='left', a=1, au='L', b=used, bu='mL', to='mL'),
                      read=spoken(p), mistakes=f'{1 - used}: did not change 1 L to 1,000 mL. {whole + used}: added.',
                      say='Same unit first: 1 L = 1,000 mL. Then subtract.', stuck=f'1,000 − {used}', ell='Say: "left means take away".',
                      tier2='Use a measuring pitcher.', steps=[('1 L = 1,000 mL.', '1,000'), ('Subtract.', f'1,000 − {used} = {whole - used}'), ('Write the unit.', f'{whole - used} mL')], min_h=24)
        each, n = rng.choice([(200, 4), (250, 4), (500, 2), (200, 3), (250, 3), (300, 3)])
        p = f'{n} bags of {each} g. Find the mass.'
        pic = G4.MD.bars([(each, f'{each} g')] * n, '?', W=420)
        return mk('g5_calc_metric', g, lv, p, dg(each * n, 'g'), pic, calc=dict(kind='times', a=each, au='g', n=n, to='g'), read=spoken(p),
                  mistakes=f'{each + n}: added.', say=f'{n} equal parts of {each} g: multiply.', stuck=f'Count in {each}s.',
                  ell=f'Say: "{n} times {each}".', tier2='Use bags of rice or blocks.', steps=[(f'{n} × {each}.', f'{n} × {each} = {each * n}'), ('Write the unit.', f'{each * n:,} g')], min_h=24)
    kind = rng.choice(['laps', 'parcels', 'share', 'rice', 'times_m', 'pour'])
    if kind == 'laps':
        lap, n = rng.choice([200, 400, 250, 300]), rng.randint(3, 9)
        p = f'A track is {lap} m. {nm} runs {n} laps. How far is that in km?'
        return _cm(g, lv, p, Fraction(lap * n, 1000), 'km', dict(kind='times', a=lap, au='m', n=n, to='km'),
                   f'{lap * n:,}: did not change m to km.', [(f'{n} × {lap} m.', f'{lap * n:,} m'), ('m to km: ÷ 1,000.', f'{lap * n:,} ÷ 1,000 = {nf(Fraction(lap * n, 1000))}')])
    if kind == 'parcels':
        m, n = rng.choice([125, 250, 300, 450, 600, 750]), rng.randint(3, 6)
        p = f'A package has a mass of {m} g. Find the mass of {n} packages in kg.'
        return _cm(g, lv, p, Fraction(m * n, 1000), 'kg', dict(kind='times', a=m, au='g', n=n, to='kg'),
                   f'{m * n:,}: did not change g to kg.', [(f'{n} × {m} g.', f'{m * n:,} g'), ('g to kg: ÷ 1,000.', f'= {nf(Fraction(m * n, 1000))} kg')])
    if kind == 'share':
        L, drink, n = rng.randint(1, 3), rng.choice([200, 400, 500]), rng.choice([2, 4, 5])
        rest = L * 1000 - drink
        if rest % n: drink, rest = 200, L * 1000 - 200
        while rest % n: n -= 1
        p = f'{nm} has {L} L of juice and drinks {drink} mL. The rest fills {n} glasses equally. How many mL in each?'
        return _cm(g, lv, p, Fraction(rest, n), 'mL', dict(kind='share', a=L, au='L', b=drink, bu='mL', n=n, to='mL'),
                   f'{rest}: forgot to share. {L * 1000 // n}: forgot the {drink} mL.', [(f'{L} L = {L * 1000:,} mL.', f'{L * 1000:,} − {drink} = {rest:,}'), (f'Share into {n}.', f'{rest:,} ÷ {n} = {rest // n}')])
    if kind == 'rice':
        kg, used = rng.randint(2, 5), rng.choice([250, 500, 750, 1250, 1500])
        p = f'A bag has {kg} kg of rice. {nm} uses {used:,} g. How many grams are left?'
        return _cm(g, lv, p, kg * 1000 - used, 'g', dict(kind='left', a=kg, au='kg', b=used, bu='g', to='g'),
                   f'{kg * 1000 + used:,}: added. {used - kg}: did not change kg to g.', [(f'{kg} kg = {kg * 1000:,} g.', f'{kg * 1000:,}'), ('Subtract.', f'{kg * 1000:,} − {used:,} = {kg * 1000 - used:,}')])
    if kind == 'times_m':
        cm, n = rng.randint(41, 89), rng.randint(2, 5)
        p = f'A cat is {cm} cm long. A lion is {n} times as long. How long is the lion in meters?'
        return _cm(g, lv, p, Fraction(cm * n, 100), 'm', dict(kind='times', a=cm, au='cm', n=n, to='m'),
                   f'{cm * n}: did not change cm to m.', [(f'{n} × {cm} cm.', f'{cm * n} cm'), ('cm to m: ÷ 100.', f'= {nf(Fraction(cm * n, 100))} m')])
    a, b = rng.choice([250, 200, 300, 150]), rng.choice(['0.5', '0.25'])
    p = f'A bottle has 1 L of water. {nm} pours out {a} mL, then {b} L. How many mL are left?'
    left = 1000 - a - int(Fraction(b) * 1000)
    return _cm(g, lv, p, left, 'mL', dict(kind='pour', a=a, b=b, to='mL'), f'{1000 - a}: forgot the {b} L.',
               [(f'{b} L = {int(Fraction(b) * 1000)} mL.', ''), ('Subtract both.', f'1,000 − {a} − {int(Fraction(b) * 1000)} = {left}')])


def _cm(g, lv, p, ans, unit, calc, mis, steps):
    return mk('g5_calc_metric', g, lv, p, dg(ans, unit), calc=calc, read=spoken(p), mistakes=mis,
              say='Same unit before you calculate. Then answer in the unit asked for.', stuck='Draw a bar model. Change every amount to one unit.',
              ell='Say the question in your own words.', tier2='Use a conversion table beside the problem.',
              steps=steps + [('Write the unit.', f'{nf(ans)} {unit}')])


# ---------------------------------------------------------------- customary and customary
IMP = [('ft', 'in', 12), ('lb', 'oz', 16), ('gal', 'pt', 8)]
CUST_LEN = [('ft', 'in', 12), ('yd', 'ft', 3), ('yd', 'in', 36), ('mi', 'yd', 1760), ('mi', 'ft', 5280)]


def g5_imperial(g, lv, rng, title=''):
    if sup(lv):
        big, small, f = rng.choice(IMP)
        k = rng.randint(2, 3)
        return conv('g5_imperial', g, lv, rng, big, small, f, 'down', k=k, pic=G4.conv_pic(big, small, f, k))
    if rng.random() < .2:
        return G4.g4_met_imp(g, lv, rng) | {'skill': 'g5_imperial'}
    big, small, f = rng.choice(IMP)
    form = rng.choice(['down', 'up', 'up', 'mixed'])
    if form == 'mixed':
        return conv('g5_imperial', g, lv, rng, big, small, f, 'mixed', k=rng.randint(2, 6), r=rng.randint(1, f - 1))
    return conv('g5_imperial', g, lv, rng, big, small, f, form, k=rng.randint(3, 15))


def g5_cust_len(g, lv, rng, title=''):
    if sup(lv):
        big, small, f = rng.choice(CUST_LEN[:2])
        k = rng.randint(2, 3)
        return conv('g5_cust_len', g, lv, rng, big, small, f, 'down', k=k, pic=G4.conv_pic(big, small, f, k))
    big, small, f = rng.choice(CUST_LEN)
    if f > 100:
        return conv('g5_cust_len', g, lv, rng, big, small, f, rng.choice(['down', 'up']), k=rng.randint(2, 4))
    form = rng.choice(['down', 'up', 'mixed'])
    if form == 'mixed':
        return conv('g5_cust_len', g, lv, rng, big, small, f, 'mixed', k=rng.randint(2, 9), r=rng.randint(1, f - 1))
    return conv('g5_cust_len', g, lv, rng, big, small, f, form, k=rng.randint(3, 12))


CUST_WC = [('lb', 'oz', 16), ('gal', 'qt', 4), ('qt', 'pt', 2), ('pt', 'c', 2)]


def g5_cust_wc(g, lv, rng, title=''):
    """Convert customary units of weight and capacity (5.MD.A.1): 16 oz = 1 lb, 2 cups = 1 pint, 2 pints = 1 quart,
    4 quarts = 1 gallon. Big to small: multiply; small to big: divide. Support: 2 or 3 of the big unit, with the bars.
    Core: also pounds and ounces together (2 lb 4 oz = ? oz), the lesson's Harder step. Tons stay in the lesson."""
    big, small, f = rng.choice(CUST_WC)
    if sup(lv):
        k = rng.randint(2, 3)
        return conv('g5_cust_wc', g, lv, rng, big, small, f, 'down', k=k, pic=G4.conv_pic(big, small, f, k))
    form = rng.choice(['down', 'up', 'up', 'mixed'] if big == 'lb' else ['down', 'up'])
    if form == 'mixed':
        return conv('g5_cust_wc', g, lv, rng, big, small, f, 'mixed', k=rng.randint(2, 5), r=rng.randint(1, 9))
    return conv('g5_cust_wc', g, lv, rng, big, small, f, form, k=rng.randint(2, 6) if f == 16 else rng.randint(3, 12))


def g5_miles_km(g, lv, rng, title=''):
    if sup(lv):
        k = rng.randint(2, 4)
        pic = D.dnl('miles', 'km', [5 * i for i in range(k + 1)], [8 * i for i in range(k)] + ['?'])
        p = f'5 miles ≈ 8 km. {5 * k} miles ≈ ? km'
        return mk('g5_miles_km', g, lv, p, dg(8 * k, 'km'), pic, calc=dict(n=5 * k, dir='mk'), read=spoken(p),
                  mistakes=f'{5 * k + 3}: added 3, not scaled.', say='Count in 8s on the km line, one step for each 5 miles.',
                  stuck='8, 16, 24, 32: count on the line.', ell='Say: "5 miles is about 8 kilometers."', tier2='Use a double number line.',
                  steps=[('5 miles ≈ 8 km.', '8'), (f'{k} steps.', f'{k} × 8 = {8 * k}'), ('About', f'{8 * k} km')], min_h=26)
    form = rng.choice(['mk', 'km', 'cmp'])
    if form == 'cmp':
        mi = rng.randint(2, 8) * 5
        km = mi * 8 // 5 + rng.choice([-8, 8, 16, -16])
        if km <= 0: km = 8
        p = f'Which is longer: {mi} miles or {km} km?'
        opts = [f'{mi} miles', f'{km} km']
        return mk('g5_miles_km', g, lv, p, choice(opts, 0 if mi * 8 > km * 5 else 1), calc=dict(mi=mi, km=km), read=spoken(p),
                  mistakes='Compared the numbers, not the lengths: 1 mile is longer than 1 km.', say=f'Change the miles to km: {mi} miles ≈ {mi * 8 // 5} km.',
                  stuck='5 miles ≈ 8 km. Scale both numbers.', ell='Say: "longer".', tier2='Use a double number line.',
                  steps=[(f'{mi} miles ≈ {mi * 8 // 5} km.', f'{mi * 8 // 5} km'), ('Compare.', opts[0 if mi * 8 > km * 5 else 1])])
    if form == 'mk':
        n = rng.randint(2, 20) * 5
        p = f'5 miles ≈ 8 km. {n} miles ≈ ? km'
        ans, st = n * 8 // 5, [(f'{n} ÷ 5 = {n // 5}.', f'{n // 5}'), (f'{n // 5} × 8.', f'{n * 8 // 5}')]
    else:
        n = rng.randint(2, 20) * 8
        p = f'5 miles ≈ 8 km. {n} km ≈ ? miles'
        ans, st = n * 5 // 8, [(f'{n} ÷ 8 = {n // 8}.', f'{n // 8}'), (f'{n // 8} × 5.', f'{n * 5 // 8}')]
    return mk('g5_miles_km', g, lv, p, dg(ans, 'km' if form == 'mk' else 'miles'), calc=dict(n=n, dir=form), read=spoken(p),
              mistakes=f'{n + 3 if form == "mk" else n - 3}: added or took away 3. Never add: scale.', say='Multiply or divide both numbers by the same number.',
              stuck='How many groups of 5 miles (or 8 km)?', ell='Say: "is about".', tier2='Make a ratio table: 5 and 8, 10 and 16 …', steps=st)


# ---------------------------------------------------------------- skills, make, review
SKILLS = {
    'g5_area_perim': 'area and perimeter of rectangles and rectilinear shapes; the perimeter from the area; compare',
    'g5_para': 'area of a parallelogram: base × perpendicular height; the height from the area',
    'g5_rtri': 'area of a right triangle: base × height ÷ 2 (half of a rectangle)',
    'g5_tri_count': 'area of a triangle on squared paper: full and half squares; half of the rectangle around it',
    'g5_tri_any': 'area of any triangle: base × perpendicular height ÷ 2; the height from the area',
    'g5_same_area': 'shapes with the same area: circle the shape with a given area (counting squares)',
    'g5_vol_count': 'volume by counting cubes in layers (hidden cubes; cm³ or cubic inches)',
    'g5_vol_cuboid': 'volume of a rectangular prism: length × width × height; the height from the volume',
    'g5_vol_comp': 'volume of a solid made of 2 rectangular prisms (count or calculate each part, add)',
    'g5_metric': 'metric units: the best unit (length, mass, capacity); the best estimate',
    'g5_conv_metric': 'convert metric measures with decimals (× and ÷ 10, 100, 1,000)',
    'g5_calc_metric': 'word problems with metric measures: the same unit first, answer in the unit asked for',
    'g5_imperial': 'customary measures: feet and inches, ounces and lb, gallons and pints; 1 inch ≈ 2.5 cm',
    'g5_miles_km': 'miles and kilometers: 5 miles ≈ 8 km; which is longer',
    'g5_cust_len': 'convert inches, feet, yards and miles',
    'g5_cust_wc': 'convert ounces and pounds, cups, pints, quarts and gallons',
    'g5_rv_time': 'review: convert units of time',
    'g5_rv_money': 'review: money problems in riyals',
}
RULES = [('area and perimeter', 'g5_area_perim'), ('parallelogram', 'g5_para'), ('right triangle', 'g5_rtri'),
         ('counting squares', 'g5_tri_count'), ('any triangle', 'g5_tri_any'), ('same area', 'g5_same_area'),
         ('counting cubes', 'g5_vol_count'), ('cuboid', 'g5_vol_cuboid'), ('composite', 'g5_vol_comp'),
         ('calculate with metric', 'g5_calc_metric'), ('convert metric', 'g5_conv_metric'), ('metric measures', 'g5_metric'),
         ('imperial', 'g5_imperial'), ('miles and kilomet', 'g5_miles_km'), ('customary units of length', 'g5_cust_len'),
         ('customary units of weight', 'g5_cust_wc')]


def g5_rv_time(g, lv, rng, title=''):
    big, small, f = rng.choice(G4.TIME[:3] if sup(lv) else G4.TIME)
    if sup(lv): return conv('g5_rv_time', g, lv, rng, big, small, f, 'down', k=rng.randint(2, 4))
    form = rng.choice(['down', 'up', 'mixed'])
    if form == 'mixed':
        return conv('g5_rv_time', g, lv, rng, big, small, f, 'mixed', k=rng.randint(1, 4), r=rng.randint(1, f - 1))
    return conv('g5_rv_time', g, lv, rng, big, small, f, form, k=rng.randint(2, 9))


def g5_rv_money(g, lv, rng, title=''):
    nm = rng.choice(NAMES)
    if sup(lv):
        price, n = rng.randint(2, 9), rng.randint(2, 4)
    else:
        price, n = rng.randint(12, 45), rng.randint(3, 8)
    p = f'{nm} buys {n} books. Each costs QR {price}. Find the total cost.'
    return mk('g5_rv_money', g, lv, p, dg(price * n, prefix='QR'), calc=dict(price=price, n=n), read=p,
              mistakes=f'{price + n}: added.', say=f'{n} equal amounts: {n} × {price}.', stuck=f'Count in {price}s.',
              ell='Say: "each, total".', tier2='Use play riyal notes.', steps=[('Multiply.', f'{n} × {price} = {price * n}'), ('Total:', f'QR {price * n}')])


GEN = {k: globals()[k] for k in SKILLS}


def skill_of(title, grade):
    t = title.lower()
    for k, v in RULES:
        if k in t: return v
    return base.skill_of(title, grade)


def make(skill, grade, level, rng, title=''):
    if skill in GEN:
        it = GEN[skill](grade, level, rng, title)
        it['skill'] = skill
        return it
    return base.make(skill, grade, level, rng, title)


REVIEW = {'length': 'G5', 'mass': 'G5', 'capacity': 'G5', 'time': 'G5', 'money': 'G5'}


def review(domain, grade, level, rng):
    s = sup(level)
    if domain == 'time': return make('g5_rv_time', grade, level, rng)
    if domain == 'money': return make('g5_rv_money', grade, level, rng)
    if domain == 'length':
        pick = rng.choice(['metric', 'metric', 'cust', 'miles'])
        if pick == 'miles' and not s:
            n = rng.randint(2, 10) * 5
            p = f'5 miles ≈ 8 km. {n} miles ≈ ? km'
            return mk('g5_miles_km', grade, level, p, dg(n * 8 // 5, 'km'), calc=dict(n=n, dir='mk'), read=spoken(p),
                      mistakes=f'{n + 3}: added 3.', say='Scale both numbers by the same amount.', stuck=f'{n} ÷ 5 = {n // 5}.',
                      ell='Say: "is about".', tier2='Use a ratio table.', steps=[(f'{n // 5} × 8.', f'{n * 8 // 5} km')])
        pairs = [('m', 'cm', 100), ('km', 'm', 1000), ('cm', 'mm', 10)] if pick != 'cust' else [('yd', 'ft', 3), ('ft', 'in', 12)]
        return _rv('g5_conv_metric' if pick != 'cust' else 'g5_cust_len', grade, level, rng, pairs, dec=pick != 'cust')
    if domain == 'mass':
        if rng.random() < .6: return _rv('g5_conv_metric', grade, level, rng, [('kg', 'g', 1000)], dec=True)
        return _rv('g5_imperial', grade, level, rng, [('lb', 'oz', 16)], dec=False)
    if domain == 'capacity':
        if rng.random() < .6: return _rv('g5_conv_metric', grade, level, rng, [('L', 'mL', 1000)], dec=True)
        return _rv('g5_imperial', grade, level, rng, [('gal', 'pt', 8)], dec=False)
    raise NotImplementedError(f'{domain} {grade}')


def _rv(skill, g, lv, rng, pairs, dec):
    big, small, f = rng.choice(pairs)
    if sup(lv): return conv(skill, g, lv, rng, big, small, f, 'down', k=rng.randint(2, 4))
    if dec:
        form = rng.choice(['xdown', 'xup'])
        return conv(skill, g, lv, rng, big, small, f, form, x=_dec(rng, f, form == 'xup'))
    return conv(skill, g, lv, rng, big, small, f, rng.choice(['down', 'up']), k=rng.randint(2, 9))


# ---------------------------------------------------------------- solve: work the answer out again
def solve(it):
    sk, c, a, pic = it['skill'], it['calc'], it['answer'], it.get('picture', '')
    opts = a.get('options', [])
    if sk not in SKILLS: return base.solve(it)
    if 'form' in c and 'f' in c: return G4.conv_solve(c)
    out, meas = G4.out, G4.meas
    if sk == 'g5_area_perim':
        if pic:
            P = G4.shp(pic)
            return meas(G4._poly_area(P) if c['what'] == 'area' else G4._perim(P))
        if 'want' in c:
            f = (lambda d: 2 * (d[0] + d[1])) if 'perim' in c['want'] else (lambda d: d[0] * d[1])
            return 0 if f(c['A']) > f(c['B']) else 1
        w = Fraction(c['A'], c['L'])
        return out(2 * (c['L'] + w))
    if sk in ('g5_para', 'g5_rtri', 'g5_tri_count', 'g5_tri_any'):
        P = G4.shp(pic)
        if c.get('q') == 'h': return meas(max(y for _, y in P) - min(y for _, y in P))
        return meas(G4._poly_area(P))
    if sk == 'g5_same_area':
        v = [G4.area_of(o) for o in opts]
        return v.index(c['A'])
    if sk in ('g5_vol_count',): return out(G4.n_cubes(pic))
    if sk == 'g5_vol_cuboid':
        if 'class="dim"' in pic:
            d = {ax: int(re.match(r'\d+', t).group(0)) for ax, t in re.findall(r'class="dim" data-axis="(\w)"[^>]*>([^<]+)<', pic)}
            return out(d['l'] * d['w'] * d['h'])
        if pic: return out(G4.n_cubes(pic))
        return out(Fraction(c['V'], c['l'] * c['w']))
    if sk == 'g5_vol_comp':
        if pic: return out(G4.n_cubes(pic))
        return out(math.prod(c['A']) + math.prod(c['B']))
    if sk == 'g5_metric':
        if c.get('est'):
            return opts.index({t: r for t, _, r in BEST_EST}[c['thing']])
        u = {t: x for t, _, x in BEST_UNIT}[c['thing']]
        return [base.plain(o) for o in opts].index(u)
    if sk == 'g5_calc_metric':
        F = {'mm': 1, 'cm': 10, 'm': 1000, 'km': 1000000, 'g': 1, 'kg': 1000, 't': 1000000, 'mL': 1, 'L': 1000}
        k = c['kind']
        if k == 'times': v = c['a'] * F[c['au']] * c['n']
        elif k == 'left': v = c['a'] * F[c['au']] - c['b'] * F[c['bu']]
        elif k == 'share': v = Fraction(c['a'] * F[c['au']] - c['b'] * F[c['bu']], c['n'])
        else: v = 1000 - c['a'] - Fraction(c['b']) * 1000
        return out(Fraction(v) / F[c['to']])
    if sk == 'g5_imperial' and 'fact' in c or sk == 'g5_imperial' and 'ft' in c:
        return G4.solve(dict(it, skill='g4_met_imp'))
    if sk == 'g5_miles_km':
        if 'mi' in c: return 0 if c['mi'] * 8 > c['km'] * 5 else 1
        return out(Fraction(c['n'] * 8, 5) if c['dir'] == 'mk' else Fraction(c['n'] * 5, 8))
    if sk == 'g5_rv_money': return out(c['price'] * c['n'])
    raise KeyError(sk)
