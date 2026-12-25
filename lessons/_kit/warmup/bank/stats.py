"""Statistics bank (warmups-all): tally charts, picture graphs, bar charts, line plots and two-way tables, as the G2 lessons
teach them, plus long-term review of sorting and counting (K), tally charts and picture graphs (G1) and bar charts (G2).
Contract: bank/__init__.py. Drawings and the code that reads them back: bank/stats_draw.py.

Question types are adapted from our own lessons (defs/g2_*.py: read a value, how many more, the total, the most; the
missing scale number; the picture graph row for a number) and from the usual daily-review styles; numbers, words and
drawings are our own. solve() reads the data back out of the drawing (bar heights against the drawn scale, symbols x
the key, tally marks, X marks over a check mark, the printed table cells, the objects of each kind), checks it is the data the
item was made from, and works the answer out again.
"""
import math

from .. import items as I
from . import stats_draw as D

SKILLS = {
    'tally': 'read a tally chart: how many, how many more, the total',
    'readpicto': 'read a picture graph with a key (1, 2, 5, 10; half symbols): how many, how many more, the total, the most',
    'drawpicto': 'circle the picture graph row that shows a number (the key)',
    'readbar': 'read a bar chart (scale in 1s, 2s, 5s, 10s): how many, how many more, the total, the most',
    'scale': 'the missing number on a bar chart scale',
    'lineplot': 'read a line plot of lengths: how many, the most, how many more, the total',
    'twoway': 'read a two-way table: a cell, a total, a missing number',
    'sort': 'sort objects into 2 groups and count a group',
}
REVIEW = {'sort': 'K', 'tally': 'G1', 'pictogram': 'G1', 'barchart': 'G2'}
DOMAIN_NAME = {'sort': 'Sorting and counting', 'tally': 'Tally charts', 'pictogram': 'Pictograms', 'barchart': 'Bar charts'}
G = I.G_ORDER


def skill_of(title, grade):
    t = title.lower()
    rules = [('two-way', 'twoway'), ('two way', 'twoway'), ('line plot', 'lineplot'), ('draw bar', 'scale'),
             ('bar', 'readbar'), ('block diagram', 'readbar'), ('draw picture graph', 'drawpicto'), ('pictogram', 'readpicto'),
             ('picture graph', 'readpicto'), ('tally', 'tally'), ('collect', 'tally'), ('table', 'twoway'), ('sort', 'sort')]
    for k, v in rules:
        if k in t: return v
    return 'tally'


# ---------------------------------------------------------------- contexts (small Qatar-flavored data sets)
CTX = {
    'fruit': dict(head='Fruit', cats=['Dates', 'Mango', 'Banana', 'Orange', 'Apple'], unit='children', low=True,
                  value='How many chose {a}?', more='How many more chose {a} than {b}?',
                  total='How many voted in all?', most='Which fruit did the most children choose?'),
    'pets': dict(head='Pet', cats=['Cat', 'Fish', 'Bird', 'Rabbit'], unit='children', low=True,
                 value='How many chose {a}?', more='How many more chose {a} than {b}?',
                 total='How many voted in all?', most='Which pet did the most children choose?'),
    'transport': dict(head='Way', cats=['Bus', 'Car', 'Walk', 'Bike'], unit='children', low=True,
                      value='How many chose {a}?', more='How many more chose {a} than {b}?',
                      total='How many voted in all?', most='Which way did the most children choose?'),
    'sport': dict(head='Sport', cats=['Football', 'Swimming', 'Running', 'Tennis'], unit='children', low=True,
                  value='How many chose {a}?', more='How many more chose {a} than {b}?',
                  total='How many voted in all?', most='Which sport did the most children choose?'),
    'books': dict(head='Name', cats=['Ahmed', 'Noor', 'Fatima', 'Khalid', 'Mariam', 'Hamad', 'Aisha', 'Omar', 'Salma'], unit='books', low=False,
                  value='How many books did {a} read?', more='How many more did {a} read than {b}?',
                  total='How many books in all?', most='Who read the most books?'),
}
ONE = {'children': 'child', 'books': 'book'}
LP_OBJ = ['pencils', 'crayons', 'ribbons', 'leaves', 'sticks', 'straws']
TW = [(['Boys', 'Girls'], ['Swim', 'Run']), (['Boys', 'Girls'], ['Football', 'Tennis']), (['Class A', 'Class B'], ['Bus', 'Walk']),
      (['Class 1', 'Class 2'], ['Apple', 'Mango']), (['Boys', 'Girls'], ['Cat', 'Fish'])]
