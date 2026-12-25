"""Measurement bank, Grade 3 lessons (warmups-all, phase 2, per-grade module). The contract is in bank/__init__.py: this
module owns all 30 Grade 3 measure lessons (skill_of, make, solve) and the long-term review of Grade 3 measurement
content (REVIEW, review) for Grade 4 and Grade 5 papers.

The skills follow the G3 lessons' own questions (lessons/_kit/defs/g3_*.py: WRM Y4 Autumn Block 3 Area, Spring Block 2
Length and perimeter, Summer Blocks 2 Money and 3 Time, and the custom CCSS lessons 3.MD.A.2, 3.MD.B.4, 3.MD.C.7,
3.G.A.2): area by counting squares (half squares too), making and comparing areas, rows x columns and length x width,
the area of an L shape split into 2 rectangles, equal parts as a unit fraction of the area; the perimeter on a grid, of
rectangles, rectilinear shapes (and their missing sides), regular polygons and other polygons; analog and digital times,
the 24-hour clock both ways, hours, minutes and seconds, years, months, weeks and days; km and m; the half and quarter
inch; mass and liquid volume (g, kg, mL, L); money in riyals and dirhams (QR 1 = 100 dh, as bank/measure.py does, even
where a lesson title says pounds and pence or dollars and cents). Grade 3 writes money as "QR 4 and 5 dh" (no decimal
point, Tim 27 Nov) except in the lesson "Write money using decimals" (QR 4.05). Clocks only through the shared
clock_svg (measure_draw.clock), 4.5 cm, no key on Grade 3.

Skills the base module already makes well are delegated to it (perim_grid, perim_calc, conv_money, ymd Support,
scale_g, jug_ml, add_money, sub_money, change). solve() works every answer out again with its own code: from the
picture where it can (the squares of a shape, the parts of a rectangle, the corners of a regular polygon, the ruler and
the object, the clock hands, the coin labels), else from item['calc'] (side lengths from the corners, times and money
in minutes and dirhams).
"""
import calendar
import math
import re
from fractions import Fraction

from .. import items as I
from . import measure as base
from . import measure_draw as D
from . import measure_grade_g3_draw as P

NAMES = base.NAMES
mk, dig, circle, big, plain, tstr = base.mk, base.dig, base.circle, base.big, base.plain, base.tstr
money_txt = base.money_txt

SKILLS = {
    'area_count': 'G3 area: count the squares of a shape on a grid (square units)',
    'area_halves': 'G3 area: rows of squares; whole squares and half squares',
    'area_make': 'G3 area: how many more squares make an area; circle the shape with an area',
    'area_cmp': 'G3 area: circle the shape with the greater or smaller area',
    'area_mult': 'G3 area: rows x columns, length x width (square cm, square m); a missing side',
    'area_split': 'G3 area: an L shape split into 2 rectangles; a rectangle split to multiply',
    'area_parts': 'G3 equal areas: the unit fraction of each equal part; circle the shape cut into equal parts',
    'perim_rect': 'G3 perimeter of a rectangle; the width from the perimeter',
    'perim_rectil': 'G3 perimeter of a rectilinear shape: add every labeled side',
    'perim_missing': 'G3 missing side of a rectilinear shape (part + part, whole - part)',
    'perim_rectil_calc': 'G3 perimeter of a rectilinear shape: the unlabeled sides first, then add',
    'perim_regular': 'G3 perimeter of a regular polygon (sides x one side); one side from the perimeter',
    'perim_poly': 'G3 perimeter of a polygon; a missing side from the perimeter',
    'analog_digital': 'G3 analog to digital: read the clock (a.m. or p.m.); "20 minutes to 3" as a digital time',
    'to24': 'G3 a 12-hour time on the 24-hour clock',
    'from24': 'G3 a 24-hour time as a 12-hour time (a.m. or p.m.)',
    'hms': 'G3 hours, minutes and seconds: convert and compare',
    'ymd3': 'G3 years, months, weeks and days: convert; the days in a month',
    'km_m': 'G3 km and m: convert both ways, mixed lengths',
    'km_measure': 'G3 distances in km and m: the total in m, how far to 1 km, the longer distance, the best unit',
    'inch_frac': 'G3 length to the nearest half or quarter inch on a ruler',
    'mass_vol': 'G3 mass (g, kg) and liquid volume (mL, L): read, estimate, one-step problems',
    'mass_est': 'G3 the best estimate of a mass or a liquid volume',
    'mass_prob': 'G3 a one-step problem with masses or liquid volumes in the same unit',
    'money_write': 'G3 riyals and dirhams: write the amount of notes and coins',
    'money_dec': 'G3 write money with a decimal point (QR 6.30)',
    'money_cmp': 'G3 compare amounts of money (greatest, smallest)',
    'money_est': 'G3 round money to the nearest riyal; estimate a total',
    'money_calc': 'G3 add and subtract money, change (exchange 100 dh for QR 1)',
    'money_prob': 'G3 money word problems: total, change, equal items, difference',
}

RULES = [('what is area', 'area_count'), ('count squares', 'area_halves'), ('make shapes', 'area_make'),
         ('compare areas', 'area_cmp'), ('area as multiplication', 'area_mult'), ('distributive', 'area_split'),
         ('equal areas', 'area_parts'), ('perimeter on a grid', 'perim_grid'), ('perimeter of a rectangle', 'perim_rect'),
         ('calculate the perimeter of rectilinear', 'perim_rectil_calc'), ('missing lengths', 'perim_missing'),
         ('perimeter of rectilinear', 'perim_rectil'), ('regular polygons', 'perim_regular'),
         ('perimeter of polygons', 'perim_poly'), ('analogue and digital', 'analog_digital'),
         ('analog and digital', 'analog_digital'), ('to the 24 hour', 'to24'), ('from the 24 hour', 'from24'),
         ('hours, minutes and seconds', 'hms'), ('years, months', 'ymd3'), ('equivalent lengths', 'km_m'),
         ('kilometres and metres', 'km_measure'), ('kilometers and meters', 'km_measure'),
         ('half and quarter inch', 'inch_frac'), ('mass and liquid volume', 'mass_vol'),
         ('tens, ones and pence', 'money_write'), ('tens, ones and dirhams', 'money_write'),
         ('money using decimals', 'money_dec'), ('pounds and pence', 'conv_money'), ('riyals and dirhams', 'conv_money'),
         ('compare amounts of money', 'money_cmp'), ('estimate with money', 'money_est'),
         ('calculate with money', 'money_calc'), ('problems with money', 'money_prob'),
         # any other Grade 3 measure title
         ('area', 'area_count'), ('perimeter', 'perim_rectil'), ('money', 'money_calc'), ('24 hour', 'to24'),
         ('clock', 'analog_digital'), ('time', 'analog_digital'), ('inch', 'inch_frac'), ('mass', 'mass_vol'),
         ('volume', 'mass_vol'), ('kilomet', 'km_m')]


def skill_of(title, grade):
    t = title.lower()
    for k, v in RULES:
        if k in t: return v
    return base.skill_of(title, grade)


def sup(lv): return lv == 'Support'


def frac_txt(fr):
    fr = Fraction(fr)
    w, r = divmod(fr.numerator, fr.denominator)
    return f'{w} {r}/{fr.denominator}' if w and r else (str(w) if not r else f'{r}/{fr.denominator}')


def money_dh(t):
    """dirhams in an amount written 'QR 3 and 45 dh', 'QR 3', '45 dh' or '315 dh'."""
    t = plain(t)
    q = re.search(r'QR (\d+)', t)
    d = re.search(r'(\d+) dh', t)
    return (int(q.group(1)) * 100 if q else 0) + (int(d.group(1)) if d else 0)


def choice3(rng, right, wrongs, fill):
    """right + 2 different wrong answers (fill() makes another when two are the same), shuffled."""
    opts = [right]
    for w in wrongs:
        if w not in opts: opts.append(w)
    k = 0
    while len(opts) < 3 and k < 50:
        w = fill(k); k += 1
        if w not in opts: opts.append(w)
    rng.shuffle(opts)
    return {'type': 'choice', 'options': opts, 'right': opts.index(right)}


# ================================================================ AREA
def area_count(g, lv, rng, title=''):
    n = rng.randint(4, 8) if sup(lv) else rng.randint(9, 15)
    cells = P.polyomino(rng, n, 3 if sup(lv) else 5, 3 if sup(lv) else 4)
    pic = P.area_grid(cells)
    return mk('area_count', g, lv, 'Area = ? square units', dig(n), pic, calc=dict(),
              read='Each square is 1 square unit. Find the area of the shaded shape.',
              mistakes=f'{n - 1} or {n + 1}: missed a square or counted one twice. A bigger number: counted the sides (perimeter).',
              say='Area is the space inside. Count each shaded square once.', stuck='Number the squares as you count: 1, 2, 3 …',
              ell='Point and count: "1 square, 2 squares …". Say: "The area is ___ square units."',
              tier2='Cover the shape with square tiles; count the tiles.',
              steps=[('Each square is 1 square unit.', '1 square unit'), ('Count the shaded squares, row by row.', f'1, 2, … {n}'),
                     (f'The area is {n} square units.', str(n))], min_h=30)


def area_halves(g, lv, rng, title=''):
    if sup(lv):
        r, c = rng.randint(2, 3), rng.randint(3, 5)
        cells = {(x, y) for x in range(c) for y in range(r)}
        return mk('area_halves', g, lv, f'{r} rows of {c}. Area = ?', dig(r * c), P.area_grid(cells), calc=dict(),
                  read=f'The rectangle has {r} rows of {c} squares. Find the area in square units.',
                  mistakes=f'{r + c}: added the rows and the squares in a row.', say=f'Count the squares in rows: {c}, then {2 * c} …',
                  stuck='Touch each square in the first row, then go on to the next row.', ell=f'Say: "{r} rows of {c} squares."',
                  tier2='Build the rectangle with square tiles, one row at a time.',
                  steps=[(f'There are {r} rows.', str(r)), (f'Each row has {c} squares.', ', '.join(str(c * i) for i in range(1, r + 1))),
                         (f'The area is {r * c} square units.', str(r * c))], min_h=28)
    n = rng.randint(5, 9)
    k = rng.choice([2, 2, 4])
    while True:
        cells = P.polyomino(rng, n, 4, 3)
        free = sorted({(c + dc, r + dr) for c, r in cells for dc, dr in ((1, 0), (-1, 0), (0, 1), (0, -1))} - cells)
        free = [(c, r) for c, r in free if c >= -1 and r >= -1]
        if len(free) >= k: break
    hs = rng.sample(free, k)
    def corner(c, r):          # the half square shares a whole edge with the shape
        ok = []
        if (c - 1, r) in cells: ok += ['tl', 'bl']
        if (c + 1, r) in cells: ok += ['tr', 'br']
        if (c, r - 1) in cells: ok += ['tl', 'tr']
        if (c, r + 1) in cells: ok += ['bl', 'br']
        return rng.choice(ok)
    halves = [(c, r, corner(c, r)) for c, r in hs]
    mc, mr = min([c for c, r in cells] + [c for c, r, _ in halves]), min([r for c, r in cells] + [r for c, r, _ in halves])
    cells = {(c - mc, r - mr) for c, r in cells}
    halves = [(c - mc, r - mr, x) for c, r, x in halves]
    A = n + k // 2
    return mk('area_halves', g, lv, 'Area = ? square units', dig(A), P.area_grid(cells, halves), calc=dict(),
              read='Count the whole squares and the half squares. 2 half squares make 1 whole square. Find the area.',
              mistakes=f'{n + k}: counted each half square as a whole one. {n}: left out the half squares.',
              say='2 half squares make 1 whole square.', stuck='Count the whole squares. Then pair up the half squares.',
              ell='Say: "half, half, 1 whole".', tier2='Cut paper squares in half on the diagonal; put 2 halves together.',
              steps=[('Count the whole squares.', str(n)), (f'Count the half squares: {k}.', f'{k} halves = {k // 2} whole'),
                     ('Add.', f'{n} + {k // 2} = {A}'), (f'The area is {A} square units.', str(A))], min_h=32)


