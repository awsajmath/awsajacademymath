"""Measurement bank, Grade 4 lessons (warmups-all, phase 2): the contract and PER-GRADE MODULES are in bank/__init__.py.

The skills follow the G4 lessons' own pages (lessons/_kit/defs/g4_*.py; WRM Y4 and Y5 blocks; CCSS 4.MD.A.1 to
4.MD.A.3, 3.MD.C and 3.MD.D, with 5.MD.C where a lesson reaches volume): area of rectangles and compound shapes,
estimating area (whole and half squares, curved shapes), perimeter of rectangles, polygons and rectilinear shapes,
converting length, mass, capacity and time, customary units (cups to gallons; inches, feet, yards; ounces and lb),
metric and imperial facts, cubic centimeters, comparing and estimating volume and capacity, timetables and
measurement word problems. Core and Support (Support: smaller numbers, a picture that shows the numbers, fewer words,
2 choices).

Pictures are our own SVG (measure_grade_g4_draw.py, bank/measure_draw.py). Areas, perimeters, volumes and capacities
are worked out again in solve() from the DRAWING (a shape's corners and its scale, the squares on a grid, the cubes of
a solid, the water in a glass); conversions and word problems from item['calc'].
US spelling in everything printed (meters, liters); "lb" is written for pounds (the words check reads "pound" as UK
money). Money is riyals (QR), as bank/measure.py does.

REVIEW: the base domains (length, mass, capacity, time, money) at Grade 4 come here, so a Grade 5 paper's "Before"
card on Grade 4 measurement is a short Grade 4 question (no new domains: other grades' papers are unchanged).
"""
import math
import re
from fractions import Fraction

from . import measure as base
from . import measure_draw as MD
from . import measure_grade_g4_draw as D
from .. import fit as FIT

NAMES = base.NAMES
sup = base.sup


def mk(skill, g, lv, prompt, answer, pic='', calc=None, min_h=None, **kw):
    it = base.mk(skill, g, lv, prompt, answer, pic, calc=calc, min_h=min_h, **kw)
    if pic and not min_h: it['min_h_mm'] = 28
    if pic:                                  # one page: a homework card (58 mm) at most NEED_MAX mm tall, the picture 24 mm or more
        over = FIT.card_need(it, 58, g, True) - NEED_MAX[sup(lv)]
        if over > 0: it['min_h_mm'] = max(20 if it['min_h_mm'] <= 24 else 24, round(it['min_h_mm'] - over, 1))
    return it


NEED_MAX = {False: 72.5, True: 64.5}


def nf(v):
    """a number as printed: 1,250 / 7.5 / 12."""
    v = Fraction(v).limit_denominator(1000) if not isinstance(v, Fraction) else v
    if v.denominator == 1: return f'{int(v):,}'
    s = f'{float(v):.3f}'.rstrip('0').rstrip('.')
    w, d = s.split('.') if '.' in s else (s, '')
    return f'{int(w):,}' + ('.' + d if d else '')


def dg(v, unit=None, prefix=None):
    a = {'type': 'digits', 'value': nf(v)}
    if unit: a['unit'] = unit
    if prefix: a['prefix'] = prefix
    return a


def choice(opts, right):
    return {'type': 'choice', 'options': list(opts), 'right': right}


def circ(opts, right):
    return {'type': 'circle', 'options': list(opts), 'right': right}


def shuf(rng, opts, right_val):
    o = list(opts); rng.shuffle(o)
    return o, o.index(right_val)


# ---------------------------------------------------------------- units
UN = {'mm': ('mm', 'mm', 'millimeters'), 'cm': ('cm', 'cm', 'centimeters'), 'm': ('m', 'm', 'meters'),
      'km': ('km', 'km', 'kilometers'), 'g': ('g', 'g', 'grams'), 'kg': ('kg', 'kg', 'kilograms'),
      'mL': ('mL', 'mL', 'milliliters'), 'L': ('L', 'L', 'liters'),
      'in': ('inch', 'inches', 'inches'), 'ft': ('foot', 'feet', 'feet'), 'yd': ('yard', 'yards', 'yards'),
      'mi': ('mile', 'miles', 'miles'), 'oz': ('oz', 'oz', 'ounces'), 'lb': ('lb', 'lb', 'lb'),
      'c': ('cup', 'cups', 'cups'), 'pt': ('pint', 'pints', 'pints'), 'qt': ('quart', 'quarts', 'quarts'),
      'gal': ('gallon', 'gallons', 'gallons'), 's': ('second', 'seconds', 'seconds'), 'min': ('minute', 'minutes', 'minutes'),
      'h': ('hour', 'hours', 'hours'), 'd': ('day', 'days', 'days'), 'wk': ('week', 'weeks', 'weeks'),
      'mo': ('month', 'months', 'months'), 'yr': ('year', 'years', 'years'), 't': ('t', 't', 'metric tons')}


def un(u, v):
    """the unit as printed after the number v (1 foot, 3 feet; 5 kg)."""
    return UN[u][0] if Fraction(v) == 1 else UN[u][1]


def q(v, u):
    return f'{nf(v)} {un(u, v)}'


def spoken(t):
    """read-aloud text: '= ?' -> 'equals how many', metric symbols in words, '≈' -> 'is about'."""
    t = t.replace('cm²', 'square centimeters').replace('m²', 'square meters').replace('cm³', 'cubic centimeters')
    t = t.replace(' = ? ', ' equals how many ').replace('≈ ? ', 'is about how many ').replace(' = ', ' equals ').replace('≈', 'is about')
    t = t.replace('the ? side', 'the missing side').replace('?', '')
    for k in ('mm', 'cm', 'km', 'mL', 'kg', 'm', 'g', 'L', 'oz'):
        t = re.sub(rf'(?<![\d,.])1 {k}\b', '1 ' + UN[k][2].rstrip('s').replace('ounce', 'ounce'), t)
        t = re.sub(rf'(?<=[\d,]) {k}\b', ' ' + UN[k][2], t)
        t = re.sub(rf'how many {k}\b', 'how many ' + UN[k][2], t)
    return t.strip()


# ---------------------------------------------------------------- conversions (one engine for every unit pair)
def conv(skill, g, lv, rng, big, small, f, form, k=None, r=None, x=None, pic=''):
    """big = f small. form: down (k big = ? small), up (k*f small = ? big), mixed (k big r small = ? small),
    rem (k*f + r small = k big and ? small), xdown (x big = ? small, x a decimal), xup (n small = ? big, a decimal)."""
    F = Fraction(f).limit_denominator(1000)
    if form == 'down':
        p, ans, au = f'{q(k, big)} = ? {UN[small][1]}', k * F, small
        st = [(f'1 {un(big, 1)} = {q(F, small)}.', q(F, small)), ('Big unit to small unit: multiply.', f'{nf(k)} × {nf(F)} = {nf(k * F)}'),
              (f'{q(k, big)} = {q(k * F, small)}.', q(k * F, small))]
        mis = f'{nf(k)}: did not change the unit. {nf(k + F)}: added, not multiplied.'
    elif form == 'up':
        p, ans, au = f'{q(k * F, small)} = ? {UN[big][1]}', Fraction(k), big
        st = [(f'1 {un(big, 1)} = {q(F, small)}.', q(F, small)), ('Small unit to big unit: divide.', f'{nf(k * F)} ÷ {nf(F)} = {nf(k)}'),
              (f'{q(k * F, small)} = {q(k, big)}.', q(k, big))]
        mis = f'{nf(k * F * F)}: multiplied, not divided. {nf(k * F)}: did not change the unit.'
    elif form == 'mixed':
        p, ans, au = f'{q(k, big)} {q(r, small)} = ? {UN[small][1]}', k * F + r, small
        st = [(f'Change {q(k, big)} to {UN[small][1]}.', f'{nf(k)} × {nf(F)} = {nf(k * F)}'), (f'Add {q(r, small)}.', f'{nf(k * F)} + {nf(r)} = {nf(k * F + r)}'),
              ('Write the total.', q(k * F + r, small))]
        mis = f'{nf(k + r)}: added without changing the {UN[big][1]}. {nf(k)}{nf(r)}: wrote the numbers side by side.'
    elif form == 'rem':
        tot = k * F + r
        p, ans, au = f'{q(tot, small)} = {q(k, big)} and ? {UN[small][1]}', Fraction(r), small
        st = [(f'{q(k, big)} = {q(k * F, small)}.', q(k * F, small)), ('Take it away.', f'{nf(tot)} − {nf(k * F)} = {nf(r)}'),
              ('Write what is left.', q(r, small))]
        mis = f'{nf(tot)}: did not take away the {UN[big][1]}.'
    elif form == 'xdown':
        X = Fraction(x).limit_denominator(1000)
        p, ans, au = f'{q(X, big)} = ? {UN[small][1]}', X * F, small
        st = [(f'1 {un(big, 1)} = {q(F, small)}.', q(F, small)), ('Big unit to small unit: multiply.', f'{nf(X)} × {nf(F)} = {nf(X * F)}'),
              ('Write the answer.', q(X * F, small))]
        mis = f'{nf(X * F / 10)}: multiplied by {nf(F / 10)}, not {nf(F)}. {nf(X)}: did not change the unit.'
    else:  # xup
        n = Fraction(x).limit_denominator(1000)
        p, ans, au = f'{q(n, small)} = ? {UN[big][1]}', n / F, big
        st = [(f'1 {un(big, 1)} = {q(F, small)}.', q(F, small)), ('Small unit to big unit: divide.', f'{nf(n)} ÷ {nf(F)} = {nf(n / F)}'),
              ('Write the answer.', q(n / F, big))]
        mis = f'{nf(n * F)}: multiplied, not divided. {nf(n / F * 10)}: the digits moved the wrong number of places.'
    calc = dict(f=str(F), form=form, k=k, r=r, x=str(x) if x is not None else None, n=str(k * F) if form == 'up' else None)
    return mk(skill, g, lv, p, dg(ans, UN[au][1]), pic, calc=calc, read=spoken(p), mistakes=mis,
              say=f'1 {un(big, 1)} = {q(F, small)}. Big to small: multiply. Small to big: divide.',
              stuck=f'Write the fact first: 1 {un(big, 1)} = {q(F, small)}.', ell=f'Say: "1 {UN[big][0]} equals {nf(F)} {UN[small][2]}."',
              tier2='Use a double number line or a conversion table: count in the fact.', steps=st,
              min_h=22 if pic else None, focus=bool(pic))