SORT = [('date', 'banana', 'dates', 'bananas'), ('camel', 'sheep', 'camels', 'sheep'), ('circle', 'triangle', 'circles', 'triangles'),
        ('cow', 'sheep', 'cows', 'sheep')]


def S(text, change=''): return {'text': text, 'change': change}


def _digits(v, unit=None):
    d = {'type': 'digits', 'value': f'{v:,}' if v >= 1000 else str(v)}
    if unit: d['unit'] = unit
    return d


def _it(skill, grade, level, prompt, answer, picture, mistakes, say, stuck, ell, tier2, steps, calc, focus=True, read=None):
    it = I.item(skill, grade, level, prompt, answer, picture, focus, read, mistakes, say, stuck, calc)
    it['teacher'].update(ell=ell, tier2=tier2)
    it['steps'] = steps
    it['min_h_mm'] = _min_h(skill, picture, answer)
    return it


# the smallest printed height (mm) at which the chart's labels (20 to 24 units in the SVG) are still about 2.6 mm tall
MIN_FS = {'tally': 22, 'readpicto': 22, 'readbar': 20, 'scale': 20, 'lineplot': 20, 'twoway': 22}


def _min_h(skill, picture, answer):
    if skill == 'drawpicto': return 30                     # 3 rows of circles, stacked
    if skill == 'sort': return 25                          # objects, no labels
    import re
    m = re.search(r'viewBox="0 0 [0-9.]+ ([0-9.]+)"', picture or '')
    return max(18, round(float(m.group(1)) * 2.6 / MIN_FS.get(skill, 20))) if m else 0


def _gi(grade): return G.index(grade) - 1          # K 0, G1 1, G2 2 ... (PK -1)


def _mis(ans, pairs):
    """'v: what it shows.' for each wrong value (not the answer, not repeated, not negative)."""
    out, seen = [], {str(ans)}
    for v, why in pairs:
        if v is None or (isinstance(v, (int, float)) and v < 0) or str(v) in seen: continue
        seen.add(str(v)); out.append(f'{v}: {why}.')
    return ' '.join(out)


def _ctx(rng, n, names_ok=True):
    k = rng.choice([c for c in CTX if names_ok or c != 'books'])
    c = CTX[k]
    cats = rng.sample(c['cats'], n)
    return k, c, cats


def _w(c, cat): return cat.lower() if c['low'] else cat


def _distinct(rng, lo, hi, n, mult=1):
    pool = [v for v in range(lo, hi + 1) if v % mult == 0]
    return rng.sample(pool, n)


def _ask_kind(rng, sup, gi, allow_total=True, allow_most=True):
    if sup:
        return rng.choice(['value', 'value', 'more'] if gi >= 2 else ['value'])
    ks = ['value', 'more', 'more'] + (['total'] if allow_total else [])
    return rng.choice(ks) if gi >= 2 else rng.choice(['value', 'more'])


def _question(kind, c, cats, vals, rng, read_step, noun, slip=1, slip_why='read the next mark'):
    """prompt, answer, calc (the question only), steps, mistakes for one of the 4 question kinds on a data set.
    read_step(i) -> S(...) says how to read category i off this kind of chart."""
    n = len(cats)
    if kind == 'value':
        i = rng.randrange(n)
        p = c['value'].format(a=_w(c, cats[i]))
        return (p, _digits(vals[i]), dict(q='value', a=cats[i]), [read_step(i), S(f'{cats[i]}: {vals[i]} {noun}.', str(vals[i]))],
                [(vals[i] + slip, slip_why), (vals[i] - slip, slip_why)])
    if kind == 'more':
        i, j = rng.sample(range(n), 2)
        if vals[i] < vals[j]: i, j = j, i
        d = vals[i] - vals[j]
        p = c['more'].format(a=_w(c, cats[i]), b=_w(c, cats[j]))
        return (p, _digits(d), dict(q='more', a=cats[i], b=cats[j]),
                [read_step(i), read_step(j), S('Compare: take the smaller from the greater.', f'{vals[i]} − {vals[j]} = {d}'),
                 S(f'{d} more.', str(d))],
                [(vals[i], 'read one value, not the difference'), (vals[j], 'read one value, not the difference'), (vals[i] + vals[j], 'added')])
    if kind == 'total':
        t = sum(vals)
        return (c['total'], _digits(t), dict(q='total'),
                [S('Read every one.', ', '.join(str(v) for v in vals)), S('Add them all: in all means the total.', ' + '.join(str(v) for v in vals) + f' = {t}'),
                 S(f'{t} {noun} in all.', str(t))],
                [(t - vals[-1], 'missed one'), (max(vals), 'gave the greatest, not the total')])
    # most: an A, B, C list of 3 categories, one of them the greatest of all
    top = max(range(n), key=lambda k: vals[k])
    others = [k for k in range(n) if k != top]
    picks = rng.sample(others, 2) + [top]
    rng.shuffle(picks)
    opts = [cats[k] for k in picks]
    return (c['most'], {'type': 'choice', 'options': opts, 'right': opts.index(cats[top])}, dict(q='most', opts=opts),
            [S('Read each one.', ', '.join(f'{cats[k]} {vals[k]}' for k in picks)), S('The most is the greatest number.', f'{vals[top]}'),
             S(f'{cats[top]}.', cats[top])],
            [])


