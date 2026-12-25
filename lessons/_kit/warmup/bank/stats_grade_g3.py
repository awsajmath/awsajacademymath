"""Statistics bank, Grade 3 lessons (warmups-all, Phase 2). The per-grade module for stats at G3 (bank/__init__.py,
PER-GRADE MODULES): skill_of, make and solve for all 5 G3 stats lessons. stats_grade_g4.py and stats_grade_g5.py reuse
the line graph and line plot generators here, at their own grade's numbers.

Each lesson gets a skill that matches what its page teaches (lessons/_kit/defs/g3_*.py, WRM Year 3 and 4, CCSS 3.MD.B):
  fracplot   Build a line plot from inch measurements (3.MD.B.4): a line plot in halves or quarters of an inch (G4:
             eighths, G5: quarters, eighths, liters and kilograms): how many at a length, how many longer than, the most
             common length, longest minus shortest, the total of one column
  barcmp     Comparison, sum and difference (3.MD.B.3): a bar chart: how many more, how many fewer, two together, in all
  charts     Interpret charts (3.MD.B.3): a scaled picture graph or bar chart (bank/stats.py readpicto and readbar at G3)
  drawline   Draw line graphs: the missing number on the scale, the best scale for the data, circle the right point
  readline   Interpret line graphs: read a value, when was it, how much warmer / how much it grew, when was it hottest
Support: smaller numbers, fewer points, every scale line labeled, 2 options where there is a choice.

Line graphs are drawn so their labels print at 3.5 mm or more (stats_grade_g3_draw.py, min_h_mm 40). solve() reads the
drawing back (points against the printed scale, X marks over the printed check labels, bars against the scale) and works
the answer out again.
"""
from fractions import Fraction as Fr

from .. import items as I
from . import stats as base
from . import stats_draw as D
from . import stats_grade_g3_draw as P

S = base.S
G = I.G_ORDER

SKILLS = {
    'fracplot': 'a line plot of lengths in halves, quarters or eighths: how many, the most, longest minus shortest, a total',
    'barcmp': 'a bar chart: how many more, how many fewer, two together, how many in all',
    'charts': 'read a scaled picture graph or bar chart (key or scale of 2, 5, 10)',
    'drawline': 'drawing a line graph: the missing scale number, the best scale, circle the right point',
    'readline': 'read a line graph: a value, when, how much warmer or how much it grew, the hottest',
    'drawscaled': 'draw a scaled picture graph or bar graph (key or scale of 2, 5, 10): the row of circles, how many circles, the scale',
}
TITLES = {'build a line plot from inch measurements': 'fracplot', 'comparison, sum and difference': 'barcmp',
          'interpret charts': 'charts', 'draw scaled picture and bar graphs': 'drawscaled', 'draw line graphs': 'drawline', 'interpret line graphs': 'readline'}


def skill_of(title, grade):
    t = title.lower().strip()
    if t in TITLES: return TITLES[t]
    return base.skill_of(title, grade)


def make(skill, grade, level, rng, title=''):
    if skill in GEN: return GEN[skill](grade, level, rng)
    return base.make(skill, grade, level, rng, title)


# ---------------------------------------------------------------- helpers
def mk(skill, g, lv, prompt, answer, pic='', *, calc, steps, mistakes, say, stuck, ell, tier2, min_h=None, read=None, focus=True):
    it = I.item(skill, g, lv, prompt, answer, pic, focus, read, mistakes, say, stuck, calc)
    it['teacher'].update(ell=ell, tier2=tier2)
    it['steps'] = steps
    if pic or (answer['type'] == 'circle' and any(str(o).startswith('<svg') for o in answer['options'])):
        it['min_h_mm'] = min_h or 30
    return it


def dg(v, unit=None):
    v = int(v) if float(v) == int(v) else v
    d = {'type': 'digits', 'value': f'{v:,}' if isinstance(v, int) else str(v)}
    if unit: d['unit'] = unit
    return d


def frs(v):
    """a Fraction as printed: '3/4', '1 1/2', or a whole number '2'."""
    v = Fr(v)
    w, f = divmod(v.numerator, v.denominator)
    if not f: return str(w)
    return f'{w} {f}/{v.denominator}' if w else f'{f}/{v.denominator}'


def fans(v, unit=None):
    """a fraction answer box, or digits when the value is whole."""
    v = Fr(v)
    if v.denominator == 1: return dg(int(v), unit)
    return {'type': 'fraction', 'value': frs(v)}


def mis(ans, pairs):
    out, seen = [], {str(ans)}
    for v, why in pairs:
        if v is None or (isinstance(v, (int, float, Fr)) and v < 0) or str(v) in seen: continue
        seen.add(str(v)); out.append(f'{v}: {why}.')
    return ' '.join(out)


def num(v):
    v = float(v)
    if abs(v - round(v)) > 1e-9: return f'{v:g}'
    v = int(round(v))
    return f'{v:,}'


def gi(grade): return G.index(grade)       # G3 4, G4 5, G5 6