def conv_pic(big, small, f, k):
    if (big, small) == ('cm', 'mm'): return MD.mm_zoom(k)
    return D.ubars(k, f'1 {un(big, 1)}', q(f, small))


def conv_lesson(skill, g, lv, rng, pairs, forms):
    """Support: k big = ? small with a picture of k bars; Core: a form from `forms`."""
    big, small, f = rng.choice(pairs)
    if sup(lv):
        k = rng.randint(2, 3)
        return conv(skill, g, lv, rng, big, small, f, 'down', k=k, pic=conv_pic(big, small, f, k))
    form = rng.choice(forms)
    k = rng.randint(2, 9) if f >= 100 else rng.randint(3, 12)
    if form == 'mixed' or form == 'rem':
        step = {10: 1, 100: 5, 1000: 50}.get(f, 1)
        r = rng.randint(1, max(1, (f - 1) // step)) * step
        if r >= f: r = f - 1
        return conv(skill, g, lv, rng, big, small, f, form, k=rng.randint(1, 5), r=r)
    return conv(skill, g, lv, rng, big, small, f, form, k=k)


LEN = [('cm', 'mm', 10), ('m', 'cm', 100), ('m', 'mm', 1000), ('km', 'm', 1000)]
TIME = [('h', 'min', 60), ('min', 's', 60), ('d', 'h', 24), ('wk', 'd', 7), ('yr', 'mo', 12)]
CAP_US = [('gal', 'qt', 4), ('qt', 'pt', 2), ('pt', 'c', 2)]
CAP_US2 = [('gal', 'pt', 8), ('qt', 'c', 4)]
LW_US = [('ft', 'in', 12), ('yd', 'ft', 3), ('lb', 'oz', 16)]


def g4_conv_len(g, lv, rng, title=''):
    return conv_lesson('g4_conv_len', g, lv, rng, LEN, ['down', 'up', 'mixed'])


def g4_kg_km(g, lv, rng, title=''):
    return conv_lesson('g4_kg_km', g, lv, rng, [('kg', 'g', 1000), ('km', 'm', 1000)], ['down', 'up', 'mixed'])


def g4_mm_ml(g, lv, rng, title=''):
    return conv_lesson('g4_mm_ml', g, lv, rng, [('m', 'mm', 1000), ('L', 'mL', 1000)], ['down', 'up', 'mixed'])


def g4_conv_time(g, lv, rng, title=''):
    if sup(lv):
        big, small, f = rng.choice(TIME[:3])
        k = rng.randint(2, 3)
        return conv('g4_conv_time', g, lv, rng, big, small, f, 'down', k=k, pic=D.ubars(k, f'1 {un(big, 1)}', q(f, small)))
    big, small, f = rng.choice(TIME)
    form = rng.choice(['down', 'up', 'mixed', 'rem'])
    if form in ('mixed', 'rem'):
        r = rng.randint(1, f - 1) if f < 60 else rng.randint(1, 11) * 5
        return conv('g4_conv_time', g, lv, rng, big, small, f, form, k=rng.randint(1, 5), r=r)
    return conv('g4_conv_time', g, lv, rng, big, small, f, form, k=rng.randint(2, 9))


def g4_cust_cap(g, lv, rng, title=''):
    if sup(lv): return conv_lesson('g4_cust_cap', g, lv, rng, CAP_US, [])
    pairs = CAP_US + CAP_US2
    big, small, f = rng.choice(pairs)
    form = rng.choice(['down', 'down', 'up', 'mixed'])
    if form == 'mixed':
        return conv('g4_cust_cap', g, lv, rng, big, small, f, 'mixed', k=rng.randint(2, 5), r=rng.randint(1, f - 1))
    return conv('g4_cust_cap', g, lv, rng, big, small, f, form, k=rng.randint(3, 9))


def g4_cust_lw(g, lv, rng, title=''):
    if sup(lv): return conv_lesson('g4_cust_lw', g, lv, rng, LW_US, [])
    big, small, f = rng.choice(LW_US + [('yd', 'in', 36)])
    form = rng.choice(['down', 'down', 'up', 'mixed']) if f != 36 else 'down'
    if form == 'mixed':
        return conv('g4_cust_lw', g, lv, rng, big, small, f, 'mixed', k=rng.randint(2, 5), r=rng.randint(1, f - 1))
    return conv('g4_cust_lw', g, lv, rng, big, small, f, form, k=rng.randint(2, 9) if f != 36 else rng.randint(2, 4))


# ---------------------------------------------------------------- metric and imperial (about)
APPROX = [('in', 'cm', '2.5'), ('kg', 'lb', '2.2'), ('mi', 'km', '1.6')]


def g4_met_imp(g, lv, rng, title=''):
    if sup(lv):
        k = rng.randint(2, 4)
        top = list(range(k + 1))
        bot = [nf(Fraction(5, 2) * i) for i in range(k)] + ['?']
        pic = D.dnl('inches', 'cm', top, bot)
        p = f'1 inch ≈ 2.5 cm. {k} inches ≈ ? cm'
        return mk('g4_met_imp', g, lv, p, dg(Fraction(5, 2) * k, 'cm'), pic, calc=dict(a='in', b='cm', fact='2.5', n=k, dir='ab'),
                  read=spoken(p), mistakes=f'{k + 2}: added 2.5 as 2. {nf(Fraction(5, 2) * (k - 1))}: stopped one step early.',
                  say='Count in 2.5s on the bottom line, one step for each inch.', stuck='2.5, 5, 7.5, 10: count on the line.',
                  ell='Say: "1 inch is about 2.5 centimeters."', tier2='Hold a ruler with inches and cm; match the marks.',
                  steps=[('1 inch ≈ 2.5 cm.', '2.5'), (f'Count {k} steps of 2.5.', ', '.join(nf(Fraction(5, 2) * i) for i in range(1, k + 1))),
                         (f'{k} inches ≈ {nf(Fraction(5, 2) * k)} cm.', f'{nf(Fraction(5, 2) * k)} cm')], min_h=26)
    kind = rng.choice(['fact', 'fact', 'back', 'ftin'])
    if kind == 'ftin':
        ft, inch = rng.randint(3, 5), rng.randint(1, 11)
        p = f'{ft} feet {inch} inches = ? inches'
        return mk('g4_met_imp', g, lv, p, dg(ft * 12 + inch, 'inches'), calc=dict(ft=ft, inch=inch), read=spoken(p),
                  mistakes=f'{ft + inch}: added without changing the feet. {ft * 10 + inch}: used 10 inches in a foot.',
                  say='1 foot = 12 inches. Change the feet, then add the inches.', stuck=f'{ft} × 12 first.',
                  ell='Say: "1 foot equals 12 inches."', tier2='Count in 12s on a number line.',
                  steps=[('1 foot = 12 inches.', '12'), (f'{ft} feet = {ft} × 12.', f'{ft * 12}'), (f'Add {inch} inches.', f'{ft * 12} + {inch} = {ft * 12 + inch}')])
    a, b, fact = rng.choice(APPROX)
    F = Fraction(fact)
    if kind == 'back' and a == 'in':
        n = rng.randint(2, 8) * 5
        p = f'1 inch ≈ 2.5 cm. {n} cm ≈ ? inches'
        ans, calc = Fraction(n) / F, dict(a=a, b=b, fact=fact, n=n, dir='ba')
        st = [('1 inch ≈ 2.5 cm.', '2.5'), ('cm to inches: divide by 2.5.', f'{n} ÷ 2.5 = {nf(ans)}'), (f'About {nf(ans)} inches.', f'{nf(ans)} inches')]
        au = 'inches'
    else:
        n = rng.randint(2, 9) if a != 'mi' else rng.choice([2, 3, 4, 5, 10])
        p = f'1 {UN[a][0]} ≈ {fact} {b}. {q(n, a)} ≈ ? {UN[b][1]}'
        ans, calc = n * F, dict(a=a, b=b, fact=fact, n=n, dir='ab')
        st = [(f'1 {UN[a][0]} ≈ {fact} {b}.', fact), (f'Multiply by {n}.', f'{n} × {fact} = {nf(ans)}'), (f'About {nf(ans)} {UN[b][1]}.', f'{nf(ans)} {UN[b][1]}')]
        au = UN[b][1]
    return mk('g4_met_imp', g, lv, p, dg(ans, au), calc=calc, read=spoken(p),
              mistakes=f'{nf(n + F) if kind != "back" else nf(n * F)}: added (or multiplied) instead of scaling the fact.',
              say='≈ means "is about". Use the fact the same number of times.', stuck='Make a table: 1, 2, 3 … and the fact, 2 × the fact …',
              ell='Say: "is about".', tier2='Use a double number line with the fact on it.', steps=st)


# ---------------------------------------------------------------- area
def _poly_area(P):
    n = len(P)
    return abs(sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n))) / 2