def _answer(calc, data):
    """Work the answer out again from data {category: value} read back off the picture."""
    q = calc['q']
    if q == 'value': return _n(data[calc['a']])
    if q == 'more': return _n(data[calc['a']] - data[calc['b']])
    if q == 'total': return _n(sum(data.values()))
    if q == 'most':
        best = max(data, key=lambda k: data[k])
        if sorted(data.values())[-2:] == [data[best]] * 2: raise ValueError('two categories tie for the most')
        return calc['opts'].index(best)
    raise KeyError(q)


def _n(v):
    if abs(v - round(v)) > 1e-6: raise ValueError(f'not a whole number: {v}')
    v = int(round(v))
    return f'{v:,}' if v >= 1000 else str(v)


def _check(data, calc):
    want = dict(zip(calc['cats'], calc['vals']))
    if {k: float(v) for k, v in data.items()} != {k: float(v) for k, v in want.items()}:
        raise ValueError(f'the drawing shows {data}, the data is {want}')


# ---------------------------------------------------------------- tally chart
def tally(grade, level, rng):
    sup, gi = level == 'Support', _gi(grade)
    n = 3 if sup or gi <= 2 else 4
    hi = (10 if sup else 15) if gi <= 2 else (14 if sup else 24)
    k, c, cats = _ctx(rng, n, names_ok=False)
    vals = _distinct(rng, 2 if sup else 4, hi, n)
    if not sup and gi >= 3 and sum(vals) > 60: vals = _distinct(rng, 4, 18, n)
    kind = _ask_kind(rng, sup, gi, allow_most=False)
    fives = lambda v: ', '.join([str(x) for x in range(5, v + 1, 5)] + [str(v)] * (v % 5 > 0)) if v >= 5 else ', '.join(map(str, range(1, v + 1)))
    read = lambda i: S(f'{cats[i]}: count the tally marks. A group of 5 is 5.', fives(vals[i]))
    p, ans, q, steps, mis = _question(kind, c, cats, vals, rng, read, c['unit'], 1, 'missed or counted a mark twice')
    pic = D.tally_chart(cats, vals, c['head'])
    return _it('tally', grade, level, p, ans, pic, _mis(ans['value'], mis),
               'Count the tally marks in 5s, then count on in 1s.',
               'If stuck, say or show: one group of 5 tally marks is 5; count 5, 10, then 11, 12 (counting in 5s).',
               'Point to one row and say: "Tally marks. Count: 5, 10, 11." Accept pointing at the row.',
               'Cover the other rows with a card. Touch each mark as you count; circle each group of 5 first.',
               steps, dict(q, cats=cats, vals=vals))


# ---------------------------------------------------------------- picture graph
def _picto_data(gi, sup, rng, n):
    if gi <= 2 and sup: key, half = 1, False
    elif gi <= 2: key, half = rng.choice([1, 2]), False
    elif sup: key, half = 2, False
    else:
        key = rng.choice([2, 5, 10]); half = key != 5
    lo_s, hi_s = (1, 6) if sup else (1, 7)
    syms = rng.sample([x / 2 for x in range(2 * lo_s, 2 * hi_s + 1) if half or x % 2 == 0], n)
    if half and not any(s % 1 for s in syms):        # show at least one half symbol when the key has halves
        syms[rng.randrange(n)] = rng.choice([x + .5 for x in range(1, hi_s) if x + .5 not in syms])
    return key, syms