# ---------------------------------------------------------------- line graphs: contexts
LCTX = {
    'temp': dict(xl=['8', '9', '10', '11', '12', '1'], xt="Time (o'clock)", unit='°C', shape='any', xs="{x} o'clock",
                 value='How warm was it at {x}?', diff='How much warmer was it at {a} than at {b}?',
                 when='When was it {v} °C?', most='When was it hottest?', stmt='It was {v} °C at {x}.', steps={'sup': [5], 'core': [5]}),          # 10 to 40 °C: real weather
    'plant': dict(xl=['1', '2', '3', '4', '5', '6'], xt='Day', unit='cm', shape='up', xs='day {x}',
                  value='How tall was the plant on {x}?', diff='How much did the plant grow from {b} to {a}?',
                  when='When was the plant {v} cm tall?', stmt='The plant was {v} cm on {x}.', opt='Day {x}',
                  steps={'sup': [1, 2], 'core': [2, 5], 'big': [5, 10]}),
    'bike': dict(xl=['0', '1', '2', '3', '4', '5'], xt='Hours', unit='km', shape='flat', xs='{x} hours', one='1 hour',
                 value='How far had the bike gone after {x}?', diff='How far did the bike go from {b} to {a}?',
                 when='When had the bike gone {v} km?', when_unit='hours', stmt='After {x} the bike had gone {v} km.',
                 steps={'sup': [2, 5], 'core': [5, 10], 'big': [10, 20]}),
    'tank': dict(xl=['0', '1', '2', '3', '4', '5'], xt='Minutes', unit='L', shape='down', xs='{x} minutes', one='1 minute',
                 value='How much water was left at {x}?', diff='How much water leaked out from {b} to {a}?',
                 when='When were there {v} L left?', when_unit='minutes', stmt='After {x} the tank had {v} L.',
                 steps={'sup': [1, 2, 5], 'core': [5, 10], 'big': [10, 20, 50]}),
    'doha': dict(xl=['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'], xt='Month', unit='°C', shape='up', xs='{x}',
                 full=['January', 'February', 'March', 'April', 'May', 'June'],
                 value='What was the temperature in Doha in {x}?', diff='How much warmer was Doha in {a} than in {b}?',
                 when='Which month was {v} °C?', most='Which month was the hottest?', stmt='It was {v} °C in {x}.',
                 steps={'sup': [5], 'core': [5]}),                 # 10 to 40 °C
    'cars': dict(xl=['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'], xt='Month', unit='Cars', shape='any', xs='{x}',
                 full=['January', 'February', 'March', 'April', 'May', 'June'],
                 value='How many cars were sold in {x}?', diff='How many more cars were sold in {a} than in {b}?',
                 when='In which month were {v} cars sold?', most='Which month had the most car sales?', stmt='{v} cars were sold in {x}.',
                 steps={'sup': [10], 'core': [50, 100], 'big': [100, 500]}),
}
GRADE_CTX = {'G3': ['temp', 'plant', 'bike', 'tank'], 'G4': ['temp', 'plant', 'bike', 'tank', 'doha', 'cars'],
             'G5': ['plant', 'bike', 'tank', 'doha', 'cars']}


def xsay(c, xl, j):
    """the words for x position j: "10 o'clock", "day 3", "2 hours", "March"."""
    x = xl[j]
    if 'full' in c: return c['full'][j]
    if x == '0' and 'one' in c: return 'the start'
    if x == '1' and 'one' in c: return c['one']
    return c['xs'].format(x=x)


def xopt(c, xl, j):
    if 'full' in c: return c['full'][j]
    if 'opt' in c: return c['opt'].format(x=xl[j])
    return xsay(c, xl, j)


def line_data(ck, grade, sup, rng, n=None):
    """(x labels, values, step, top) for a line graph context at this grade. Values sit on a line, or halfway
    between 2 lines on G4 and G5 Core (an even step)."""
    c = LCTX[ck]
    big = gi(grade) >= gi('G4') and not sup
    step = rng.choice(c['steps']['sup' if sup else 'big' if big and 'big' in c['steps'] else 'core'])
    n = n or (4 if sup else rng.choice([5, 6]))
    if 'full' in c: n = min(n, 5)                         # month names need the room
    half = big and step % 2 == 0 and step >= 10 and rng.random() < .5
    lo_k = 2 if ck in ('temp', 'doha') and step == 5 else 0
    k = rng.randint(max(n + 1, 5), 6 if sup else 8)
    top = step * k
    unit = Fr(step, 2) if half else Fr(step)
    pool = [unit * m for m in range(1, int(top / unit) + 1) if unit * m >= step * lo_k]
    sh = c['shape']
    for _ in range(200):
        if sh == 'up':
            ys = sorted(rng.sample(pool, n))
        elif sh == 'down':
            ys = sorted(rng.sample(pool, n), reverse=True)
            if rng.random() < .3: ys[-1] = Fr(0)                 # the tank is empty at the end
        elif sh == 'flat':
            inc = sorted(rng.sample(pool, n - 2))
            f = rng.randrange(len(inc))
            ys = [Fr(0)] + inc[:f + 1] + [inc[f]] + inc[f + 1:]
        else:
            ys = rng.sample(pool, n)
            if max(ys) - min(ys) < 2 * step: continue
        if max(ys) <= top and (sh != 'any' or len(set(ys)) == n): break
    ys = [int(v) if v.denominator == 1 else float(v) for v in map(Fr, ys)]
    xl = c['xl'][:n]
    return xl, ys, step, top


def _read_step(c, xl, ys, j):
    return S(f'Find {xsay(c, xl, j)}. Go up to the point, then across to the scale.', f'{num(ys[j])} {c["unit"] if c["unit"] != "Cars" else "cars"}')