def area_make(g, lv, rng, title=''):
    if sup(lv) or rng.random() < .55:
        k = rng.randint(2, 4) if sup(lv) else rng.randint(4, 7)
        N = k + (rng.randint(2, 3) if sup(lv) else rng.randint(3, 6))
        cells = P.polyomino(rng, k, 3 if sup(lv) else 4, 2)
        gc = max(c for c, r in cells) + 4
        pic = P.area_grid(cells, gc=gc, gr=4)
        return mk('area_make', g, lv, f'Make the area {N} squares. How many more?', dig(N - k), pic, calc=dict(target=N),
                  read=f'Shade more squares to make an area of {N} square units. How many more squares do you shade?',
                  mistakes=f'{N}: wrote the area, not the squares to add. {N + k}: added.', say=f'Count the shaded squares. Count on to {N}.',
                  stuck=f'Count on from {k} to {N} on your fingers.', ell=f'Say: "I have {k}. I need {N}. I shade ___ more."',
                  tier2=f'Put {k} tiles down; add tiles until there are {N}.',
                  steps=[('Count the shaded squares.', str(k)), (f'Count on to {N}.', f'{k} + ? = {N}'), (f'Shade {N - k} more.', str(N - k))],
                  min_h=26)
    N = rng.randint(6, 10)
    areas = [N, N - 1, N + 1]
    shapes = [P.polyomino(rng, a, 4, 3) for a in areas]
    order = list(range(3)); rng.shuffle(order)
    opts = [P.area_grid(shapes[i], gc=6, gr=5, cell=30) for i in order]
    return mk('area_make', g, lv, f'Circle the shape with an area of {N} squares.', {'type': 'circle', 'options': opts, 'right': order.index(0)},
              calc=dict(target=N), read=f'Circle the shape with an area of {N} square units.',
              mistakes='Another shape: missed a square or counted one twice.', say='Count the squares in each shape.',
              stuck='Mark each square with a dot as you count it.', ell=f'Say: "This shape has ___ squares."',
              tier2='Copy each shape with tiles and count.', steps=[('Count the squares in each shape.', ''), (f'Find the one with {N}.', str(N)), ('Circle it.', '')],
              min_h=26)


def area_cmp(g, lv, rng, title=''):
    want = rng.choice(['greater', 'smaller'])
    if sup(lv):
        a = rng.randint(3, 6); b = a + rng.randint(2, 3)
        sa, sb = P.polyomino(rng, a, 3, 3), P.polyomino(rng, b, 3, 3)
        gc, gr = 5, 5
    else:
        a = rng.randint(6, 10); b = a + rng.randint(1, 2)
        sa = P.polyomino(rng, a, 5, 2)                 # the smaller shape is long and thin
        sb = P.polyomino(rng, b, 3, 4)
        gc, gr = 7, 6
    shapes = [(a, sa), (b, sb)]; rng.shuffle(shapes)
    opts = [P.area_grid(s, gc=gc, gr=gr, cell=30) for _, s in shapes]
    vals = [v for v, _ in shapes]
    r = vals.index(max(vals) if want == 'greater' else min(vals))
    return mk('area_cmp', g, lv, f'Circle the shape with the {want} area.', {'type': 'circle', 'options': opts, 'right': r},
              calc=dict(want=want), mistakes='The longer shape: a longer shape does not always cover more squares.',
              say='Count the squares in each shape. Then compare.', stuck='Write the number of squares under each shape.',
              ell=f'Say: "{max(vals)} is more than {min(vals)}."', tier2='Build both shapes with tiles; line the tiles up to compare.',
              steps=[('Count the squares in each shape.', f'{vals[0]} and {vals[1]}'), (f'Find the {want} number.', str(max(vals) if want == 'greater' else min(vals))),
                     ('Circle that shape.', '')], min_h=30)


def _rect_pts(w, h): return [(0, 0), (w, 0), (w, h), (0, h)]


def area_mult(g, lv, rng, title=''):
    if sup(lv):
        r, c = rng.randint(2, 4), rng.randint(3, 6)
        if r == c: c += 1
        cells = {(x, y) for x in range(c) for y in range(r)}
        return mk('area_mult', g, lv, f'{r} rows of {c}. {r} × {c} = ?', dig(r * c), P.area_grid(cells), calc=dict(form='rows', pts=_rect_pts(c, r)),
                  read=f'The rectangle has {r} rows of {c} squares. Find the area: {r} times {c}.',
                  mistakes=f'{r + c}: added instead of multiplied.', say=f'{r} rows of {c} is {r} × {c}.',
                  stuck=f'Skip count by {c}s: ' + ', '.join(str(c * i) for i in range(1, r + 1)) + '.', ell=f'Say: "{r} times {c} equals {r * c}."',
                  tier2='Make the rectangle with tiles; count the rows.',
                  steps=[(f'{r} rows of {c} squares.', f'{r} × {c}'), (f'Skip count by {c}s.', ', '.join(str(c * i) for i in range(1, r + 1))),
                         (f'The area is {r * c} square units.', str(r * c))], min_h=28)
    u = rng.choice(['cm', 'cm', 'm'])
    w, h = rng.randint(4, 9), rng.randint(2, 7)
    if w == h: w += 1
    if rng.random() < .65:
        pic = P.poly_lab(_rect_pts(w, h), [w, None, None, h], u, size=230)
        A = w * h
        return mk('area_mult', g, lv, f'Area = ? square {u}', dig(A), pic, calc=dict(form='area', pts=_rect_pts(w, h)),
                  read=f'The rectangle is {w} {u} long and {h} {u} wide. Find the area in square {u}.',
                  mistakes=f'{2 * (w + h)}: found the perimeter. {w + h}: added the sides.', say='Area = length × width.',
                  stuck=f'Think of {h} rows of {w} squares.', ell=f'Say: "{w} times {h} equals {A} square {u}."',
                  tier2='Draw the squares inside the rectangle on grid paper.',
                  steps=[('Area = length × width.', f'{w} × {h}'), ('Multiply.', f'{w} × {h} = {A}'), (f'The area is {A} square {u}.', str(A))], min_h=26)
    A = w * h
    miss = rng.choice(['w', 'h'])
    labs = [w if miss == 'h' else '?', None, None, h if miss == 'w' else '?']
    known = h if miss == 'w' else w
    ans = A // known
    return mk('area_mult', g, lv, f'Area = {A} square {u}. ? = ?', dig(ans, u), P.poly_lab(_rect_pts(w, h), labs, u, size=230),
              calc=dict(form='side', area=A, known=known), read=f'The area is {A} square {u}. One side is {known} {u}. Find the missing side.',
              mistakes=f'{A - known}: subtracted. {A * known}: multiplied.', say=f'{known} × ? = {A}.',
              stuck=f'Count in {known}s to {A}.', ell=f'Say: "{known} times {ans} equals {A}."', tier2='Make the area with tiles in rows of the known side.',
              steps=[(f'{known} × ? = {A}.', f'{known} × ? = {A}'), ('Use the times table (or divide).', f'{A} ÷ {known} = {ans}'),
                     (f'The missing side is {ans} {u}.', f'{ans} {u}')], min_h=26)


def area_split(g, lv, rng, title=''):
    if sup(lv):
        W, H = rng.randint(4, 6), rng.randint(3, 4)
        cw, ch = rng.randint(1, W - 2), rng.randint(1, H - 2)
        cells = {(x, y) for x in range(W) for y in range(H) if not (x >= W - cw and y < ch)}
        p2 = {(x, y) for x, y in cells if x >= W - cw}
        A = len(cells)
        a1, a2 = (W - cw) * H, cw * (H - ch)
        return mk('area_split', g, lv, 'Area = ? square units', dig(A), P.area_grid(cells, fill2=P.FILL2, part2=p2),
                  calc=dict(pts=[(0, 0), (W - cw, 0), (W - cw, ch), (W, ch), (W, H), (0, H)]),
                  read='The shape is split into 2 rectangles. Find the area of each part. Add.',
                  mistakes=f'{a1} or {a2}: found only one part.', say='Find the squares in the blue part and the orange part. Add.',
                  stuck=f'Blue: {H} rows of {W - cw}. Orange: {H - ch} rows of {cw}.', ell=f'Say: "{a1} plus {a2} equals {A}."',
                  tier2='Build the 2 rectangles with 2 colors of tiles; push them together.',
                  steps=[('Blue part.', f'{H} × {W - cw} = {a1}'), ('Orange part.', f'{H - ch} × {cw} = {a2}'), ('Add the parts.', f'{a1} + {a2} = {A}'),
                         (f'The area is {A} square units.', str(A))], min_h=30)
    u = rng.choice(['cm', 'm'])
    if rng.random() < .35:                      # a × (b + c) = a × b + a × c
        a, b, c = rng.randint(3, 8), rng.randint(3, 6), rng.randint(2, 4)
        pts = _rect_pts(b + c, a)
        def ex(Pp, sc):
            x = Pp[0][0] + b * sc
            return (f'<line x1="{x:.1f}" y1="{Pp[0][1]:.1f}" x2="{x:.1f}" y2="{Pp[3][1]:.1f}" stroke="{D.RED}" stroke-width="3" stroke-dasharray="7 5"/>'
                    + D.T(Pp[0][0] + b * sc / 2, (Pp[0][1] + Pp[3][1]) / 2 + 10, 'A', 28, bold=True, fill=D.BLUE)
                    + D.T(x + c * sc / 2, (Pp[0][1] + Pp[3][1]) / 2 + 10, 'B', 28, bold=True, fill=D.BLUE)
                    + D.T(Pp[0][0] + b * sc / 2, Pp[0][1] - 12, f'{b} {u}', 24, bold=True)
                    + D.T(x + c * sc / 2, Pp[0][1] - 12, f'{c} {u}', 24, bold=True))
        pic = P.poly_lab(pts, [None, None, None, a], u, size=240, extra=ex)
        A = a * (b + c)
        return mk('area_split', g, lv, f'Area = ? square {u}', dig(A), pic, calc=dict(pts=pts),
                  read=f'The rectangle is split into A and B. Find the area of each part. Add. The area is {a} × {b + c}.',
                  mistakes=f'{a * b} or {a * c}: found only one part. {a + b + c}: added the sides.',
                  say=f'A is {a} × {b}. B is {a} × {c}. Add.', stuck='Find A first. Then B. Then add.',
                  ell=f'Say: "{a * b} plus {a * c} equals {A}."', tier2='Split a tile rectangle into 2 parts with a ruler.',
                  steps=[('Area of A.', f'{a} × {b} = {a * b}'), ('Area of B.', f'{a} × {c} = {a * c}'), ('Add.', f'{a * b} + {a * c} = {A}'),
                         (f'So {a} × {b + c} = {A} square {u}.', str(A))], min_h=28)
    W, H = rng.randint(6, 10), rng.randint(4, 8)
    cw, ch = rng.randint(2, W - 3), rng.randint(1, H - 2)
    pts = [(0, 0), (W - cw, 0), (W - cw, ch), (W, ch), (W, H), (0, H)]
    def ex(Pp, sc):
        x, y0, y1 = Pp[1][0], Pp[2][1], Pp[4][1]
        return (f'<line x1="{x:.1f}" y1="{y0:.1f}" x2="{x:.1f}" y2="{y1:.1f}" stroke="{D.RED}" stroke-width="3" stroke-dasharray="7 5"/>'
                + D.T((Pp[0][0] + x) / 2, (Pp[0][1] + y1) / 2 + 10, 'A', 28, bold=True, fill=D.BLUE)
                + D.T((x + Pp[3][0]) / 2, (y0 + y1) / 2 + 10, 'B', 28, bold=True, fill=D.BLUE))
    labs = [W - cw, None, cw, H - ch, None, H]
    pic = P.poly_lab(pts, labs, u, size=240, extra=ex)
    a1, a2 = (W - cw) * H, cw * (H - ch)
    A = a1 + a2
    return mk('area_split', g, lv, f'Area = ? square {u}', dig(A), pic, calc=dict(pts=pts),
              read='The L shape is split into rectangles A and B. Find the area of each. Add.',
              mistakes=f'{a1} or {a2}: found only one part. {W * H}: used the whole rectangle around it.',
              say='Area of A + area of B.', stuck=f'A is {W - cw} by {H}. B is {cw} by {H - ch}.',
              ell=f'Say: "A is {a1}. B is {a2}. The area is {A}."', tier2='Cut an L shape from grid paper into 2 rectangles.',
              steps=[('Area of A.', f'{W - cw} × {H} = {a1}'), ('Area of B.', f'{cw} × {H - ch} = {a2}'), ('Add.', f'{a1} + {a2} = {A}'),
                     (f'The area is {A} square {u}.', str(A))], min_h=30)