def readpicto(grade, level, rng):
    sup, gi = level == 'Support', _gi(grade)
    n = 3 if sup else 4
    k, c, cats = _ctx(rng, n, names_ok=not sup)          # Support: the short "How many chose ...?" prompts
    key, syms = _picto_data(gi, sup, rng, n)
    vals = [int(s * key) for s in syms]
    kind = _ask_kind(rng, sup, gi, allow_total=sum(vals) <= 100)

    def read(i):
        s = syms[i]; full = int(s)
        counts = [str(key * m) for m in range(1, full + 1)]
        if s % 1: counts.append(str(vals[i]))
        what = f'{full} symbols' + (' and a half' if s % 1 else '')
        return S(f'{cats[i]}: {what}. Count in {key}s{" (a half is " + str(key // 2) + ")" if s % 1 else ""}.', ', '.join(counts))
    p, ans, q, steps, mis = _question(kind, c, cats, vals, rng, read, c['unit'], key, 'miscounted one circle')
    if kind == 'value' and key > 1:
        sy = syms[cats.index(q['a'])]
        mis.insert(0, (int(sy) if sy % 1 == 0 else None, f'counted the circles, not {key} each'))
    steps.insert(0, S(f'Read the key: 1 circle = {key}.', f'{key}'))
    pic = D.pictogram(cats, syms, key, ONE.get(c['unit'], c['unit']) if key == 1 else c['unit'], (c['head'], c['unit'].capitalize()), slots=max(5, math.ceil(max(syms))))
    return _it('readpicto', grade, level, p, ans, pic,
               _mis(ans['value'], mis) + (f' Counted the circles as 1 each, not {key}.' if key > 1 and kind != 'value' else '') + (' Read a half circle as a whole one.' if any(s % 1 for s in syms) else ''),
               f'Read the key first: 1 circle = {key}. Count in {key}s along the row.',
               f'If stuck, say or show: skip counting in {key}s on a number track; write {key}, {2 * key}, {3 * key} above the circles.' if key > 1 else
               'If stuck, say or show: touch each circle and count (1 circle is 1 child).',
               'Point to the key: "1 circle is ' + str(key) + '." Students repeat. Then point to the row in the question.',
               f'Write the skip count ({key}, {2 * key}, ...) above the circles in the row. A half circle is half of {key}.' if key > 1 else
               'Cover the other rows. Touch and count the circles in one row.',
               steps, dict(q, cats=cats, vals=vals, key=key))


def drawpicto(grade, level, rng):
    sup, gi = level == 'Support', _gi(grade)
    unit = rng.choice(['cars', 'children', 'books', 'cats', 'buses'])
    if sup:
        key = 2; s = rng.randint(2, 5)
    else:
        key = rng.choice([2, 5, 10]); s = rng.choice([x / 2 for x in range(4, 13)] if key != 5 else list(range(2, 7)))
    v = int(s * key)
    opts = [s]
    if v <= 9: opts.append(v)                                  # one circle for each (forgot the key)
    for alt in ([int(s), s + .5] if s % 1 else [s + 1, s - 1, s + 2]):
        if len(opts) < 3 and alt not in opts and alt > 0: opts.append(alt)
    rng.shuffle(opts)
    slots = max(5, math.ceil(max(opts)))
    pics = [D.symbol_row(o, slots) for o in opts]
    right = opts.index(s)
    half = s % 1 > 0
    steps = [S(f'1 circle = {key} {unit}.', f'{key}'),
             S(f'Count in {key}s to {v}.', ', '.join(str(key * m) for m in range(1, int(s) + 1)) + (f', {v}' if half else '')),
             S(f'That is {int(s)} circles' + (' and a half.' if half else '.'), f'{v} {unit}'),
             S('Circle that row.', f'{int(s)}{" ½" if half else ""} circles')]
    return _it('drawpicto', grade, level, f'1 circle = {key} {unit}. Circle the row for {v} {unit}.',
               {'type': 'circle', 'options': pics, 'right': right, 'stack': True}, '',
               'The row with one circle for each: forgot the key. A row with one circle more or less: miscounted, or left out the half.',
               f'Each circle is {key}. Count in {key}s as you touch the circles.',
               f'If stuck, say or show: skip counting in {key}s on a number track; stop at {v} and count the jumps.',
               f'Say: "1 circle is {key}." Point to each row and count in {key}s together. Accept pointing.',
               f'Give cubes in towers of {key}. Build {v}, then match one circle to each tower.',
               steps, dict(key=key, target=v), focus=False)