def readline(grade, level, rng):
    sup = level == 'Support'
    ck = rng.choice(GRADE_CTX[grade] if not sup else [k for k in GRADE_CTX[grade] if k != 'cars'])
    c = LCTX[ck]
    xl, ys, step, top = line_data(ck, grade, sup, rng)
    n = len(ys)
    unit = c['unit'] if c['unit'] != 'Cars' else None
    uw = c['unit'] if c['unit'] != 'Cars' else 'cars'
    uniq = [j for j in range(n) if ys.count(ys[j]) == 1]
    kinds = ['value', 'value', 'when'] if sup else ['value', 'diff', 'diff', 'when'] + (['most'] if 'most' in c else [])
    q = rng.choice(kinds)
    pic = P.line_graph(xl, ys, step, top, c['xt'], c['unit'])
    calc = dict(ctx=ck, q=q, ys=ys)
    if q == 'value':
        j = rng.choice(range(1, n) if c['shape'] in ('flat', 'down') else range(n))
        p = c['value'].format(x=xsay(c, xl, j))
        ans = dg(ys[j], unit)
        calc['j'] = j
        steps = [S(f'The scale goes up in {step}s.', ', '.join(num(step * m) for m in range(4)) + ' …'), _read_step(c, xl, ys, j),
                 S(f'The answer is {num(ys[j])} {uw}.', num(ys[j]))]
        wrong = mis(num(ys[j]), [(num(ys[j] + step), 'read the next line up'), (num(ys[j] - step), 'read the line below'),
                                 (num(ys[j - 1]) if j else None, 'read the point next to it')])
    elif q == 'diff':
        if c['shape'] in ('up', 'flat'):
            pairs = [(a, b) for a in range(n) for b in range(a) if ys[a] > ys[b]]
        elif c['shape'] == 'down':
            pairs = [(a, b) for a in range(n) for b in range(a) if ys[b] > ys[a]]
        else:
            pairs = [(a, b) for a in range(n) for b in range(n) if ys[a] > ys[b]]
        a, b = rng.choice(pairs)
        if c['shape'] == 'down':
            d = ys[b] - ys[a]
            p = c['diff'].format(a=xsay(c, xl, a), b=xsay(c, xl, b))
        else:
            d = ys[a] - ys[b]
            p = c['diff'].format(a=xsay(c, xl, a), b=xsay(c, xl, b))
        ans = dg(d, unit)
        calc.update(a=a, b=b)
        big, small = (ys[b], ys[a]) if c['shape'] == 'down' else (ys[a], ys[b])
        steps = [_read_step(c, xl, ys, a), _read_step(c, xl, ys, b), S('Subtract the smaller from the greater.', f'{num(big)} − {num(small)} = {num(d)}'),
                 S(f'The answer is {num(d)} {uw}.', num(d))]
        wrong = mis(num(d), [(num(big), 'read one point, not the difference'), (num(big + small), 'added'), (num(d + step), 'misread a point by one line')])
    elif q == 'when':
        j = rng.choice([x for x in uniq if ys[x] > 0 and (x > 0 or c['shape'] not in ('flat', 'down'))])
        p = c['when'].format(v=num(ys[j]))
        calc['v'] = ys[j]
        if 'when_unit' in c:
            ans = dg(int(xl[j]), c['when_unit'])
            wrong = mis(xl[j], [(num(ys[j]), 'wrote the value, not the time'), (str(int(xl[j]) + 1), 'read the next point')])
        else:
            others = [x for x in range(n) if x != j]
            picks = rng.sample(others, 1 if sup else 2) + [j]
            picks.sort()
            opts = [xopt(c, xl, x) for x in picks]
            ans = {'type': 'choice', 'options': opts, 'right': opts.index(xopt(c, xl, j))}
            calc['opts'] = opts
            wrong = 'Read the scale value as the time. Read the point next to the right one.'
        steps = [S(f'Find {num(ys[j])} on the scale.', num(ys[j])), S('Go across to the line, then down to the bottom.', xl[j]),
                 S(f'The answer is {xopt(c, xl, j)}.', xl[j])]
    else:
        j = max(range(n), key=lambda x: ys[x])
        others = [x for x in range(n) if x != j]
        picks = sorted(rng.sample(others, 2) + [j])
        opts = [xopt(c, xl, x) for x in picks]
        ans = {'type': 'choice', 'options': opts, 'right': opts.index(xopt(c, xl, j))}
        p = c['most']
        calc['opts'] = opts
        steps = [S('Find the highest point on the line.', num(ys[j])), S('Go down to the bottom and read it.', xl[j]),
                 S(f'The answer is {xopt(c, xl, j)}.', xl[j])]
        wrong = 'Picked the last point, or the lowest point.'
    return mk('readline', grade, level, p, ans, pic, calc=calc, steps=steps, mistakes=wrong, min_h=P.LG_MIN_H,
              say='Find the point. Go across to the scale to read its value, or down to read when.',
              stuck=f'If stuck, say or show: lay a ruler across from the point to the scale; the scale goes up in {step}s (reading a line graph).',
              ell='Point to the bottom: "time". Point to the side: "the scale". Students repeat. Accept pointing at the answer.',
              tier2='Put a finger on the point. Slide one finger across to the scale and one down to the bottom.')


# ---------------------------------------------------------------- drawing line graphs
SETS = [[(1, 10), (10, 100), (100, 1000)], [(2, 20), (5, 50), (10, 100)], [(10, 100), (50, 500), (100, 1000)]]


def scale_text(st, top): return f'0 to {top:,} in {st}s'