def _scale(W, H, wmax=290, hmax=165):
    return min(wmax / W, hmax / H, 34)


def rect_pts(w, h):
    return [(0, 0), (w, 0), (w, h), (0, h)]


def lshape(W, H, cw, ch, flip=False):
    """an L: a W x H rectangle with a cw x ch corner cut at the top right (flip: top left). labels: top, right outer."""
    P = [(0, 0), (W - cw, 0), (W - cw, ch), (W, ch), (W, H), (0, H)]
    if flip: P = [(W - x, y) for x, y in P]
    return P


def g4_area_rect(g, lv, rng, title=''):
    if sup(lv):
        c, r = rng.randint(3, 6), rng.randint(2, 4)
        cells = [(1 + i, 1 + j) for i in range(c) for j in range(r)]
        pic = D.grid(c + 2, r + 2, cells, c=34)
        p = 'Find the area.'
        return mk('g4_area_rect', g, lv, p, dg(c * r, 'cm²'), pic, calc=dict(c=c, r=r), read=spoken(p),
                  mistakes=f'{2 * (c + r)}: counted around the edge (that is the perimeter). {c + r}: added a row and a column.',
                  say=f'Count 1 row: {c}. Count the rows: {r}.', stuck=f'{r} rows of {c}: count in {c}s.',
                  ell=f'Say: "{r} rows of {c} is {c * r} square centimeters."', tier2='Cover the rectangle with square tiles and count.',
                  steps=[(f'1 row has {c} squares.', str(c)), (f'There are {r} rows.', f'{r} × {c}'), (f'{r} × {c} = {c * r}.', f'{c * r} cm²')], min_h=30)
    form = rng.choice(['lab', 'lab', 'width', 'word'])
    w, h = rng.randint(6, 12), rng.randint(3, 9)
    if w == h: w += 1
    u_ = rng.choice(['cm', 'cm', 'm'])
    if form == 'word':
        thing = rng.choice(['rug', 'garden', 'classroom floor', 'carpet'])
        p = f'A {thing} is {w} m by {h} m. Find the area.'
        return mk('g4_area_rect', g, lv, p, dg(w * h, 'm²'), calc=dict(w=w, h=h), read=spoken(p),
                  mistakes=f'{2 * (w + h)}: found the perimeter. {w + h}: added the 2 sides.', say='Area = length × width.',
                  stuck='Draw the rectangle and write the 2 lengths.', ell='Say: "length times width".', tier2='Draw it on squared paper.',
                  steps=[('Area = length × width.', f'{w} × {h}'), ('Multiply.', f'{w} × {h} = {w * h}'), ('Write the unit.', f'{w * h} m²')])
    u = _scale(w, h)
    if form == 'width':
        p = f'Area: {w * h} {u_}². Find the ? side.'
        pic = D.shape(rect_pts(w, h), u, [w, '?', None, None], unit=u_, ra=[0])
        return mk('g4_area_rect', g, lv, p, dg(h, u_), pic, calc=dict(q='side', A=w * h, w=w), read=spoken(p),
                  mistakes=f'{w * h - w}: subtracted. {w * h * w}: multiplied.', say=f'Length × ? = area. {w} × ? = {w * h}.',
                  stuck=f'Count in {w}s to {w * h}.', ell='Say: "area divided by length is the width."', tier2='Build it with tiles: rows of the length.',
                  steps=[(f'{w} × ? = {w * h}.', f'{w * h} ÷ {w}'), ('Divide.', f'{w * h} ÷ {w} = {h}'), (f'The side is {h} {u_}.', f'{h} {u_}')], min_h=28)
    pic = D.shape(rect_pts(w, h), u, [w, h, None, None], unit=u_, ra=[0])
    p = 'Find the area of the rectangle.'
    return mk('g4_area_rect', g, lv, p, dg(w * h, f'{u_}²'), pic, calc=dict(w=w, h=h), read=spoken(p),
              mistakes=f'{2 * (w + h)}: found the perimeter. {w + h}: added the 2 sides.', say='Area = length × width.',
              stuck=f'Imagine {h} rows of {w} squares.', ell='Say: "length times width".', tier2='Draw the squares on the rectangle.',
              steps=[('Area = length × width.', f'{w} × {h}'), ('Multiply.', f'{w} × {h} = {w * h}'), ('Write square units.', f'{w * h} {u_}²')], min_h=28)


def g4_area_comp(g, lv, rng, title=''):
    if sup(lv):
        W, H = rng.randint(4, 6), rng.randint(3, 4)
        cw, ch = rng.randint(1, W - 2), rng.randint(1, H - 2)
        cells = [(1 + i, 1 + j) for i in range(W) for j in range(H) if not (i >= W - cw and j < ch)]
        A = W * H - cw * ch
        xs = 1 + W - cw
        pic = D.grid(W + 2, H + 2, cells, c=32, dashed=[((xs, 1), (xs, 1 + H))],
                     regions=[(1 + (W - cw) / 2, 1 + H / 2, 'A'), (xs + cw / 2, 1 + ch + (H - ch) / 2, 'B')])
        p = 'Find the area.'
        a1, a2 = (W - cw) * H, cw * (H - ch)
        return mk('g4_area_comp', g, lv, p, dg(A, 'cm²'), pic, calc=dict(W=W, H=H, cw=cw, ch=ch), read=spoken(p),
                  mistakes=f'{W * H}: counted the whole rectangle. {a1}: counted only part A.', say='Find the area of A, then B. Add.',
                  stuck='Count the squares in A. Then count the squares in B.', ell=f'Say: "A is {a1}. B is {a2}. Together {A}."',
                  tier2='Color A and B in 2 colors, then count.',
                  steps=[(f'A: {H} rows of {W - cw}.', f'{H} × {W - cw} = {a1}'), (f'B: {H - ch} rows of {cw}.', f'{H - ch} × {cw} = {a2}'),
                         ('Add.', f'{a1} + {a2} = {A}')], min_h=32)
    W, H = rng.randint(8, 13), rng.randint(6, 9)
    cw, ch = rng.randint(3, W - 4), rng.randint(2, H - 3)
    u_ = rng.choice(['cm', 'm'])
    P = lshape(W, H, cw, ch, flip=rng.random() < .5)
    u = _scale(W, H)
    pic = D.shape(P, u, [W - cw, None, None, H - ch, W, H], unit=u_)
    A = W * H - cw * ch
    p = 'Find the area of the shape.'
    return mk('g4_area_comp', g, lv, p, dg(A, f'{u_}²'), pic, calc=dict(W=W, H=H, cw=cw, ch=ch), read=spoken(p),
              mistakes=f'{W * H}: used the whole rectangle and forgot the cut-out. {2 * (W + H)}: found the perimeter.',
              say='Split the shape into 2 rectangles, or take the cut-out away from the whole rectangle.',
              stuck=f'Find the 2 missing sides first: {W} − {W - cw} = {cw} and {H} − {H - ch} = {ch}.',
              ell='Say: "split, area of A, area of B, add".', tier2='Cut the shape out of squared paper and split it.',
              steps=[(f'Whole rectangle: {W} × {H}.', f'{W * H}'), (f'Cut-out: {cw} × {ch}.', f'{cw * ch}'),
                     ('Take it away.', f'{W * H} − {cw * ch} = {A}'), ('Write square units.', f'{A} {u_}²')], min_h=30)


