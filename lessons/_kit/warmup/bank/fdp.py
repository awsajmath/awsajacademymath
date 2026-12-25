"""Fractions, Decimals and Percentages bank (warmups-all, strand owner fdp). Contract: bank/__init__.py.

Phase 1: Grade 2 (16 lessons, WRM Year 3 Fractions A and B, and the rows-and-columns lesson) and the review domains a
Grade 2 paper asks for ('halves': K and G1 content, 'fractions': G1 content). Question types follow the lessons' own
problems (defs/g2_*.py): bar models, shapes in equal parts, fractions of a set in equal groups, 0 to 1 number lines,
pitchers and meter sticks, equivalent fractions on two bars or two lines. Numbers, words and drawings are our own
(fdp_draw.py). Every item has 'calc' (the numbers) and the picture carries data-* marks, so solve() counts what the
picture shows (parts, shaded parts, marks, objects, groups) and works the answer out again.

Levels: Support = smaller denominators and amounts, a picture that shows the numbers (groups ringed, the bar under
the sum); Core = the grade's numbers, a picture only where the question needs one.

Phase 2: Grade 3 (35 lessons, WRM Year 4 Fractions and Decimals) in fdp_g3.py (drawings fdp_draw3.py): one skill per
lesson (skill_of(title, 'G3')), the 'decimals' review domain (G3 content) and G3 'fractions' review for G4 and G5.
"""
import re
from fractions import Fraction
from math import gcd

from .. import items as I
from . import fdp_draw as D

SKILLS = {
    'whole': 'how many parts make 1 whole / what fraction is still needed for 1 whole',
    'grid': 'count the squares in a rectangle of rows and columns',
    'unit': 'name a unit fraction / circle the bar with 1/d shaded (equal parts)',
    'nonunit': 'what fraction is shaded (non-unit)',
    'cmpunit': 'circle the greater / greatest / smallest unit fraction',
    'cmpnon': 'circle the greater / greatest / smallest non-unit fraction',
    'countfr': 'count on or back in fractions on a number line: the fraction in the box',
    'numline': 'the fraction at the arrow on a 0 to 1 number line',
    'eqline': 'equivalent fractions on two number lines',
    'eqbar': 'equivalent fractions on two bars',
    'scale': 'read a 1 liter pitcher or a 1 meter stick as a fraction',
    'unitset': 'a unit fraction of an amount (groups or a bar model)',
    'nonunitset': 'a non-unit fraction of an amount',
    'reason': 'fraction of an amount word problems (the rest, what is left, the whole)',
    'add': 'add fractions with the same denominator',
    'sub': 'subtract fractions with the same denominator (and from 1 whole)',
    'partwhole': 'break apart the whole: the fraction that makes 1 whole with a given part',
    'halfshape': 'circle the shape cut in halves / quarters / thirds (review)',
    'halfset': 'half / a quarter / a third of a small amount (review)',
}
REVIEW = {'halves': 'K', 'fractions': 'G1', 'decimals': 'G3'}
DOMAIN_NAME = {'halves': 'Halves and quarters', 'fractions': 'Fractions', 'decimals': 'Decimals'}

ORD = {1: ('whole', 'wholes'), 2: ('half', 'halves'), 3: ('third', 'thirds'), 4: ('quarter', 'quarters'), 5: ('fifth', 'fifths'),
       6: ('sixth', 'sixths'), 7: ('seventh', 'sevenths'), 8: ('eighth', 'eighths'), 9: ('ninth', 'ninths'),
       10: ('tenth', 'tenths'), 11: ('eleventh', 'elevenths'), 12: ('twelfth', 'twelfths')}
NAMES = ['Mariam', 'Ahmed', 'Fatima', 'Khalid', 'Noor', 'Hamad', 'Aisha', 'Omar', 'Salma', 'Yousef']
HE = {'Mariam': 'she', 'Fatima': 'she', 'Noor': 'she', 'Aisha': 'she', 'Salma': 'she'}

RULES = [('break apart the whole', 'partwhole'), ('add fraction', 'add'), ('subtract fraction', 'sub'), ('compare and order non-unit', 'cmpnon'),
         ('compare and order unit', 'cmpunit'), ('count in fractions', 'countfr'), ('equivalent fractions as bar', 'eqbar'),
         ('equivalent fractions on a number line', 'eqline'), ('scales', 'scale'), ('fractions on a number line', 'numline'),
         ('non-unit fractions of a set', 'nonunitset'), ('unit fractions of a set', 'unitset'), ('rows and columns', 'grid'),
         ('fractions of an amount', 'reason'), ('denominators of unit', 'unit'), ('numerators of non-unit', 'nonunit'),
         ('understand the whole', 'whole')]


def skill_of(title, grade):
    if grade == 'G3': return G3.skill_of(title)               # Phase 2: Grade 3 has its own skills (fdp_g3.py)
    t = title.lower()
    for k, v in RULES:
        if k in t: return v
    raise NotImplementedError(f'fdp: no skill for {grade} "{title}" yet (Phase 2)')


# ---------------------------------------------------------------- helpers
def fw(n, d):
    """'3 quarters', '1 half', '2 wholes'."""
    if d not in ORD: return f'{n} over {d}'
    return f'{n} {ORD[d][0] if n == 1 else ORD[d][1]}'


def words(text):
    """Read aloud: 3/4 -> 3 quarters, − -> minus."""
    t = re.sub(r'(\d+)/(\d+)', lambda m: fw(int(m.group(1)), int(m.group(2))), text)
    return t.replace('−', 'minus').replace('+', 'plus').replace('=', 'equals')


def FR(n, d): return {'type': 'fraction', 'value': f'{n}/{d}'}


def DG(v, unit=None):
    a = {'type': 'digits', 'value': f'{v:,}' if v >= 1000 else str(v)}
    if unit: a['unit'] = unit
    return a


def S(text, change=''): return {'text': text, 'change': str(change)}


def mk(skill, grade, level, prompt, answer, pic='', *, focus=True, mistakes='', say='', stuck='', ell='', tier2='', calc=None, steps=None, read=None):
    it = I.item(skill, grade, level, prompt, answer, pic, focus, read or words(prompt), mistakes, say, stuck, calc)
    it['teacher'].update(ell=ell, tier2=tier2)
    it['steps'] = steps or []
    mh = min_h(pic, answer)
    if mh: it['min_h_mm'] = mh
    return it


def min_h(pic, answer):
    """The smallest print height (mm) a picture can have and still be read: labels at least 3.5 mm high; a drawing
    with no labels (bars, groups of objects, squares) at least 16 mm, so parts and objects can be counted."""
    if pic:
        h = float(re.search(r'height="([\d.]+)"', pic).group(1))
        fs = [float(x) for x in re.findall(r'font-size="([\d.]+)"', pic)]
        return round(max(16, 3.5 * h / min(fs)) if fs else 16)
    opts = answer.get('options') or []
    if opts and all(str(o).lstrip().startswith('<svg') for o in opts):
        return 30 if answer.get('stack') or len(opts) > 2 else 24
    return 0