def drawline(grade, level, rng):
    sup = level == 'Support'
    q = rng.choice(['box', 'plot'] if sup else ['box', 'plot', 'best'])
    if q == 'best':
        sets = SETS[:2] if grade == 'G3' else SETS
        opts_n = rng.choice(sets)
        r = rng.randrange(3)
        st, top = opts_n[r]
        lo = opts_n[r - 1][1] if r else top // 2
        while True:
            data = rng.sample([v for v in range(st, top + 1, st) if v <= top], 4)
            if max(data) > lo and len(set(data)) == 4: break
        data.sort()
        opts = [scale_text(*o) for o in opts_n]
        dtxt = ', '.join(f'{v:,}' for v in data[:-1]) + f' and {data[-1]:,}'
        return mk('drawline', grade, level, f'The data is {dtxt}. Which scale is best?', {'type': 'choice', 'options': opts, 'right': r},
                  calc=dict(q='best', data=data),
                  steps=[S('Find the greatest number.', f'{data[-1]:,}'), S('The scale must go up to it.', f'{data[-1]:,} or more'),
                         S('Pick the scale that just fits it, with no more than 10 jumps.', opts[r]), S(f'The answer is {opts[r]}.', opts[r])],
                  mistakes='The scale that is too short does not reach the greatest number. The scale that is far too big makes the line flat and hard to read.',
                  say='The scale must reach the greatest number, and the points should use most of the graph.',
                  stuck='If stuck, say or show: count up each scale to its top number; does it reach the greatest data number? (choosing a scale)',
                  ell='Say: "greatest number". Point to it. Then point to each scale and say its top number.',
                  tier2='Write each scale as a skip count on a strip. Hold each strip next to the greatest number.')
    ck = rng.choice([k for k in GRADE_CTX[grade] if not (sup and k == 'cars')])
    c = LCTX[ck]
    xl, ys, step, top = line_data(ck, grade, sup, rng)
    uw = c['unit'] if c['unit'] != 'Cars' else 'cars'
    if q == 'box':
        k = top // step
        miss = rng.randint(2, k - 1)
        a = miss * step
        pic = P.line_graph(xl, ys, step, top, c['xt'], c['unit'], missing=miss)
        return mk('drawline', grade, level, 'What number goes in the box?', dg(a), pic, calc=dict(q='box', ctx=ck), min_h=P.LG_MIN_H,
                  steps=[S('Read 2 numbers next to each other on the scale.', f'{num(step)} → {num(2 * step)}' if miss > 2 else f'{num(3 * step)} → {num(4 * step)}'),
                         S(f'The scale goes up in {step}s.', f'+{step}'), S('Count up to the box.', ', '.join(num(step * m) for m in range(miss + 1))),
                         S(f'The missing number is {a:,}.', f'{a:,}')],
                  mistakes=mis(f'{a:,}', [(f'{miss}', 'counted the lines in 1s'), (f'{a + step:,}', 'counted one line too many'), (f'{a - step:,}', 'counted one line too few')]),
                  say=f'A scale goes up in equal steps. This one goes up in {step}s.',
                  stuck=f'If stuck, say or show: counting in {step}s from 0 on a number line standing up (a scale has equal steps).',
                  ell='Point up the scale and count together. Stop at the box: "What comes next?"',
                  tier2=f'Give a number track in {step}s. Lay it beside the scale and match each line.')
    n = len(ys)
    h = rng.randrange(1, n)
    v = ys[h]
    pool = [w for w in (v + step, v - step, v + 2 * step, v - 2 * step) if 0 <= w <= top and w != v]
    wr = rng.sample(pool[:3], 1 if sup else 2)
    vals = sorted([v] + wr, reverse=True)
    letters = 'ABC'[:len(vals)]
    cands = list(zip(letters, vals))
    right = vals.index(v)
    pic = P.line_graph(xl, ys, step, top, c['xt'], c['unit'], hide=h, cands=cands)
    x = xsay(c, xl, h)
    p = c['stmt'].format(v=num(v), x=x) + ' Circle the right point.'
    return mk('drawline', grade, level, p, {'type': 'circle', 'options': [I.big(l, 30) for l in letters], 'right': right}, pic,
              calc=dict(q='plot', v=v, ctx=ck), min_h=P.LG_MIN_H,
              steps=[S(f'Find {x} at the bottom.', xl[h]), S(f'Find {num(v)} on the scale. The scale goes up in {step}s.', num(v)),
                     S('Go up from the bottom and across from the scale. The point is where they meet.', letters[right]),
                     S(f'The answer is {letters[right]}.', letters[right])],
              mistakes='A point one line too high or too low: misread the scale. A point at the number of lines: counted the scale in 1s.',
              say=f'Go up from {x}. Go across from {num(v)} on the scale. The point goes where they meet.',
              stuck=f'If stuck, say or show: count up the scale in {step}s to {num(v)}, then slide across to the line above {xl[h]} (plotting a point).',
              ell=f'Point to {xl[h]}, then to {num(v)} on the scale. Say: "up, across, meet."',
              tier2='Use 2 strips of paper: one standing up from the bottom label, one lying across from the scale. Circle where they cross.')