def g4_est_area(g, lv, rng, title=''):
    if sup(lv) or rng.random() < .5:
        if sup(lv):
            w, h = 2, rng.randint(2, 3)
        else:
            w, h = 4, rng.randint(1, 3)
        r = w // 2
        x0, y0 = 1, 1
        P = [(x0, y0 + r), (x0 + r, y0), (x0 + w, y0 + r), (x0 + w, y0 + r + h), (x0, y0 + r + h)]
        if not sup(lv) and rng.random() < .5:      # a boat: the slopes at the bottom
            P = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0 + r, y0 + h + r), (x0, y0 + h)]
        A = w * h + r * r
        halves = 2 * r if r == 1 else 4
        pic = D.grid(w + 2, h + r + 2, poly=P, c=34)
        p = 'Find the area. 2 halves = 1 square.'
        fulls = A - halves // 2
        return mk('g4_est_area', g, lv, p, dg(A, 'cm²'), pic, calc=dict(w=w, h=h), read=spoken(p),
                  mistakes=f'{fulls}: counted only the whole squares. {fulls + halves}: counted each half as a whole square.',
                  say='Count the whole squares. Then put 2 halves together to make 1 square.',
                  stuck='Mark each whole square with a dot. Pair up the halves.', ell='Say: "2 halves make 1 whole."',
                  tier2='Cut 2 paper half squares and put them together.',
                  steps=[('Count the whole squares.', str(fulls)), (f'{halves} halves make {halves // 2} squares.', str(halves // 2)),
                         ('Add.', f'{fulls} + {halves // 2} = {A}')], min_h=32)
    rx, ry = rng.choice([2, 2.5, 3, 3.5]), rng.choice([1.5, 2, 2.5])
    cols, rows = math.ceil(2 * rx) + 2, math.ceil(2 * ry) + 2
    pic = D.grid(cols, rows, blob=(cols / 2, rows / 2, rx, ry), c=30)
    A = math.pi * rx * ry
    est = round(A)
    lo, hi = max(2, round(A / 2.4)), round(A * 2.2)
    opts, right = shuf(rng, [f'about {lo} cm²', f'about {est} cm²', f'about {hi} cm²'], f'about {est} cm²')
    p = 'Circle the best estimate for the area.'
    return mk('g4_est_area', g, lv, p, choice(opts, right), pic, calc=dict(rx=rx, ry=ry), read=spoken(p),
              mistakes='Counted only the whole squares, or counted every square the shape touches.',
              say='Count the whole squares. Then put part squares together to make about 1 square each.',
              stuck='Dot the whole squares first. Then pair the big parts with the small parts.', ell='Say: "about".',
              tier2='Trace the shape on squared paper; color the whole squares.',
              steps=[('Count the whole squares.', ''), ('Put the part squares together.', ''), (f'About {est} cm².', f'about {est} cm²')], min_h=30)


# ---------------------------------------------------------------- perimeter
def _perim(P):
    n = len(P)
    return sum(math.hypot(P[(i + 1) % n][0] - P[i][0], P[(i + 1) % n][1] - P[i][1]) for i in range(n))


def g4_perim_rect(g, lv, rng, title=''):
    if sup(lv):
        w, h = rng.randint(3, 8), rng.randint(2, 5)
        if w == h: w += 1
        pic = D.shape(rect_pts(w, h), _scale(w, h), [w, h, w, h], ra=[0])
        P = 2 * (w + h)
        p = 'Find the perimeter.'
        return mk('g4_perim_rect', g, lv, p, dg(P, 'cm'), pic, calc=dict(w=w, h=h), read=p,
                  mistakes=f'{w + h}: added only 2 sides. {w * h}: multiplied (that is the area).', say='Perimeter is the distance around. Add all 4 sides.',
                  stuck='Tick each side as you add it.', ell='Say: "around, add all the sides".', tier2='Walk a finger around the edge.',
                  steps=[('Add all 4 sides.', f'{w} + {h} + {w} + {h}'), ('Add.', f'= {P}'), (f'The perimeter is {P} cm.', f'{P} cm')], min_h=28)
    form = rng.choice(['two', 'two', 'square', 'width'])
    u_ = rng.choice(['cm', 'cm', 'm'])
    if form == 'square':
        s = rng.randint(4, 15)
        pic = D.shape(rect_pts(s, s), _scale(s, s), [s, None, None, None], unit=u_, ticks=range(4), ra=[0])
        p = 'A square has 4 equal sides. Find the perimeter.'
        return mk('g4_perim_rect', g, lv, p, dg(4 * s, u_), pic, calc=dict(w=s, h=s), read=p,
                  mistakes=f'{s}: wrote 1 side. {s * s}: found the area.', say='4 equal sides: 4 × 1 side.', stuck=f'Write {s} on every side.',
                  ell='Say: "4 equal sides".', tier2='Use 4 equal straws.', steps=[('4 equal sides.', f'4 × {s}'), ('Multiply.', f'4 × {s} = {4 * s}'), ('Write the unit.', f'{4 * s} {u_}')], min_h=28)
    w, h = rng.randint(6, 15), rng.randint(3, 9)
    if w == h: w += 1
    P = 2 * (w + h)
    if form == 'width':
        pic = D.shape(rect_pts(w, h), _scale(w, h), [w, '?', None, None], unit=u_, ra=[0])
        p = f'Perimeter: {P} {u_}. Find the ? side.'
        return mk('g4_perim_rect', g, lv, p, dg(h, u_), pic, calc=dict(q='side', P=P, w=w), read=p,
                  mistakes=f'{P - w}: took away only 1 length. {P - 2 * w}: forgot to halve.',
                  say=f'2 lengths: {w} + {w} = {2 * w}. The 2 widths make the rest.', stuck=f'{P} − {2 * w} = {P - 2 * w}. Half of it is 1 width.',
                  ell='Say: "2 lengths and 2 widths".', tier2='Use a string loop of the perimeter.',
                  steps=[('Take away the 2 lengths.', f'{P} − {w} − {w} = {P - 2 * w}'), ('Halve it for 1 width.', f'{P - 2 * w} ÷ 2 = {h}'), (f'The side is {h} {u_}.', f'{h} {u_}')], min_h=28)
    pic = D.shape(rect_pts(w, h), _scale(w, h), [w, h, None, None], unit=u_, ra=[0])
    p = 'Find the perimeter of the rectangle.'
    return mk('g4_perim_rect', g, lv, p, dg(P, u_), pic, calc=dict(w=w, h=h), read=p,
              mistakes=f'{w + h}: added only the 2 labeled sides. {w * h}: multiplied (that is the area).',
              say='Opposite sides of a rectangle are equal.', stuck=f'Write the length on every side: {w}, {h}, {w}, {h}.',
              ell='Point to the opposite sides: "the same".', tier2='Label each side with a sticky note.',
              steps=[('Opposite sides are equal.', f'{w}, {h}, {w}, {h}'), ('Add all 4.', f'{w} + {h} + {w} + {h} = {P}'), ('Write the unit.', f'{P} {u_}')], min_h=28)


POLY_NAME = {3: 'triangle', 4: 'square', 5: 'pentagon', 6: 'hexagon', 8: 'octagon'}
TRI = [(3, 4, 5), (5, 5, 6), (4, 5, 6), (5, 6, 7), (6, 6, 6), (4, 6, 7), (6, 8, 10), (5, 7, 8), (7, 8, 9), (6, 9, 10)]


def tri_pts(a, b, c):
    """a triangle with sides a (base), b, c drawn to scale: corners (0,0), (a,0) and the apex up."""
    x = (a * a + c * c - b * b) / (2 * a)
    y = math.sqrt(max(0.0, c * c - x * x))
    return [(0, y), (a, y), (x, 0)]


def g4_perim_poly(g, lv, rng, title=''):
    form = 'tri' if sup(lv) else rng.choice(['reg', 'reg', 'back', 'trap'])
    if form == 'tri':
        a, b, c = rng.choice(TRI[:6])
        P = tri_pts(a, b, c)
        u = _scale(a, P[0][1])
        pic = D.shape(P, u, [a, b, c])
        p = 'Find the perimeter of the triangle.'
        return mk('g4_perim_poly', g, lv, p, dg(a + b + c, 'cm'), pic, calc=dict(sides=[a, b, c]), read=p,
                  mistakes=f'{a + b}: missed a side.', say='Add every side once.', stuck='Tick each side as you add it.',
                  ell='Point to each side and say its length.', tier2='Trace each side with a finger.',
                  steps=[('Add every side.', f'{a} + {b} + {c}'), ('Add.', f'= {a + b + c}'), ('Write the unit.', f'{a + b + c} cm')], min_h=28)
    if form == 'trap':
        k = rng.choice([1, 2])
        b_, hgt, off = rng.randint(4, 7) * k + 3 * k, 4 * k, 3 * k
        top = b_ - off
        P = [(0, 0), (top, 0), (b_, hgt), (0, hgt)]
        sides = [top, 5 * k, b_, hgt]
        pic = D.shape(P, _scale(b_, hgt), sides, ra=[0, 3])
        p = 'Find the perimeter of the shape.'
        S = sum(sides)
        return mk('g4_perim_poly', g, lv, p, dg(S, 'cm'), pic, calc=dict(sides=sides), read=p,
                  mistakes=f'{S - sides[1]}: missed the slanted side.', say='Add every side once.', stuck='Tick each side as you add it.',
                  ell='Point to each side and say its length.', tier2='Add 2 sides at a time.',
                  steps=[('Add every side.', ' + '.join(map(str, sides))), ('Add.', f'= {S}'), ('Write the unit.', f'{S} cm')], min_h=28)
    n = rng.choice([5, 6, 8])
    s = rng.randint(3, 12)
    R = s / (2 * math.sin(math.pi / n))
    u = 150 / (2 * R)
    if form == 'reg':
        pic = D.regular(n, s, u)
        p = f'Regular {POLY_NAME[n]}. Find the perimeter.'
        return mk('g4_perim_poly', g, lv, p, dg(n * s, 'cm'), pic, calc=dict(n=n, s=s), read=p,
                  mistakes=f'{s}: wrote 1 side. {s + n}: added the number of sides.', say=f'Regular: all {n} sides are equal. {n} × {s}.',
                  stuck=f'Count the sides: {n}. Each is {s} cm.', ell='Say: "regular: all the sides are equal".', tier2=f'Count in {s}s, one for each side.',
                  steps=[(f'A {POLY_NAME[n]} has {n} equal sides.', f'{n} × {s}'), ('Multiply.', f'{n} × {s} = {n * s}'), ('Write the unit.', f'{n * s} cm')], min_h=27)
    pic = D.shape([(x, y) for x, y in _reg_pts(n, s)], u, ['?'] + [None] * (n - 1), ticks=range(n))
    p = f'Regular {POLY_NAME[n]}: perimeter {n * s} cm. Find 1 side.'
    return mk('g4_perim_poly', g, lv, p, dg(s, 'cm'), pic, calc=dict(n=n, P=n * s), read=p,
              mistakes=f'{n * s - n}: subtracted. {n * s * n}: multiplied.', say=f'{n} equal sides make {n * s}. Divide by {n}.',
              stuck=f'Count in {n}s? No: share {n * s} into {n} equal parts.', ell='Say: "perimeter divided by the number of sides".',
              tier2=f'Share {n * s} counters into {n} groups.', steps=[(f'{n} equal sides.', f'{n * s} ÷ {n}'), ('Divide.', f'{n * s} ÷ {n} = {s}'), ('Write the unit.', f'{s} cm')], min_h=27)


def _reg_pts(n, s):
    R = s / (2 * math.sin(math.pi / n))
    rot = math.pi / 2 + math.pi / n
    pts = [(R * math.cos(rot + 2 * math.pi * k / n), R * math.sin(rot + 2 * math.pi * k / n)) for k in range(n)]
    mx, my = min(p[0] for p in pts), min(p[1] for p in pts)
    return [(x - mx, y - my) for x, y in pts]


def g4_perim_rectil(g, lv, rng, title=''):
    if sup(lv):
        W, H = rng.randint(3, 5), rng.randint(3, 4)
        cw, ch = rng.randint(1, W - 2), rng.randint(1, H - 2)
        cells = [(1 + i, 1 + j) for i in range(W) for j in range(H) if not (i >= W - cw and j < ch)]
        pic = D.grid(W + 2, H + 2, cells, c=32, key='side = 1 cm')
        P = 2 * (W + H)
        p = 'Find the perimeter.'
        return mk('g4_perim_rectil', g, lv, p, dg(P, 'cm'), pic, calc=dict(W=W, H=H), read=p,
                  mistakes=f'{len(cells)}: counted the squares inside (that is the area).', say='Perimeter is the distance around. Count each 1 cm side on the edge.',
                  stuck='Start at a corner. Trace around and count.', ell='Say: "around, the edge".', tier2='Mark each side with a dot as you count.',
                  steps=[('Start at a corner.', ''), ('Count every 1 cm side around.', f'1, 2, … {P}'), (f'The perimeter is {P} cm.', f'{P} cm')], min_h=32)
    W, H = rng.randint(8, 13), rng.randint(6, 9)
    cw, ch = rng.randint(3, W - 4), rng.randint(2, H - 3)
    flip = rng.random() < .5
    Pts = lshape(W, H, cw, ch, flip)
    u_ = rng.choice(['cm', 'm'])
    u = _scale(W, H)
    if rng.random() < .5:
        pic = D.shape(Pts, u, [W - cw, None, None, H - ch, W, H], unit=u_)
        p = 'Find the perimeter of the shape.'
        Pm = 2 * (W + H)
        return mk('g4_perim_rectil', g, lv, p, dg(Pm, u_), pic, calc=dict(q='per'), read=p,
                  mistakes=f'{W + H + (W - cw) + (H - ch)}: added only the 4 labeled sides. {W * H - cw * ch}: found the area.',
                  say='Find the 2 missing sides first. Then add all 6 sides.', stuck=f'{W} − {W - cw} = {cw}. {H} − {H - ch} = {ch}.',
                  ell='Say: "find the missing sides, then add".', tier2='Write the length on every side, then tick each as you add.',
                  steps=[('Find the missing sides.', f'{cw} and {ch}'), ('Add all 6 sides.', f'{W - cw} + {ch} + {cw} + {H - ch} + {W} + {H}'),
                         ('Add.', f'= {Pm} {u_}')], min_h=30)
    which = rng.choice([1, 2])
    labs = [W - cw, None, None, H - ch, W, H]
    labs[which] = 'a'
    if which == 1: labs[2] = cw
    else: labs[1] = ch
    ans = ch if which == 1 else cw
    pic = D.shape(Pts, u, labs, unit=u_)
    p = 'Find the length of side a.'
    big, part = (H, H - ch) if which == 1 else (W, W - cw)
    return mk('g4_perim_rectil', g, lv, p, dg(ans, u_), pic, calc=dict(q='side', i=which), read=p,
              mistakes=f'{big + part}: added, not subtracted. {big}: used the whole side.',
              say='Find the side opposite a. The 2 parts make the whole side.', stuck=f'{big} − {part} = ?',
              ell='Say: "the whole side minus the part".', tier2='Use a strip of paper: the whole and the part.',
              steps=[('The whole side opposite.', f'{big}'), ('Take away the part.', f'{big} − {part} = {ans}'), (f'a = {ans} {u_}.', f'{ans} {u_}')], min_h=30)


# ---------------------------------------------------------------- volume (cubes)
def tower_cells(heights):
    return [(i, 0, k) for i, h in enumerate(heights) for k in range(h)]


def g4_cubic_cm(g, lv, rng, title=''):
    if sup(lv):
        hs = [rng.randint(1, 3) for _ in range(rng.randint(2, 4))]
        while not 4 <= sum(hs) <= 8: hs = [rng.randint(1, 3) for _ in range(rng.randint(2, 4))]
        cells = tower_cells(hs)
        n = len(cells)
        pic = D.cubes(cells, u=36, key='= 1 cm³')
        p = 'Find the volume.'
        return mk('g4_cubic_cm', g, lv, p, dg(n, 'cm³'), pic, calc=dict(), read=spoken(p),
                  mistakes=f'{n + 2}: counted some faces, not cubes.', say='Count the cubes. 1 cube is 1 cm³.',
                  stuck='Touch each cube once as you count.', ell=f'Say: "{n} cubes, {n} cubic centimeters."', tier2='Build it with real cubes.',
                  steps=[('Count the cubes.', f'1, 2, … {n}'), (f'{n} cubes.', str(n)), (f'The volume is {n} cm³.', f'{n} cm³')], min_h=30)
    l, w, h = rng.randint(2, 4), rng.randint(2, 3), rng.randint(2, 3)
    cells = D.cuboid_cells(l, w, h)
    pic = D.cubes(cells, u=30, key='= 1 cm³')
    V = l * w * h
    seen = l * h + w * h + l * w - l - w - h + 1
    p = 'Find the volume. Some are hidden.'
    return mk('g4_cubic_cm', g, lv, p, dg(V, 'cm³'), pic, calc=dict(), read=spoken(p),
              mistakes=f'{seen}: counted only the cubes you can see.', say='Count the cubes in 1 layer. Count the layers.',
              stuck=f'The top layer has {l} × {w} = {l * w} cubes. There are {h} layers.', ell='Say: "1 layer, layers, hidden cubes".',
              tier2='Build it with cubes, layer by layer.',
              steps=[('Cubes in 1 layer.', f'{l} × {w} = {l * w}'), (f'{h} layers.', f'{l * w} × {h} = {V}'), (f'The volume is {V} cm³.', f'{V} cm³')], min_h=32)


def _solids_same(cell_sets, u, labels=None):
    ext = [D.cube_extent(c, u) for c in cell_sets]
    W = max(x1 - x0 for x0, _, x1, _ in ext) + 16
    H = max(y1 - y0 for _, y0, _, y1 in ext) + 16 + (36 if labels else 0)
    return [D.cubes(c, u=u, W=W, H=H, label=(labels[i] if labels else None)) for i, c in enumerate(cell_sets)]


def g4_cmp_vol(g, lv, rng, title=''):
    want = rng.choice(['greater', 'smaller']) if not sup(lv) else 'greater'
    if sup(lv):
        while True:
            a = [rng.randint(1, 3) for _ in range(rng.randint(2, 3))]
            b = [rng.randint(1, 3) for _ in range(rng.randint(2, 3))]
            if sum(a) != sum(b) and 3 <= sum(a) <= 8 and 3 <= sum(b) <= 8: break
        sets = [tower_cells(a), tower_cells(b)]
    else:
        while True:
            dims = [(rng.randint(1, 4), rng.randint(1, 2), rng.randint(1, 4)) for _ in range(3)]
            vols = [l * w * h for l, w, h in dims]
            if len(set(vols)) == 3 and all(4 <= v <= 24 for v in vols): break
        sets = [D.cuboid_cells(*d) for d in dims]
    u = 26 if not sup(lv) else 30
    opts = _solids_same(sets, u)
    vols = [len(s) for s in sets]
    right = vols.index(max(vols) if want == 'greater' else min(vols))
    p = f'Circle the {want} volume.'
    return mk('g4_cmp_vol', g, lv, p, circ(opts, right), calc=dict(want=want), read=spoken(p),
              mistakes='Chose the taller or the longer shape, not the one with more cubes.',
              say='Count the cubes in each shape. More cubes means a greater volume.', stuck='Write the number of cubes under each shape.',
              ell=f'Say: "{want} volume: {"more" if want == "greater" else "fewer"} cubes".', tier2='Build each shape with cubes and compare.',
              steps=[('Count the cubes in each.', ', '.join(map(str, vols))), (f'The {want} volume.', str(max(vols) if want == 'greater' else min(vols)))],
              min_h=26 if not sup(lv) else 28)


THINGS_V = [('a sugar cube', 1, [1, 100, 10000]), ('a lunch box', 2000, [20, 2000, 200000]),
            ('a matchbox', 30, [30, 3000, 300000]), ('a shoe box', 6000, [60, 6000, 600000]),
            ('a juice box', 250, [2, 250, 25000])]


def g4_est_vol(g, lv, rng, title=''):
    if sup(lv):
        l, w, h = rng.randint(2, 3), 2, rng.randint(2, 3)
        cells = D.cuboid_cells(l, w, h)
        pic = D.cubes(cells, u=30, key='= 1 cm³')
        V = l * w * h
        p = f'{l * w} cubes a layer. Find the volume.'
        return mk('g4_est_vol', g, lv, p, dg(V, 'cm³'), pic, calc=dict(layer=l * w, layers=h), read=p,
                  mistakes=f'{l * w + h}: added, not multiplied.', say='Cubes in 1 layer × the number of layers.',
                  stuck=f'Count in {l * w}s, one for each layer.', ell=f'Say: "{h} layers of {l * w}".', tier2='Build the layers with cubes.',
                  steps=[('1 layer.', str(l * w)), (f'{h} layers.', f'{l * w} × {h} = {V}'), ('Write the unit.', f'{V} cm³')], min_h=30)
    if rng.random() < .5:
        thing, v, opts_n = rng.choice(THINGS_V)
        opts, right = shuf(rng, [f'{x:,} cm³' for x in opts_n], f'{v:,} cm³')
        p = f'Circle the best estimate for the volume of {thing}.'
        return mk('g4_est_vol', g, lv, p, choice(opts, right), calc=dict(thing=thing), read=spoken(p),
                  mistakes='Picked a number that is far too small or far too big.', say='1 cm³ is about the size of a sugar cube.',
                  stuck='How many sugar cubes would fill it?', ell='Say: "about the size of".', tier2='Show a 1 cm cube and the real object.',
                  steps=[('1 cm³ is a sugar cube.', ''), (f'How many fill {thing}?', ''), ('The best estimate.', f'{v:,} cm³')])
    layer, layers = rng.randint(8, 20), rng.randint(4, 9)
    p = f'A box is about {layer} cubes in 1 layer. It is about {layers} layers tall. Estimate its volume.'
    return mk('g4_est_vol', g, lv, p, dg(layer * layers, 'cm³'), calc=dict(layer=layer, layers=layers), read=p,
              mistakes=f'{layer + layers}: added, not multiplied.', say='Cubes in 1 layer × the number of layers.',
              stuck=f'{layers} layers of {layer}: {layers} × {layer}.', ell='Say: "about".', tier2='Use a multiplication grid.',
              steps=[('1 layer × layers.', f'{layer} × {layers}'), ('Multiply.', f'= {layer * layers}'), ('About:', f'{layer * layers} cm³')])


# ---------------------------------------------------------------- capacity estimate
THINGS_C = [('a spoon', '5 mL', ['5 mL', '500 mL', '5 L']), ('a cup', '250 mL', ['25 mL', '250 mL', '25 L']),
            ('a bucket', '10 L', ['10 mL', '1 L', '10 L']), ('a bath', '200 L', ['2 L', '20 mL', '200 L']),
            ('a juice box', '200 mL', ['2 mL', '200 mL', '20 L'])]
FRAC_W = {(1, 2): 'half full', (1, 4): 'a quarter full', (3, 4): 'three quarters full', (1, 3): 'a third full'}


def g4_est_cap(g, lv, rng, title=''):
    form = 'glass' if sup(lv) else rng.choice(['glass', 'glass', 'cups', 'best'])
    if form == 'glass':
        n, d = (1, 2) if sup(lv) else rng.choice([(1, 4), (3, 4), (1, 3), (1, 2)])
        inside = (rng.randint(2, 8) * 50 if sup(lv) else rng.randint(2, 9) * 50) * n
        if n == 1 and d == 3: inside = rng.randint(1, 6) * 100
        cap = inside * d // n
        pic = D.container(n, d, inside)
        p = f'It is {FRAC_W[(n, d)]}. Find the capacity.'
        return mk('g4_est_cap', g, lv, p, dg(cap, 'mL'), pic, calc=dict(n=n, d=d, inside=inside), read=spoken(p),
                  mistakes=f'{inside}: wrote the water inside, not the full glass.', say='Capacity is how much it holds when it is full.',
                  stuck=f'How many {"halves" if d == 2 else "parts"} make the full glass? {d}.', ell='Say: "full, half full, capacity".',
                  tier2='Fill a real glass halfway, then pour in the same again.',
                  steps=[(f'The water is {FRAC_W[(n, d)]}: {inside} mL.', f'{inside} mL'), (f'1 part is {inside // n} mL.', f'{inside} ÷ {n} = {inside // n}'),
                         (f'{d} parts fill it.', f'{inside // n} × {d} = {cap}')], min_h=28)
    if form == 'cups':
        cup = rng.choice([200, 250, 300, 500])
        k = rng.randint(2, 6)
        p = f'1 cup holds {cup} mL. A bottle holds {k} cups. Estimate its capacity.'
        return mk('g4_est_cap', g, lv, p, dg(cup * k, 'mL'), calc=dict(cup=cup, k=k), read=spoken(p),
                  mistakes=f'{cup + k}: added, not multiplied.', say=f'{k} cups of {cup} mL: {k} × {cup}.', stuck=f'Count in {cup}s.',
                  ell='Say: "holds".', tier2='Fill a bottle with cups of water.',
                  steps=[(f'{k} cups of {cup} mL.', f'{k} × {cup}'), ('Multiply.', f'= {cup * k:,}'), ('About:', f'{cup * k:,} mL')])
    thing, v, opts = rng.choice(THINGS_C)
    opts, right = shuf(rng, opts, v)
    p = f'Circle the best estimate for the capacity of {thing}.'
    return mk('g4_est_cap', g, lv, p, choice(opts, right), calc=dict(thing=thing), read=spoken(p),
              mistakes='Mixed up mL and L.', say='1 mL is a few drops. 1 L is a big bottle of water.', stuck='Is it smaller or bigger than a 1 L bottle?',
              ell='Say: "milliliters for small, liters for big".', tier2='Show a spoon, a cup and a 1 L bottle.',
              steps=[('mL: small amounts. L: big amounts.', ''), ('The best estimate.', v)])


# ---------------------------------------------------------------- timetables
STOPS = ['School', 'Souq', 'Park', 'Museum', 'Library', 'Mall']


def hm(t):
    return f'{t // 60:02d}:{t % 60:02d}'


def g4_timetable(g, lv, rng, title=''):
    ns, nb = (3, 2) if sup(lv) else (4, 2)
    stops = rng.sample(STOPS, ns)
    gaps = [rng.randint(1, 4) * 5 for _ in range(ns - 1)] if sup(lv) else [rng.randint(6, 25) for _ in range(ns - 1)]
    first = rng.randint(7 * 12, 9 * 12) * 5
    starts = [first + i * rng.choice([20, 30, 40]) for i in range(nb)] if sup(lv) else [first + rng.randint(5, 9) * 5 * i + (rng.randint(1, 4) if i else 0) for i in range(nb)]
    buses = ['Bus A', 'Bus B', 'Bus C'][:nb]
    rows = []
    for si, s in enumerate(stops):
        rows.append([s] + [hm(st + sum(gaps[:si])) for st in starts])
    pic = MD.table([''] + buses, rows, colw=(140,) + (110,) * nb, rh=46, fs=26)
    bi = rng.randrange(nb)
    if sup(lv):
        a, b = 0, 1
    else:
        a = rng.randrange(ns - 1); b = rng.randint(a + 1, ns - 1)
        if (a, b) == (0, 1) and rng.random() < .6: b = ns - 1
    q = 'dur' if sup(lv) or rng.random() < .55 else 'arr'
    t0 = starts[bi] + sum(gaps[:a]); t1 = starts[bi] + sum(gaps[:b])
    if q == 'dur':
        p = f'{buses[bi]}: {stops[a]} to {stops[b]}. ' + ('How long?' if sup(lv) else 'How many minutes?')
        ans, au = str(t1 - t0), 'minutes'
        steps = [(f'{buses[bi]} at the {stops[a]}: {hm(t0)}.', hm(t0)), (f'At the {stops[b]}: {hm(t1)}.', hm(t1)),
                 ('Count on from the first time.', f'{t1 - t0} minutes')]
        mis = f'{int(hm(t1).replace(":", "")) - int(hm(t0).replace(":", ""))}: subtracted the times like whole numbers (an hour is 60 minutes).'
    else:
        p = f'When does {buses[bi]} get to the {stops[b]}?'
        ans, au = hm(t1), ''
        steps = [(f'Find {buses[bi]} in the table.', buses[bi]), (f'Go down to the {stops[b]}.', hm(t1))]
        mis = 'Read the time from the wrong bus or the wrong stop.'
    a_ = {'type': 'digits', 'value': ans}
    if au: a_['unit'] = au
    return mk('g4_timetable', g, lv, p, a_, pic, calc=dict(rows=rows, buses=buses, bus=bi, a=a, b=b, q=q), read=p, mistakes=mis,
              say='Find the bus column. Find the 2 stops. Count on from the first time.', stuck='Count on to the next o\'clock, then the extra minutes.',
              ell='Say: "leaves, gets to, timetable".', tier2='Use a time line marked in 5 minutes.', steps=steps, min_h=28 if not sup(lv) else 26)


# ---------------------------------------------------------------- word problems
def g4_wp(g, lv, rng, title=''):
    nm = rng.choice(NAMES)
    if sup(lv):
        kind = rng.choice(['dist', 'mass', 'money'])
        if kind == 'dist':
            a, b = rng.randint(1, 4) * 100, rng.randint(1, 4) * 100
            p = f'{nm} walks {a} m, then {b} m. How far in all?'
            pic = MD.bars([(a, f'{a} m'), (b, f'{b} m')], '?')
            return mk('g4_wp', g, lv, p, dg(a + b, 'm'), pic, calc=dict(kind='dist', a=a, b=b), read=spoken(p),
                      mistakes=f'{abs(a - b)}: subtracted.', say='Part + part = the whole distance.', stuck=f'{a} + {b}: add the hundreds.',
                      ell='Say: "in all means add".', tier2='Walk 2 lengths on a number line.',
                      steps=[('Add the 2 parts.', f'{a} + {b}'), ('Add.', f'= {a + b}'), ('Write the unit.', f'{a + b} m')], min_h=24)
        if kind == 'mass':
            a = rng.randint(5, 9) * 100; b = rng.randint(1, a // 100 - 1) * 100
            p = f'{a} g of rice. {nm} uses {b} g. How much is left?'
            pic = MD.bars([(a - b, '?'), (b, f'{b} g')], f'{a} g')
            return mk('g4_wp', g, lv, p, dg(a - b, 'g'), pic, calc=dict(kind='mass', a=a, b=b), read=spoken(p),
                      mistakes=f'{a + b}: added.', say='Whole − used = left.', stuck=f'{a} − {b}: take away the hundreds.',
                      ell='Say: "left means take away".', tier2='Use base 10 hundreds.',
                      steps=[('Whole − part.', f'{a} − {b}'), ('Subtract.', f'= {a - b}'), ('Write the unit.', f'{a - b} g')], min_h=24)
        paid = 20; price = rng.randint(5, 15)
        p = f'A book is QR {price}. {nm} pays QR 20. Find the change.'
        pic = MD.bars([(price, f'QR {price}'), (paid - price, '?')], 'QR 20')
        return mk('g4_wp', g, lv, p, dg(paid - price, prefix='QR'), pic, calc=dict(kind='money', a=paid, b=price), read=p,
                  mistakes=f'{paid + price}: added.', say='Paid − cost = change.', stuck=f'Count on from {price} to 20.',
                  ell='Say: "change is the money you get back".', tier2='Use play riyal notes and coins.',
                  steps=[('Paid − cost.', f'20 − {price}'), ('Subtract.', f'= {paid - price}'), ('Change:', f'QR {paid - price}')], min_h=24)
    kind = rng.choice(['dist', 'mass', 'money', 'cups', 'end', 'total'])
    if kind == 'dist':
        a = rng.randint(5, 19) * 50; b = a if rng.random() < .5 else rng.randint(5, 19) * 50
        p = f'{nm} walks {a} m to school and {b} m home. Find the total distance.'
        return _wp(g, lv, p, a + b, 'm', dict(kind='dist', a=a, b=b), f'{abs(a - b)}: subtracted.', [('Add.', f'{a} + {b} = {a + b}'), ('Write the unit.', f'{a + b} m')])
    if kind == 'mass':
        kg = rng.randint(1, 3); used = rng.randint(2, 18) * 50
        p = f'A bag of flour is {kg} kg. {nm} uses {used} g. How many grams are left?'
        return _wp(g, lv, p, kg * 1000 - used, 'g', dict(kind='mass', a=kg * 1000, b=used),
                   f'{kg * 1000 + used}: added. {abs(used - kg)}: did not change kg to g.', [(f'{kg} kg = {kg * 1000:,} g.', f'{kg * 1000:,}'), ('Subtract.', f'{kg * 1000:,} − {used} = {kg * 1000 - used:,}')])
    if kind == 'money':
        paid = rng.choice([20, 50, 100]); price = rng.randint(paid // 4, paid - 1)
        p = f'{nm} has QR {paid}. {nm} buys a game for QR {price}. Find the change.'
        return _wp(g, lv, p, paid - price, None, dict(kind='money', a=paid, b=price), f'{paid + price}: added.',
                   [('Paid − cost.', f'{paid} − {price}'), ('Change:', f'QR {paid - price}')], prefix='QR')
    if kind == 'cups':
        L = rng.randint(1, 3); cup = rng.choice([200, 250, 500])
        p = f'A jug holds {L} L. Each cup holds {cup} mL. How many cups can you fill?'
        return _wp(g, lv, p, L * 1000 // cup, 'cups', dict(kind='cups', a=L * 1000, b=cup), f'{L * cup}: multiplied.',
                   [(f'{L} L = {L * 1000:,} mL.', f'{L * 1000:,}'), (f'How many {cup}s?', f'{L * 1000:,} ÷ {cup} = {L * 1000 // cup}')])
    if kind == 'end':
        h, m = rng.randint(1, 8), rng.randint(0, 11) * 5
        dh, dm = rng.randint(0, 2), rng.choice([15, 20, 30, 45, 50])
        e = (h * 60 + m + dh * 60 + dm)
        eh, em = divmod(e, 60)
        dur = f'{dh} hour{"s" if dh != 1 else ""} {dm} minutes' if dh else f'{dm} minutes'
        p = f'A film starts at {h}:{m:02d} p.m. It lasts {dur}. When does it end?'
        return mk('g4_wp', g, lv, p, {'type': 'digits', 'value': f'{eh}:{em:02d}', 'unit': 'p.m.'},
                  calc=dict(kind='end', start=[h, m], d=dh * 60 + dm), read=p,
                  mistakes=f'{h + dh}:{m + dm}: added the minutes past 60.', say='Add the hours, then the minutes. 60 minutes make 1 hour.',
                  stuck='Use a time line: jump the hours, then the minutes.', ell='Say: "starts, lasts, ends".', tier2='Move the hands on a clock.',
                  steps=[(f'Start {h}:{m:02d}.', f'{h}:{m:02d}'), (f'Add {dur}.', f'{eh}:{em:02d}'), ('It ends at', f'{eh}:{em:02d} p.m.')])
    mins = rng.choice([25, 30, 35, 40, 45, 50]); days = rng.randint(3, 7)
    p = f'Practice is {mins} minutes each day. How many minutes in {days} days?'
    return _wp(g, lv, p, mins * days, 'minutes', dict(kind='total', a=mins, b=days), f'{mins + days}: added.', [('Multiply.', f'{mins} × {days} = {mins * days}')])


def _wp(g, lv, p, ans, unit, calc, mis, steps, prefix=None):
    return mk('g4_wp', g, lv, p, dg(ans, unit, prefix), calc=calc, read=spoken(p), mistakes=mis,
              say='Read it twice. Draw a bar model. Choose +, −, × or ÷.', stuck='Write what you know and what you want to find.',
              ell='Say the question in your own words. Point to the numbers.', tier2='Act it out or draw a bar model.',
              steps=[('Find the numbers and the unit.', '')] + steps)


# ---------------------------------------------------------------- skills, make, review
SKILLS = {
    'g4_area_rect': 'area of a rectangle: count squares on a grid, length × width, a missing side, a word problem',
    'g4_area_comp': 'area of an L-shaped compound shape: split into A and B, or the whole minus the cut-out',
    'g4_est_area': 'estimate area: whole and half squares; the best estimate for a curved shape',
    'g4_perim_rect': 'perimeter of a rectangle or square; a missing side from the perimeter',
    'g4_perim_poly': 'perimeter of a polygon: add every side; regular polygons (n × side); a side from the perimeter',
    'g4_perim_rectil': 'perimeter of a rectilinear shape: on a grid, missing sides first, a missing side',
    'g4_conv_len': 'convert mm, cm, m and km (× and ÷ 10, 100, 1,000)',
    'g4_conv_time': 'convert seconds, minutes, hours, days, weeks, months and years',
    'g4_timetable': 'read a bus timetable: when a bus gets to a stop; how long a journey takes',
    'g4_cmp_vol': 'compare the volumes of cube shapes (circle the greater or smaller)',
    'g4_cubic_cm': 'volume in cm³ by counting cubes (hidden cubes in a cuboid)',
    'g4_est_vol': 'estimate volume: cubes in 1 layer × layers; the best estimate for a real object',
    'g4_est_cap': 'estimate capacity from how full a glass is; cups in a bottle; the best estimate',
    'g4_kg_km': 'convert kg and g, km and m (× and ÷ 1,000)',
    'g4_mm_ml': 'convert m and mm, L and mL (× and ÷ 1,000)',
    'g4_cust_cap': 'customary capacity: cups, pints, quarts and gallons',
    'g4_cust_lw': 'customary length and weight: inches, feet, yards; ounces and lb',
    'g4_met_imp': 'metric and imperial: 1 inch ≈ 2.5 cm, 1 kg ≈ 2.2 lb, 1 mile ≈ 1.6 km; feet and inches',
    'g4_wp': 'measurement word problems: distance, time, mass, money and capacity',
}
RULES = [('compound', 'g4_area_comp'), ('area of rectangles', 'g4_area_rect'), ('estimate area', 'g4_est_area'),
         ('timetable', 'g4_timetable'), ('compare volume', 'g4_cmp_vol'), ('metric and imperial', 'g4_met_imp'),
         ('units of length', 'g4_conv_len'), ('units of time', 'g4_conv_time'), ('cubic', 'g4_cubic_cm'),
         ('customary capacity', 'g4_cust_cap'), ('customary length', 'g4_cust_lw'), ('estimate capacity', 'g4_est_cap'),
         ('estimate volume', 'g4_est_vol'), ('kilograms and kilomet', 'g4_kg_km'), ('word problems', 'g4_wp'),
         ('millimet', 'g4_mm_ml'), ('perimeter of polygons', 'g4_perim_poly'), ('perimeter of rectangles', 'g4_perim_rect'),
         ('rectilinear', 'g4_perim_rectil')]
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


# long-term review of Grade 4 content (a Grade 5 paper's "Before" card, or a Grade 4 paper's own review): short cards
REVIEW = {'length': 'G4', 'mass': 'G4', 'capacity': 'G4', 'time': 'G4', 'money': 'G4'}


def review(domain, grade, level, rng):
    s = sup(level)
    if domain == 'length':
        pick = rng.choice(['len', 'len', 'us', 'per'])
        if pick == 'per':
            w, h = (rng.randint(3, 8), rng.randint(2, 5)) if s else (rng.randint(6, 15), rng.randint(3, 9))
            if w == h: w += 1
            p = f'A rectangle is {w} cm by {h} cm. Find the perimeter.'
            return mk('g4_perim_rect', grade, level, p, dg(2 * (w + h), 'cm'), calc=dict(w=w, h=h, words=True), read=p,
                      mistakes=f'{w + h}: added only 2 sides. {w * h}: found the area.', say='Add all 4 sides.', stuck=f'{w} + {h} + {w} + {h}',
                      ell='Say: "around".', tier2='Draw the rectangle and label every side.',
                      steps=[('Add all 4 sides.', f'{w} + {h} + {w} + {h} = {2 * (w + h)}')])
        pairs = LEN if pick == 'len' else [('ft', 'in', 12), ('yd', 'ft', 3)]
        return _rv_conv('g4_conv_len' if pick == 'len' else 'g4_cust_lw', grade, level, rng, pairs)
    if domain == 'mass':
        return _rv_conv('g4_kg_km', grade, level, rng, [('kg', 'g', 1000)]) if rng.random() < .6 else \
            _rv_conv('g4_cust_lw', grade, level, rng, [('lb', 'oz', 16)])
    if domain == 'capacity':
        return _rv_conv('g4_mm_ml', grade, level, rng, [('L', 'mL', 1000)]) if rng.random() < .5 else \
            _rv_conv('g4_cust_cap', grade, level, rng, CAP_US)
    if domain == 'time':
        return _rv_conv('g4_conv_time', grade, level, rng, TIME[:3] if s else TIME)
    if domain == 'money':
        nm = rng.choice(NAMES)
        if s:
            paid, price = 20, rng.randint(5, 15)
        else:
            paid = rng.choice([50, 100]); price = rng.randint(paid // 4, paid - 1)
        p = f'{nm} pays QR {paid} for a book that costs QR {price}. Find the change.'
        return _wp(grade, level, p, paid - price, None, dict(kind='money', a=paid, b=price), f'{paid + price}: added.',
                   [('Paid − cost.', f'{paid} − {price} = {paid - price}')], prefix='QR')
    raise NotImplementedError(f'{domain} {grade}')


def _rv_conv(skill, g, lv, rng, pairs):
    big, small, f = rng.choice(pairs)
    if sup(lv):
        return conv(skill, g, lv, rng, big, small, f, 'down', k=rng.randint(2, 4))
    form = rng.choice(['down', 'up'])
    return conv(skill, g, lv, rng, big, small, f, form, k=rng.randint(2, 9))


# ---------------------------------------------------------------- solve: work the answer out again
def _attr(el, name):
    m = re.search(rf'\b{name}="([^"]*)"', el)
    return m.group(1) if m else None


def shp(svg):
    """(corners in units, units) of the polygon.shp in a drawing."""
    el = re.search(r'<polygon class="shp"[^>]*>', svg).group(0)
    u = float(_attr(el, 'data-u'))
    pts = [tuple(float(v) / u for v in p.split(',')) for p in _attr(el, 'points').split()]
    return pts


def area_of(svg):
    if 'class="shp"' in svg: return _poly_area(shp(svg))
    return len(re.findall(r'<rect class="ac"', svg))


def grid_perim(svg):
    cells = set()
    for el in re.findall(r'<rect class="ac"[^>]*>', svg):
        c = float(_attr(el, 'data-c'))
        cells.add((round(float(_attr(el, 'x')) / c), round(float(_attr(el, 'y')) / c)))
    return sum(1 for x, y in cells for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if (x + dx, y + dy) not in cells)


def side_len(P, i):
    (a, b), (c, d) = P[i], P[(i + 1) % len(P)]
    return math.hypot(c - a, d - b)


def meas(v):
    """a length or area measured from the drawing, to the nearest half unit (the drawing is to 0.001 px)."""
    return out(Fraction(round(v * 2), 2))


def n_cubes(svg):
    return svg.count('<g class="cu">')


def out(v):
    return nf(Fraction(v).limit_denominator(1000)) if not isinstance(v, float) else nf(Fraction(round(v, 6)).limit_denominator(1000))


def conv_solve(c):
    f = Fraction(c['f'])
    form = c['form']
    if form == 'down': return out(c['k'] * f)
    if form == 'up': return out(Fraction(c['n']) / f)
    if form == 'mixed': return out(c['k'] * f + c['r'])
    if form == 'rem': return out((c['k'] * f + c['r']) % f)
    if form == 'xdown': return out(Fraction(c['x']) * f)
    return out(Fraction(c['x']) / f)


def solve(it):
    sk, c, a, pic = it['skill'], it['calc'], it['answer'], it.get('picture', '')
    opts = a.get('options', [])
    if sk not in SKILLS: return base.solve(it)
    if 'form' in c and 'f' in c: return conv_solve(c)
    if sk == 'g4_area_rect':
        if pic and c.get('q') == 'side':
            P = shp(pic); return meas(max(y for _, y in P) - min(y for _, y in P))
        if pic: return meas(area_of(pic))
        return out(c['w'] * c['h'])
    if sk in ('g4_area_comp',):
        return meas(area_of(pic))
    if sk == 'g4_est_area':
        if a['type'] == 'digits': return meas(area_of(pic))
        el = re.search(r'<ellipse class="blob"[^>]*>', pic).group(0)
        cc = float(_attr(el, 'data-c'))
        A = math.pi * float(_attr(el, 'rx')) * float(_attr(el, 'ry')) / cc / cc
        vals = [float(re.search(r'about ([\d,]+)', o).group(1).replace(',', '')) for o in opts]
        return min(range(len(vals)), key=lambda i: abs(vals[i] - A))
    if sk in ('g4_perim_rect', 'g4_perim_poly', 'g4_perim_rectil'):
        if c.get('words'): return out(2 * (c['w'] + c['h']))
        if 'rect class="ac"' in pic: return out(grid_perim(pic))
        P = shp(pic)
        if c.get('q') == 'side' and sk == 'g4_perim_rect': return meas(max(y for _, y in P) - min(y for _, y in P))
        if c.get('q') == 'side': return meas(side_len(P, c['i']))
        if 'P' in c and sk == 'g4_perim_poly': return meas(_perim(P) / len(P))
        return meas(_perim(P))
    if sk in ('g4_cubic_cm',): return out(n_cubes(pic))
    if sk == 'g4_est_vol':
        if pic: return out(n_cubes(pic))
        if a['type'] == 'choice':
            v = {t: v for t, v, _ in THINGS_V}[c['thing']]
            return [o.replace(',', '') for o in opts].index(f'{v} cm³')
        return out(c['layer'] * c['layers'])
    if sk == 'g4_cmp_vol':
        v = [n_cubes(o) for o in opts]
        return v.index(max(v) if c['want'] == 'greater' else min(v))
    if sk == 'g4_est_cap':
        if pic:
            cont = re.search(r'<rect class="cont"[^>]*>', pic).group(0); wat = re.search(r'<rect class="water"[^>]*>', pic).group(0)
            frac = Fraction(float(_attr(wat, 'height')) / float(_attr(cont, 'height'))).limit_denominator(12)
            inside = int(re.search(r'class="inl"[^>]*>([\d,]+) mL<', pic).group(1).replace(',', ''))
            return out(inside / frac)
        if a['type'] == 'choice':
            return opts.index({t: v for t, v, _ in THINGS_C}[c['thing']])
        return out(c['cup'] * c['k'])
    if sk == 'g4_met_imp':
        if 'ft' in c: return out(c['ft'] * 12 + c['inch'])
        F = Fraction(c['fact'])
        return out(c['n'] * F if c['dir'] == 'ab' else Fraction(c['n']) / F)
    if sk == 'g4_timetable':
        col = c['bus'] + 1
        def mins(s): hh, mm = s.split(':'); return int(hh) * 60 + int(mm)
        t0, t1 = mins(c['rows'][c['a']][col]), mins(c['rows'][c['b']][col])
        return str(t1 - t0) if c['q'] == 'dur' else f'{t1 // 60:02d}:{t1 % 60:02d}'
    if sk == 'g4_wp':
        k = c['kind']
        if k == 'end':
            t = c['start'][0] * 60 + c['start'][1] + c['d']
            return f'{t // 60}:{t % 60:02d}'
        x, y = c['a'], c['b']
        return out({'dist': x + y, 'mass': x - y, 'money': x - y, 'cups': Fraction(x, y), 'total': x * y}[k])
    raise KeyError(sk)