# ---------------------------------------------------------------- bar chart
def _bar_data(gi, sup, rng, n):
    if sup or gi <= 1:
        step = 1; top = rng.choice([6, 8, 10]); vals = _distinct(rng, 1, top, n)
    elif gi == 2:
        step = rng.choice([2, 5, 10])
        top = {2: rng.choice([10, 12, 16, 20]), 5: rng.choice([30, 40, 50]), 10: rng.choice([60, 80, 100])}[step]
        vals = _distinct(rng, step // 2 if step != 5 else 5, top, n, mult=1 if step == 2 else 5)
    else:
        step = rng.choice([5, 10, 20]); top = step * rng.randint(6, 10); vals = _distinct(rng, step // 2, top, n, mult=step // 2 if step > 5 else 5)
    return step, top, vals


def readbar(grade, level, rng):
    sup, gi = level == 'Support', _gi(grade)
    n = 3 if sup else 4
    k, c, cats = _ctx(rng, n, names_ok=not sup)          # Support: the short "How many chose ...?" prompts
    step, top, vals = _bar_data(gi, sup, rng, n)
    kind = _ask_kind(rng, sup, gi, allow_total=sum(vals) <= (100 if gi <= 2 else 1000))

    def read(i):
        v = vals[i]; lo = v // step * step
        if v % step: return S(f'{cats[i]}: the bar ends halfway between {lo} and {lo + step}.', f'{cats[i]} = {v}')
        return S(f'{cats[i]}: go across from the top of the bar to the scale.', f'{cats[i]} = {v}')
    p, ans, q, steps, mis = _question(kind, c, cats, vals, rng, read, c['unit'], step, 'read the next line on the scale')
    steps.insert(0, S(f'The scale goes up in {step}s.', ', '.join(str(step * m) for m in range(4)) + ' …'))
    pic = D.bar_chart(cats, vals, step, top)
    return _it('readbar', grade, level, p, ans, pic,
               _mis(ans['value'], mis) + (f' Counted the lines in 1s, not {step}s.' if step > 1 else ''),
               f'Find the top of the bar. Go across to the scale. The scale goes up in {step}s.',
               f'If stuck, say or show: skip counting in {step}s up the scale; put a ruler across from the top of the bar.',
               'Point to the bar and to the scale: "Bar. Scale. The bar ends at ..." Accept pointing at the number.',
               'Lay a ruler or a strip of paper across from the top of the bar to the scale. Read the number it touches.',
               steps, dict(q, cats=cats, vals=vals))


def scale(grade, level, rng):
    sup, gi = level == 'Support', _gi(grade)
    n = 3
    k, c, cats = _ctx(rng, n, names_ok=not sup)          # Support: the short "How many chose ...?" prompts
    if sup: step = rng.choice([1, 2]); kk = rng.choice([5, 6]) if step == 2 else rng.choice([6, 8])
    else: step = rng.choice([2, 5, 10]); kk = rng.choice([5, 6, 8])
    top = step * kk
    vals = _distinct(rng, 1, kk, n)
    vals = [v * step for v in vals]
    miss = rng.randint(2, kk - 1)
    pic = D.bar_chart(cats, vals, step, top, missing=miss)
    a = miss * step
    steps = [S('Find the jump: read 2 numbers next to each other.', f'{step} → {2 * step}' if miss != 2 else f'{0} → {step}'),
             S(f'The scale goes up in {step}s.', f'+{step}'),
             S('Count up to the box.', ', '.join(str(step * m) for m in range(miss + 1))),
             S(f'The missing number is {a}.', str(a))]
    return _it('scale', grade, level, 'What number goes in the box?', _digits(a), pic,
               _mis(a, [(miss, 'counted the lines in 1s'), (a + step, 'counted one step too many'), (a - step, 'counted one step too few')]),
               f'Read the numbers on the scale. It goes up in {step}s.',
               f'If stuck, say or show: counting in {step}s from 0 on a number track (the scale is a number line standing up).',
               'Point up the scale and count together. Stop at the box: "What comes next?"',
               f'Give a number track in {step}s. Lay it beside the scale and match each line.',
               steps, dict(step=step), focus=True)


# ---------------------------------------------------------------- line plot
def lineplot(grade, level, rng):
    sup, gi = level == 'Support', _gi(grade)
    obj = rng.choice(LP_OBJ)
    span = 4 if sup else 5
    lo = rng.randint(2, 6 if sup else 7)
    hi = lo + span
    total = rng.randint(4, 6) if sup else rng.randint(7, 10)
    while True:
        xs = sorted(rng.choice(range(lo, hi + 1)) for _ in range(total))
        cnt = {v: xs.count(v) for v in range(lo, hi + 1)}
        top = sorted(cnt.values())
        if max(top) <= 5 and top[-1] > top[-2]: break
    kind = rng.choice(['value', 'total'] if sup else ['value', 'most', 'more', 'total'])
    lens = [v for v in range(lo, hi + 1) if cnt[v]]
    unit = 'inches'
    if kind == 'value':
        v = rng.choice(lens)
        p = f'How many {obj} are {v} inches?'
        ans = _digits(cnt[v])
        q = dict(q='value', a=v)
        steps = [S(f'Find {v} on the line.', f'{v}'), S(f'Count the Xs above {v}.', ', '.join(str(i) for i in range(1, cnt[v] + 1))),
                 S(f'{cnt[v]} {obj} are {v} inches long.', str(cnt[v]))]
        mis = _mis(cnt[v], [(v, 'wrote the length, not the number of Xs'), (cnt.get(v + 1), 'counted the next column'), (cnt.get(v - 1), 'counted the next column'), (cnt[v] + 1, 'counted an X twice')])
    elif kind == 'most':
        m = max(cnt, key=lambda k: cnt[k])
        p = f'Which length has the most {obj}?'
        ans = _digits(m, 'inches')
        q = dict(q='most')
        steps = [S('Find the tallest column of Xs.', f'{cnt[m]} Xs'), S('Read the number under it.', f'{m}'),
                 S(f'{m} inches has the most {obj}.', f'{m}')]
        mis = _mis(m, [(cnt[m], 'wrote how many Xs, not the length'), (m + 1, 'read the number next to the column'), (m - 1, 'read the number next to the column')])
    elif kind == 'more':
        a, b = rng.choice([(x, y) for x in lens for y in lens if cnt[x] > cnt[y]])
        d = cnt[a] - cnt[b]
        p = f'How many more are {a} inches than {b} inches?'
        ans = _digits(d)
        q = dict(q='more', a=a, b=b)
        steps = [S(f'Count the Xs above {a}.', f'{cnt[a]}'), S(f'Count the Xs above {b}.', f'{cnt[b]}'),
                 S('Subtract to find how many more.', f'{cnt[a]} − {cnt[b]} = {d}'), S(f'{d} more.', str(d))]
        mis = _mis(d, [(a - b, 'subtracted the lengths'), (cnt[a], 'counted one column only'), (cnt[a] + cnt[b], 'added'), (cnt[a], 'counted one column only')])
    else:
        p = f'How many {obj} in all?'
        ans = _digits(total)
        q = dict(q='total')
        steps = [S('Each X is one.', ''), S('Count every X.', ', '.join(f'{cnt[v]}' for v in lens) if len(lens) > 1 else ''),
                 S('Add the columns.', ' + '.join(str(cnt[v]) for v in lens) + f' = {total}'), S(f'{total} {obj} in all.', str(total))]
        mis = _mis(total, [(len(lens), 'counted the columns'), (hi, 'read the last number on the line'), (total - 1, 'missed an X')])
    pic = D.line_plot(lo, hi, xs, unit)
    return _it('lineplot', grade, level, p, ans, pic, mis,
               'Each X is one object. The number under the X is its length.',
               'If stuck, say or show: one X for each object, the length is the number on the line (counting objects one to one).',
               'Point to an X: "One pencil." Point to the number under it: "6 inches." Students repeat.',
               'Cover the other columns with a card. Touch each X and count.',
               steps, dict(q, lo=lo, hi=hi, xs=xs))


# ---------------------------------------------------------------- two-way table
def twoway(grade, level, rng):
    sup, gi = level == 'Support', _gi(grade)
    cols, rows = rng.choice(TW)
    hi = 9 if sup else (15 if gi <= 2 else 40)
    cells = [[rng.randint(2, hi) for _ in cols] for _ in rows]
    kind = rng.choice(['cell', 'rowsum'] if sup else ['cell', 'total', 'part', 'colsum'])
    r, cc = rng.randrange(2), rng.randrange(2)
    rn, cn = rows[r], cols[cc]
    who = cn.lower() if cn in ('Boys', 'Girls') else f'in {cn}'
    show_tot = kind in ('total', 'part')
    head = [''] + cols + (['Total'] if show_tot else [])
    body = [[rows[i]] + cells[i] + ([sum(cells[i])] if show_tot else []) for i in range(2)]
    if kind == 'cell':
        p = f'How many {who} chose {rn.lower()}?'
        a = cells[r][cc]
        steps = [S(f'Find the {rn} row.', rn), S(f'Find the {cn} column.', cn), S('Read the box where they meet.', str(a)), S(f'The answer is {a}.', str(a))]
        mis = _mis(a, [(cells[r][1 - cc], 'read the other column'), (cells[1 - r][cc], 'read the other row'), (sum(cells[r]), 'added the whole row')])
    elif kind == 'rowsum':
        p = f'How many chose {rn.lower()} in all?'
        a = sum(cells[r])
        steps = [S(f'Find the {rn} row.', rn), S('Read both boxes.', f'{cells[r][0]} and {cells[r][1]}'),
                 S('Add them.', f'{cells[r][0]} + {cells[r][1]} = {a}'), S(f'{a} children.', str(a))]
        mis = _mis(a, [(cells[r][0], 'read one box only'), (cells[r][1], 'read one box only')])
    elif kind == 'total':
        p = f'What number goes in the box?'
        a = sum(cells[r]); body[r][3] = None
        steps = [S(f'The box is the total for {rn}.', rn), S('Add the 2 boxes in that row.', f'{cells[r][0]} + {cells[r][1]} = {a}'), S(f'The total is {a}.', str(a))]
        mis = _mis(a, [(cells[0][cc] + cells[1][cc], 'added a column, not the row'), (cells[r][0], 'read one box only'), (cells[r][1], 'read one box only')])
    elif kind == 'part':
        p = 'What number goes in the box?'
        a = cells[r][cc]; body[r][1 + cc] = None
        t = sum(cells[r])
        steps = [S(f'The {rn} total is {t}.', str(t)), S('The missing box is the total take away the other part.', f'{t} − {cells[r][1 - cc]} = {a}'),
                 S(f'The missing number is {a}.', str(a))]
        mis = _mis(a, [(t + cells[r][1 - cc], 'added instead of subtracting')])
    else:
        p = f'How many {who} are there in all?' if cn in ('Boys', 'Girls') else f'How many {who} in all?'
        a = cells[0][cc] + cells[1][cc]
        steps = [S(f'Find the {cn} column.', cn), S('Add the 2 boxes in that column.', f'{cells[0][cc]} + {cells[1][cc]} = {a}'), S(f'{a} in all.', str(a))]
        mis = _mis(a, [(sum(cells[0]), 'added a row, not the column'), (cells[0][cc], 'read one box only'), (cells[1][cc], 'read one box only')])
    pic = D.table(head, body, w0=150, w=116 if len(head) == 4 else 130)
    return _it('twoway', grade, level, p, _digits(a), pic, mis,
               'Find the row. Find the column. The box where they meet is the answer.',
               'If stuck, say or show: put one finger on the row and one on the column and slide them to meet (reading a table).',
               'Point along the row and down the column: "Row. Column. They meet here." Students repeat.',
               'Cover the other row with a card. Use a finger on each heading.',
               steps, dict(q=kind, r=r, c=cc, cells=cells))


# ---------------------------------------------------------------- sort and count
def sort(grade, level, rng):
    sup, gi = level == 'Support', _gi(grade)
    a_k, b_k, a_n, b_n = rng.choice(SORT)
    tot = rng.randint(4, 6) if sup else rng.randint(6, 10)
    na = rng.randint(1, tot - 1)
    if na == tot - na: na += 1 if na + 1 < tot else -1
    kinds = [a_k] * na + [b_k] * (tot - na)
    rng.shuffle(kinds)
    more = not sup and gi >= 2 and rng.random() < .4
    which = rng.choice([0, 1])
    k, name = (a_k, a_n) if which == 0 else (b_k, b_n)
    nk = kinds.count(k)
    pic = D.objects(kinds, rng)
    if more:
        big, small = (a_n, b_n) if na > tot - na else (b_n, a_n)
        nb, ns = max(na, tot - na), min(na, tot - na)
        p = f'How many more {big} than {small}?'
        ans = nb - ns
        steps = [S(f'Sort: count the {big}.', str(nb)), S(f'Count the {small}.', str(ns)), S('Subtract.', f'{nb} − {ns} = {ans}'), S(f'{ans} more.', str(ans))]
        q = dict(q='more', a=a_k if a_n == big else b_k, b=b_k if a_n == big else a_k)
        mis = _mis(ans, [(nb, 'counted one group only'), (tot, 'counted them all')])
    else:
        p = f'Sort them. How many {name}?'
        ans = nk
        steps = [S(f'Sort: find the {name}.', ''), S('Touch each one and count.', ', '.join(str(i) for i in range(1, nk + 1))), S(f'{nk} {name}.', str(nk))]
        q = dict(q='value', a=k)
        mis = _mis(ans, [(tot, 'counted all the objects'), (tot - nk, 'counted the other group')])
    return _it('sort', grade, level, p, _digits(ans), pic, mis,
               f'Sort first: find only the {name}. Touch each one as you count.',
               'If stuck, say or show: sorting real objects into 2 groups on 2 plates, then counting one plate (one-to-one counting).',
               f'Point to one {k}: "This is a {k}." Students point to the others. Accept pointing and counting on fingers.',
               'Cross off each one as you count it. Use counters on the page if needed.',
               steps, dict(q, kinds=sorted(set(kinds))))


GEN = {'tally': tally, 'readpicto': readpicto, 'drawpicto': drawpicto, 'readbar': readbar, 'scale': scale,
       'lineplot': lineplot, 'twoway': twoway, 'sort': sort}


def make(skill, grade, level, rng, title=''):
    return GEN[skill](grade, level, rng)


def review(domain, grade, level, rng):
    """Long-term review on grade-`grade` content (an earlier year)."""
    if domain == 'sort': return sort(grade, level, rng)
    if domain == 'tally': return tally(grade, level, rng)
    if domain == 'pictogram': return readpicto(grade, level, rng)
    if domain == 'barchart': return readbar(grade, level, rng)
    raise KeyError(domain)


# ---------------------------------------------------------------- solve: read the drawing back and work it out again
def solve(it):
    sk, c = it['skill'], it['calc']
    pic = it.get('picture') or ''
    if sk == 'tally':
        data = D.decode_tally(pic); _check(data, c); return _answer(c, data)
    if sk == 'readpicto':
        data = D.decode_pictogram(pic); _check(data, c); return _answer(c, data)
    if sk == 'readbar':
        data = dict(zip(c['cats'], D.decode_bars(pic))); _check(data, c); return _answer(c, data)
    if sk == 'scale':
        return _n(D.decode_missing_label(pic))
    if sk == 'drawpicto':
        shows = [D.count_symbols(o) * c['key'] for o in it['answer']['options']]
        hits = [i for i, v in enumerate(shows) if abs(v - c['target']) < 1e-9]
        if len(hits) != 1: raise ValueError(f'{len(hits)} rows show {c["target"]}: {shows}')
        return hits[0]
    if sk == 'lineplot':
        data = D.decode_line_plot(pic)
        want = {v: c['xs'].count(v) for v in range(c['lo'], c['hi'] + 1)}
        if data != want: raise ValueError(f'the line plot shows {data}, the data is {want}')
        q = c['q']
        if q == 'value': return _n(data[c['a']])
        if q == 'more': return _n(data[c['a']] - data[c['b']])
        if q == 'total': return _n(sum(data.values()))
        return _n(max(data, key=lambda k: data[k]))
    if sk == 'twoway':
        cells, miss = D.decode_table(pic)
        q, r, cc = c['q'], c['r'] + 1, c['c'] + 1
        if q == 'cell': return _n(cells[(r, cc)])
        if q == 'rowsum': return _n(cells[(r, 1)] + cells[(r, 2)])
        if q == 'colsum': return _n(cells[(1, cc)] + cells[(2, cc)])
        if q == 'total':
            assert miss == (r, 3); return _n(cells[(r, 1)] + cells[(r, 2)])
        if q == 'part':
            assert miss == (r, cc); return _n(cells[(r, 3)] - cells[(r, 3 - cc)])
        raise KeyError(q)
    if sk == 'sort':
        data = D.decode_objects(pic)
        if c['q'] == 'value': return _n(data[c['a']])
        return _n(data[c['a']] - data[c['b']])
    raise KeyError(sk)