# ---------------------------------------------------------------- line plot with fractions
FP = {
    'len': dict(objs=['crayons', 'shells', 'straws', 'ribbons', 'leaves', 'pencils', 'bugs'], unit='inches',
                value='How many {o} are {L} long?', more='How many {o} are longer than {L}?',
                diff='How much longer is the longest one than the shortest one?', most='What is the most common length?',
                total='Find the total length of the {o} that are {L} long.'),
    'cup': dict(objs=['cups'], unit='liters', value='How many cups hold {L} of water?', more='How many cups hold more than {L}?',
                diff='How much more is in the fullest cup than in the emptiest cup?', total='Find the total water in the {L} cups.'),
    'bag': dict(objs=['bags'], unit='kilograms', value='How many bags weigh {L}?', more='How many bags weigh more than {L}?',
                diff='How much heavier is the heaviest bag than the lightest bag?', total='Find the total mass of the {L} bags.'),
}


SING = {'crayons': 'crayon', 'shells': 'shell', 'straws': 'straw', 'ribbons': 'ribbon', 'leaves': 'leaf', 'pencils': 'pencil', 'bugs': 'bug'}


def ft(v, d, simp):
    """a value as the line plot prints it: simplest form, or (G4) over the plot's denominator: 6/8, 1 2/8."""
    v = Fr(v)
    if simp or v.denominator == 1: return frs(v)
    w = v.numerator // v.denominator
    n = (v - w) * d
    if n.denominator != 1: return frs(v)
    return f'{w} {n.numerator}/{d}' if w else f'{n.numerator}/{d}'


def fta(v, d, simp, unit=None):
    """the answer box for a value: digits when whole, else a fraction as the plot prints it."""
    v = Fr(v)
    if v.denominator == 1: return dg(int(v), unit)
    return {'type': 'fraction', 'value': ft(v, d, simp)}


def lword(kind, v, d=8, simp=True):
    s = ft(v, d, simp)
    if kind == 'cup': return f'{s} L'
    if kind == 'bag': return f'{s} kg'
    return f'{s} inch' if v <= 1 else f'{s} inches'


def _fp_setup(grade, sup, rng):
    """(denominator, lo, hi, simplify labels, kind)."""
    if grade == 'G3':
        return (2, Fr(rng.choice([0, 1])), None, True, 'len') if sup else (4, Fr(rng.choice([0, 1])), None, True, 'len')
    if grade == 'G4':
        return (4, Fr(0), Fr(1), False, 'len') if sup else (8, Fr(0), Fr(1), False, 'len')
    kind = rng.choice(['len', 'len', 'cup', 'bag'])
    if sup: return (4, Fr(0), Fr(1), True, kind)
    d = rng.choice([4, 8])
    return (d, Fr(0), Fr(2) if d == 4 else Fr(1), True, kind)


def fracplot(grade, level, rng):
    sup = level == 'Support'
    d, lo, hi, simp, kind = _fp_setup(grade, sup, rng)
    if hi is None: hi = lo + (3 if d == 2 else 2)
    ticks = [lo + Fr(m, d) for m in range(int((hi - lo) * d) + 1)]
    use = ticks[1:] if lo == 0 else ticks
    c = FP[kind]
    o = rng.choice(c['objs'])
    total = rng.randint(5, 7) if sup else rng.randint(8, 11)
    while True:
        xs = sorted(rng.choice(use) for _ in range(total))
        cnt = {v: xs.count(v) for v in ticks}
        top = sorted(cnt.values())
        if max(top) <= 5 and top[-1] > top[-2] and max(xs) > min(xs) and (max(xs) - min(xs)).denominator > 1: break
    has = [v for v in ticks if cnt[v]]
    kinds = (['value', 'more'] if sup else ['value', 'more', 'diff'] + (['most'] if 'most' in c else []) + (['total'] if grade != 'G3' else []))
    q = rng.choice(kinds)
    calc = dict(q=q, xs=[frs(v) for v in xs], kind=kind, d=d, simp=simp)
    f = lambda v: ft(v, d, simp)
    if q == 'value':
        L = rng.choice(has)
        p = c['value'].format(o=o, L=lword(kind, L, d, simp))
        a = cnt[L]
        ans = dg(a)
        calc['L'] = frs(L)
        steps = [S(f'Find {f(L)} on the line.', f(L)), S(f'Count the Xs above {f(L)}.', ', '.join(str(i) for i in range(1, a + 1))),
                 S(f'The answer is {a}.', str(a))]
        wrong = mis(a, [(a + 1, 'counted an X twice'), (cnt.get(L + Fr(1, d)) or None, 'counted the next column'), (cnt.get(L - Fr(1, d)) or None, 'counted the next column')])
    elif q == 'more':
        L = rng.choice([v for v in has[:-1]])
        a = sum(cnt[v] for v in ticks if v > L)
        p = c['more'].format(o=o, L=lword(kind, L, d, simp))
        ans = dg(a)
        calc['L'] = frs(L)
        cols = [v for v in has if v > L]
        steps = [S(f'Find {f(L)}. Look at the columns to the right of it.', ', '.join(f(v) for v in cols)),
                 S('Count their Xs.', ' + '.join(str(cnt[v]) for v in cols) + f' = {a}'), S(f'The answer is {a}.', str(a))]
        wrong = mis(a, [(a + cnt[L], 'counted the column at ' + f(L) + ' too'), (total - a - cnt[L], 'counted the shorter ones')])
    elif q == 'diff':
        a = max(has) - min(has)
        p = f'How much longer is the longest {SING[o]} than the shortest?' if kind == 'len' else c['diff']
        ans = fta(a, d, simp)
        steps = [S('Find the X furthest right and the X furthest left.', f'{f(max(has))} and {f(min(has))}'),
                 S('Subtract.', f'{f(max(has))} − {f(min(has))} = {f(a)}'), S(f'The answer is {f(a)}.', f(a))]
        wrong = mis(f(a), [(f(max(has)), 'gave the longest, not the difference'), (str(len(has) - 1), 'counted the columns')])
    elif q == 'most':
        m = max(ticks, key=lambda v: cnt[v])
        p = c['most'] + ' Write it in inches.'
        ans = fta(m, d, simp)
        steps = [S('Find the tallest column of Xs.', f'{cnt[m]} Xs'), S('Read the number under it.', f(m)), S(f'The answer is {f(m)}.', f(m))]
        wrong = mis(f(m), [(str(cnt[m]), 'wrote how many Xs, not the length'), (f(m + Fr(1, d)), 'read the number next to the column')])
    else:
        L = rng.choice([v for v in has if cnt[v] >= 2 and v.denominator > 1] or [v for v in has if v.denominator > 1])
        a = cnt[L] * L
        p = c['total'].format(o=o, L=lword(kind, L, d, simp))
        ans = fta(a, d, simp, {'len': 'inches', 'cup': 'L', 'bag': 'kg'}[kind])
        calc['L'] = frs(L)
        steps = [S(f'Count the Xs above {f(L)}.', str(cnt[L])), S(f'Add {f(L)} that many times (or multiply).', f'{cnt[L]} × {f(L)} = {f(a)}'),
                 S(f'The answer is {f(a)}.', f(a))]
        wrong = mis(f(a), [(str(cnt[L]), 'counted the Xs only'), (f(L), 'gave one, not the total')])
    pic = P.frac_plot(lo, hi, d, xs, c['unit'], simplify=simp)
    return mk('fracplot', grade, level, p, ans, pic, calc=calc, steps=steps, mistakes=wrong, min_h=P.LP_MIN_H,
              say='Each X is one. The number under the X is its size.',
              stuck=f'If stuck, say or show: the line is split into {d} equal parts between whole numbers; count the parts to find each label (fractions on a number line).',
              ell='Point to an X: "one." Point to the number under it: "its length." Students repeat.',
              tier2='Cover the other columns with a card. Touch each X and count.')