def _equal_sizes(rng, R, C):
    tot = R * C
    ns = [n for n in (2, 3, 4, 6) if tot % n == 0 and tot // n >= 2]
    n = rng.choice(ns)
    return [tot // n] * n


def area_parts(g, lv, rng, title=''):
    if sup(lv):
        n = rng.choice([2, 3, 4])
        R = rng.choice([1, 2])
        part = P.parts_of(R, n, None, columns=True)
        pic = P.partition(R, n, part, shade=rng.randrange(n), cell=52 if R == 1 else 44)
        return mk('area_parts', g, lv, 'The shaded part is ? of the area.', {'type': 'fraction', 'value': f'1/{n}'}, pic, calc=dict(),
                  read=f'The rectangle is cut into {n} equal parts. What fraction of the area is shaded?',
                  mistakes=f'1/{n - 1}: counted only the parts not shaded. {n}/1: wrote the parts upside down.',
                  say='Count the equal parts. 1 part is shaded.', stuck='Count all the parts: that is the bottom number.',
                  ell=f'Say: "1 out of {n} equal parts. 1/{n}."', tier2='Fold a paper strip into equal parts; shade 1.',
                  steps=[('Count the equal parts.', str(n)), ('1 part is shaded.', '1'), (f'The shaded part is 1/{n} of the area.', f'1/{n}')], min_h=22)
    while True:
        R, C = rng.choice([(3, 4), (2, 6), (4, 4), (3, 6), (2, 4), (4, 3), (2, 5)])
        sizes = _equal_sizes(rng, R, C)
        if len(sizes) >= 2: break
    n = len(sizes)
    if rng.random() < .5:
        part = P.parts_of(R, C, sizes)
        pic = P.partition(R, C, part, shade=rng.randrange(n), cell=36)
        return mk('area_parts', g, lv, 'The shaded part is ? of the area.', {'type': 'fraction', 'value': f'1/{n}'}, pic, calc=dict(),
                  read='Count the squares in each part. The parts are equal. What fraction of the area is the shaded part?',
                  mistakes=f'{sizes[0]}/{R * C}: wrote the squares, not the parts (it is equal, but write 1/{n}). 1/{sizes[0]}: used the squares in a part.',
                  say='Equal parts have the same number of squares, even with different shapes.',
                  stuck=f'Count the squares in each part: {sizes[0]} each. How many parts?', ell=f'Say: "{n} equal parts. Each part is 1/{n}."',
                  tier2='Cut the parts out of grid paper and lay them on top of each other.',
                  steps=[('Count the squares in each part.', f'{sizes[0]} each'), (f'There are {n} equal parts.', str(n)),
                         (f'The shaded part is 1/{n} of the area.', f'1/{n}')], min_h=26)
    tot = R * C
    while True:
        cut = sorted(rng.sample(range(1, tot), n - 1))
        un = [b - a for a, b in zip([0] + cut, cut + [tot])]
        if min(un) >= 1 and len(set(un)) > 1: break
    pics = [(True, P.partition(R, C, P.parts_of(R, C, sizes), cell=30)), (False, P.partition(R, C, P.parts_of(R, C, un), cell=30))]
    rng.shuffle(pics)
    r = [e for e, _ in pics].index(True)
    return mk('area_parts', g, lv, 'Circle the shape cut into equal parts.', {'type': 'circle', 'options': [p for _, p in pics], 'right': r},
              calc=dict(), mistakes=f'The other shape: it has {n} parts, but they are not equal ({", ".join(map(str, un))} squares).',
              say='Count the squares in each part. Equal parts have the same number.', stuck='Write the number of squares in each part.',
              ell='Say: "equal" and "not equal".', tier2='Color each part a different color; count each color.',
              steps=[('Count the squares in each part.', ''), ('Equal parts have the same number of squares.', f'{sizes[0]} each'), ('Circle that shape.', '')],
              min_h=26)


# ================================================================ PERIMETER
def _side_lens(pts):
    return [round(abs(pts[(i + 1) % len(pts)][0] - pts[i][0]) + abs(pts[(i + 1) % len(pts)][1] - pts[i][1])) for i in range(len(pts))]


def _rectil(rng, small):
    """corners of an L shape (6 sides), a 2-step shape or a shape with a notch (8 sides), in whole units."""
    if small:
        W, H = rng.randint(5, 8), rng.randint(4, 6)
        cw, ch = rng.randint(2, W - 2), rng.randint(2, H - 2)
        return [(0, 0), (W - cw, 0), (W - cw, ch), (W, ch), (W, H), (0, H)]
    kind = rng.choice(['L', 'L', 'step', 'notch'])
    if kind == 'L':
        W, H = rng.randint(6, 12), rng.randint(4, 9)
        cw, ch = rng.randint(2, W - 3), rng.randint(2, H - 2)
        pts = [(0, 0), (W - cw, 0), (W - cw, ch), (W, ch), (W, H), (0, H)]
        return pts if rng.random() < .5 else [(W - x, y) for x, y in pts][::-1]
    if kind == 'step':
        W, H = rng.randint(8, 12), rng.randint(7, 10)
        a, b = rng.randint(2, 4), rng.randint(2, 4)
        h1 = rng.randint(2, H - 5)
        h2 = rng.randint(h1 + 2, H - 2)
        return [(0, 0), (a, 0), (a, h1), (a + b, h1), (a + b, h2), (W, h2), (W, H), (0, H)]
    W, H = rng.randint(10, 13), rng.randint(5, 8)
    x1 = rng.randint(2, 3); nw = rng.randint(4, W - x1 - 3); d = rng.randint(2, H - 2)
    return [(0, 0), (x1, 0), (x1, d), (x1 + nw, d), (x1 + nw, 0), (W, 0), (W, H), (0, H)]


def perim_rect(g, lv, rng, title=''):
    if sup(lv) or rng.random() < .55:
        it = base.make('perim_calc', g, lv, rng, title)
        return it
    u = rng.choice(['cm', 'cm', 'm'])
    L, w = rng.randint(6, 15), rng.randint(2, 7)
    Pm = 2 * (L + w)
    pic = P.poly_lab(_rect_pts(L, w), [L, None, None, '?'], u, size=230)
    return mk('perim_rect', g, lv, f'Perimeter = {Pm} {u}. Width = ?', dig(w, u), pic, calc=dict(P=Pm, L=L),
              read=f'The perimeter of the rectangle is {Pm} {u}. The length is {L} {u}. Find the width.',
              mistakes=f'{Pm - L}: took away only 1 length. {Pm - 2 * L}: forgot to halve for the 2 widths.',
              say='2 lengths + 2 widths = the perimeter.', stuck=f'Take away 2 lengths: {Pm} − {2 * L}. Then halve.',
              ell=f'Say: "The width is {w} {u}."', tier2='Use string the length of the perimeter; make the rectangle.',
              steps=[('2 lengths.', f'{L} + {L} = {2 * L}'), ('Take them away.', f'{Pm} − {2 * L} = {Pm - 2 * L}'), ('Halve for 1 width.', f'{Pm - 2 * L} ÷ 2 = {w}'),
                     (f'The width is {w} {u}.', f'{w} {u}')], min_h=26)


def perim_rectil(g, lv, rng, title=''):
    pts = _rectil(rng, sup(lv))
    u = 'cm' if sup(lv) or rng.random() < .6 else 'm'
    sides = _side_lens(pts)
    Pm = sum(sides)
    pic = P.poly_lab(pts, sides, u, size=240 if len(pts) == 6 else 260, fs=26, bare=True)
    return mk('perim_rectil', g, lv, 'Perimeter = ?', dig(Pm, u), pic, calc=dict(pts=pts),
              read=f'Find the perimeter of the shape. Add all {len(pts)} sides.',
              mistakes=f'{Pm - min(sides)}: missed a side. {Pm - sides[0]}: started and stopped before the last side.',
              say=f'The shape has {len(pts)} sides. Add every side once.', stuck='Start at a corner. Check off each side as you add it.',
              ell='Point to each side and say its length.', tier2='Trace the shape with a finger; count the sides first.',
              steps=[(f'Count the sides: {len(pts)}.', str(len(pts))), ('Add every side.', ' + '.join(map(str, sides))), (f'The perimeter is {Pm} {u}.', f'{Pm} {u}')],
              min_h=30)


def perim_missing(g, lv, rng, title=''):
    pts = _rectil(rng, sup(lv))
    u = 'cm' if sup(lv) or rng.random() < .6 else 'm'
    sides = _side_lens(pts)
    n = len(pts)
    if sup(lv):          # a whole side: part + part (the longest side in each direction)
        hor = [i for i in range(n) if pts[i][1] == pts[(i + 1) % n][1]]
        ver = [i for i in range(n) if i not in hor]
        miss = rng.choice([max(hor, key=lambda i: sides[i]), max(ver, key=lambda i: sides[i])])
    else:
        miss = rng.randrange(n)
    labs = [s if i != miss else '?' for i, s in enumerate(sides)]
    ans = sides[miss]
    horiz = pts[miss][1] == pts[(miss + 1) % n][1]
    pic = P.poly_lab(pts, labs, u, size=240 if n == 6 else 260, fs=26, bare=True)
    return mk('perim_missing', g, lv, 'Find the missing side.', dig(ans, u), pic, calc=dict(pts=pts, miss=miss),
              read='Find the length of the side with the question mark.',
              mistakes='Added when the side is a part, or subtracted when the side is the whole.',
              say=('The sides across the top' if horiz else 'The sides up the side') + ' make the same total as the side opposite.',
              stuck='Look at the sides that go the same way. Which side is the whole? Which are the parts?',
              ell='Say: "whole", "part", "part".', tier2='Use a bar model: the whole on top, the 2 parts under it.',
              steps=[('Find the sides that go the same way.', 'across' if horiz else 'up and down'), ('Whole = part + part.', ''),
                     (f'The missing side is {ans} {u}.', f'{ans} {u}')], min_h=30)


def perim_rectil_calc(g, lv, rng, title=''):
    u = 'cm' if sup(lv) or rng.random() < .6 else 'm'
    if sup(lv):
        L, w = rng.randint(3, 8), rng.randint(2, 5)
        if L == w: L += 1
        pts = _rect_pts(L, w)
        labs = [L, None, None, w]
    else:
        pts = _rectil(rng, False)
        sides = _side_lens(pts)
        n = len(pts)
        hor = [i for i in range(n) if pts[i][1] == pts[(i + 1) % n][1]]
        ver = [i for i in range(n) if i not in hor]
        drop = {rng.choice(hor), rng.choice(ver)}
        labs = [s if i not in drop else None for i, s in enumerate(sides)]
    sides = _side_lens(pts)
    Pm = sum(sides)
    pic = P.poly_lab(pts, labs, u, size=230 if len(pts) == 4 else 260, fs=26, bare=True)
    return mk('perim_rectil_calc', g, lv, 'Perimeter = ?', dig(Pm, u), pic, calc=dict(pts=pts),
              read='Find the perimeter. First find the sides with no number.',
              mistakes=f'{sum(l for l in labs if l)}: added only the labeled sides.', say='Find the missing sides first. Then add every side.',
              stuck='Opposite sides of a rectangle are equal. In an L shape, part + part = whole.', ell='Point to each side: "This side is ___."',
              tier2='Write the length on every side before you add.',
              steps=[('Find the sides with no number.', ', '.join(f'{s}' for s, l in zip(sides, labs) if l is None)), ('Add every side.', ' + '.join(map(str, sides))),
                     (f'The perimeter is {Pm} {u}.', f'{Pm} {u}')], min_h=28 if len(pts) == 4 else 30)


POLY = {3: 'triangle', 4: 'square', 5: 'pentagon', 6: 'hexagon', 8: 'octagon'}


def perim_regular(g, lv, rng, title=''):
    if sup(lv):
        n = rng.choice([3, 4, 5]); s = rng.randint(2, 6)
        pic = P.regular(n, [s] * n)
        return mk('perim_regular', g, lv, 'Perimeter = ?', dig(n * s, 'cm'), pic, calc=dict(form='P', side=s),
                  read=f'The regular {POLY[n]} has {n} sides of {s} cm. Find the perimeter.', mistakes=f'{s}: wrote 1 side. {n + s}: added {n} and {s}.',
                  say=f'{n} sides of {s} cm: {n} × {s}.', stuck=f'Count in {s}s: ' + ', '.join(str(s * i) for i in range(1, n + 1)) + '.',
                  ell=f'Say: "{n} times {s} equals {n * s}."', tier2=f'Make the shape with {n} equal straws.',
                  steps=[(f'{n} equal sides.', str(n)), (f'{n} × {s}.', f'{n} × {s} = {n * s}'), (f'The perimeter is {n * s} cm.', f'{n * s} cm')], min_h=28)
    n = rng.choice([3, 5, 6, 8, 4, 5, 6])
    s = rng.randint(3, 12 if n <= 4 else 9)
    u = rng.choice(['cm', 'cm', 'm', 'in'])
    un = {'in': 'inches'}.get(u, u)
    if rng.random() < .6:
        pic = P.regular(n, [s], u)
        return mk('perim_regular', g, lv, f'A regular {POLY[n]}. Perimeter = ?', dig(n * s, un), pic, calc=dict(form='P', side=s),
                  read=f'This is a regular {POLY[n]}. Each side is {s} {un}. Find the perimeter.',
                  mistakes=f'{s}: wrote 1 side. {(n - 1) * s}: missed a side.', say=f'Regular: all {n} sides are equal. {n} × {s}.',
                  stuck=f'Count the sides: {n}. Then {n} × {s}.', ell=f'Say: "{n} times {s} equals {n * s}."', tier2='Mark each equal side with a tick mark as you count.',
                  steps=[(f'A {POLY[n]} has {n} equal sides.', str(n)), (f'{n} × {s}.', f'{n} × {s} = {n * s}'), (f'The perimeter is {n * s} {un}.', f'{n * s} {un}')],
                  min_h=28)
    Pm = n * s
    pic = P.regular(n, ['?'], u)
    return mk('perim_regular', g, lv, f'Regular {POLY[n]}: perimeter {Pm} {u}. 1 side = ?', dig(s, un), pic, calc=dict(form='side', P=Pm),
              read=f'A regular {POLY[n]} has a perimeter of {Pm} {un}. Find the length of 1 side.',
              mistakes=f'{Pm - n}: subtracted. {Pm * n}: multiplied.', say=f'{n} equal sides make {Pm}. {Pm} ÷ {n}.',
              stuck=f'{n} × ? = {Pm}. Use the {n} times table.', ell=f'Say: "{Pm} divided by {n} equals {s}."', tier2=f'Share {Pm} counters into {n} equal groups.',
              steps=[(f'Count the sides: {n}.', str(n)), (f'{Pm} ÷ {n}.', f'{Pm} ÷ {n} = {s}'), (f'1 side is {s} {un}.', f'{s} {un}')], min_h=28)


def _tri(rng, lo, hi):
    while True:
        a, b = rng.randint(lo, hi), rng.randint(lo, hi)
        c = rng.randint(max(abs(a - b) + 2, lo), a + b - 2)
        cosA = (a * a + b * b - c * c) / (2 * a * b)
        if -.6 < cosA < .75: break
    s = math.sqrt(1 - cosA * cosA)
    return [(0, 0), (a, 0), (b * cosA, -b * s)]


def _poly_shape(rng):
    k = rng.choice(['tri', 'house', 'trap'])
    if k == 'tri': return _tri(rng, 5, 12)
    if k == 'house':
        hw, r, s = rng.choice([(3, 4, 5), (4, 3, 5), (6, 8, 10), (8, 6, 10), (4, 3, 5)])
        h = rng.randint(4, 9)
        return [(0, 0), (hw, -r), (2 * hw, 0), (2 * hw, h), (0, h)]
    off, hg, sl = rng.choice([(3, 4, 5), (4, 3, 5), (6, 8, 10)])
    top = rng.randint(3, 8)
    return [(off, 0), (off + top, 0), (2 * off + top, hg), (0, hg)]


def _glen(pts):
    return [round(math.hypot(pts[(i + 1) % len(pts)][0] - pts[i][0], pts[(i + 1) % len(pts)][1] - pts[i][1])) for i in range(len(pts))]


def perim_poly(g, lv, rng, title=''):
    pts = _tri(rng, 3, 8) if sup(lv) else _poly_shape(rng)
    sides = _glen(pts)
    Pm = sum(sides)
    u = 'cm' if sup(lv) or rng.random() < .7 else 'm'
    if sup(lv) or rng.random() < .55:
        pic = P.poly_lab(pts, sides, u, size=230, fs=26)
        return mk('perim_poly', g, lv, 'Perimeter = ?', dig(Pm, u), pic, calc=dict(form='P', pts=pts),
                  read=f'Find the perimeter of the shape. Add all {len(pts)} sides.', mistakes=f'{Pm - min(sides)}: missed a side.',
                  say='Start at a corner. Add every side once.', stuck='Check off each side as you add it.', ell='Point to each side and say its length.',
                  tier2='Trace the shape with a finger; add on a number line.',
                  steps=[(f'The shape has {len(pts)} sides.', str(len(pts))), ('Add them.', f'{" + ".join(map(str, sides))} = {Pm}'), (f'The perimeter is {Pm} {u}.', f'{Pm} {u}')],
                  min_h=28)
    miss = rng.randrange(len(pts))
    labs = [s if i != miss else '?' for i, s in enumerate(sides)]
    known = sum(s for i, s in enumerate(sides) if i != miss)
    return mk('perim_poly', g, lv, f'Perimeter = {Pm} {u}. ? = ?', dig(sides[miss], u), P.poly_lab(pts, labs, u, size=230, fs=26),
              calc=dict(form='miss', pts=pts, miss=miss, P=Pm), read=f'The perimeter is {Pm} {u}. Find the missing side.',
              mistakes=f'{known}: added the sides you know. {Pm + known}: added the perimeter too.',
              say='Add the sides you know. Take that from the perimeter.', stuck=f'Add the known sides: {known}. Then {Pm} − {known}.',
              ell=f'Say: "{Pm} minus {known} equals {sides[miss]}."', tier2='Use a bar model: the perimeter is the whole.',
              steps=[('Add the sides you know.', f'{" + ".join(str(l) for l in labs if l != "?")} = {known}'), ('Take it from the perimeter.', f'{Pm} − {known} = {sides[miss]}'),
                     (f'The missing side is {sides[miss]} {u}.', f'{sides[miss]} {u}')], min_h=28)


# ================================================================ TIME
def analog_digital(g, lv, rng, title=''):
    if sup(lv):
        h, m = rng.randint(1, 12), rng.choice([5, 10, 20, 25, 35, 40, 50, 55])
        pic = D.clock(h, m, key=False)
        return mk('analog_digital', g, lv, 'Write the digital time.', dig(tstr(h, m)), pic, calc=dict(form='clock'),
                  mistakes=f'{h}:{m // 5:02d}: wrote the number the minute hand points to.' + (f' {tstr(h % 12 + 1, m)}: read the next hour.' if m > 30 else ''),
                  say='The short blue hand shows the hour. Count the long red hand in 5s.', stuck='Count round in 5s from 12 to the minute hand.',
                  ell=f'Say: "It is {tstr(h, m)}."', tier2='Use a geared clock; set the time and write it.',
                  steps=[('Read the hour hand.', str(h)), ('Count the minutes in 5s.', f'{m} minutes'), (f'It is {tstr(h, m)}.', tstr(h, m))], min_h=45)
    if rng.random() < .55:
        when = rng.choice(['morning', 'evening'])
        h = rng.randint(6, 11) if when == 'morning' else rng.randint(5, 10)
        m = rng.choice([x for x in range(1, 60) if x % 5]) if rng.random() < .5 else rng.choice([5, 10, 20, 25, 35, 40, 50, 55])
        ap = 'a.m.' if when == 'morning' else 'p.m.'
        return mk('analog_digital', g, lv, f'It is {when}. Write the time.', dig(tstr(h, m), ap), D.clock(h, m, key=False), calc=dict(form='clock'),
                  read=f'It is {when}. Write the digital time.',
                  mistakes=(f'{tstr(h % 12 + 1, m)}: read the next hour. ' if m > 30 else '') + f'{h}:{m // 5:02d}: wrote the number under the minute hand.',
                  say=f'Hour first, then the minutes. {when.capitalize()} is {ap}', stuck='Count in 5s to the number before the minute hand, then count on in 1s.',
                  ell=f'Say: "It is {tstr(h, m)} {ap}"', tier2='Set a geared clock to the minute.',
                  steps=[('Read the hour hand.', str(h)), ('Count the minutes.', f'{m} minutes'), (f'It is {tstr(h, m)} {ap}', f'{tstr(h, m)} {ap}')], min_h=45)
    kind = rng.choice(['past', 'to', 'to'])
    mins = rng.choice([5, 10, 15, 20, 25]) if kind == 'to' else rng.choice([5, 10, 15, 20, 25])
    hr = rng.randint(1, 12)
    word = {15: 'quarter'}.get(mins, f'{mins} minutes')
    words = f'{word} {kind} {hr}'
    ans = tstr(hr, mins) if kind == 'past' else tstr((hr - 2) % 12 + 1, 60 - mins)
    return mk('analog_digital', g, lv, f'Write {words} as a digital time.', dig(ans), calc=dict(form='words', kind=kind, mins=mins, hr=hr),
              read=f'Write {words} as a digital time.',
              mistakes=(f'{tstr(hr, 60 - mins)}: kept the hour; "to {hr}" is still in the hour before. {tstr(hr, mins)}: read "to" as "past".' if kind == 'to'
                        else f'{tstr(hr, 60 - mins)}: read "past" as "to".'),
              say=('"To" means minutes before the hour: the hour is one less.' if kind == 'to' else '"Past" means minutes after the hour.'),
              stuck=f'60 − {mins} = {60 - mins} minutes.' if kind == 'to' else f'{hr} o\'clock and {mins} minutes.',
              ell=f'Say: "{words} is {ans}."', tier2='Show the time on a geared clock, then read the minutes in 5s.',
              steps=([(f'{mins} minutes to {hr}: it is still the hour before.', str((hr - 2) % 12 + 1)), ('Find the minutes.', f'60 − {mins} = {60 - mins}'), (f'It is {ans}.', ans)]
                     if kind == 'to' else [(f'The hour is {hr}.', str(hr)), (f'{mins} minutes past.', f'{mins:02d}'), (f'It is {ans}.', ans)]), focus=False)


def _ap(h24, m): return f'{(h24 % 12) or 12}:{m:02d} {"a.m." if h24 < 12 else "p.m."}'


def to24(g, lv, rng, title=''):
    if sup(lv):
        h, m = rng.randint(1, 11), rng.choice([0, 0, 30, 15, 45])
        ans = f'{h + 12}:{m:02d}'
        lo = min(max(1, h - 2), 7)
        return mk('to24', g, lv, f'{h}:{m:02d} p.m. = ? on the 24-hour clock', dig(ans), P.pm_strip(lo, lo + 4), calc=dict(h=h, m=m, ap='p.m.'),
                  read=f'Write {h}:{m:02d} p.m. on the 24-hour clock.', mistakes=f'{h}:{m:02d}: did not add 12 for p.m.',
                  say='p.m. hours: add 12.', stuck=f'Find {h} on the top row. Read the number under it.', ell=f'Say: "{h} p.m. is {h + 12} hundred."',
                  tier2='Use a 24-hour clock face with the 13 to 24 ring.',
                  steps=[('It is p.m.: add 12 to the hour.', f'{h} + 12 = {h + 12}'), ('The minutes stay the same.', f'{m:02d}'), (f'It is {ans}.', ans)], min_h=20)
    h24 = rng.choice(list(range(13, 24)) * 2 + list(range(1, 12)) + [0, 12])
    m = rng.choice([5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55])
    t12 = _ap(h24, m)
    ans = f'{h24:02d}:{m:02d}'
    return mk('to24', g, lv, f'Write {t12} on the 24-hour clock.', dig(ans), calc=dict(h=(h24 % 12) or 12, m=m, ap=t12.split()[1]),
              mistakes=(f'{(h24 % 12) or 12}:{m:02d}: did not add 12.' if h24 > 12 else f'{h24 + 12}:{m:02d}: added 12 to an a.m. time.' if 0 < h24 < 12
                        else ('24:' if h24 == 0 else '0:') + f'{m:02d}: midnight hour is 00, noon hour is 12.'),
              say='a.m.: keep the hour (2 digits). p.m.: add 12. 12 a.m. is 00.', stuck='Is it a.m. or p.m.? Then use the rule.',
              ell=f'Say: "{t12} is {ans}."', tier2='Use a 24-hour time line of a school day.',
              steps=[('a.m. or p.m.?', t12.split()[1]), ('Change the hour.', f'{(h24 % 12) or 12} → {h24:02d}'), (f'It is {ans}.', ans)], focus=False)


def from24(g, lv, rng, title=''):
    if sup(lv):
        H, m = rng.randint(13, 23), rng.choice([0, 0, 30, 15, 45])
        ans = tstr(H - 12, m)
        lo = min(max(1, H - 14), 7)
        return mk('from24', g, lv, f'{H}:{m:02d} = ? p.m.', dig(ans, 'p.m.'), P.pm_strip(lo, lo + 4), calc=dict(H=H, m=m, form='box'),
                  read=f'Write {H}:{m:02d} as a 12-hour time.', mistakes=f'{H - 10}:{m:02d}: took away 10, not 12.',
                  say='Hours 13 to 23: take away 12.', stuck=f'Find {H} on the bottom row. Read the number above it.', ell=f'Say: "{H} hundred is {H - 12} p.m."',
                  tier2='Use a 24-hour clock face with the 13 to 24 ring.',
                  steps=[('The hour is 13 or more: take away 12.', f'{H} − 12 = {H - 12}'), ('The minutes stay the same.', f'{m:02d}'), (f'It is {ans} p.m.', f'{ans} p.m.')],
                  min_h=20)
    H = rng.choice(list(range(13, 24)) * 2 + list(range(1, 12)) + [0, 12])
    m = rng.choice([5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55])
    right = _ap(H, m)
    flip = right.replace('a.m.', 'X').replace('p.m.', 'a.m.').replace('X', 'p.m.')
    w2 = f'{H - 10}:{m:02d} p.m.' if H >= 13 else f'{(H % 12 or 12) % 12 + 1}:{m:02d} {right.split()[1]}'
    ans = choice3(rng, right, [flip, w2], lambda k: f'{(H % 12 + 2 + k) % 12 + 1}:{m:02d} {right.split()[1]}')
    return mk('from24', g, lv, f'{H:02d}:{m:02d} is the same as …', ans, calc=dict(H=H, m=m, form='choice'),
              read=f'Which 12-hour time is the same as {H:02d}:{m:02d}?',
              mistakes=f'{flip}: mixed up a.m. and p.m. {w2}: ' + ('took away 10, not 12.' if H >= 13 else 'read the hour wrong.'),
              say='Before 12:00 is a.m. 12:00 and after is p.m. Hours 13 to 23: take away 12.', stuck='Is the hour less than 12? Then it is a.m.',
              ell=f'Say: "{H:02d}:{m:02d} is {right}."', tier2='Use a 24-hour time line of a day.',
              steps=[('Morning or afternoon?', right.split()[1]), ('Change the hour.', f'{H:02d} → {(H % 12) or 12}'), ('Circle it.', right)], focus=False)


def hms(g, lv, rng, title=''):
    if sup(lv):
        f = rng.choice(['m2s', 'h2m'])
        k = rng.randint(2, 3)
        big_u, small_u, lab = ('minutes', 'seconds', ('1 min', '60 sec')) if f == 'm2s' else ('hours', 'minutes', ('1 hour', '60 min'))
        return mk('hms', g, lv, f'{k} {big_u} = ? {small_u}', dig(k * 60, small_u), D.unit_bars(k, *lab), calc=dict(f=f, k=k),
                  read=f'How many {small_u} are in {k} {big_u}?', mistakes=f'{k * 100}: used 100, not 60.', say=f'1 {big_u[:-1]} = 60 {small_u}. Count in 60s.',
                  stuck='Count the bars: 60, 120, 180.', ell=f'Say: "{k} {big_u} is {k * 60} {small_u}."', tier2='Watch a timer for 1 minute; count 60 seconds.',
                  steps=[(f'1 {big_u[:-1]} = 60 {small_u}.', '60'), (f'{k} × 60.', f'{k} × 60 = {k * 60}'), (f'{k * 60} {small_u}.', f'{k * 60} {small_u}')], min_h=22)
    f = rng.choice(['m2s', 's2m', 'h2m', 'd2h', 'mix', 'cmp'])
    if f == 'cmp':
        k = rng.randint(2, 6); s = k * 60 + rng.choice([-40, -30, -20, 20, 30, 40])
        texts = [f'{k} minutes', f'{s} seconds']; rng.shuffle(texts)
        want = rng.choice(['longer', 'shorter'])
        v = [base._secs(t) for t in texts]
        r = v.index(max(v) if want == 'longer' else min(v))
        return mk('hms', g, lv, f'Circle the {want} time.', circle([big(t) for t in texts], r), calc=dict(f='cmp', want=want, texts=texts),
                  mistakes='Compared the numbers, not the times: minutes are longer than seconds.', say='Change minutes to seconds: × 60.',
                  stuck=f'{k} minutes = {k} × 60 = {k * 60} seconds.', ell='Say: "60 seconds in 1 minute."', tier2='Use a units of time ladder.',
                  steps=[('Change to seconds.', f'{k} × 60 = {k * 60}'), ('Compare.', f'{k * 60} and {s}'), (f'Circle the {want}.', texts[r])])
    if f == 'm2s': k = rng.randint(2, 9); p, ans, u, c = f'{k} minutes = ? seconds', 60 * k, 'seconds', dict(f=f, k=k)
    elif f == 's2m': k = rng.randint(2, 8); p, ans, u, c = f'{60 * k} seconds = ? minutes', k, 'minutes', dict(f=f, k=60 * k)
    elif f == 'h2m': k = rng.randint(2, 5); p, ans, u, c = f'{k} hours = ? minutes', 60 * k, 'minutes', dict(f=f, k=k)
    elif f == 'd2h': k = rng.randint(2, 4); p, ans, u, c = f'{k} days = ? hours', 24 * k, 'hours', dict(f=f, k=k)
    else:
        k, s = rng.randint(1, 3), rng.randint(1, 11) * 5
        p, ans, u, c = f'{k} minute{"s" if k > 1 else ""} and {s} seconds = ? seconds', 60 * k + s, 'seconds', dict(f=f, k=k, s=s)
    fact = '1 day = 24 hours.' if f == 'd2h' else ('1 hour = 60 minutes.' if f == 'h2m' else '1 minute = 60 seconds.')
    op = '÷' if f == 's2m' else '×'
    return mk('hms', g, lv, p, dig(ans, u), calc=c, read=p.replace('?', 'how many').replace(' = ', ' equals '),
              mistakes=f'{c["k"] * 100 if f != "s2m" else c["k"] // 100}: used 100, not {24 if f == "d2h" else 60}.', say=fact,
              stuck=('Bigger unit to smaller: multiply.' if op == '×' else 'Smaller unit to bigger: divide by 60.'), ell=f'Say: "{fact}"',
              tier2='Use a units of time ladder (seconds, minutes, hours, days).',
              steps=[(fact, '60' if f != 'd2h' else '24'), ('Multiply or divide.', p.replace('?', str(ans))), (f'{ans:,} {u}.', f'{ans:,} {u}')], focus=False)


MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


def ymd3(g, lv, rng, title=''):
    if sup(lv): return base.make('ymd', g, lv, rng, title)
    f = rng.choice(['w2d', 'd2w', 'y2m', 'm2y', 'wd', 'month'])
    if f == 'month':
        mo = rng.choice([1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
        ans = calendar.monthrange(2027, mo)[1]
        return mk('ymd3', g, lv, f'How many days are in {MONTHS[mo - 1]}?', dig(ans, 'days'), calc=dict(f=f, mo=mo),
                  mistakes=f'{61 - ans}: mixed up the 30-day and 31-day months. 28: thought every month is 4 weeks.',
                  say='30 days: April, June, September, November. February: 28 (29 in a leap year). The rest: 31.',
                  stuck='Use the knuckles: a knuckle month has 31 days.', ell=f'Say: "{MONTHS[mo - 1]} has {ans} days."', tier2='Look at a calendar for this year.',
                  steps=[(f'Find {MONTHS[mo - 1]}.', MONTHS[mo - 1]), ('30 or 31 days?', str(ans)), (f'{ans} days.', f'{ans} days')], focus=False)
    if f == 'w2d': k = rng.randint(2, 8); p, ans, u, c, fact = f'{k} weeks = ? days', 7 * k, 'days', dict(f=f, k=k), '1 week = 7 days.'
    elif f == 'd2w': k = rng.randint(2, 8); p, ans, u, c, fact = f'{7 * k} days = ? weeks', k, 'weeks', dict(f=f, k=7 * k), '1 week = 7 days.'
    elif f == 'y2m': k = rng.randint(2, 5); p, ans, u, c, fact = f'{k} years = ? months', 12 * k, 'months', dict(f=f, k=k), '1 year = 12 months.'
    elif f == 'm2y': k = rng.randint(2, 5); p, ans, u, c, fact = f'{12 * k} months = ? years', k, 'years', dict(f=f, k=12 * k), '1 year = 12 months.'
    else:
        k, d = rng.randint(1, 4), rng.randint(1, 6)
        p, ans, u, c, fact = f'{k} week{"s" if k > 1 else ""} and {d} days = ? days', 7 * k + d, 'days', dict(f=f, k=k, d=d), '1 week = 7 days.'
    return mk('ymd3', g, lv, p, dig(ans, u), calc=c, read=p.replace('?', 'how many').replace(' = ', ' equals '),
              mistakes='Used 10 for a week or a year, or multiplied when you should divide.', say=fact,
              stuck='Bigger unit to smaller: multiply. Smaller unit to bigger: divide.', ell=f'Say: "{fact}"', tier2='Use a calendar to count.',
              steps=[(fact, fact.split('= ')[1].split()[0]), ('Multiply or divide.', p.replace('?', str(ans))), (f'{ans} {u}.', f'{ans} {u}')], focus=False)


# ================================================================ LENGTH
def km_m(g, lv, rng, title=''):
    if sup(lv):
        k = rng.randint(2, 4)
        return mk('km_m', g, lv, f'{k} km = ? m', dig(k * 1000, 'm'), D.unit_bars(k, '1 km', '1,000 m'), calc=dict(f='k2m', k=k),
                  read=f'{k} kilometers equals how many meters?', mistakes=f'{k * 100}: used 100 m in 1 km.', say='1 km = 1,000 m. Count in 1,000s.',
                  stuck='Count the bars: 1,000, 2,000 …', ell=f'Say: "{k} kilometers is {k:,} thousand meters."', tier2='Walk 100 m on the field, 10 times is 1 km.',
                  steps=[('1 km = 1,000 m.', '1,000'), (f'Count {k} thousands.', ', '.join(f'{1000 * i:,}' for i in range(1, k + 1))), (f'{k} km = {k * 1000:,} m.', f'{k * 1000:,} m')],
                  min_h=22)
    f = rng.choice(['k2m', 'm2k', 'mix', 'back'])
    if f == 'k2m': k = rng.randint(2, 9); p, ans, u, c = f'{k} km = ? m', k * 1000, 'm', dict(f=f, k=k)
    elif f == 'm2k': k = rng.randint(2, 9); p, ans, u, c = f'{k * 1000:,} m = ? km', k, 'km', dict(f=f, m=k * 1000)
    elif f == 'mix':
        k, r = rng.randint(1, 8), rng.choice([rng.randint(1, 19) * 50, rng.randint(1, 9) * 10])
        p, ans, u, c = f'{k} km {r} m = ? m', k * 1000 + r, 'm', dict(f=f, k=k, r=r)
    else:
        k, r = rng.randint(1, 8), rng.choice([rng.randint(1, 19) * 50, rng.randint(1, 9) * 10])
        p, ans, u, c = f'{k * 1000 + r:,} m = {k} km and ? m', r, 'm', dict(f=f, tot=k * 1000 + r)
    rd = re.sub(r'\bm\b', 'meters', re.sub(r'\bkm\b', 'kilometers', p)).replace(' = ', ' equals ').replace('?', 'how many')
    return mk('km_m', g, lv, p, dig(ans, u), calc=c, read=rd,
              mistakes='Used 100 m in 1 km, or put the digits in the wrong place (4 km 70 m is 4,070 m, not 470 m).',
              say='1 km = 1,000 m.', stuck='Write the thousands for the km, then the meters in the hundreds, tens and ones.',
              ell='Say: "1 kilometer is 1,000 meters."', tier2='Use a place value chart: thousands are the km.',
              steps=[('1 km = 1,000 m.', '1,000'), ('Change the km.', p.replace('?', f'{ans:,}')), (f'{ans:,} {u}.', f'{ans:,} {u}')], focus=False)


THINGS_U = [('a football field', 'm'), ('a trip from Doha to Al Khor', 'km'), ('a pencil', 'cm'), ('a classroom', 'm'),
            ('a bus trip to the beach', 'km'), ('a book', 'cm'), ('a swimming pool', 'm')]


def km_measure(g, lv, rng, title=''):
    if sup(lv):
        k, r = rng.randint(1, 2), rng.randint(2, 8) * 100
        parts = [(1000, '1 km')] * k + [(r, f'{r} m')]
        return mk('km_measure', g, lv, 'How far is it in meters?', dig(k * 1000 + r, 'm'), D.bars(parts, '? m'), calc=dict(f='tot', k=k, r=r),
                  read=f'The road is {k} km and {r} m long. How far is it in meters?', mistakes=f'{k + r}: added km and m without changing km to m.',
                  say='1 km = 1,000 m. Add the meters.', stuck=f'{k} km = {k * 1000:,} m. Then add {r} m.', ell=f'Say: "{k * 1000 + r:,} meters."',
                  tier2='Use a place value chart: 1 km in the thousands.',
                  steps=[(f'{k} km = {k * 1000:,} m.', f'{k * 1000:,}'), (f'Add {r} m.', f'{k * 1000:,} + {r} = {k * 1000 + r:,}'), (f'{k * 1000 + r:,} m.', f'{k * 1000 + r:,} m')],
                  min_h=24)
    f = rng.choice(['to1k', 'cmp', 'add', 'unit'])
    if f == 'to1k':
        x = rng.randint(1, 19) * 50
        return mk('km_measure', g, lv, f'A walk is {x} m. How many more m make 1 km?', dig(1000 - x, 'm'), calc=dict(f=f, x=x),
                  mistakes=f'{100 - x % 100 if x % 100 else 100}: counted on to the next hundred only. {1000 + x:,}: added.',
                  say='1 km = 1,000 m. Count on to 1,000.', stuck=f'Count on from {x} to the next hundred, then to 1,000.', ell=f'Say: "{x} and {1000 - x} make 1,000."',
                  tier2='Use a 0 to 1,000 m number line.', steps=[('1 km = 1,000 m.', '1,000'), (f'1,000 − {x}.', f'1,000 − {x} = {1000 - x}'), (f'{1000 - x} m more.', f'{1000 - x} m')],
                  focus=False)
    if f == 'cmp':
        k = rng.randint(2, 6); a = rng.choice([50, 60, 70, 80])
        texts = [f'{k} km {a * 10} m', f'{k * 1000 + a:,} m']; rng.shuffle(texts)
        want = rng.choice(['longer', 'shorter'])
        v = [_km_m(t) for t in texts]
        r = v.index(max(v) if want == 'longer' else min(v))
        return mk('km_measure', g, lv, f'Circle the {want} distance.', circle([big(t) for t in texts], r), calc=dict(f=f, want=want, texts=texts),
                  mistakes=f'Read {a * 10} m and {a} m as the same, or did not change km to m.', say='Change both to meters. Then compare.',
                  stuck=f'{k} km {a * 10} m = {k * 1000 + a * 10:,} m.', ell='Say: "longer, shorter".', tier2='Write both in a place value chart.',
                  steps=[('Change to meters.', f'{k * 1000 + a * 10:,} m and {k * 1000 + a:,} m'), ('Compare.', ''), (f'Circle the {want}.', texts[r])])
    if f == 'add':
        a, b = rng.randint(1, 3), rng.randint(1, 3)
        x, y = rng.randint(1, 9) * 100, rng.randint(1, 9) * 100
        p = f'{a} km {x} m + {b} km {y} m = ? m'
        tot = (a + b) * 1000 + x + y
        return mk('km_measure', g, lv, p, dig(tot, 'm'), calc=dict(f=f, a=a, x=x, b=b, y=y),
                  read=f'{a} kilometers {x} meters plus {b} kilometers {y} meters. How many meters in total?',
                  mistakes=f'{a + b} km {x + y} m written as {a + b}{x + y}: did not exchange 1,000 m for 1 km.' if x + y >= 1000 else f'{a + b + x + y}: added without changing km to m.',
                  say='Change both to meters. Then add.', stuck=f'{a * 1000 + x:,} + {b * 1000 + y:,}.', ell=f'Say: "{tot:,} meters."', tier2='Use a bar model for the 2 parts.',
                  steps=[('Change to meters.', f'{a * 1000 + x:,} m and {b * 1000 + y:,} m'), ('Add.', f'{a * 1000 + x:,} + {b * 1000 + y:,} = {tot:,}'), (f'{tot:,} m.', f'{tot:,} m')],
                  focus=False)
    thing, u = rng.choice(THINGS_U)
    opts = ['cm', 'm', 'km']
    return mk('km_measure', g, lv, f'Best unit for the length of {thing}?', circle([big(o) for o in opts], opts.index(u)), calc=dict(f=f, thing=thing),
              mistakes='Chose a unit far too big or too small.', say='cm for small things, m for rooms and fields, km for long trips.',
              stuck='Is it longer than you can walk in a minute? Then km.', ell='Say: "centimeters, meters, kilometers".', tier2='Sort picture cards by cm, m and km.',
              steps=[('Think about how long it is.', ''), ('Choose cm, m or km.', u), ('Circle it.', u)])


def _km_m(t):
    t = plain(t).replace(',', '')
    k = re.search(r'(\d+) km', t); m = re.search(r'(\d+) m\b', t)
    return (int(k.group(1)) * 1000 if k else 0) + (int(m.group(1)) if m else 0)


def inch_frac(g, lv, rng, title=''):
    kind = rng.choice(['pencil', 'crayon', 'marker', 'key', 'straw'])
    if sup(lv):
        n, sub = 6, 2
        L = Fraction(rng.randint(1, 4) * 2 + 1, 2)
        st = 0
    else:
        n, sub = 6, 4
        while True:
            L = Fraction(rng.randint(5, 20), 4)
            if L.denominator > 1: break
        st = rng.choice([0, 0, 1]) if L <= 4 else 0
    pic = P.inch_ruler(n, float(L), kind, start=st, sub=sub)
    unit = 'half' if sup(lv) else 'quarter'
    ans = frac_txt(L)
    pr = f'How long is the {kind}?' if st == 0 else f'The {kind} starts at 1. How long is it?'
    return mk('inch_frac', g, lv, pr + ' (inches)', {'type': 'fraction', 'value': ans}, pic, calc=dict(sub=sub),
              read=f'{pr} Measure to the nearest {unit} inch.',
              mistakes=(f'{frac_txt(L + st)}: read the end mark but the {kind} starts at 1. ' if st else '')
              + ('Counted the small marks as whole inches, or used quarters for halves.'),
              say=f'Each inch is cut into {sub} equal parts. Count the whole inches, then the {unit}s.',
              stuck=f'Put a finger on the last whole inch. Count the {unit} marks to the end.', ell=f'Say: "It is {ans} inches long."',
              tier2='Fold a paper inch strip in halves, then quarters; measure real objects.',
              steps=[('Find the start and the end.', f'{st} to {frac_txt(L + st)}'), ('Count the whole inches, then the part.', ans), (f'It is {ans} inches long.', ans)],
              min_h=26 if sup(lv) else 30)


# ================================================================ MASS AND LIQUID VOLUME
EST = [('a big bottle of water', ['1 L', '10 L', '10 mL'], '1 L'), ('a melon', ['2 kg', '2 g', '20 kg'], '2 kg'),
       ('a school bag', ['3 kg', '3 g', '30 kg'], '3 kg'), ('a cup of tea', ['200 mL', '2 L', '20 L'], '200 mL'),
       ('an apple', ['150 g', '15 kg', '1 g'], '150 g'), ('a bucket of water', ['10 L', '10 mL', '100 L'], '10 L'),
       ('a pencil', ['5 g', '5 kg', '50 kg'], '5 g'), ('a spoon of medicine', ['5 mL', '5 L', '50 L'], '5 mL')]
EST_RIGHT = {'a big bottle of water': 1000, 'a melon': 2000, 'a school bag': 3000, 'a cup of tea': 200, 'an apple': 150,
             'a bucket of water': 10000, 'a pencil': 5, 'a spoon of medicine': 5}   # g or mL, from the lesson


def _gml(t):
    v, u = re.match(r'(\d+) (\w+)', plain(t)).groups()
    return int(v) * {'g': 1, 'kg': 1000, 'mL': 1, 'L': 1000}[u]


def mass_vol(g, lv, rng, title=''):
    if sup(lv): return base.make(rng.choice(['scale_g', 'jug_ml']), g, lv, rng, title)
    f = rng.choice(['scale_g', 'jug_ml', 'est', 'prob', 'prob'])
    if f in ('scale_g', 'jug_ml'): return base.make(f, g, lv, rng, title)
    if f == 'est':
        thing, opts, right = rng.choice(EST)
        o = list(opts); rng.shuffle(o)
        return mk('mass_est', g, lv, f'{thing.capitalize()}: about how much?', circle([big(x) for x in o], o.index(right)), calc=dict(thing=thing),
                  read=f'Circle the best estimate for {thing}.', mistakes='Chose a unit that is far too big or too small.',
                  say='1 kg is a bag of sugar. 1 g is a paper clip. 1 L is a big bottle. 1 mL is a few drops.',
                  stuck='Think of something you know: is it heavier or lighter, more or less?', ell='Say: "about ___".',
                  tier2='Hold 1 kg and 1 g; pour 1 L and 1 mL.', steps=[('Think of a thing you know.', ''), ('Compare.', ''), ('Circle the best estimate.', right)])
    k = rng.choice(['sub', 'mul', 'div'])
    if k == 'sub':
        a = rng.randint(5, 9) * 100; b = rng.randint(1, a // 100 - 1) * 100 + rng.choice([0, 50])
        p = f'A pitcher has {a} mL of juice. {rng.choice(NAMES)} pours out {b} mL. How much is left?'
        ans, u, c = a - b, 'mL', dict(op='-', a=a, b=b)
        st = [('Take away.', f'{a} − {b} = {a - b}'), (f'{a - b} mL is left.', f'{a - b} mL')]
    elif k == 'mul':
        n, e = rng.randint(3, 5), rng.randint(2, 5)
        p = f'{n} bags of rice. Each bag is {e} kg. How many kg in all?'
        ans, u, c = n * e, 'kg', dict(op='*', a=n, b=e)
        st = [('Equal groups: multiply.', f'{n} × {e} = {n * e}'), (f'{n * e} kg in all.', f'{n * e} kg')]
    else:
        n, e = rng.randint(2, 5), rng.randint(2, 6)
        p = f'Share {n * e} L of water into {n} buckets. How many L in each?'
        ans, u, c = e, 'L', dict(op='/', a=n * e, b=n)
        st = [('Share equally: divide.', f'{n * e} ÷ {n} = {e}'), (f'{e} L in each bucket.', f'{e} L')]
    return mk('mass_prob', g, lv, p, dig(ans, u), calc=c, mistakes='Chose the wrong operation (added instead of taking away, or multiplied instead of sharing).',
              say='Draw a bar model. Is it a part, equal groups or sharing?', stuck='Act it out with cubes or cups.', ell=f'Say: "{ans} {u}."',
              tier2='Use real pitchers and bags with the same numbers.', steps=st, focus=False)


# ================================================================ MONEY (riyals and dirhams, QR 1 = 100 dh)
def _coins_for(d, use=(50, 25, 10, 5, 1)):
    out = []
    for c in use:
        while d >= c: out.append(c); d -= c
    return out


def money_write(g, lv, rng, title=''):
    if sup(lv):
        q, t = rng.randint(1, 4), rng.randint(1, 4)
        ten = rng.random() < .6
        coins = [10] * t if ten else [1] * t
        tot = q * 100 + (10 * t if ten else t)
        right = money_txt(tot)
        wrong = money_txt(q * 100 + (t if ten else 10 * t))
        opts = [right, wrong]; rng.shuffle(opts)
        return mk('money_write', g, lv, 'How much money?', {'type': 'choice', 'options': opts, 'right': opts.index(right)}, D.money([1] * q, coins), calc=dict(),
                  mistakes=f'{wrong}: mixed up 10 dh coins and 1 dh coins.', say='Notes make the riyals. Coins make the dirhams.',
                  stuck='Count the notes: QR 1, QR 2 … Then count the coins.', ell=f'Say: "{q} riyals and {tot % 100} dirhams."', tier2='Use play notes and coins.',
                  steps=[('Count the riyal notes.', f'QR {q}'), ('Count the dirham coins.', f'{tot % 100} dh'), ('Write the amount.', right)], min_h=26)
    notes = sorted(rng.sample([10, 5, 1, 1, 5, 10], rng.randint(2, 3)), reverse=True)
    while True:
        coins = sorted((rng.choice([50, 25, 10, 5, 1]) for _ in range(rng.randint(2, 4))), reverse=True)
        if sum(coins) < 100: break
    q, d = sum(notes), sum(coins)
    right = money_txt(q * 100 + d)
    ans = choice3(rng, right, [money_txt(len(notes) * 100 + d), money_txt(q * 100 + d - coins[-1]) if len(coins) > 1 else money_txt((q + 1) * 100 + d)],
                  lambda k: money_txt((q + 1 + k) * 100 + d))
    return mk('money_write', g, lv, 'How much money?', ans, D.money(notes, coins), calc=dict(),
              mistakes='Counted the notes, not their value, or missed a coin.', say='Count the notes (QR 10, QR 5, QR 1), then the coins.',
              stuck='Start with the biggest note. Then start again with the biggest coin.', ell=f'Say: "{q} riyals and {d} dirhams."',
              tier2='Sort play money into notes and coins first.', steps=[('Count the notes.', f'QR {q}'), ('Count the coins.', f'{d} dh'), ('Write the amount.', right)],
              min_h=28)


def money_dec(g, lv, rng, title=''):
    if sup(lv):
        q = rng.randint(1, 4); d = rng.randint(1, 9) * 10
        pic = D.money([1] * q, _coins_for(d, (50, 10)))
        ans = f'{q}.{d:02d}'
        return mk('money_dec', g, lv, f'QR {q} and {d} dh = QR ?', dig(ans, prefix='QR'), pic, calc=dict(q=q, d=d),
                  read=f'Write QR {q} and {d} dirhams as a decimal.', mistakes=f'{q}.{d // 10}: wrote only 1 digit for the dirhams (it is right, but write 2).',
                  say='Riyals before the point. Dirhams after the point, always 2 digits.', stuck=f'QR {q} . {d} dh', ell=f'Say: "{q} point {d // 10} {d % 10} riyals."',
                  tier2='Use a riyals and dirhams place value chart with a point.',
                  steps=[('Riyals before the point.', str(q)), ('Dirhams after the point (2 digits).', f'{d:02d}'), (f'QR {ans}.', f'QR {ans}')], min_h=26)
    f = rng.choice(['words', 'words', 'pic', 'dh'])
    if f == 'pic':
        notes = sorted(rng.sample([10, 5, 1, 1, 5], rng.randint(1, 3)), reverse=True)
        while True:
            coins = sorted((rng.choice([50, 25, 10, 5, 1]) for _ in range(rng.randint(2, 4))), reverse=True)
            if sum(coins) < 100: break
        q, d = sum(notes), sum(coins)
        ans = f'{q}.{d:02d}'
        return mk('money_dec', g, lv, 'How much money? QR ?', dig(ans, prefix='QR'), D.money(notes, coins), calc=dict(form='pic'),
                  read='Count the money. Write the amount as a decimal.', mistakes=f'{q}.{d}' + (': wrote 1 digit for under 10 dh.' if d < 10 else ': check the coins again.'),
                  say='Notes are riyals, coins are dirhams. 2 digits after the point.', stuck='Count the notes. Then count the coins.',
                  ell=f'Say: "QR {ans}."', tier2='Use play notes and coins.', steps=[('Count the notes.', f'QR {q}'), ('Count the coins.', f'{d} dh'), (f'QR {ans}.', f'QR {ans}')],
                  min_h=28)
    if f == 'dh':
        d = rng.randint(1, 99)
        return mk('money_dec', g, lv, f'{d} dh = QR ?', dig(f'0.{d:02d}', prefix='QR'), calc=dict(q=0, d=d),
                  read=f'Write {d} dirhams in riyals, as a decimal.', mistakes=f'{d}: wrote the dirhams as riyals.',
                  say=f'{d} dh is less than QR 1: 0 riyals and {d} hundredths.', stuck='0 before the point. The dirhams after it, 2 digits.',
                  ell=f'Say: "{d} dirhams is QR 0.{d:02d}."', tier2='Use a 100 square: 1 square is 1 dh.',
                  steps=[('0 riyals.', '0'), ('The dirhams after the point.', f'{d:02d}'), (f'QR 0.{d:02d}.', f'QR 0.{d:02d}')], focus=False)
    q = rng.randint(1, 15); d = rng.choice([rng.randint(1, 9), rng.randint(1, 9) * 10, rng.randint(11, 99)])
    return mk('money_dec', g, lv, f'Write QR {q} and {d} dh as a decimal.', dig(f'{q}.{d:02d}', prefix='QR'), calc=dict(q=q, d=d),
              mistakes=(f'{q}.{d}: 1 digit after the point; {d} dh needs a 0 first (0{d}).' if d < 10 else f'{q}{d}: forgot the point.'),
              say='Dirhams always fill 2 places after the point.', stuck=f'{d} dh = {d:02d}.', ell=f'Say: "QR {q}.{d:02d}."', tier2='Use a place value chart: ones . tenths hundredths.',
              steps=[('Riyals before the point.', str(q)), ('Dirhams after the point (2 digits).', f'{d:02d}'), (f'QR {q}.{d:02d}.', f'QR {q}.{d:02d}')], focus=False)


def money_cmp(g, lv, rng, title=''):
    if sup(lv):
        a, b = rng.sample(range(1, 9), 2)
        x, y = rng.randint(1, 9) * 10, rng.randint(1, 9) * 10
        vals = [a * 100 + x, b * 100 + y]
        want = rng.choice(['greater', 'smaller'])
    else:
        q = rng.randint(2, 9); d = rng.randint(1, 9)
        trap = [q * 100 + d, q * 100 + 10 * d, (q + rng.choice([-1, 1])) * 100 + rng.randint(1, 9) * 10 + rng.choice([0, 5])]
        if rng.random() < .4: trap[2] = q * 100 + 10 * d + rng.choice([-5, 5, 15])
        vals = trap
        want = rng.choice(['greatest', 'smallest'])
    texts = [money_txt(v) for v in vals]
    if rng.random() < .3 and not sup(lv): texts[2] = f'{vals[2]} dh'
    o = list(range(len(texts))); rng.shuffle(o)
    texts = [texts[i] for i in o]; vals = [vals[i] for i in o]
    r = vals.index(max(vals) if want in ('greater', 'greatest') else min(vals))
    pic = P.money_chart(vals) if sup(lv) else ''
    return mk('money_cmp', g, lv, f'Circle the {want} amount.', {'type': 'choice', 'options': texts, 'right': r}, pic, calc=dict(want=want), min_h=24,
              mistakes='Compared the dirhams first, or read 8 dh as 80 dh.', say='Compare the riyals first. Same riyals? Then compare the dirhams.',
              stuck='Change each amount to dirhams: QR 1 = 100 dh.', ell='Say: "more riyals, more money".', tier2='Line up the amounts in a riyals and dirhams chart.',
              steps=[('Compare the riyals.', ''), ('Same riyals? Compare the dirhams.', ''), (f'Circle the {want}.', texts[r])], focus=False)


def _round_r(dh): return (dh + 50) // 100


def money_est(g, lv, rng, title=''):
    if sup(lv):
        q = rng.randint(2, 9); d = rng.choice([10, 20, 30, 40, 60, 70, 80, 90])
        ans = q + (1 if d >= 50 else 0)
        return mk('money_est', g, lv, f'Round QR {q} and {d} dh to the nearest riyal.', dig(ans, prefix='QR'), P.money_line(q, d), calc=dict(f='round', v=q * 100 + d),
                  read=f'Round QR {q} and {d} dirhams to the nearest riyal. Look at the arrow.', mistakes=f'QR {q + 1 if ans == q else q}: rounded the wrong way.',
                  say='Is the arrow before halfway or after halfway?', stuck=f'Before 50 dh: QR {q}. 50 dh or more: QR {q + 1}.', ell=f'Say: "It is nearer QR {ans}."',
                  tier2=f'Walk a floor number line from QR {q} to QR {q + 1}.',
                  steps=[('Find halfway: 50 dh.', '50 dh'), (f'{d} dh is {"after" if d >= 50 else "before"} halfway.', ''), (f'It rounds to QR {ans}.', f'QR {ans}')], min_h=20)
    if rng.random() < .5:
        q = rng.randint(1, 15); d = rng.randint(1, 19) * 5
        v = q * 100 + d
        ans = _round_r(v)
        return mk('money_est', g, lv, f'Round QR {q} and {d} dh to the nearest riyal.', dig(ans, prefix='QR'), calc=dict(f='round', v=v),
                  mistakes=(f'QR {q}: 50 dh is halfway, and halfway rounds up.' if d == 50 else f'QR {q + 1 if ans == q else q}: rounded the wrong way.'),
                  say='Less than 50 dh: round down. 50 dh or more: round up.', stuck=f'Draw a line from QR {q} to QR {q + 1}. Mark halfway.',
                  ell=f'Say: "QR {q} and {d} dh is about QR {ans}."', tier2='Use a money number line with halfway marked.',
                  steps=[('Look at the dirhams.', f'{d} dh'), ('50 or more rounds up.', 'up' if d >= 50 else 'down'), (f'QR {ans}.', f'QR {ans}')], focus=False)
    a, x = rng.randint(1, 8), rng.choice([5, 10, 15, 20, 80, 85, 90, 95])
    b, y = rng.randint(1, 8), rng.choice([10, 20, 30, 60, 70, 75, 90])
    ans = _round_r(a * 100 + x) + _round_r(b * 100 + y)
    A, B = f'QR {a} and {x} dh', f'QR {b} and {y} dh'
    return mk('money_est', g, lv, 'Round each price. Estimate the total.', dig(ans, prefix='QR'), D.tags([A, B], '+'), calc=dict(f='sum', v=[a * 100 + x, b * 100 + y]),
              read=f'Round each price to the nearest riyal. Estimate the total of {A} and {B}.',
              mistakes='Rounded a price the wrong way, or found the exact total.', say='Round each price first. Then add the riyals.',
              stuck=f'{A} is about QR {_round_r(a * 100 + x)}. {B} is about QR {_round_r(b * 100 + y)}.', ell=f'Say: "about QR {ans}".',
              tier2='Use a money number line for each price.',
              steps=[('Round the first price.', f'QR {_round_r(a * 100 + x)}'), ('Round the second price.', f'QR {_round_r(b * 100 + y)}'),
                     ('Add.', f'about QR {ans}')], min_h=24)


def money_calc(g, lv, rng, title=''):
    return base.make(rng.choice(['add_money', 'sub_money', 'add_money', 'sub_money', 'change'] if not sup(lv) else ['add_money', 'sub_money']), g, lv, rng, title)


ITEMS = ['juice', 'book', 'pen', 'cap', 'ball', 'notebook', 'sandwich', 'toy car']


def money_prob(g, lv, rng, title=''):
    n = rng.choice(NAMES)
    if sup(lv):
        if rng.random() < .5:
            i1, i2 = rng.sample(ITEMS[:5], 2)
            a, b = rng.randint(2, 6), rng.randint(2, 5)
            return mk('money_prob', g, lv, f'A {i1} is QR {a}. A {i2} is QR {b}. Total?', dig(a + b, prefix='QR'), D.tags([f'QR {a}', f'QR {b}'], '+'),
                      calc=dict(f='tot', v=[a * 100, b * 100]), read=f'A {i1} costs QR {a}. A {i2} costs QR {b}. How much in all?',
                      mistakes=f'QR {abs(a - b)}: took away.', say='In all: add.', stuck=f'Start at {max(a, b)}. Count on {min(a, b)}.',
                      ell=f'Say: "{a} plus {b} equals {a + b} riyals."', tier2='Use play notes.',
                      steps=[('In all: add.', f'{a} + {b}'), ('Add.', f'{a} + {b} = {a + b}'), (f'QR {a + b}.', f'QR {a + b}')], min_h=24)
        item = rng.choice(['pen', 'book', 'juice', 'toy car', 'ball'])
        p_ = rng.randint(2, 8)
        return mk('money_prob', g, lv, f'Pay QR 10. The {item} is QR {p_}. Change?', dig(10 - p_, prefix='QR'), D.shop(item, f'QR {p_}', paid_notes=[10]),
                  calc=dict(f='change', paid=1000, v=[p_ * 100]), read=f'The {item} costs QR {p_}. You pay QR 10. How much change?',
                  mistakes=f'QR {p_}: wrote the price. QR {10 + p_}: added.', say=f'Count on from {p_} to 10.', stuck=f'10 − {p_} = ?',
                  ell=f'Say: "The change is {10 - p_} riyals."', tier2='Role-play a shop with play notes.',
                  steps=[('Change: take away.', f'10 − {p_}'), ('Count on.', f'{p_} + {10 - p_} = 10'), (f'QR {10 - p_}.', f'QR {10 - p_}')], min_h=30)
    f = rng.choice(['tot', 'change', 'each', 'diff'])
    if f == 'tot':
        i1, i2 = rng.sample(ITEMS, 2)
        a, b = rng.randint(1, 6) * 100 + rng.choice([25, 50, 75, 40, 60, 80]), rng.randint(1, 6) * 100 + rng.choice([25, 50, 75, 30, 45, 90])
        v, p = a + b, f'A {i1} is {money_txt(a)}. A {i2} is {money_txt(b)}. Total?'
        wr = [money_txt((a // 100 + b // 100) * 100 + (a % 100 + b % 100) % 100), money_txt(v + 100)]
        c = dict(f=f, v=[a, b])
    elif f == 'change':
        paid = rng.choice([10, 20])
        a = rng.randint(2, paid - 3) * 100 + rng.choice([15, 25, 40, 55, 65, 80, 95])
        v, p = paid * 100 - a, f'{n} pays QR {paid} for {money_txt(a)}. Change?'
        wr = [money_txt((paid - a // 100) * 100 + a % 100), money_txt((paid - a // 100) * 100 + 100 - a % 100)]
        c = dict(f=f, paid=paid * 100, v=[a])
    elif f == 'each':
        k = rng.randint(2, 4)
        a = rng.randint(1, 4) * 100 + rng.choice([20, 25, 50, 75, 40, 60])
        it = rng.choice(['Pencils', 'Caps', 'Juices', 'Books'])
        v, p = k * a, f'{it} cost {money_txt(a)} each. Cost of {k}?'
        wr = [money_txt(k * (a // 100) * 100 + a % 100), money_txt(k * (a // 100) * 100 + (k * (a % 100)) % 100)]
        c = dict(f=f, k=k, v=[a])
    else:
        a = rng.randint(1, 6) * 100 + rng.choice([20, 45, 70, 80]); b = a + rng.randint(2, 8) * 100 + rng.choice([-15, 25, 30, -35])
        v, p = b - a, f'Difference between {money_txt(a)} and {money_txt(b)}?'
        wr = [money_txt(v + 100), money_txt(b + a)]
        c = dict(f=f, v=[a, b])
    right = money_txt(v)
    ans = choice3(rng, right, wr, lambda k: money_txt(v + (k + 2) * 100))
    return mk('money_prob', g, lv, p, ans, calc=c,
              mistakes='Did not exchange 100 dh for QR 1, or chose the wrong operation.', say='Draw a bar model: total, change, equal items or difference?',
              stuck='Work in dirhams: QR 1 = 100 dh. Then change back.', ell=f'Say: "{right}."', tier2='Act it out with play notes and coins.',
              steps=[('Choose the operation.', {'tot': '+', 'change': '−', 'each': '×', 'diff': '−'}[f]), ('Riyals, then dirhams; exchange 100 dh.', ''), ('The answer.', right)],
              focus=False)


GEN = {'area_count': area_count, 'area_halves': area_halves, 'area_make': area_make, 'area_cmp': area_cmp, 'area_mult': area_mult,
       'area_split': area_split, 'area_parts': area_parts, 'perim_rect': perim_rect, 'perim_rectil': perim_rectil,
       'perim_missing': perim_missing, 'perim_rectil_calc': perim_rectil_calc, 'perim_regular': perim_regular, 'perim_poly': perim_poly,
       'analog_digital': analog_digital, 'to24': to24, 'from24': from24, 'hms': hms, 'ymd3': ymd3, 'km_m': km_m, 'km_measure': km_measure,
       'inch_frac': inch_frac, 'mass_vol': mass_vol, 'money_write': money_write, 'money_dec': money_dec, 'money_cmp': money_cmp,
       'money_est': money_est, 'money_calc': money_calc, 'money_prob': money_prob}


def make(skill, grade, level, rng, title=''):
    if skill in GEN:
        it = GEN[skill](grade, level, rng, title)
    else:
        it = base.make(skill, grade, level, rng, title)
    it['grade'] = grade
    return it


# ================================================================ long-term review of Grade 3 content (G4 and G5 papers)
REVIEW = {'length': 'G3', 'mass': 'G3', 'capacity': 'G3', 'time': 'G3', 'money': 'G3', 'area': 'G3', 'perimeter': 'G3'}
DOMAIN_NAME = {'length': 'Length', 'mass': 'Mass', 'capacity': 'Capacity', 'time': 'Time', 'money': 'Money', 'area': 'Area',
               'perimeter': 'Perimeter'}


def _rv_mass(g, lv, rng):
    if sup(lv): return base.make('scale_g', g, lv, rng)
    a, b = rng.randint(2, 9) * 100, rng.randint(1, 9) * 50
    op = rng.choice(['+', '-'])
    if op == '-' and b >= a: a, b = b + 100, a
    p = f'{a} g {"+" if op == "+" else "−"} {b} g = ? g'
    return mk('mass_prob', g, lv, p, dig(a + b if op == '+' else a - b, 'g'), calc=dict(op=op, a=a, b=b), read=p.replace('?', 'how many').replace('=', 'equals'),
              mistakes='Added when it says take away, or a slip with the hundreds.', say='Same units: add or subtract the numbers.',
              stuck='Add or subtract the hundreds, then the tens.', ell='Say: "grams".', tier2='Use base 10 blocks for the grams.',
              steps=[('Same unit: g.', 'g'), ('Work it out.', p.replace('?', str(a + b if op == '+' else a - b))), ('Write the unit.', 'g')], focus=False)


def _rv_cap(g, lv, rng):
    if sup(lv):
        a, b = rng.randint(1, 4) * 100, rng.randint(1, 4) * 100
        return mk('mass_prob', g, lv, f'{a} mL + {b} mL = ? mL', dig(a + b, 'mL'), D.bars([(a, f'{a} mL'), (b, f'{b} mL')], '?'), calc=dict(op='+', a=a, b=b),
                  read=f'{a} milliliters plus {b} milliliters equals how many milliliters?', mistakes='A slip adding the hundreds.',
                  say='Add the two parts.', stuck=f'{a // 100} hundreds + {b // 100} hundreds.', ell='Say: "milliliters".', tier2='Pour two cups into one pitcher.',
                  steps=[('Add the parts.', f'{a} + {b} = {a + b}'), (f'{a + b} mL.', f'{a + b} mL')], min_h=22)
    n, e = rng.randint(2, 5), rng.randint(2, 6)
    if rng.random() < .5:
        p = f'{n} bottles of {e} L. How many L in all?'
        return mk('mass_prob', g, lv, p, dig(n * e, 'L'), calc=dict(op='*', a=n, b=e), mistakes=f'{n + e}: added.', say='Equal groups: multiply.',
                  stuck=f'Count in {e}s.', ell='Say: "liters".', tier2='Use cups for liters.', steps=[('Multiply.', f'{n} × {e} = {n * e}'), (f'{n * e} L.', f'{n * e} L')], focus=False)
    p = f'Share {n * e} L into {n} pitchers. L in each?'
    return mk('mass_prob', g, lv, p, dig(e, 'L'), calc=dict(op='/', a=n * e, b=n), mistakes=f'{n * e - n}: subtracted.', say='Share equally: divide.',
              stuck=f'{n} × ? = {n * e}.', ell='Say: "liters in each".', tier2='Share counters into groups.', steps=[('Divide.', f'{n * e} ÷ {n} = {e}'), (f'{e} L.', f'{e} L')], focus=False)


REV3 = {'length': ['km_m', 'km_m', 'km_measure'], 'time': ['to24', 'from24', 'hms'], 'money': ['money_dec', 'conv_money', 'money_est'],
        'area': ['area_mult'], 'perimeter': ['perim_regular', 'perim_rect']}


def review(domain, grade, level, rng):
    """a quick question on Grade 3 measurement content (asked on Grade 4 and Grade 5 papers; any grade works)."""
    g = 'G3'
    if domain == 'mass': it = _rv_mass(g, level, rng)
    elif domain == 'capacity': it = _rv_cap(g, level, rng)
    elif domain in REV3:
        sk = rng.choice(REV3[domain])
        if sk == 'km_measure' and sup(level): sk = 'km_m'
        it = make(sk, g, level, rng)
    else:
        raise NotImplementedError(f'{domain} G3')
    it['grade'] = g
    return it


# ================================================================ solve: work the answer out again
def _cells(svg_s, cls):
    return len(re.findall(rf'class="{cls}"', svg_s))


def _area_pic(svg_s):
    return Fraction(_cells(svg_s, 'ac')) + Fraction(_cells(svg_s, 'ah'), 2)


def _parts(svg_s):
    cnt, sh = {}, set()
    for c, p in re.findall(r'<rect class="(pc(?: sh)?)" data-p="(\d+)"', svg_s):
        cnt[p] = cnt.get(p, 0) + 1
        if c.endswith('sh'): sh.add(p)
    return cnt, sh


def _shoelace(pts):
    return abs(sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))) / 2


def _dist(a, b):
    return round(((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** .5)


def _fmt(v):
    return f'{int(v):,}'


def _money_choice(opts, dh):
    want = money_txt(dh)
    return [plain(o) for o in opts].index(want)


def solve(it):
    sk, c, a, pic = it['skill'], it['calc'], it['answer'], it.get('picture', '')
    opts = a.get('options', [])
    if sk not in SKILLS: return base.solve(it)
    if sk in ('area_count', 'area_halves') and 'pts' not in c:
        return _fmt(_area_pic(pic))
    if sk == 'area_make':
        if a['type'] == 'circle': return [_area_pic(o) for o in opts].index(c['target'])
        return _fmt(c['target'] - _area_pic(pic))
    if sk == 'area_cmp':
        v = [_area_pic(o) for o in opts]
        return v.index(max(v) if c['want'] == 'greater' else min(v))
    if sk == 'area_mult':
        if c['form'] == 'side': return _fmt(c['area'] // c['known'])
        if c['form'] == 'rows': return _fmt(_area_pic(pic))
        return _fmt(_shoelace(c['pts']))
    if sk == 'area_split':
        return _fmt(_area_pic(pic)) if 'class="ac"' in pic else _fmt(_shoelace(c['pts']))
    if sk == 'area_parts':
        if a['type'] == 'circle':
            eq = [len(set(_parts(o)[0].values())) == 1 for o in opts]
            return eq.index(True)
        cnt, sh = _parts(pic)
        return frac_txt(Fraction(sum(cnt[p] for p in sh), sum(cnt.values())))
    if sk == 'perim_rect': return _fmt((c['P'] - 2 * c['L']) // 2)
    if sk in ('perim_rectil', 'perim_rectil_calc'):
        pts = c['pts']; return _fmt(sum(_dist(pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts))))
    if sk == 'perim_missing':
        pts, i = c['pts'], c['miss']; return _fmt(_dist(pts[i], pts[(i + 1) % len(pts)]))
    if sk == 'perim_regular':
        n = len(re.search(r'class="rp" points="([^"]+)"', pic).group(1).split())
        return _fmt(n * c['side']) if c['form'] == 'P' else _fmt(c['P'] // n)
    if sk == 'perim_poly':
        pts = c['pts']
        s = [_dist(pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts))]
        return _fmt(sum(s)) if c['form'] == 'P' else _fmt(c['P'] - sum(x for i, x in enumerate(s) if i != c['miss']))
    if sk == 'analog_digital':
        if c['form'] == 'clock': return tstr(*base._hands(pic))
        t = c['hr'] * 60 + (c['mins'] if c['kind'] == 'past' else -c['mins'])
        hh, mm = divmod(t % 720, 60)
        return tstr(hh or 12, mm)
    if sk == 'to24':
        H = c['h'] % 12 + (12 if c['ap'] == 'p.m.' else 0)
        return f'{H:02d}:{c["m"]:02d}'
    if sk == 'from24':
        H, m = c['H'], c['m']
        if c['form'] == 'box': return f'{H - 12}:{m:02d}'
        txt = f'{H % 12 if H % 12 else 12}:{m:02d} {"p.m." if H >= 12 else "a.m."}'
        return opts.index(txt)
    if sk == 'hms':
        if c['f'] == 'cmp':
            v = [int(t.split()[0]) * (60 if 'minute' in t else 1) for t in c['texts']]
            return v.index(max(v) if c['want'] == 'longer' else min(v))
        k = c['k']
        return _fmt({'m2s': k * 60, 'h2m': k * 60, 's2m': k // 60, 'd2h': k * 24, 'mix': k * 60 + c.get('s', 0)}[c['f']])
    if sk == 'ymd3':
        if c['f'] == 'month': return _fmt(calendar.monthrange(2026, c['mo'])[1])
        k = c['k']
        return _fmt({'w2d': k * 7, 'd2w': k // 7, 'y2m': k * 12, 'm2y': k // 12, 'wd': k * 7 + c.get('d', 0)}[c['f']])
    if sk == 'km_m':
        f = c['f']
        return _fmt({'k2m': lambda: c['k'] * 1000, 'm2k': lambda: c['m'] // 1000, 'mix': lambda: c['k'] * 1000 + c['r'],
                     'back': lambda: c['tot'] % 1000}[f]())
    if sk == 'km_measure':
        f = c['f']
        if f == 'tot': return _fmt(c['k'] * 1000 + c['r'])
        if f == 'to1k': return _fmt(1000 - c['x'])
        if f == 'add': return _fmt(c['a'] * 1000 + c['x'] + c['b'] * 1000 + c['y'])
        if f == 'cmp':
            v = [_km_m(t) for t in c['texts']]; return v.index(max(v) if c['want'] == 'longer' else min(v))
        best = {'a football field': 'm', 'a trip from Doha to Al Khor': 'km', 'a pencil': 'cm', 'a classroom': 'm',
                'a bus trip to the beach': 'km', 'a book': 'cm', 'a swimming pool': 'm'}[c['thing']]
        return [plain(o) for o in opts].index(best)
    if sk == 'inch_frac':
        L, _ = base._ruler_read(pic)
        return frac_txt(Fraction(round(L * c['sub']), c['sub']))
    if sk == 'mass_est':
        return [_gml(o) for o in opts].index(EST_RIGHT[c['thing']])
    if sk == 'mass_prob':
        x, y = c['a'], c['b']
        return _fmt({'+': x + y, '-': x - y, '*': x * y, '/': x // y}[c['op']])
    if sk == 'money_write':
        return _money_choice(opts, base._coins(pic))
    if sk == 'money_dec':
        if c.get('form') == 'pic':
            t = base._coins(pic); return f'{t // 100}.{t % 100:02d}'
        return f'{c["q"]}.{c["d"]:02d}'
    if sk == 'money_cmp':
        v = [money_dh(o) for o in opts]
        return v.index(max(v) if c['want'] in ('greater', 'greatest') else min(v))
    if sk == 'money_est':
        return _fmt(sum((v + 50) // 100 for v in (c['v'] if c['f'] == 'sum' else [c['v']])))
    if sk == 'money_prob':
        f, v = c['f'], c['v']
        tot = {'tot': lambda: v[0] + v[1], 'change': lambda: c['paid'] - v[0], 'each': lambda: c['k'] * v[0], 'diff': lambda: v[1] - v[0]}[f]()
        if a['type'] == 'digits': return _fmt(tot // 100)
        return _money_choice(opts, tot)
    raise KeyError(sk)