def _shape_pic(kind, d, k):
    if kind == 'pie': return D.pie(d, k)
    if kind == 'grid': return D.grid_shape(2, d // 2, k)
    return D.bar(d, k)


def _unequal(d, rng):
    """d part widths (adding to 1) that are clearly NOT equal."""
    while True:
        xs = [rng.choice([.55, .8, 1.25, 1.6]) for _ in range(d)]
        if max(xs) / min(xs) >= 2 and abs(xs[0] - sum(xs) / d) > .2: break
    s = sum(xs)
    return [x / s for x in xs]


def _shuffle(opts, rng, right=0):
    order = list(range(len(opts))); rng.shuffle(order)
    return [opts[i] for i in order], order.index(right)


ELL_SHADE = 'Point: "equal parts" (sweep the whole), "shaded" (tap the colored parts). Students point and echo. Accept pointing or the fraction said.'
T2_STRIP = 'Fold a paper strip into the same number of equal parts and shade it the same way. Count the parts first.'


# ---------------------------------------------------------------- lesson skills
def make(skill, grade, level, rng, title=''):
    sup = level == 'Support'
    g = grade
    if skill in G3.SKILLS3: return G3.make(skill, g, level, rng)

    if skill == 'unit':
        if sup:
            d = rng.choice([2, 3, 4]); kind = rng.choice(['bar', 'pie'])
            return mk(skill, g, level, 'What fraction is shaded?', FR(1, d), _shape_pic(kind, d, 1),
                      mistakes=f'1/{d + 1}: counted the lines, not the parts. {d}/1: wrote it upside down.',
                      say=f'How many equal parts? That is the denominator. How many shaded?', stuck='Touch and count the equal parts. Reteach: the denominator is the number of equal parts.',
                      ell=ELL_SHADE, tier2=T2_STRIP, calc=dict(d=d, k=1, kind=kind),
                      steps=[S('Count the equal parts. That is the bottom number.', d), S('Count the shaded parts. That is the top number.', 1),
                             S(f'1 of {d} equal parts is shaded.', f'1/{d}')])
        d = rng.choice([3, 4, 5, 6, 8])
        d2 = rng.choice([x for x in (d - 1, d + 1) if x >= 2])
        opts = [D.bar_option(d, 1), D.bar_option(d, 1, cuts=_unequal(d, rng)), D.bar_option(d2, 1)]
        opts, right = _shuffle(opts, rng)
        return mk(skill, g, level, f'Circle the bar with 1/{d} shaded.', {'type': 'circle', 'options': opts, 'right': right},
                  mistakes=f'The bar with {d} parts that are not equal: the parts must be equal. The bar with {d2} parts: counted the wrong number of parts.',
                  say=f'1/{d}: {d} EQUAL parts, 1 shaded. Check both.', stuck='Are the parts the same size? Count the parts. Reteach: equal parts and the denominator.',
                  ell='Point: "equal" (same size), "not equal". Students point to the equal bar and say "1 ' + ORD[d][0] + '".',
                  tier2='Lay a paper strip folded into ' + str(d) + ' equal parts on each bar. Which one matches?', calc=dict(d=d, want='unit'),
                  steps=[S(f'1/{d} needs {d} equal parts.', d), S('Check each bar: count the parts, check they are the same size.'),
                         S('One bar has parts that are not equal. One has the wrong number of parts.'), S(f'Circle the bar with {d} equal parts, 1 shaded.', f'1/{d}')])

    if skill == 'nonunit':
        if sup:
            d = rng.choice([3, 4, 5]); k = rng.randint(2, d - 1); kind = 'bar'
        else:
            d = rng.choice([5, 6, 7, 8, 9, 10]); k = rng.randint(2, d - 1)
            kind = rng.choice(['bar', 'pie'] + (['grid'] if d in (6, 8, 10) else []))
        return mk(skill, g, level, 'What fraction is shaded?', FR(k, d), _shape_pic(kind, d, k),
                  mistakes=f'{k}/{d - k}: wrote shaded over not shaded. {d - k}/{d}: counted the parts that are not shaded. 1/{d}: wrote a unit fraction.',
                  say='Bottom: all the equal parts. Top: the parts we count (shaded).', stuck='Count all the parts, then count the shaded parts. Reteach: the numerator counts the shaded parts.',
                  ell=ELL_SHADE, tier2=T2_STRIP, calc=dict(d=d, k=k, kind=kind),
                  steps=[S('Count all the equal parts: the denominator.', d), S('Count the shaded parts: the numerator.', k),
                         S(f'{k} of {d} equal parts are shaded.', f'{k}/{d}')])

    if skill == 'whole':
        if sup:
            d = rng.choice([2, 3, 4]); kind = rng.choice(['bar', 'pie'])
            return mk(skill, g, level, f'How many {ORD[d][1]} make 1 whole?', DG(d), _shape_pic(kind, d, 0),
                      mistakes=f'{d - 1}: counted the lines, not the parts. 1: thought 1 part is the whole.',
                      say=f'Count the equal parts. {d} {ORD[d][1]} make 1 whole.', stuck='Touch each part and count. Reteach: the whole is all the equal parts.',
                      ell=f'Say "{ORD[d][1]}" and sweep the whole: "1 whole". Students count the parts aloud.', tier2='Cut a paper circle or strip into the parts and put it back together: 1 whole.',
                      calc=dict(d=d, kind=kind),
                      steps=[S('Count the equal parts.', f'1 … {d}'), S(f'{d} {ORD[d][1]} make 1 whole.', d)])
        d = rng.choice([3, 4, 5, 6, 8]); k = rng.randint(1, d - 1); kind = rng.choice(['bar', 'pie'])
        return mk(skill, g, level, 'How much more makes 1 whole?', FR(d - k, d), _shape_pic(kind, d, k),
                  mistakes=f'{k}/{d}: wrote the shaded part. {d - k}/{k}: wrong denominator. 1/{d}: one more part only.',
                  say=f'1 whole is {d}/{d}. How many parts are not shaded yet?', stuck=f'Count the parts that are not shaded. Reteach: {d}/{d} = 1 whole.',
                  ell='Point: "shaded", "not shaded", "1 whole". Students point to the white parts and count.', tier2='Shade the white parts one at a time with a finger, counting. Then write the count over ' + str(d) + '.',
                  calc=dict(d=d, k=k, kind=kind),
                  steps=[S(f'1 whole is all {d} parts.', f'{d}/{d}'), S(f'{k} parts are shaded.', f'{k}/{d}'),
                         S('Count the parts that are not shaded.', f'{d} − {k} = {d - k}'), S(f'{d - k}/{d} more makes 1 whole.', f'{d - k}/{d}')])

    if skill == 'grid':
        if sup:
            r, c = rng.choice([(2, 2), (2, 3), (2, 4), (3, 3), (3, 2)])
        else:
            r, c = rng.choice([(r, c) for r in (2, 3, 4) for c in (3, 4, 5, 6) if r * c <= 24 and r != c])
        return mk(skill, g, level, 'How many squares?', DG(r * c), D.squares(r, c),
                  mistakes=f'{r + c}: added the rows and the columns. {r * c - c} or {r * c + c}: missed or counted a row twice.',
                  say=f'Count the rows. Count the squares in one row. {r} rows of {c}.', stuck=f'Count one row: {c}. Then count on a row at a time. Reteach: rows go across, columns go down.',
                  ell='Sweep across: "row". Sweep down: "column". Students sweep and echo.', tier2='Build it with square tiles, one row at a time.',
                  calc=dict(rows=r, cols=c),
                  steps=[S('Count the rows (across).', f'{r} rows'), S('Count the squares in one row.', f'{c} in a row'),
                         S('Add a row at a time.', ' + '.join([str(c)] * r)), S(f'There are {r * c} squares.', r * c)])

    if skill == 'cmpunit':
        if sup:
            a, b = rng.sample([2, 3, 4, 5, 6, 8], 2)
            opts = [D.bar_option(a, 1, label=(1, a)), D.bar_option(b, 1, label=(1, b))]
            right = 0 if a < b else 1
            return mk(skill, g, level, 'Circle the greater fraction.', {'type': 'circle', 'options': opts, 'right': right, 'stack': True},
                      focus=False, mistakes=f'1/{max(a, b)}: thought a bigger denominator means a bigger fraction.',
                      say='The bars are the same size. Which shaded part is longer?', stuck='Compare the shaded parts. Reteach: more equal parts means smaller parts.',
                      ell='Point to each shaded part: "bigger", "smaller". Students point to the bigger part.', tier2='Fold 2 same-size strips into the 2 fractions and lay them side by side.',
                      calc=dict(den=[a, b], num=[1, 1], want='max'),
                      steps=[S('The 2 bars are the same whole.'), S('Look at the shaded parts. More parts means smaller parts.', f'1/{a} and 1/{b}'),
                             S(f'1/{min(a, b)} is the greater fraction. Circle it.', f'1/{min(a, b)}')])
        ds = rng.sample([2, 3, 4, 5, 6, 7, 8, 9, 10, 12], 3)
        want = rng.choice(['max', 'min'])
        pick = min(ds) if want == 'max' else max(ds)
        word = 'greatest' if want == 'max' else 'smallest'
        return mk(skill, g, level, f'Circle the {word} fraction.', {'type': 'circle', 'options': [D.frac_html(1, x) for x in ds], 'right': ds.index(pick)},
                  focus=False, mistakes=f'1/{max(ds) if want == "max" else min(ds)}: compared the denominators like whole numbers.',
                  say='Same numerator, 1. The more parts, the smaller each part.', stuck='Draw 2 bars the same size and split them. Reteach: comparing unit fractions.',
                  ell='Show 2 strips: "halves" (big parts), "eighths" (small parts). Students point to the bigger part.', tier2='Use a fraction wall: find each fraction and compare the lengths.',
                  calc=dict(den=ds, num=[1, 1, 1], want=want),
                  steps=[S('All the numerators are 1.', ', '.join(f'1/{x}' for x in ds)), S('More equal parts means smaller parts.', f'{max(ds)} parts are smallest'),
                         S(f'1/{pick} is the {word}. Circle it.', f'1/{pick}')])

    if skill == 'cmpnon':
        if sup:
            d = rng.choice([4, 5, 6, 8]); a, b = rng.sample(range(1, d), 2)
            opts = [D.bar_option(d, a, label=(a, d)), D.bar_option(d, b, label=(b, d))]
            return mk(skill, g, level, 'Circle the greater fraction.', {'type': 'circle', 'options': opts, 'right': 0 if a > b else 1, 'stack': True},
                      focus=False, mistakes=f'{min(a, b)}/{d}: looked at the bottom numbers (they are the same) or the shorter bar.',
                      say='Same denominator: the parts are the same size. More parts shaded is greater.', stuck='Count the shaded parts on each bar. Reteach: same denominator, compare the numerators.',
                      ell='Point: "more shaded", "less shaded". Students point and say "greater".', tier2='Shade 2 strips with the same number of parts; lay them side by side.',
                      calc=dict(den=[d, d], num=[a, b], want='max'),
                      steps=[S(f'Same denominator: the parts are the same size.', f'{ORD[d][1]}'), S('Compare the numerators.', f'{a} and {b}'),
                             S(f'{max(a, b)}/{d} is greater. Circle it.', f'{max(a, b)}/{d}')])
        want = rng.choice(['max', 'min']); word = 'greatest' if want == 'max' else 'smallest'
        if rng.random() < .5:
            d = rng.choice([7, 8, 9, 10, 11, 12]); ns = rng.sample(range(1, d), 3); ds = [d] * 3
            how = 'Same denominator: compare the numerators.'
        else:
            n = rng.choice([2, 3, 4, 5]); ds = rng.sample([x for x in range(n + 1, 13)], 3); ns = [n] * 3
            how = 'Same numerator: the more parts in the whole, the smaller each part.'
        vals = [Fraction(x, y) for x, y in zip(ns, ds)]
        right = vals.index(max(vals) if want == 'max' else min(vals))
        wrong = vals.index(min(vals) if want == 'max' else max(vals))
        return mk(skill, g, level, f'Circle the {word} fraction.', {'type': 'circle', 'options': [D.frac_html(x, y) for x, y in zip(ns, ds)], 'right': right},
                  focus=False, mistakes=f'{ns[wrong]}/{ds[wrong]}: compared the wrong numbers (the denominators like whole numbers).',
                  say=how, stuck='Draw the fractions as bars of the same size. Reteach: compare and order fractions.',
                  ell='Point to the top numbers, then the bottom numbers: "same" or "different". Then compare.', tier2='Use a fraction wall: find each fraction and compare the lengths.',
                  calc=dict(den=ds, num=ns, want=want),
                  steps=[S(how, ', '.join(f'{x}/{y}' for x, y in zip(ns, ds))), S('Put them in order.', ' < '.join(f'{x}/{y}' for x, y in sorted(zip(ns, ds), key=lambda p: Fraction(*p)))),
                         S(f'{ns[right]}/{ds[right]} is the {word}. Circle it.', f'{ns[right]}/{ds[right]}')])

    if skill == 'countfr':
        if sup:
            d = rng.choice([4, 5, 6]); s = 1; back = False
        else:
            d = rng.choice([5, 6, 7, 8, 9, 10]); s = rng.randint(1, d - 4); back = rng.random() < .4
        marks = [s, s + 1, s + 2, s + 3]
        if back: marks = marks[::-1]
        box = marks[3]
        pic = D.nline(d, labels={m: (m, d) for m in marks[:3]}, boxes=(box,), W=460, fs=26 if d > 8 else 32)
        dirw = 'back' if back else 'on'
        return mk(skill, g, level, f'Count {dirw} in {ORD[d][1]}.', FR(box, d), pic, read=f'Count {dirw} in {ORD[d][1]}. What fraction goes in the box?',
                  mistakes=f'{box}/{d + 1} or {box + 1}/{d}: counted the marks, not the jumps. {"Counted on, not back." if back else ""}'.strip(),
                  say=f'Each jump is 1/{d}. The bottom number stays {d}.', stuck=f'Point to each mark and say the fractions aloud. Reteach: counting in {ORD[d][1]}.',
                  ell=f'Chorus: "1 {ORD[d][0]}, 2 {ORD[d][1]}, 3 {ORD[d][1]} …" while pointing to the marks.', tier2='Lay a fraction strip on the line and count the parts aloud.',
                  calc=dict(d=d, marks=marks),
                  steps=[S(f'The line is in {ORD[d][1]}: the bottom number is {d}.', d), S(f'Count {dirw} 1 more {ORD[d][0]}.', f'{marks[2]} {"−" if back else "+"} 1 = {box}'),
                         S(f'The box is {box}/{d}.', f'{box}/{d}')])

    if skill == 'numline':
        d = rng.choice([2, 3, 4]) if sup else rng.choice([5, 6, 7, 8, 9, 10])
        k = rng.randint(1, d - 1)
        return mk(skill, g, level, 'What fraction is the arrow on?', FR(k, d), D.nline(d, at=k),
                  mistakes=f'{k}/{d + 1}: counted the marks, not the equal parts. {k + 1}/{d}: counted the 0 mark.',
                  say='Count the equal parts from 0 to 1: the denominator. Count the jumps to the arrow: the numerator.', stuck=f'Count the gaps, not the lines. Reteach: fractions on a number line.',
                  ell='Point: "0", "1", "equal parts", "arrow". Students count the jumps aloud.', tier2='Lay a paper strip folded into the same parts on the line; shade up to the arrow.',
                  calc=dict(d=d, k=k),
                  steps=[S('Count the equal parts from 0 to 1.', d), S('Count the jumps from 0 to the arrow.', k), S(f'The arrow is on {k}/{d}.', f'{k}/{d}')])

    if skill == 'eqline':
        pairs = [(2, 4), (2, 6), (3, 6), (4, 8), (2, 8)] if sup else [(2, 6), (2, 8), (2, 10), (3, 6), (3, 9), (4, 8), (5, 10), (3, 12), (4, 12), (6, 12)]
        a, b = rng.choice(pairs); k = 1 if sup else rng.randint(1, a - 1)
        m = k * b // a
        return mk(skill, g, level, f'Find the {ORD[b][1]} in line with {k}/{a}.', FR(m, b), D.eq_lines(a, k, b, fs=26 if b > 8 else 28),
                  mistakes=f'{k}/{b}: kept the numerator. {m}/{a}: kept the denominator.',
                  say=f'Follow the dashed line down. Count the {ORD[b][1]} from 0.', stuck=f'Count the jumps on the bottom line up to the dashed line. Reteach: equivalent fractions on a number line.',
                  ell='Point: "in line" (trace the dashed line down), "the same". Students count the bottom jumps aloud.', tier2='Lay 2 fraction strips, one under the other; find where they line up.',
                  calc=dict(a=a, k=k, b=b),
                  steps=[S(f'Find {k}/{a} on the top line.', f'{k}/{a}'), S('Go straight down to the bottom line.'),
                         S(f'Count the {ORD[b][1]} from 0.', m), S(f'{k}/{a} = {m}/{b}.', f'{m}/{b}')])

    if skill == 'eqbar':
        if sup:
            a, b = rng.choice([(2, 4), (2, 6), (3, 6), (4, 8)]); k = 1; m = b // a
            return mk(skill, g, level, 'Write the bottom fraction.', FR(m, b), D.two_bars(a, k, b, m, lab1=(k, a), lab2='?'), read='What fraction of the bottom bar is shaded?',
                      mistakes=f'{m}/{a}: used the top bar\'s denominator. 1/{b}: counted one part.',
                      say=f'The bars are the same size. Count the parts in the bottom bar and the shaded ones.', stuck=f'Count all the bottom parts, then the shaded ones. Reteach: equivalent fractions with bars.',
                      ell='Point: "the same amount". Students trace the shaded parts on both bars.', tier2='Fold 2 same-size strips; lay one on the other.',
                      calc=dict(a=a, k=k, b=b, shade=True),
                      steps=[S('Count all the parts in the bottom bar.', b), S('Count the shaded parts.', m), S(f'{k}/{a} = {m}/{b}.', f'{m}/{b}')])
        a, b = rng.choice([(2, 6), (2, 8), (3, 6), (3, 9), (4, 8), (5, 10), (4, 12), (3, 12)]); k = rng.randint(1, a - 1); m = k * b // a
        return mk(skill, g, level, f'Write {k}/{a} in {ORD[b][1]}.', FR(m, b), D.two_bars(a, k, b, 0, lab1=(k, a), lab2='?'),
                  mistakes=f'{k}/{b}: kept the numerator. {m}/{a}: kept the denominator.',
                  say=f'The bars are the same size. How many {ORD[b][1]} cover the shaded part?', stuck=f'Shade the bottom bar up to the end of the top shading, then count. Reteach: equivalent fractions with bars.',
                  ell='Point: "the same amount", "in line". Students shade with a finger and count.', tier2='Use a fraction wall: line up the 2 rows and count.',
                  calc=dict(a=a, k=k, b=b, shade=False),
                  steps=[S(f'The top bar shows {k}/{a}.', f'{k}/{a}'), S(f'Each {ORD[a][0]} is {b // a} {ORD[b][1]}.', f'1/{a} = {b // a}/{b}'),
                         S(f'Count the {ORD[b][1]} under the shading.', f'{k} × {b // a} = {m}'), S(f'{k}/{a} = {m}/{b}.', f'{m}/{b}')])

    if skill == 'scale':
        use_jug = sup or rng.random() < .5
        d = rng.choice([2, 3, 4]) if sup else rng.choice([4, 5, 6, 8] if use_jug else [3, 4, 5, 6, 8, 10])
        k = rng.randint(1, d - 1)
        if use_jug:
            return mk(skill, g, level, 'How much water is in the pitcher?', FR(k, d), D.jug(d, k), read='How much water is in the pitcher? Write it as a fraction of 1 liter.',
                      mistakes=f'{k}/{d + 1}: counted the lines from the bottom. {k} liters: forgot the whole is 1 liter.',
                      say='The top line is 1 liter. Count the equal parts. Count up to the water.', stuck='Count the parts from the bottom of the pitcher. Reteach: fractions and scales.',
                      ell='Point: "1 liter" (top line), "water". Students count the parts up to the water.', tier2='Hold a fraction strip upright next to the pitcher; shade up to the water.',
                      calc=dict(d=d, k=k, kind='jug'),
                      steps=[S('The top line is 1 liter. Count the equal parts.', d), S('Count the parts up to the water.', k), S(f'There is {k}/{d} liter.', f'{k}/{d}')])
        return mk(skill, g, level, 'How long is the ribbon?', FR(k, d), D.ribbon(d, k), read='How long is the ribbon? Write it as a fraction of 1 meter.',
                  mistakes=f'{k}/{d + 1}: counted the lines, not the parts. {k} m: forgot the stick is 1 meter.',
                  say='The stick is 1 meter. Count the equal parts. Count the parts under the ribbon.', stuck='Count the gaps, not the lines. Reteach: fractions and scales.',
                  ell='Point: "1 meter", "ribbon", "equal parts". Students count the parts under the ribbon.', tier2='Use a meter stick and a ribbon; fold a paper strip the same way.',
                  calc=dict(d=d, k=k, kind='ribbon'),
                  steps=[S('The stick is 1 meter. Count the equal parts.', d), S('Count the parts under the ribbon.', k), S(f'The ribbon is {k}/{d} m.', f'{k}/{d}')])

    if skill in ('unitset', 'nonunitset'):
        unit = skill == 'unitset'
        if sup:
            d = rng.choice([2, 3, 4] if unit else [3, 4]); per = rng.randint(2, 4 if d < 4 else 3)
        else:
            d = rng.choice([2, 3, 4, 5, 10] if unit else [3, 4, 5, 6, 8]); per = rng.randint(2, 9 if d <= 5 else 5)
        k = 1 if unit else rng.choice([x for x in range(2, d) if gcd(x, d) == 1])
        n = d * per
        kind = rng.choice(list(D.KINDS))
        pic = D.groups(n, d, kind) if sup else D.amount_bar(n, d, k)
        steps = [S(f'Split {n} into {d} equal groups.', f'{n} ÷ {d} = {per}')]
        if not unit: steps.append(S(f'Take {k} of the groups.', f'{k} × {per} = {k * per}'))
        steps.append(S(f'{k}/{d} of {n} is {k * per}.', k * per))
        return mk(skill, g, level, f'Find {k}/{d} of {n}.', DG(k * per), pic,
                  mistakes=(f'{n // k if n % k == 0 and not unit else n - per}: divided by the wrong number. ' if not unit else f'{n - per}: took the groups that are left. ')
                  + (f'{per}: found 1/{d}, forgot to take {k} groups.' if not unit else f'{d}: wrote the number of groups.'),
                  say=f'Share {n} into {d} equal groups (divide by {d}).' + ('' if unit else f' Then take {k} groups.'),
                  stuck=f'Deal {n} counters into {d} groups, one at a time. Reteach: {"unit" if unit else "non-unit"} fractions of a set.',
                  ell='Point: "equal groups", "1 group". Students deal counters and say "1, 2, 3 …".', tier2=f'Use {n} real counters and {d} plates. Deal them out, then count.',
                  calc=dict(n=n, d=d, k=k), steps=steps)

    if skill == 'reason':
        if sup:
            d = rng.choice([3, 4]); per = rng.randint(2, 3); n = d * per
            kind = rng.choice(['cookie', 'date', 'apple'])
            things = D.KINDS[kind][0]
            return mk(skill, g, level, f'{n} {things}: 1/{d} are eaten. How many are left?', DG(n - per), D.groups(n, d, kind), read=f'There are {n} {things}. 1 {ORD[d][0]} of them are eaten. How many are left?',
                      mistakes=f'{per}: found the {things} eaten, not the ones left. {n - 1}: took away 1.',
                      say=f'1/{d} is 1 group. Take 1 group away. Count the rest.', stuck='Cover 1 group with your hand. Count the rest. Reteach: fractions of an amount.',
                      ell=f'Act it out: "eat" 1 group of counters. Point: "eaten", "left".', tier2=f'Use {n} counters on {d} plates; take 1 plate away.',
                      calc=dict(n=n, d=d, k=1, mode='rest'),
                      steps=[S(f'Split {n} into {d} equal groups.', f'{n} ÷ {d} = {per}'), S('1 group is eaten.', per),
                             S('Count the groups left.', f'{n} − {per} = {n - per}'), S(f'{n - per} {things} are left.', n - per)])
        mode = rng.choice(['rest', 'left', 'whole'])
        name = rng.choice(NAMES); he = HE.get(name, 'he')
        if mode == 'whole':
            d = rng.choice([3, 4, 5]); per = rng.randint(2, 10); left = per * (d - 1)
            return mk(skill, g, level, f'{name} spends 1/{d} of {"her" if he == "she" else "his"} money. {he.capitalize()} has {left} dirhams left. How much did {name} have?',
                      DG(per * d, 'dirhams'), '', focus=False,
                      mistakes=f'{per}: found 1 part only. {left}: wrote the money left, not the whole. {left * d}: multiplied {left} by {d}.',
                      say=f'{left} dirhams is {d - 1} parts of {d}. Find 1 part, then the whole.', stuck='Draw a bar in ' + str(d) + ' parts; write ' + str(left) + ' under the parts left. Reteach: reasoning with fractions of an amount.',
                      ell='Draw the bar: point "spent", "left", "whole". Students say "1 part is …".', tier2='Use the bar model with counters in each part.',
                      calc=dict(left=left, d=d, k=1, mode='whole'),
                      steps=[S(f'{name} spent 1 part. {d - 1} parts are left.', f'{d - 1} parts = {left}'), S('Find 1 part.', f'{left} ÷ {d - 1} = {per}'),
                             S(f'The whole is {d} parts.', f'{d} × {per} = {per * d}'), S(f'{name} had {per * d} dirhams.', per * d)])
        if mode == 'left':
            d = rng.choice([4, 5, 10]); per = rng.randint(2, 6); n = per * d; k = rng.choice([x for x in range(d // 2, d) if gcd(x, d) == 1])
            return mk(skill, g, level, f'{name} walks {n} km. {he.capitalize()} has walked {k}/{d} of it. How far is left?', DG(n - k * per, 'km'), '', focus=False,
                      mistakes=f'{k * per}: found how far {he} has walked. {per}: found 1/{d} only.',
                      say=f'1/{d} of {n} is {per}. {d - k} parts are left.', stuck='Draw a bar in ' + str(d) + ' parts. Shade the parts walked. Reteach: reasoning with fractions of an amount.',
                      ell='Draw a road in parts: point "walked", "left". Students count the parts left.', tier2='Use a bar model with the numbers in each part.',
                      calc=dict(n=n, d=d, k=k, mode='left'),
                      steps=[S(f'Find 1/{d} of {n}.', f'{n} ÷ {d} = {per}'), S(f'{d - k} parts are left.', f'{d} − {k} = {d - k}'),
                             S('Find those parts.', f'{d - k} × {per} = {(d - k) * per}'), S(f'{(d - k) * per} km is left.', (d - k) * per)])
        d = rng.choice([3, 4, 5, 6, 8]); per = rng.randint(2, 6); n = per * d; k = rng.choice([x for x in range(1, d) if gcd(x, d) == 1])
        thing, c1, c2 = rng.choice([('balloons', 'red', 'blue'), ('cars', 'white', 'black'), ('cakes', 'iced', 'plain'), ('flowers', 'yellow', 'pink')])
        return mk(skill, g, level, f'There are {n} {thing}. {k}/{d} are {c1}. The rest are {c2}. How many are {c2}?', DG(n - k * per), '', focus=False,
                  mistakes=f'{k * per}: found the {c1} {thing}. {per}: found 1/{d} only.',
                  say=f'Find 1/{d} of {n}. The rest is {d - k} parts.', stuck='Draw a bar in ' + str(d) + ' parts. Reteach: reasoning with fractions of an amount.',
                  ell=f'Point: "the rest" (the other parts). Students color the parts: {c1} and {c2}.', tier2='Use counters on plates, one plate per part.',
                  calc=dict(n=n, d=d, k=k, mode='rest'),
                  steps=[S(f'Find 1/{d} of {n}.', f'{n} ÷ {d} = {per}'), S(f'The rest is {d - k} parts.', f'{d} − {k} = {d - k}'),
                         S('Find those parts.', f'{d - k} × {per} = {(d - k) * per}'), S(f'{(d - k) * per} are {c2}.', (d - k) * per)])

    if skill == 'partwhole':
        d = rng.choice([3, 4, 5, 6]) if sup else rng.choice([5, 6, 7, 8, 9, 10, 12])
        a = rng.randint(1, d - 1); r = d - a
        parts = [(a, d), '+', '?', '=', '1']
        pic = D.expr_bar(parts, d, a, 0, 'add') if sup else ''
        return mk(skill, g, level, 'What fraction makes 1 whole?' if sup else f'{a}/{d} + ? = 1', FR(r, d), pic, focus=sup,
                  read=f'{fw(a, d)} plus what equals 1 whole?',
                  mistakes=f'{a}/{d}: wrote the part given. {r}/{d + r}: changed the denominator. 1/{d}: one part only.',
                  say=f'1 whole is {d}/{d}. How many more {ORD[d][1]} make {d}/{d}?', stuck=f'Count the white parts of a bar in {d}. Reteach: break apart the whole.',
                  ell=f'Point: "1 whole" (sweep the bar), "part". Say "{d} {ORD[d][1]} make 1 whole".', tier2=f'Use a strip in {d} parts: shade {a}, count the rest.',
                  calc=dict(a=a, d=d),
                  steps=[S(f'1 whole is {d}/{d}.', f'1 = {d}/{d}'), S('Find the missing parts.', f'{d} − {a} = {r}'),
                         S(f'{a}/{d} + {r}/{d} = 1.', f'{r}/{d}')])

    if skill in ('add', 'sub'):
        add = skill == 'add'
        if sup:
            d = rng.choice([4, 5, 6, 7, 8])
            if add:
                a = rng.randint(1, d - 2); b = rng.randint(1, d - 1 - a)
            else:
                a = rng.randint(2, d - 1); b = rng.randint(1, a - 1)
            parts = [(a, d), '+' if add else '−', (b, d), '=', '?']
            pic = D.expr_bar(parts, d, a, b, 'add' if add else 'take')
            whole = False
        else:
            d = rng.choice([5, 6, 7, 8, 9, 10, 11, 12]); whole = (not add) and rng.random() < .35
            if add:
                a = rng.randint(1, d - 2); b = rng.randint(1, d - 1 - a)
            elif whole:
                a = d; b = rng.randint(1, d - 1)
            else:
                a = rng.randint(3, d - 1); b = rng.randint(1, a - 1)
            pic = ''
        r = a + b if add else a - b
        sign = '+' if add else '−'
        lead = '1' if whole else f'{a}/{d}'
        prompt = ('Add.' if add else 'Subtract.') if sup else f'{lead} {sign} {b}/{d} ='
        return mk(skill, g, level, prompt, FR(r, d), pic, focus=sup,
                  read=f'{words(f"{lead} {sign} {b}/{d}")} equals what?',
                  mistakes=(f'{r}/{d + d}: added the denominators too. ' if add else f'{r} over 0: subtracted the denominators too. ')
                  + (f'{b}/{d}: took away from 1, not from {d}/{d}.' if whole else f'{a + b if not add else abs(a - b)}/{d}: {"subtracted" if add else "added"}.'),
                  say=('Same denominator: add the numerators. The denominator stays the same.' if add else
                       ('1 whole is ' + f'{d}/{d}. Take away the numerators.' if whole else 'Same denominator: subtract the numerators. The denominator stays the same.')),
                  stuck=f'Use a bar in {d} parts: {"shade " + str(a) + " then " + str(b) + " more" if add else "shade " + str(a) + ", cross out " + str(b)}. Reteach: {"add" if add else "subtract"} fractions.',
                  ell=f'Say the fractions in words: "{fw(a, d) if not whole else "1 whole"} {"plus" if add else "minus"} {fw(b, d)}". The word {ORD[d][1]} stays the same.',
                  tier2='Use a fraction strip: shade and count the parts.' if add else 'Use a fraction strip: shade, cross out, count what is left.',
                  calc=dict(a=a, b=b, d=d, op=sign, whole=whole),
                  steps=([S(f'1 whole is {d}/{d}.', f'1 = {d}/{d}')] if whole else [])
                  + [S('The denominators are the same. Keep it.', d), S(f'{"Add" if add else "Subtract"} the numerators.', f'{a} {sign} {b} = {r}'),
                     S(f'{lead} {sign} {b}/{d} = {r}/{d}.', f'{r}/{d}')])

    if skill in ('halfshape', 'halfset'):
        return _review_k(skill, g, level, rng)
    raise NotImplementedError(skill)


# ---------------------------------------------------------------- review (earlier grades)
def _review_k(skill, g, level, rng):
    """K and G1 halves and quarters (and G1 thirds): shapes cut into equal parts and small amounts."""
    sup = level == 'Support'
    gi = I.G_ORDER.index(g)
    if skill == 'halfshape':
        if gi <= 1: d = 2 if sup or rng.random() < .6 else 4
        else: d = rng.choice([2, 4] if sup else [2, 3, 4])
        other = {2: 4, 3: 2, 4: 2}[d]
        if gi >= 2 and not sup:
            opts = [D.bar_option(d, 1, w=300, h=130), D.bar_option(d, 1, cuts=_unequal(d, rng), w=300, h=130), D.bar_option(other, 1, w=300, h=130)]
            prompt = f'Circle the shape with 1/{d} shaded.'
        else:
            opts = [D.bar_option(d, 0, w=300, h=130), D.bar_option(d, 0, cuts=_unequal(d, rng), w=300, h=130), D.bar_option(other, 0, w=300, h=130)]
            prompt = f'Circle the shape cut into {ORD[d][1]}.'
        opts, right = _shuffle(opts, rng)
        return mk('halfshape', g, level, prompt, {'type': 'circle', 'options': opts, 'right': right},
                  mistakes=f'{d} parts that are not equal: {ORD[d][1]} must be equal. {other} parts: counted the wrong number of parts.',
                  say=f'{ORD[d][1].capitalize()}: {d} EQUAL parts.', stuck='Fold a paper rectangle: are the parts the same size? Reteach: halves and quarters of a shape.',
                  ell=f'Point: "equal" (same size), "not equal". Students say "{ORD[d][1]}" and point.', tier2='Fold paper shapes and match them to the pictures.',
                  calc=dict(d=d, want='unit' if 'shaded' in prompt else 'cut'),
                  steps=[S(f'{ORD[d][1].capitalize()} means {d} equal parts.', d), S('Count the parts in each shape. Check they are the same size.'),
                         S(f'Circle the shape with {d} equal parts.', ORD[d][1])])
    # halfset: half / a quarter (/ a third) of a small amount
    if gi <= 1:
        d = 2 if sup or rng.random() < .6 else 4
        per = rng.randint(1, 3) if sup else rng.randint(2, 5 if d == 2 else 2)
    else:
        d = rng.choice([2, 4] if sup else [2, 3, 4])
        per = rng.randint(2, 4) if sup else rng.randint(3, 8 if d == 2 else 4)
    n = d * per
    kind = rng.choice(['counter', 'apple', 'star', 'cookie', 'date'])
    things = D.KINDS[kind][0]
    word = {2: 'half', 3: 'a third', 4: 'a quarter'}[d]
    pic = D.groups(n, d, kind) if sup else D.groups(n, 1, kind, ring=False)
    return mk('halfset', g, level, f'Find {word} of {n}.', DG(per), pic,
              mistakes=f'{n}: counted them all. {per + 1} or {per - 1}: the groups were not equal.',
              say=f'Share the {things} into {d} equal groups. How many in 1 group?', stuck=f'Deal real counters into {d} groups, one at a time. Reteach: {word} of a quantity.',
              ell=f'Act it out: "share", "equal", "{word}". Students deal counters and count 1 group.', tier2=f'Use {n} counters and {d} plates. Deal them out.',
              calc=dict(n=n, d=d),
              steps=[S(f'Share {n} into {d} equal groups.', f'{n} ÷ {d}'), S('Count 1 group.', per), S(f'{word.capitalize()} of {n} is {per}.', per)])


def _review_fr(g, level, rng):
    """G1 fractions: name the shaded fraction (halves, thirds, quarters, 3/4), a unit fraction of an amount, count in
    quarters (or halves, thirds) up to a whole."""
    sup = level == 'Support'
    kind = rng.choice(['shade', 'shade', 'set', 'count'] if not sup else ['shade', 'set'])
    if kind == 'shade':
        d, k = rng.choice([(2, 1), (4, 1), (3, 1), (4, 3)] if not sup else [(2, 1), (4, 1), (3, 1)])
        shp = rng.choice(['bar', 'pie'])
        return mk('nonunit' if k > 1 else 'unit', g, level, 'What fraction is shaded?', FR(k, d), _shape_pic(shp, d, k),
                  mistakes=f'{k}/{d + 1}: counted the lines, not the parts. {d - k}/{d}: counted the parts that are not shaded.',
                  say='Count all the equal parts. Count the shaded parts.', stuck=f'Touch and count the equal parts. Reteach: recognize a {ORD[d][0]}.',
                  ell=ELL_SHADE, tier2=T2_STRIP, calc=dict(d=d, k=k, kind=shp),
                  steps=[S('Count all the equal parts.', d), S('Count the shaded parts.', k), S(f'{k} of {d} equal parts: {fw(k, d)}.', f'{k}/{d}')])
    if kind == 'set':
        d = rng.choice([2, 3, 4]); per = rng.randint(2, 3 if sup else 5); n = d * per
        k = 1
        kk = rng.choice(list(D.KINDS))
        pic = D.groups(n, d, kk) if sup else D.groups(n, 1, kk, ring=False)
        return mk('unitset', g, level, f'Find 1/{d} of {n}.', DG(per), pic,
                  mistakes=f'{n - per}: took the groups that are left. {d}: wrote the number of groups.',
                  say=f'Share {n} into {d} equal groups. 1 group is 1/{d}.', stuck=f'Deal {n} counters into {d} groups. Reteach: find a {ORD[d][0]}.',
                  ell='Point: "equal groups", "1 group". Students deal counters.', tier2=f'Use {n} real counters and {d} plates.',
                  calc=dict(n=n, d=d, k=k),
                  steps=[S(f'Share {n} into {d} equal groups.', f'{n} ÷ {d} = {per}'), S(f'1/{d} of {n} is 1 group.', per)])
    d = rng.choice([2, 3, 4])
    cells = [(i, d) for i in range(1, d)] + ['?']
    if d == 2: cells = [(1, 2), '?']
    return mk('countfr', g, level, f'Count in {ORD[d][1]}. What comes next?', FR(d, d), D.track(cells),
              mistakes=f'{d - 1}/{d + 1} or {d}/{d + 1}: changed the bottom number. 1/{d}: started again.',
              say=f'Count in {ORD[d][1]}: the bottom number stays {d}. {d}/{d} is 1 whole.', stuck=f'Count the parts of a strip cut into {ORD[d][1]}. Reteach: count in fractions up to a whole.',
              ell=f'Chorus: "1 {ORD[d][0]}, 2 {ORD[d][1]} …" pointing to each card.', tier2=f'Use a strip cut into {d}: add 1 part at a time.',
              calc=dict(d=d, shown=[list(c) for c in cells if c != '?']),
              steps=[S(f'The bottom number stays {d}.', d), S('The top number goes up by 1.', f'{d - 1} + 1 = {d}'), S(f'Next is {d}/{d}: 1 whole.', f'{d}/{d}')])




G2_SKILLS = ['unit', 'nonunit', 'whole', 'numline', 'unitset', 'cmpunit', 'eqbar', 'add']


def review(domain, grade, level, rng):
    gi = I.G_ORDER.index(grade)
    if domain == 'halves':
        if gi >= 3: return make(rng.choice(['unitset', 'unit', 'whole']), grade, level, rng)
        return _review_k(rng.choice(['halfshape', 'halfset']), grade, level, rng)
    if domain == 'decimals':                                   # Grade 3 content (tenths, hundredths) and later
        return G3.make(rng.choice(G3.DEC_REVIEW), grade, level, rng)
    if domain == 'fractions':
        if gi >= 4: return G3.make(rng.choice(G3.FRAC_REVIEW), grade, level, rng)
        if gi >= 3: return make(rng.choice(G2_SKILLS), grade, level, rng)
        if gi == 2: return _review_fr(grade, level, rng)
        return _review_k(rng.choice(['halfshape', 'halfset']), grade, level, rng)
    raise NotImplementedError(domain)


# ---------------------------------------------------------------- solve: work the answer out again from the picture and calc
def _attrs(s, name):
    return re.findall(rf'{name}="([^"]*)"', s or '')


def _parts(s, bar=None):
    """[(shaded, width)] of the data-p parts in a drawing (of one bar when `bar` is given)."""
    out = []
    for tag in re.findall(r'<(?:rect|path)\b[^>]*data-p="[su]"[^>]*>', s or ''):
        if bar is not None and f'data-bar="{bar}"' not in tag: continue
        w = re.search(r'data-w="([\d.]+)"', tag)
        out.append((('data-p="s"' in tag), float(w.group(1)) if w else 1.0))
    return out


def _ticks(s, line=0):
    xs = []
    for tag in re.findall(r'<line\b[^>]*data-tick="\d+"[^>]*>', s or ''):
        if f'data-line="{line}"' in tag: xs.append(float(re.search(r'x1="([\d.]+)"', tag).group(1)))
    return sorted(xs)


def _index(xs, x):
    i = min(range(len(xs)), key=lambda j: abs(xs[j] - x))
    assert abs(xs[i] - x) < 1.5, 'not on a mark'
    return i


def _raw(s): return [tuple(int(v) for v in x.split('/')) for x in _attrs(s, 'data-fr')]


def _fr(s): return [Fraction(a, b) for a, b in _raw(s)]


def _fs(v):
    v = Fraction(v); return f'{v.numerator}/{v.denominator}'


def _equal(ps): return max(w for _, w in ps) / min(w for _, w in ps) < 1.02


def solve(it):
    c, sk, pic = it['calc'], it['skill'], it.get('picture', '')
    a = it['answer']
    if 'how' in c: return G3.solve(it)                        # Grade 3 skills (fdp_g3.py)
    if sk in ('unit', 'halfshape') and a['type'] == 'circle':
        good = []
        for i, o in enumerate(a['options']):
            ps = _parts(o)
            ok = len(ps) == c['d'] and _equal(ps) and sum(s for s, _ in ps) == (1 if c['want'] == 'unit' else 0)
            if ok: good.append(i)
        assert len(good) == 1, f'{len(good)} options fit'
        return good[0]
    if sk in ('unit', 'nonunit'):
        ps = _parts(pic); assert _equal(ps)
        k = sum(s for s, _ in ps)
        return f'{k}/{len(ps)}'                 # not reduced: 2/4 shaded is written 2/4 here
    if sk == 'whole':
        ps = _parts(pic); assert _equal(ps)
        if a['type'] == 'digits': return str(len(ps))
        return f'{len(ps) - sum(s for s, _ in ps)}/{len(ps)}'
    if sk == 'grid':
        return str(len(_attrs(pic, 'data-sq')))
    if sk in ('cmpunit', 'cmpnon'):
        if all(str(o).lstrip().startswith('<svg') for o in a['options']):
            vals = []
            for o in a['options']:
                ps = _parts(o); assert _equal(ps)
                vals.append(round(sum(w for s, w in ps if s) / sum(w for _, w in ps), 4))
        else:
            vals = [_fr(o)[0] for o in a['options']]
        assert len(set(vals)) == len(vals)
        return vals.index(max(vals) if c['want'] == 'max' else min(vals))
    if sk == 'countfr':
        if 'data-tick' in pic:
            xs = _ticks(pic, 0)
            bx = [float(x) + float(w) / 2 for x, w in re.findall(r'<rect x="([\d.]+)" y="[\d.]+" width="([\d.]+)"[^>]*data-q="1"', pic)]
            n = len(xs) - 1; i = _index(xs, bx[0])
            lab = sorted(a for a, b in _raw(pic)); assert all(b == n for _, b in _raw(pic))
            assert lab == list(range(lab[0], lab[0] + 3)) and i in (lab[0] - 1, lab[-1] + 1)
            return f'{i}/{n}'
        shown = [tuple(map(int, x.split('/'))) for x in _attrs(pic, 'data-fr')]
        nums = [x[0] for x in shown]
        nxt = nums[-1] + (nums[-1] - nums[-2] if len(nums) > 1 else nums[-1])
        return f'{nxt}/{shown[0][1]}'
    if sk == 'numline':
        xs = _ticks(pic, 0)
        ax = float(_attrs(pic, 'data-arrow')[0])
        return f'{_index(xs, ax)}/{len(xs) - 1}'
    if sk == 'eqline':
        top, bot = _ticks(pic, 0), _ticks(pic, 1)
        gx = float(_attrs(pic, 'data-guide')[0])
        assert Fraction(_index(top, gx), len(top) - 1) == _fr(pic)[0]
        return f'{_index(bot, gx)}/{len(bot) - 1}'
    if sk == 'eqbar':
        top, bot = _parts(pic, 0), _parts(pic, 1)
        assert _equal(top) and _equal(bot)
        v = Fraction(sum(s for s, _ in top), len(top))
        if c.get('shade'):
            m = sum(s for s, _ in bot); assert Fraction(m, len(bot)) == v
        else:
            m = v * len(bot); assert m.denominator == 1
        return f'{int(m)}/{len(bot)}'
    if sk == 'scale':
        if c['kind'] == 'jug':
            marks = len(_attrs(pic, 'data-mark')); w = Fraction(_attrs(pic, 'data-water')[0]) * marks
            return f'{round(w)}/{marks}'
        xs = _ticks(pic, 0); rw = float(_attrs(pic, 'data-ribbon')[0])
        return f'{_index(xs, xs[0] + rw)}/{len(xs) - 1}'
    if sk in ('unitset', 'nonunitset', 'halfset'):
        k = c.get('k', 1)
        if 'data-grp' in pic:
            n, g = len(_attrs(pic, 'data-obj')), len(_attrs(pic, 'data-grp'))
            assert n == c['n'] and g == c['d']
            return str(n // g * k)
        if 'data-total' in pic:
            tot = int(_attrs(pic, 'data-total')[0]); ps = _parts(pic)
            assert sum(s for s, _ in ps) == k
            return str(tot // len(ps) * k)
        if 'data-obj' in pic: assert len(_attrs(pic, 'data-obj')) == c['n']
        return str(c['n'] // c['d'] * k)
    if sk == 'reason':
        if c['mode'] == 'whole': return str(c['left'] // (c['d'] - c['k']) * c['d'])
        if pic: assert len(_attrs(pic, 'data-obj')) == c['n'] and len(_attrs(pic, 'data-grp')) == c['d']
        return str(c['n'] - c['n'] // c['d'] * c['k'])
    if sk in ('partwhole', 'add', 'sub') and not pic:       # Core: the sum is the prompt, e.g. '3/9 + 4/9 =', '1 − 2/8 ='
        t = it['prompt']
        m = re.fullmatch(r'(\d+)/(\d+) \+ \? = 1', t)
        if m: return f'{int(m.group(2)) - int(m.group(1))}/{m.group(2)}'
        m = re.fullmatch(r'(?:(\d+)/(\d+)|1) ([+−]) (\d+)/(\d+) =', t)
        d = int(m.group(5)); x = int(m.group(1)) if m.group(1) else d
        assert not m.group(2) or int(m.group(2)) == d
        return f'{x + int(m.group(4)) if m.group(3) == "+" else x - int(m.group(4))}/{d}'
    if sk == 'partwhole':
        (an, d), = _raw(pic)
        assert 'data-num="1"' in pic
        if 'data-p=' in pic:
            ps = _parts(pic); assert len(ps) == d and sum(x for x, _ in ps) == an
        return f'{d - an}/{d}'
    if sk in ('add', 'sub'):
        fr = _raw(pic)
        ops = re.findall(r'data-op="1"[^>]*>([^<]+)<', pic)
        whole = 'data-num="1"' in pic.split('data-fr')[0]
        (yn, d) = fr[-1]
        xn = d if whole else fr[0][0]
        assert whole or fr[0][1] == d
        v = xn + yn if ops[0] == '+' else xn - yn
        if 'data-p=' in pic:                      # Support: the bar shows the same parts
            ps = _parts(pic)
            assert len(ps) == d and sum(s for s, _ in ps) == (xn + yn if ops[0] == '+' else xn)
        return f'{v}/{d}'
    raise KeyError(sk)


from . import fdp_g3 as G3  # noqa: E402  (Grade 3 skills; imports this module)
SKILLS.update(G3.SKILLS3)