# ---------------------------------------------------------------- bar chart: comparison, sum and difference
BC = {'fruit': ('How many fewer chose {b} than {a}?', 'How many chose {a} and {b} in all?'),
      'pets': ('How many fewer chose {b} than {a}?', 'How many chose {a} and {b} in all?'),
      'transport': ('How many fewer chose {b} than {a}?', 'How many chose {a} and {b} in all?'),
      'sport': ('How many fewer chose {b} than {a}?', 'How many chose {a} and {b} in all?'),
      'books': ('How many fewer books did {b} read than {a}?', 'How many books did {a} and {b} read in all?')}


def barcmp(grade, level, rng, kinds=None):
    sup = level == 'Support'
    n = 3 if sup else 4
    k, c, cats = base._ctx(rng, n, names_ok=not sup)
    if sup:
        step, top = 2, rng.choice([10, 12])
        vals = base._distinct(rng, 1, top // 2, n)
        vals = [v * 2 for v in vals]
    else:
        step = rng.choice([2, 5, 10])
        top = step * rng.randint(6, 10)
        vals = base._distinct(rng, step, top, n, mult=step)
    q = rng.choice(kinds or (['more', 'sum2'] if sup else ['more', 'fewer', 'sum2', 'total']))
    w = lambda x: base._w(c, x)
    rd = lambda i: S(f'{cats[i]}: go across from the top of the bar to the scale.', f'{cats[i]} = {vals[i]}')
    if q == 'read':
        i = rng.randrange(n)
        a = vals[i]
        p = c['value'].format(a=w(cats[i]))
        calc = dict(q='read', a=cats[i])
        steps = [rd(i), S(f'The answer is {a}.', str(a))]
        wrong = mis(a, [(a + step, 'read the next line'), (a - step, 'read the line below')])
    elif q in ('more', 'fewer'):
        i, j = rng.sample(range(n), 2)
        if vals[i] < vals[j]: i, j = j, i
        a = vals[i] - vals[j]
        p = c['more'].format(a=w(cats[i]), b=w(cats[j])) if q == 'more' else BC[k][0].format(a=w(cats[i]), b=w(cats[j]))
        calc = dict(q=q, a=cats[i], b=cats[j])
        steps = [rd(i), rd(j), S('Find the difference: subtract.', f'{vals[i]} − {vals[j]} = {a}'), S(f'{a} {"more" if q == "more" else "fewer"}.', str(a))]
        wrong = mis(a, [(vals[i], 'read one bar, not the difference'), (vals[i] + vals[j], 'added instead of subtracting')])
    elif q == 'sum2':
        i, j = sorted(rng.sample(range(n), 2))
        a = vals[i] + vals[j]
        p = BC[k][1].format(a=w(cats[i]), b=w(cats[j]))
        calc = dict(q='sum2', a=cats[i], b=cats[j])
        steps = [rd(i), rd(j), S('In all: add.', f'{vals[i]} + {vals[j]} = {a}'), S(f'{a} in all.', str(a))]
        wrong = mis(a, [(abs(vals[i] - vals[j]), 'subtracted instead of adding'), (max(vals[i], vals[j]), 'read one bar only')])
    else:
        a = sum(vals)
        p = c['total']
        calc = dict(q='total')
        steps = [S('Read every bar.', ', '.join(str(v) for v in vals)), S('Add them all.', ' + '.join(map(str, vals)) + f' = {a}'), S(f'{a} in all.', str(a))]
        wrong = mis(a, [(a - vals[-1], 'missed a bar'), (max(vals), 'gave the greatest, not the total')])
    calc.update(cats=cats, vals=vals)
    pic = D.bar_chart(cats, vals, step, top, H=250)       # 430 wide: on a homework card it is as tall as the width allows
    return mk('barcmp', grade, level, p, dg(a), pic, calc=calc, steps=steps, mistakes=wrong, min_h=base._min_h('readbar', pic, None),
              say=f'Read each bar on the scale (it goes up in {step}s). More or fewer: subtract. In all or together: add.',
              stuck=f'If stuck, say or show: a bar model with the two bars side by side; the difference is the gap (comparing with subtraction).',
              ell='Say: "more, fewer: subtract. In all: add." Students repeat and point to the bars.',
              tier2='Lay a ruler across from the top of each bar to the scale. Write the number on the bar.')


# ---------------------------------------------------------------- interpret charts: picture graphs and bar charts
def charts(grade, level, rng):
    """a picture graph (the base skill) or a bar chart read off its scale (drawn as barcmp draws it, a little shorter)."""
    if rng.random() < .5: return base.readpicto(grade, level, rng)
    return barcmp(grade, level, rng, kinds=['read', 'read', 'more'] if level == 'Support' else ['read', 'more', 'total'])


# ---------------------------------------------------------------- draw scaled picture graphs and bar graphs (3.MD.B.3)
DS_UNITS = ['books', 'shells', 'stickers', 'children', 'riyals']


def drawscaled(grade, level, rng):
    """the lesson's own steps: 1 circle stands for 2, 5 or 10 (whole circles only: half circles are the lesson's Harder
    level), and a bar graph scale that counts in 2s, 5s or 10s. The items keep the base skills ('drawpicto', 'scale'),
    so base.solve reads the drawing back."""
    sup = level == 'Support'
    key = rng.choice([2, 5] if sup else [2, 5, 10])
    kind = rng.choice(['row', 'row', 'scale'] if sup else ['row', 'count', 'scale'])
    S = base.S
    if kind == 'scale':
        n = 3
        k, c, cats = base._ctx(rng, n, names_ok=not sup)
        kk = rng.choice([5, 6])
        vals = [v * key for v in base._distinct(rng, 1, kk, n)]
        miss = rng.randint(2, kk - 1)
        pic = D.bar_chart(cats, vals, key, key * kk, missing=miss)
        a = miss * key
        return base._it('scale', grade, level, f'The scale counts in {key}s. What number goes in the box?', base._digits(a), pic,
                        base._mis(a, [(miss, 'counted the lines in 1s'), (a + key, 'counted one step too many'), (a - key, 'counted one step too few')]),
                        f'Read the numbers on the scale. It counts in {key}s.',
                        f'If stuck, say or show: counting in {key}s from 0 on a number track (the scale is a number line standing up).',
                        'Point up the scale and count together. Stop at the box: "What comes next?"',
                        f'Give a number track in {key}s. Lay it beside the scale and match each line.',
                        [S(f'The scale counts in {key}s.', f'+{key}'), S('Count up from 0 to the box.', ', '.join(str(key * m) for m in range(miss + 1))),
                         S(f'The missing number is {a}.', str(a))], dict(step=key), focus=True)
    unit = rng.choice([u for u in DS_UNITS if kind == 'row' or u != 'children'])
    s = rng.randint(2, 4) if sup else rng.randint(3, 6)
    v = s * key
    count_in = ', '.join(str(key * m) for m in range(1, s + 1))
    if kind == 'count':
        nm = rng.choice(['Huda', 'Ali', 'Mona', 'Omar', 'Noor', 'Ahmed'])
        has = f'{nm} has QR {v}' if unit == 'riyals' else f'{nm} has {v} {unit}'
        p = f'1 circle stands for {key} {unit}. {has}. How many circles does {nm} need?'
        return mk('drawscaled', grade, level, p, dg(s), calc=dict(key=key, target=v), focus=False,
                  steps=[S(f'1 circle stands for {key} {unit}.', str(key)), S(f'Count in {key}s to {v}.', count_in), S(f'{nm} needs {s} circles.', str(s))],
                  mistakes=mis(s, [(v, 'one circle for each: forgot the key'), (s + 1, 'counted one step too many'), (s - 1, 'counted one step too few')]),
                  say=f'Each circle is {key}. Count in {key}s to {v}. How many counts?',
                  stuck=f'If stuck, say or show: skip counting in {key}s on a number track; stop at {v} and count the jumps.',
                  ell=f'Say: "1 circle stands for {key}." Count in {key}s on fingers together.',
                  tier2=f'Give cubes in towers of {key}. Build {v}, then draw one circle for each tower.')
    opts = [s]
    for alt in ([v] if v <= 8 else []) + [s + 1, s - 1, s + 2]:
        if len(opts) < 3 and alt not in opts and alt > 0: opts.append(alt)
    rng.shuffle(opts)
    slots = max(5, max(opts))
    amount = f'QR {v}' if unit == 'riyals' else f'{v} {unit}'
    return base._it('drawpicto', grade, level, f'1 circle stands for {key} {unit}. Circle the row for {amount}.',
                    {'type': 'circle', 'options': [D.symbol_row(o, slots) for o in opts], 'right': opts.index(s), 'stack': True}, '',
                    'The row with one circle for each: forgot the key. A row with one circle more or less: miscounted.',
                    f'Each circle is {key}. Count in {key}s as you touch the circles.',
                    f'If stuck, say or show: skip counting in {key}s on a number track; stop at {v} and count the jumps.',
                    f'Say: "1 circle stands for {key}." Point to each row and count in {key}s together. Accept pointing.',
                    f'Give cubes in towers of {key}. Build {v}, then match one circle to each tower.',
                    [S(f'1 circle stands for {key} {unit}.', f'{key}'), S(f'Count in {key}s to {v}.', count_in),
                     S(f'That is {s} circles.', amount), S('Circle that row.', f'{s} circles')], dict(key=key, target=v), focus=False)


GEN = {'drawscaled': drawscaled, 'fracplot': fracplot, 'barcmp': barcmp, 'charts': charts, 'drawline': drawline, 'readline': readline}


# ---------------------------------------------------------------- solve: read the drawing back
def solve(it):
    sk, c, a = it['skill'], it['calc'], it['answer']
    pic = it.get('picture') or ''
    if sk == 'readline': return solve_readline(it)
    if sk == 'drawline': return solve_drawline(it)
    if sk == 'fracplot': return solve_fracplot(it)
    if sk == 'drawscaled':                                   # how many circles: count in the key up to the amount
        n, tot = 0, 0
        while tot < c['target']: tot += c['key']; n += 1
        if tot != c['target']: raise ValueError('not whole circles')
        return base._n(n)
    if sk == 'barcmp':
        data = dict(zip(c['cats'], D.decode_bars(pic)))
        base._check(data, c)
        q = c['q']
        if q == 'read': return base._n(data[c['a']])
        if q in ('more', 'fewer'): return base._n(data[c['a']] - data[c['b']])
        if q == 'sum2': return base._n(data[c['a']] + data[c['b']])
        return base._n(sum(data.values()))
    return base.solve(it)


def _fmt_ans(v, a, c=None):
    v = Fr(v)
    if v.denominator == 1: return f'{int(v):,}'
    if c and not c.get('simp', True):
        w = v.numerator // v.denominator
        n = (v - w) * c['d']
        if n.denominator == 1: return f'{w} {n.numerator}/{c["d"]}' if w else f'{n.numerator}/{c["d"]}'
    return frs(v)


def solve_readline(it):
    c, a = it['calc'], it['answer']
    ctx = LCTX[c['ctx']]
    pts, xl = P.decode_line(it['picture'])
    if [pts[j] for j in sorted(pts)] != c['ys']: raise ValueError(f'the graph shows {pts}, the data is {c["ys"]}')
    q = c['q']
    if q == 'value': return num(pts[c['j']])
    if q == 'diff': return num(abs(pts[c['a']] - pts[c['b']]))
    if q == 'when':
        js = [j for j, v in pts.items() if abs(v - c['v']) < 1e-9]
        if len(js) != 1: raise ValueError(f'{len(js)} points are {c["v"]}')
        if a['type'] == 'digits': return str(int(xl[js[0]]))
        return a['options'].index(xopt(ctx, xl, js[0]))
    if q == 'most':
        j = max(pts, key=lambda k: pts[k])
        if sorted(pts.values())[-1] == sorted(pts.values())[-2]: raise ValueError('two points tie for the most')
        return a['options'].index(xopt(ctx, xl, j))
    raise KeyError(q)


def solve_drawline(it):
    c, a = it['calc'], it['answer']
    if c['q'] == 'box': return num(P.decode_mbox(it['picture']))
    if c['q'] == 'plot':
        cd = P.decode_cands(it['picture'])
        hits = sorted(l for l, v in cd.items() if abs(v - c['v']) < 1e-9)
        if len(hits) != 1: raise ValueError(f'{len(hits)} points show {c["v"]}')
        letters = [I.big(l, 30) for l in 'ABC'[:len(cd)]]
        return letters.index(I.big(hits[0], 30))
    import re
    best, fits = None, []
    for i, o in enumerate(a['options']):
        m = re.fullmatch(r'0 to ([\d,]+) in (\d+)s', o)
        top, st = int(m.group(1).replace(',', '')), int(m.group(2))
        if top >= max(c['data']) and top // st <= 10: fits.append((top, i))
    return min(fits)[1]


def solve_fracplot(it):
    c, a = it['calc'], it['answer']
    data = P.decode_frac_plot(it['picture'])
    want = {}
    for s in c['xs']:
        v = _parse(s); want[v] = want.get(v, 0) + 1
    if {k: v for k, v in data.items() if v} != want: raise ValueError(f'the line plot shows {data}, the data is {want}')
    q = c['q']
    has = [v for v, n in data.items() if n]
    if q == 'value': return str(data[_parse(c['L'])])
    if q == 'more':
        L = _parse(c['L']); return str(sum(n for v, n in data.items() if v > L))
    if q == 'diff': return _fmt_ans(max(has) - min(has), a, c)
    if q == 'most':
        m = max(data, key=lambda k: data[k])
        if sorted(data.values())[-1] == sorted(data.values())[-2]: raise ValueError('two columns tie')
        return _fmt_ans(m, a, c)
    if q == 'total':
        L = _parse(c['L']); return _fmt_ans(data[L] * L, a, c)
    raise KeyError(q)


def _parse(s):
    s = str(s).strip()
    if ' ' in s:
        w, f = s.split(' '); return int(w) + Fr(f)
    return Fr(s)
