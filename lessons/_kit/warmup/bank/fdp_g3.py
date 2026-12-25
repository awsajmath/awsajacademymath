"""Grade 3 skills of the Fractions, Decimals and Percentages bank (fdp.py): 35 lessons, WRM Year 4 Fractions and
Decimals A and B (CCSS 3.NF.A, with the decimal steps of 4.NF.C). One skill per lesson (SKILLS3), each with Core and
Support levels. Support: smaller numbers, a picture that shows the numbers (bars, hundred squares, counters on a
place value chart), fewer words. Core: the lesson's numbers, often a bare equation.

Every item has calc['how'] (how solve() reads it) and calc['form'] (how the answer is written: 'frac:8' in eighths,
'mixed:4', 'auto:4' a whole number, fraction or mixed number, 'num' a whole number or a decimal). solve() works the
answer out again from the picture (equation tokens, number line labels and marks, counters, shaded parts) with code
apart from the generator. Drawings: fdp_draw3.py (and fdp_draw.py).
"""
import re
from fractions import Fraction
from math import gcd

from . import fdp as F
from . import fdp_draw as D
from . import fdp_draw3 as E

SKILLS3 = {
    'whole3': 'the parts that make 1 whole (bar, or a part-whole equation)',
    'numer3': 'what fraction is shaded; a/b is a groups of 1/b',
    'nl3': 'the fraction at the arrow on a 0 to 1 number line',
    'eqnl3': 'equivalent fractions on two number lines',
    'eqfam': 'equivalent fractions: split every part (two bars, or write in other parts)',
    'cmpfr3': 'circle the greater / greatest / smallest fraction (same numerator or same denominator)',
    'countb1': 'count on or back in fractions past 1 whole (number track)',
    'improper': 'the shaded bars as an improper fraction',
    'mix2imp': 'a mixed number as an improper fraction',
    'imp2mix': 'an improper fraction as a mixed number',
    'partmix': 'break apart a mixed number (3 2/5 = 3 + ?, = 1 + ?)',
    'nlmix': 'the mixed number at the arrow on a number line',
    'cmpmix': 'circle the greater / greatest / smallest mixed number',
    'add3': 'add two or more fractions with the same denominator',
    'addmix': 'add a fraction or a whole number to a mixed number',
    'sub3': 'subtract two fractions (and from 1 whole)',
    'submix': 'subtract a whole number or a fraction from a mixed number',
    'tenthfr': 'tenths as fractions (bar of 10, number line in tenths)',
    'tenthdec': 'tenths as decimals',
    'pvtenth': 'the number on an Ones | Tenths place value chart',
    'tenthnl': 'the decimal at the arrow on a number line in tenths',
    'div10a': 'divide a 1-digit number by 10',
    'div10b': 'divide a 2-digit number by 10',
    'div100': 'divide a 1- or 2-digit number by 100',
    'hundfr': 'hundredths as fractions (hundred square)',
    'hunddec': 'hundredths as decimals',
    'pvhund': 'the number on an Ones | Tenths | Hundredths chart',
    'whole10': 'two decimals (tenths) that make 1 whole',
    'whole100': 'two decimals (hundredths) that make 1 whole',
    'partdec': 'break apart a decimal into ones, tenths and hundredths',
    'flexdec': 'break apart a decimal in other ways (0.73 = 0.6 + 0.13)',
    'hqdec': 'halves and quarters as decimals (and back)',
    'cmpdec': 'compare two decimals with <, > or =',
    'orddec': 'circle the greatest / smallest decimal',
    'round': 'round a decimal to the nearest whole number',
}

RULES3 = [('add fractions and mixed', 'addmix'), ('add two or more', 'add3'), ('compare and order mixed', 'cmpmix'),
          ('compare and order non-unit', 'cmpfr3'), ('compare decimals', 'cmpdec'), ('improper fractions to mixed', 'imp2mix'),
          ('mixed numbers to improper', 'mix2imp'), ('count beyond 1', 'countb1'), ('by 100', 'div100'),
          ('1-digit number by 10', 'div10a'), ('2-digit number by 10', 'div10b'), ('equivalent fraction families', 'eqfam'),
          ('equivalent fractions on a number line', 'eqnl3'), ('break apart decimals in different ways', 'flexdec'),
          ('fractions on a number line', 'nl3'), ('halves and quarters as decimals', 'hqdec'), ('hundredths as decimals', 'hunddec'),
          ('hundredths as fractions', 'hundfr'), ('hundredths on a place value', 'pvhund'), ('whole with hundredths', 'whole100'),
          ('whole with tenths', 'whole10'), ('number lines with mixed', 'nlmix'), ('order decimals', 'orddec'),
          ('break apart a mixed', 'partmix'), ('break apart decimals', 'partdec'), ('round to the nearest whole', 'round'),
          ('subtract from mixed', 'submix'), ('subtract two fractions', 'sub3'), ('tenths as decimals', 'tenthdec'),
          ('tenths as fractions', 'tenthfr'), ('tenths on a number line', 'tenthnl'), ('tenths on a place value', 'pvtenth'),
          ('understand improper', 'improper'), ('numerators of non-unit', 'numer3'), ('understand the whole', 'whole3')]

FRAC_REVIEW = ['whole3', 'numer3', 'nl3', 'eqfam', 'countb1', 'improper', 'mix2imp', 'add3', 'sub3', 'cmpfr3']
DEC_REVIEW = ['tenthdec', 'pvtenth', 'tenthnl', 'hunddec', 'pvhund', 'whole10', 'div10a', 'hqdec', 'cmpdec', 'round']


def skill_of(title):
    t = title.lower()
    for k, v in RULES3:
        if k in t: return v
    raise NotImplementedError(f'fdp: no G3 skill for "{title}"')


# ---------------------------------------------------------------- the answer, worked out by the generator
ORD, S, FR, DG, fw = F.ORD, F.S, F.FR, F.DG, F.fw


def mixs(w, n, d): return f'{w} {n}/{d}'


def MX(w, n, d): return {'type': 'fraction', 'value': mixs(w, n, d)}


def hs(h):
    """hundredths (an int) written as a decimal: 40 -> '0.4', 307 -> '3.07', 200 -> '2'"""
    w, r = divmod(h, 100)
    if r == 0: return str(w)
    return f'{w}.{r // 10}' if r % 10 == 0 else f'{w}.{r:02d}'


def DEC(h): return {'type': 'digits', 'value': hs(h)}


def auto_ans(num, d):
    """num/d as the answer box wants it: a whole number, a fraction (under 1) or a mixed number."""
    w, r = divmod(num, d)
    if r == 0: return DG(w)
    if w == 0: return FR(r, d)
    return MX(w, r, d)


def auto_s(num, d):
    w, r = divmod(num, d)
    return str(w) if r == 0 else (f'{r}/{d}' if w == 0 else mixs(w, r, d))


def spoken(parts):
    out = []
    for p in parts:
        if isinstance(p, tuple) and p[0] == 'm': out.append(f'{p[1]} and {fw(p[2], p[3])}')
        elif isinstance(p, tuple): out.append(fw(p[0], p[1]))
        elif p == '?': out.append('what')
        else: out.append({'+': 'plus', '−': 'minus', '×': 'times', '÷': 'divided by', '=': 'equals'}.get(p, p))
    return ' '.join(out) + '?'


def ptxt(p):
    if isinstance(p, tuple) and p[0] == 'm': return mixs(p[1], p[2], p[3])
    if isinstance(p, tuple): return f'{p[0]}/{p[1]}'
    return '?' if p == '?' else p


def eqs(parts): return ' '.join(ptxt(p) for p in parts)


def mk(skill, g, level, prompt, answer, pic, how, form=None, mh=None, **kw):
    calc = dict(kw.pop('calc', {}), how=how)
    if form: calc['form'] = form
    it = F.mk(skill, g, level, prompt, answer, pic, calc=calc, **kw)
    if mh: it['min_h_mm'] = max(it.get('min_h_mm', 0), mh)
    return it


ELL_FR = 'Point: "equal parts", "shaded", "whole". Students point and echo. Accept pointing or the fraction said.'
ELL_DEC = 'Point and say: "ones", "tenths", "hundredths", "decimal point". Students echo and point to each column.'
T2_DEC = 'Build it with place value counters on a printed chart: 1, 0.1 and 0.01 counters.'
T2_FR = 'Use fraction strips: lay them out, shade and count the equal parts.'


def _kind(d, rng):
    return rng.choice(['bar', 'pie'] + (['grid'] if d in (6, 8, 10, 12) else []))


# ---------------------------------------------------------------- the skills
def make(skill, g, level, rng):
    sup = level == 'Support'

    if skill == 'whole3':
        if sup:
            d = rng.choice([3, 4, 5, 6]); k = rng.randint(1, d - 1); kind = rng.choice(['bar', 'pie'])
            return mk(skill, g, level, 'How much more makes 1 whole?', FR(d - k, d), F._shape_pic(kind, d, k), 'g2:whole',
                      mistakes=f'{k}/{d}: wrote the shaded part. {d - k}/{k}: wrong denominator.',
                      say=f'1 whole is {d}/{d}. Count the parts that are not shaded.', stuck=f'Count the white parts. Reteach: {d}/{d} is 1 whole.',
                      ell='Point: "shaded", "not shaded", "1 whole". Students count the white parts.', tier2=T2_FR,
                      calc=dict(d=d, k=k, kind=kind),
                      steps=[S(f'1 whole is all {d} parts.', f'{d}/{d}'), S(f'{k} parts are shaded.', f'{k}/{d}'),
                             S('Count the parts that are not shaded.', f'{d} − {k} = {d - k}'), S(f'{d - k}/{d} more makes 1 whole.', f'{d - k}/{d}')])
        d = rng.choice([6, 7, 8, 9, 10, 12])
        if rng.random() < .5:
            a = rng.randint(1, d - 1); parts = [(a, d), '+', '?', '=', '1']; r = d - a; given = [a]
        else:
            a = rng.randint(1, d - 3); b = rng.randint(1, d - 1 - a); r = d - a - b; given = [a, b]
            parts = ['1', '=', (a, d), '+', '?', '+', (b, d)] if rng.random() < .5 else [(a, d), '+', (b, d), '+', '?', '=', '1']
        return mk(skill, g, level, 'What fraction makes 1 whole?', FR(r, d), E.eqn(parts, 46), 'eq', f'frac:{d}', read=spoken(parts),
                  mistakes=f'{sum(given)}/{d}: added the parts given. {r}/{d + r}: changed the denominator.',
                  say=f'1 whole is {d}/{d}. How many more {ORD[d][1]} make {d}/{d}?', stuck=f'Draw a bar in {d} parts; shade the parts given and count the rest. Reteach: understand the whole.',
                  ell='Point: "1 whole", "part". Say "' + f'{d} {ORD[d][1]} make 1 whole".', tier2=T2_FR, calc=dict(d=d, given=given),
                  steps=[S(f'1 whole is {d}/{d}.', f'1 = {d}/{d}'), S('Take away the parts given.', f'{d} − {" − ".join(map(str, given))} = {r}'),
                         S(f'The missing part is {r}/{d}.', f'{r}/{d}')])

    if skill == 'numer3':
        if sup:
            d = rng.choice([3, 4, 5, 6]); k = rng.randint(2, d - 1); kind = 'bar'
        else:
            d = rng.choice([6, 7, 8, 9, 10, 12]); k = rng.randint(2, d - 1); kind = _kind(d, rng)
        if sup or rng.random() < .5:
            return mk(skill, g, level, 'What fraction is shaded?', FR(k, d), F._shape_pic(kind, d, k), 'g2:nonunit',
                      mistakes=f'{k}/{d - k}: shaded over not shaded. {d - k}/{d}: counted the white parts.',
                      say='The denominator: all the equal parts. The numerator: the shaded parts.', stuck='Count all the parts, then the shaded parts. Reteach: the numerator counts the parts we have.',
                      ell=F.ELL_SHADE, tier2=F.T2_STRIP, calc=dict(d=d, k=k, kind=kind),
                      steps=[S('Count all the equal parts: the denominator.', d), S('Count the shaded parts: the numerator.', k), S(f'{k}/{d} is shaded.', f'{k}/{d}')])
        parts = [(k, d), '=', '?', '×', (1, d)]
        return mk(skill, g, level, 'How many groups of 1/' + str(d) + '?', DG(k), E.eqn(parts, 46), 'eq', 'num', read=f'{fw(k, d)} is how many groups of 1 {ORD[d][0]}?',
                  mistakes=f'{d}: used the denominator. 1: thought there is 1 part.',
                  say=f'{k}/{d} is {k} parts. Each part is 1/{d}.', stuck=f'Shade {k} parts of a bar in {d}; count them. Reteach: the numerator.',
                  ell='Point to the top number: "numerator", "how many parts". Students say "' + f'{k} {ORD[d][1]}".', tier2=T2_FR, calc=dict(d=d, k=k),
                  steps=[S(f'1/{d} is 1 equal part.', f'1/{d}'), S(f'{k}/{d} is {k} of those parts.', f'{k} × 1/{d}'), S(f'The answer is {k}.', k)])

    if skill == 'nl3':
        d = rng.choice([2, 3, 4, 5]) if sup else rng.choice([6, 7, 8, 9, 10, 12])
        k = rng.randint(1, d - 1)
        return mk(skill, g, level, 'What fraction is the arrow on?', FR(k, d), D.nline(d, at=k, fs=30 if d > 9 else 34), 'g2:numline',
                  mistakes=f'{k}/{d + 1}: counted the marks, not the equal parts. {k + 1}/{d}: counted the 0 mark.',
                  say='Count the equal parts from 0 to 1. Count the jumps to the arrow.', stuck='Count the gaps, not the marks. Reteach: fractions on a number line.',
                  ell='Point: "0", "1", "jump". Students count the jumps aloud.', tier2='Lay a paper strip folded into the same parts on the line.',
                  calc=dict(d=d, k=k), steps=[S('Count the equal parts from 0 to 1.', d), S('Count the jumps to the arrow.', k), S(f'The arrow is on {k}/{d}.', f'{k}/{d}')])

    if skill == 'eqnl3':
        if sup:
            a, b = rng.choice([(2, 4), (2, 6), (3, 6), (2, 8), (4, 8)]); k = 1
        else:
            a, b = rng.choice([(2, 8), (2, 10), (3, 9), (3, 12), (4, 8), (4, 12), (5, 10), (6, 12)]); k = rng.randint(1, a - 1)
            if rng.random() < .45: a, b, k = b, a, k * b // a      # the other way: from the line with more parts
        m = k * b // a
        return mk(skill, g, level, 'Write the fraction in the box.', FR(m, b), E.eq_lines3(a, k, b, fs=32 if max(a, b) > 8 else 34), 'g2:eqline',
                  read=f'The 2 number lines are the same length. Find the {ORD[b][1]} in line with {fw(k, a)}.',
                  mistakes=f'{k}/{b}: kept the numerator. {m}/{a}: kept the denominator.',
                  say='Follow the dashed line down. Count the jumps on the bottom line from 0.', stuck='Count the bottom jumps up to the dashed line. Reteach: equivalent fractions on a number line.',
                  ell='Point: "in line", "the same". Students trace the dashed line and count.', tier2='Lay 2 fraction strips, one under the other; find where they line up.',
                  calc=dict(a=a, k=k, b=b),
                  steps=[S(f'Find {k}/{a} on the top line.', f'{k}/{a}'), S('Go straight down to the bottom line.'), S(f'Count the {ORD[b][1]} from 0.', m), S(f'{k}/{a} = {m}/{b}.', f'{m}/{b}')])

    if skill == 'eqfam':
        if sup:
            a, b = rng.choice([(2, 4), (2, 6), (3, 6), (4, 8), (5, 10)]); k = rng.randint(1, a - 1); m = k * b // a
            return mk(skill, g, level, 'Write the bottom fraction.', FR(m, b), D.two_bars(a, k, b, m, lab1=(k, a), lab2='?'), 'g2:eqbar',
                      read='The 2 bars are the same. What fraction of the bottom bar is shaded?',
                      mistakes=f'{m}/{a}: used the top denominator. {k}/{b}: kept the numerator.',
                      say=f'Every part of the top bar is split into {b // a}. Count the bottom parts and the shaded ones.', stuck='Count all the bottom parts, then the shaded ones. Reteach: equivalent fraction families.',
                      ell='Point: "the same amount", "split". Students trace the shading on both bars.', tier2='Fold 2 same-size strips; fold one again.',
                      calc=dict(a=a, k=k, b=b, shade=True),
                      steps=[S(f'Each {ORD[a][0]} is split into {b // a} parts.', f'{a} × {b // a} = {b}'), S('Count the shaded parts.', m), S(f'{k}/{a} = {m}/{b}.', f'{m}/{b}')])
        a0 = rng.choice([2, 3, 4, 5, 6]); f = rng.choice([x for x in (2, 3, 4) if a0 * x <= 12])
        k0 = rng.choice([x for x in range(1, a0) if gcd(x, a0) == 1])
        if rng.random() < .65: k, a, b = k0, a0, a0 * f        # into more parts
        else: k, a, b = k0 * f, a0 * f, a0                        # into fewer parts
        m = k * b // a
        parts = [(k, a), '=', '?']
        return mk(skill, g, level, f'Write {k}/{a} in {ORD[b][1]}.', FR(m, b), E.eqn(parts, 48), 'eq', f'frac:{b}',
                  read=f'Write {fw(k, a)} in {ORD[b][1]}.',
                  mistakes=f'{k}/{b}: changed only the denominator. {k * b}/{b}: multiplied the numerator by {b}.',
                  say=(f'Split every {ORD[a][0]} into {b // a}: the numerator and the denominator are both multiplied by {b // a}.' if b > a
                       else f'Join every {a // b} parts into 1: divide the numerator and the denominator by {a // b}.'),
                  stuck=f'Draw 2 bars the same size: one in {a} parts, one in {b} parts. Reteach: equivalent fraction families.',
                  ell='Say "the same amount, more parts" with 2 strips. Students echo.', tier2='Use a fraction wall: read straight down.',
                  calc=dict(a=a, k=k, b=b),
                  steps=[S(f'{a} {"×" if b > a else "÷"} {max(a, b) // min(a, b)} = {b}', b),
                         S(f'Do the same to the numerator: {k} {"×" if b > a else "÷"} {max(a, b) // min(a, b)} = {m}', m), S(f'{k}/{a} = {m}/{b}.', f'{m}/{b}')])

    if skill == 'cmpfr3':
        if sup:
            d = rng.choice([4, 5, 6, 8]); a, b = rng.sample(range(1, d), 2)
            opts = [D.bar_option(d, a, label=(a, d)), D.bar_option(d, b, label=(b, d))]
            return mk(skill, g, level, 'Circle the greater fraction.', {'type': 'circle', 'options': opts, 'right': 0 if a > b else 1, 'stack': True}, '', 'g2:cmpnon',
                      focus=False, mistakes=f'{min(a, b)}/{d}: looked at the shorter shading.',
                      say='Same denominator: the parts are the same size. More parts shaded is greater.', stuck='Count the shaded parts on each bar. Reteach: compare fractions.',
                      ell='Point: "more shaded", "less shaded". Students say "greater".', tier2='Shade 2 strips with the same parts; lay them side by side.',
                      calc=dict(den=[d, d], num=[a, b], want='max'),
                      steps=[S('Same denominator: same size parts.', ORD[d][1]), S('Compare the numerators.', f'{a} and {b}'), S(f'{max(a, b)}/{d} is greater.', f'{max(a, b)}/{d}')])
        want = rng.choice(['max', 'min']); word = 'greatest' if want == 'max' else 'smallest'
        if rng.random() < .5:
            d = rng.choice([7, 8, 9, 10, 11, 12]); ns = rng.sample(range(1, d), 3); ds = [d] * 3
            how = 'Same denominator: compare the numerators.'
        else:
            n = rng.choice([2, 3, 4, 5, 6]); ds = rng.sample(range(n + 1, 13), 3); ns = [n] * 3
            how = 'Same numerator: the more parts in the whole, the smaller each part.'
        vals = [Fraction(x, y) for x, y in zip(ns, ds)]
        right = vals.index(max(vals) if want == 'max' else min(vals))
        return mk(skill, g, level, f'Circle the {word} fraction.', {'type': 'circle', 'options': [D.frac_html(x, y) for x, y in zip(ns, ds)], 'right': right}, '', 'g2:cmpnon',
                  focus=False, mistakes='Compared the denominators like whole numbers (a bigger denominator means smaller parts).',
                  say=how, stuck='Draw the fractions as bars the same size. Reteach: compare and order non-unit fractions.',
                  ell='Point to the top numbers, then the bottom numbers: "same" or "different".', tier2='Use a fraction wall: compare the lengths.',
                  calc=dict(den=ds, num=ns, want=want),
                  steps=[S(how), S('Put them in order.', ' < '.join(f'{x}/{y}' for x, y in sorted(zip(ns, ds), key=lambda p: Fraction(*p)))),
                         S(f'{ns[right]}/{ds[right]} is the {word}.', f'{ns[right]}/{ds[right]}')])

    if skill == 'countb1':
        if sup:
            d = rng.choice([2, 3, 4]); st = 1; nc = 4; back = False
        else:
            d = rng.choice([3, 4, 5, 6, 8]); st = rng.choice([1, 1, 2, 3] if d > 3 else [1, 2]); nc = 5; back = rng.random() < .4
        lo = max(1, d + 1 - st * (nc - 1)); hi = d - 1
        s0 = rng.randint(lo, hi) if lo <= hi else 1                       # the run crosses 1 whole
        vals = [s0 + i * st for i in range(nc)]
        if back: vals = vals[::-1]
        qi = nc - 1 if sup else rng.randint(1, nc - 1)
        cells = [Fraction(v, d) for v in vals]; cells[qi] = '?'
        ans = vals[qi]
        dirw = 'back' if back else 'on'
        stepw = f'1/{d}' if st == 1 else f'{st}/{d}'
        return mk(skill, g, level, f'Count {dirw} in steps of {stepw}.' if st > 1 else f'Count {dirw} in {ORD[d][1]}.', auto_ans(ans, d), E.vtrack(cells, 28 if sup else 26, cw=100 if sup else 96),
                  'track', f'auto:{d}', read=f'Count {dirw} in steps of {fw(st, d)}. What goes in the box?',
                  mistakes=f'{ans}/{d + 1}: changed the denominator. After {d}/{d} comes 1, then 1 and 1 {ORD[d][0]}.',
                  say=f'{d}/{d} is 1 whole. Keep counting: 1 and 1/{d}, 1 and 2/{d} …', stuck=f'Count on a number line in {ORD[d][1]} past 1. Reteach: count beyond 1.',
                  ell=f'Chorus the count, pointing to each cell: "… 1 whole, 1 and 1 {ORD[d][0]} …".', tier2=f'Line up fraction strips in {ORD[d][1]} past 1 whole and count the parts.',
                  calc=dict(d=d, st=st, vals=vals, qi=qi),
                  steps=[S(f'Each step is {fw(st, d)}.', stepw), S(f'{d}/{d} is 1 whole.', '1'),
                         S(f'Count {dirw} to the box.', auto_s(ans, d)), S(f'The box is {auto_s(ans, d)}.', auto_s(ans, d))])

    if skill == 'improper':
        if sup:
            d = rng.choice([2, 3, 4]); w = 1
        else:
            d = rng.choice([3, 4, 5, 6, 8]); w = rng.randint(1, 3 if d <= 5 else 2)
        n = rng.randint(1, d - 1); N = w * d + n
        return mk(skill, g, level, 'Write the shaded part as an improper fraction.', FR(N, d), E.wholes_bars(w, n, d, h=44 if w < 3 else 38), 'improper',
                  mh=24 if w + 1 > 2 else None, read=f'Each bar is 1 whole. Count the shaded {ORD[d][1]}. Write an improper fraction.',
                  mistakes=f'{n}/{d}: counted only the last bar. {N}/{N + d - n}: counted all the parts as the denominator.',
                  say=f'Each bar is 1 whole in {d} parts. Count all the shaded {ORD[d][1]}.', stuck=f'Count the shaded parts across the bars: 1, 2, 3 … Reteach: improper fractions.',
                  ell='Point: "1 whole" (a full bar), "improper" (more than 1 whole). Students count the shaded parts.', tier2=f'Use fraction strips in {ORD[d][1]}: lay out {w + 1} wholes.',
                  calc=dict(w=w, n=n, d=d),
                  steps=[S(f'Each whole has {d} {ORD[d][1]}.', d), S(f'{w} full {"bar" if w == 1 else "bars"}: {w} × {d} = {w * d}', w * d),
                         S(f'Add the {n} in the last bar.', f'{w * d} + {n} = {N}'), S(f'{N}/{d}.', f'{N}/{d}')])

    if skill in ('mix2imp', 'imp2mix'):
        if sup:
            d = rng.choice([2, 3, 4, 5]); w = rng.randint(1, 2)
        else:
            d = rng.choice([3, 4, 5, 6, 7, 8, 10]); w = rng.randint(1, 5 if d <= 5 else 3)
        n = rng.randint(1, d - 1); N = w * d + n
        to_imp = skill == 'mix2imp'
        parts = [('m', w, n, d), '=', '?'] if to_imp else [(N, d), '=', '?']
        pic = E.eqn(parts, 46)
        if sup: pic = E.vstack([pic, E.wholes_bars(w, n, d, h=36)])
        return mk(skill, g, level, 'Write it as an improper fraction.' if to_imp else 'Write it as a mixed number.', FR(N, d) if to_imp else MX(w, n, d), pic,
                  'eq', f'frac:{d}' if to_imp else f'mixed:{d}', mh=30 if sup else None, read=spoken(parts),
                  mistakes=(f'{w + n}/{d}: added the whole number to the numerator. {w * n + d}/{d}: multiplied the wrong numbers.' if to_imp
                            else f'{N // d} {N % d}/{N}: changed the denominator. {N % d} {N // d}/{d}: swapped the parts.'),
                  say=(f'Each whole is {d}/{d}. {w} wholes are {w * d}/{d}. Add {n}/{d}.' if to_imp else f'How many {d}/{d} wholes are in {N}/{d}? The parts left over make the fraction.'),
                  stuck=f'Draw the bars: each whole in {d} parts. Count. Reteach: {"mixed numbers to improper fractions" if to_imp else "improper fractions to mixed numbers"}.',
                  ell='Point: "whole number", "fraction", "mixed number", "improper fraction". Students echo.', tier2=f'Use fraction strips in {ORD[d][1]}: group them into wholes.',
                  calc=dict(w=w, n=n, d=d),
                  steps=([S(f'Each whole is {d} {ORD[d][1]}.', f'{w} × {d} = {w * d}'), S(f'Add the {n} more.', f'{w * d} + {n} = {N}'), S(f'{mixs(w, n, d)} = {N}/{d}.', f'{N}/{d}')]
                         if to_imp else [S(f'Make wholes of {d}/{d}.', f'{N} ÷ {d} = {w} r {n}'), S(f'{w} wholes and {n} {ORD[d][1] if n > 1 else ORD[d][0]} left.', mixs(w, n, d)),
                                         S(f'{N}/{d} = {mixs(w, n, d)}.', mixs(w, n, d))]))

    if skill == 'partmix':
        d = rng.choice([3, 4, 5, 6]) if sup else rng.choice([4, 5, 6, 8, 10])
        w = rng.randint(1, 3) if sup else rng.randint(2, 6)
        n = rng.randint(1, d - 1)
        mode = 'frac' if sup else rng.choice(['frac', 'whole', 'flex', 'flex'])
        if mode == 'frac': parts = [('m', w, n, d), '=', str(w), '+', '?']; ans = n
        elif mode == 'whole': parts = [('m', w, n, d), '=', '?', '+', (n, d)]; ans = w * d
        else:
            a = rng.randint(1, w - 1); parts = [('m', w, n, d), '=', str(a), '+', '?']; ans = (w - a) * d + n
        pic = E.eqn(parts, 44)
        if sup: pic = E.vstack([pic, E.wholes_bars(w, n, d, h=34)])
        return mk(skill, g, level, 'Complete the number sentence.', auto_ans(ans, d), pic, 'eq', f'auto:{d}', mh=30 if sup else None, read=spoken(parts),
                  mistakes=f'{auto_s(w * d + n - ans, d)}: wrote the part given. Took away from the wrong part.',
                  say=f'{mixs(w, n, d)} is {w} wholes and {n}/{d}. What part is missing?', stuck=f'Draw {w} whole bars and {n}/{d}; cover the part given. Reteach: break apart a mixed number.',
                  ell='Point: "whole", "part", "split". Students touch the whole bars, then the fraction.', tier2='Use a part-whole model with fraction strips in each part.',
                  calc=dict(w=w, n=n, d=d, mode=mode),
                  steps=[S(f'{mixs(w, n, d)} is {w} wholes and {n}/{d}.', f'{w} + {n}/{d}'), S('Find what is missing.', auto_s(ans, d)),
                         S(f'{eqs(parts).replace("?", auto_s(ans, d))}', auto_s(ans, d))])

    if skill == 'nlmix':
        if sup:
            d = rng.choice([2, 3, 4]); w = rng.randint(1, 4); span = 1
        else:
            d = rng.choice([3, 4, 5, 6]); w = rng.randint(1, 7); span = 2
        k = rng.choice([i for i in range(1, d * span) if i % d])
        pic = E.vline(Fraction(w), Fraction(1, d), d * span, at=k, labels=tuple(range(0, d * span + 1, d)), fs=34)
        ans = w * d + k
        return mk(skill, g, level, 'What number is the arrow on?', auto_ans(ans, d), pic, 'line', f'auto:{d}', read='What mixed number is the arrow on?',
                  mistakes=f'{k}/{d}: forgot the whole number. {auto_s(ans + d, d)}: counted from the wrong whole number.',
                  say=f'Find the whole number before the arrow. Count the {ORD[d][1]} from there.', stuck=f'Count the jumps between 2 whole numbers: {d}. Reteach: number lines with mixed numbers.',
                  ell='Point: "whole number", "jump", "arrow". Students count the jumps aloud.', tier2='Lay fraction strips along the line.',
                  calc=dict(w=w, d=d, k=k),
                  steps=[S(f'Each whole is split into {d} jumps.', ORD[d][1]), S('Find the whole number before the arrow.', w + k // d),
                         S('Count the jumps after it.', k % d), S(f'The arrow is on {auto_s(ans, d)}.', auto_s(ans, d))])

    if skill == 'cmpmix':
        if sup:
            d = rng.choice([2, 3, 4])
            while True:
                x = (rng.randint(1, 2), rng.randint(1, d - 1)); y = (rng.randint(1, 2), rng.randint(1, d - 1))
                if x != y: break
            slots = max(x[0], y[0]) + 1
            opts = [E.mixed_option(x[0], x[1], d, slots), E.mixed_option(y[0], y[1], d, slots)]
            gx = x[0] * d + x[1] > y[0] * d + y[1]
            g_ = x if gx else y
            return mk(skill, g, level, 'Circle the greater number.', {'type': 'circle', 'options': opts, 'right': 0 if gx else 1, 'stack': True}, '', 'cmp',
                      focus=False, mistakes='Looked at the fraction first: compare the whole numbers first.',
                      say='Compare the whole numbers first. If they are the same, compare the fractions.', stuck='Count the full bars first. Reteach: compare mixed numbers.',
                      ell='Point: "whole", "greater". Students point to the longer shading.', tier2='Build both with fraction strips; lay them side by side.',
                      calc=dict(d=d, want='max', a=list(x), b=list(y)),
                      steps=[S('Compare the whole numbers.', f'{x[0]} and {y[0]}'), S('If they are the same, compare the fractions.'),
                             S(f'{mixs(g_[0], g_[1], d)} is greater.', mixs(g_[0], g_[1], d))])
        d = rng.choice([4, 5, 6, 8, 10]); want = rng.choice(['max', 'min']); word = 'greatest' if want == 'max' else 'smallest'
        while True:
            ws = [rng.randint(1, 4) for _ in range(3)]
            if len(set(ws)) == 3: ws[rng.randrange(3)] = ws[(rng.randrange(2) + 1) % 3]   # two share a whole number
            xs = [(w, rng.randint(1, d - 1)) for w in ws]
            vals = [w * d + n for w, n in xs]
            if len(set(vals)) == 3: break
        right = vals.index(max(vals) if want == 'max' else min(vals))
        srt = sorted(xs, key=lambda t: t[0] * d + t[1])
        return mk(skill, g, level, f'Circle the {word} number.', {'type': 'circle', 'options': [E.mix_html(w, n, d) for w, n in xs], 'right': right}, '', 'cmp',
                  focus=False, mistakes='Compared the fractions before the whole numbers.',
                  say='Whole numbers first. Same whole number: compare the numerators (same denominator).', stuck='Place them on a number line. Reteach: compare and order mixed numbers.',
                  ell='Point: "whole number", "fraction", "greatest", "smallest". Students echo.', tier2='Draw each one as bars and compare.',
                  calc=dict(d=d, want=want, xs=[list(t) for t in xs]),
                  steps=[S('Compare the whole numbers.', ', '.join(str(w) for w, _ in xs)), S('Same whole number: compare the fractions.'),
                         S('In order:', ' < '.join(mixs(w, n, d) for w, n in srt)), S(f'{mixs(*xs[right], d)} is the {word}.', mixs(*xs[right], d))])

    if skill in ('add3', 'sub3'):
        add = skill == 'add3'
        if sup:
            d = rng.choice([4, 5, 6, 7, 8])
            if add: a = rng.randint(1, d - 2); b = rng.randint(1, d - 1 - a)
            else: a = rng.randint(2, d - 1); b = rng.randint(1, a - 1)
            parts = [(a, d), '+' if add else '−', (b, d), '=', '?']; terms = [a, b]
            pic = E.vstack([E.eqn(parts, 44), E.sum_bars(0, a, b, d, take=not add, h=56)])
            r = a + b if add else a - b
            how_s = f'{a} {"+" if add else "−"} {b} = {r}'
        else:
            d = rng.choice([7, 8, 9, 10, 11, 12])
            if add:
                if rng.random() < .55:
                    a = rng.randint(1, d - 3); b = rng.randint(1, d - 2 - a); c = rng.randint(1, d - 1 - a - b)
                    parts = [(a, d), '+', (b, d), '+', (c, d), '=', '?']; terms = [a, b, c]; r = a + b + c
                else:
                    a = rng.randint(1, d - 2); b = rng.randint(1, d - 1 - a); parts = [(a, d), '+', (b, d), '=', '?']; terms = [a, b]; r = a + b
                how_s = ' + '.join(map(str, terms)) + f' = {r}'
            else:
                mode = rng.choice(['two', 'two', 'one', 'big'])
                if mode == 'one': a = d; b = rng.randint(1, d - 1); parts = ['1', '−', (b, d), '=', '?']
                elif mode == 'big': a = rng.randint(d + 1, 2 * d - 2); b = rng.randint(a - d + 1, d - 1); parts = [(a, d), '−', (b, d), '=', '?']
                else: a = rng.randint(3, d - 1); b = rng.randint(1, a - 1); parts = [(a, d), '−', (b, d), '=', '?']
                terms = [a, b]; r = a - b; how_s = f'{a} − {b} = {r}'
            pic = E.eqn(parts, 46)
        return mk(skill, g, level, 'Add.' if add else 'Subtract.', FR(r, d), pic, 'eq', f'frac:{d}', mh=26 if sup else None, read=spoken(parts),
                  mistakes=(f'{r}/{d * len(terms)}: added the denominators too.' if add else f'{r}/0: subtracted the denominators too. 1 − a fraction: write 1 as {d}/{d} first.'),
                  say=f'Same denominator: {"add" if add else "subtract"} the numerators. The denominator stays {d}.',
                  stuck=f'Use a bar in {d} parts: {"shade each part in a new color" if add else "shade, then cross out"}. Reteach: {"add two or more fractions" if add else "subtract two fractions"}.',
                  ell=f'Say it in words: "{ORD[d][1]} {"plus" if add else "minus"} {ORD[d][1]} is {ORD[d][1]}". The word stays the same.', tier2=T2_FR,
                  calc=dict(d=d, terms=terms),
                  steps=[S('The denominators are the same. Keep it.', d), S(f'{"Add" if add else "Subtract"} the numerators.', how_s), S(f'The answer is {r}/{d}.', f'{r}/{d}')])

    if skill in ('addmix', 'submix'):
        add = skill == 'addmix'
        d = rng.choice([3, 4, 5, 6]) if sup else rng.choice([4, 5, 6, 7, 8, 10])
        if sup:
            w = rng.randint(1, 2)
            if add: n = rng.randint(1, d - 2); b = rng.randint(1, d - 1 - n)
            else: n = rng.randint(2, d - 1); b = rng.randint(1, n - 1)
            parts = [('m', w, n, d), '+' if add else '−', (b, d), '=', '?']
            pic = E.vstack([E.eqn(parts, 42), E.sum_bars(w, n, b, d, take=not add, h=30)])
            ans = w * d + n + b if add else w * d + n - b
        else:
            mode = rng.choice(['whole', 'cross', 'cross', 'mixed'])
            w = rng.randint(1, 4); n = rng.randint(1, d - 1)
            if mode == 'whole':
                k = rng.randint(1, 4)
                parts = [str(k), '+', (n, d), '=', '?'] if add else [('m', w + k, n, d), '−', str(k), '=', '?']
                ans = k * d + n if add else w * d + n
            elif mode == 'cross':
                if add: b = rng.randint(d - n + 1, d - 1) if n > 1 else d - 1; parts = [('m', w, n, d), '+', (b, d), '=', '?']; ans = w * d + n + b
                else: b = rng.randint(n + 1, d - 1) if n < d - 1 else d - 1; parts = [('m', w, n, d), '−', (b, d), '=', '?']; ans = w * d + n - b
                if not add and n >= b: n = 1; parts[0] = ('m', w, 1, d); ans = w * d + 1 - b
            else:
                w2 = rng.randint(1, 3)
                if add:
                    n2 = rng.randint(1, d - 1 - n) if n < d - 1 else 0
                    if not n2: n = 1; n2 = 1
                    parts = [('m', w, n, d), '+', ('m', w2, n2, d), '=', '?']; ans = (w + w2) * d + n + n2
                else:
                    if n == 1: n = 2
                    n2 = rng.randint(1, n - 1); parts = [('m', w + w2, n, d), '−', ('m', w2, n2, d), '=', '?']; ans = w * d + n - n2
            pic = E.eqn(parts, 44)
            if ans % d == 0: return make(skill, g, level, rng)
        return mk(skill, g, level, 'Add.' if add else 'Subtract.', auto_ans(ans, d), pic, 'eq', f'auto:{d}', mh=30 if sup else None, read=spoken(parts),
                  mistakes=('Added the denominators. Forgot to make a whole: ' + f'{d}/{d} = 1.' if add else f'Took the fraction from the whole number. Crossing a whole: change 1 whole into {d}/{d}.'),
                  say=('Add the whole numbers, then the fractions. If the fractions make more than 1, make a new whole.' if add
                       else f'Take away the whole numbers, then the fractions. Not enough {ORD[d][1]}? Change 1 whole into {d}/{d}.'),
                  stuck=f'Draw bars for the mixed number and count {"on" if add else "back"} in {ORD[d][1]}. Reteach: {"add fractions and mixed numbers" if add else "subtract from mixed numbers"}.',
                  ell='Point: "whole number", "fraction", "mixed number". Students say the wholes, then the parts.', tier2=f'Use whole strips and strips in {ORD[d][1]}; {"join" if add else "take away"} and count.',
                  calc=dict(d=d, parts=eqs(parts)),
                  steps=[S('Work on the whole numbers and the fractions.', eqs(parts)), S(f'Count {"on" if add else "back"} in {ORD[d][1]}; {d}/{d} makes 1 whole.'),
                         S(f'The answer is {auto_s(ans, d)}.', auto_s(ans, d))])

    # ---------------- tenths and hundredths
    if skill == 'tenthfr':
        k = rng.randint(1, 9)
        if sup or rng.random() < .5:
            return mk(skill, g, level, 'What fraction is shaded?', FR(k, 10), D.bar(10, k, h=110), 'g2:nonunit',
                      mistakes=f'{k}/{10 - k}: shaded over not shaded. {10 - k}/10: counted the white parts.',
                      say='The whole has 10 equal parts: tenths. Count the shaded tenths.', stuck='Touch and count the parts: 10. Reteach: tenths as fractions.',
                      ell='Say "1 tenth, 2 tenths …" touching each part. Students echo.', tier2='Use a strip folded into 10; shade and count.',
                      calc=dict(d=10, k=k, kind='bar'), steps=[S('Count all the parts.', 10), S('Count the shaded parts.', k), S(f'{k}/10 is shaded.', f'{k}/10')])
        return mk(skill, g, level, 'What fraction is the arrow on?', FR(k, 10), D.nline(10, at=k, fs=30), 'g2:numline',
                  mistakes=f'{k}/11: counted the marks. {k + 1}/10: counted the 0 mark.',
                  say='0 to 1 is split into 10 jumps: tenths. Count the jumps to the arrow.', stuck='Count the gaps, not the marks. Reteach: tenths as fractions.',
                  ell='Point: "jump", "tenth". Students count the jumps aloud.', tier2='Lay a 10-part strip on the line.',
                  calc=dict(d=10, k=k), steps=[S('Count the jumps from 0 to 1.', 10), S('Count the jumps to the arrow.', k), S(f'The arrow is on {k}/10.', f'{k}/10')])

    if skill == 'tenthdec':
        k = rng.randint(1, 9)
        if sup:
            return mk(skill, g, level, 'Write the shaded part as a decimal.', DEC(k * 10), D.bar(10, k, h=110), 'shaded', 'num',
                      read='Each part is 1 tenth. Write the shaded part as a decimal.',
                      mistakes=f'{k}: forgot the 0 and the decimal point. 0.{10 - k}: counted the white parts.',
                      say=f'{k} tenths is 0 point {k}. 0 ones, {k} tenths.', stuck='Count the shaded tenths; write 0, the point, then the tenths. Reteach: tenths as decimals.',
                      ell=ELL_DEC, tier2=T2_DEC, calc=dict(k=k),
                      steps=[S('Each part is 1 tenth: 0.1.', '0.1'), S('Count the shaded tenths.', k), S(f'{k} tenths = 0.{k}.', f'0.{k}')])
        if rng.random() < .5:
            parts = [(k, 10), '=', '?']
            return mk(skill, g, level, 'Write it as a decimal.', DEC(k * 10), E.eqn(parts, 50), 'eq', 'num', read=f'Write {fw(k, 10)} as a decimal.',
                      mistakes=f'0.0{k}: wrote hundredths. {k}.0: wrote ones.', say=f'{k} tenths: 0 ones and {k} in the tenths column.',
                      stuck='Show it on an Ones | Tenths chart. Reteach: tenths as decimals.', ell=ELL_DEC, tier2=T2_DEC, calc=dict(k=k),
                      steps=[S('Tenths go just after the decimal point.'), S(f'{k}/10 = 0.{k}.', f'0.{k}')])
        return mk(skill, g, level, 'What decimal is the arrow on?', DEC(k * 10), E.vline(0, Fraction(1, 10), 10, at=k, labels=(0, 10)), 'line', 'num',
                  mistakes=f'0.{k + 1}: counted the 0 mark. {k}: forgot the decimal point.', say='Each jump is 0.1. Count the jumps from 0.',
                  stuck='Say "0.1, 0.2, 0.3 …" along the line. Reteach: tenths as decimals.', ell=ELL_DEC, tier2='Lay a 10-part strip on the line.', calc=dict(k=k),
                  steps=[S('0 to 1 has 10 jumps. Each jump is 0.1.', '0.1'), S('Count the jumps to the arrow.', k), S(f'The arrow is on 0.{k}.', f'0.{k}')])

    if skill in ('pvtenth', 'pvhund'):
        hund = skill == 'pvhund'
        if hund:
            cols = ['Ones', 'Tenths', 'Hundredths']
            cnt = [rng.randint(0, 2), rng.randint(0, 4), rng.randint(1, 5)] if sup else [rng.randint(0, 9), rng.randint(0, 9), rng.randint(1, 9)]
            if not sup and rng.random() < .3: cnt[1] = 0
            h = cnt[0] * 100 + cnt[1] * 10 + cnt[2]
        else:
            if sup: cols = ['Ones', 'Tenths']; cnt = [rng.randint(0, 3), rng.randint(1, 6)]; h = cnt[0] * 100 + cnt[1] * 10
            else: cols = ['Tens', 'Ones', 'Tenths']; cnt = [rng.randint(1, 4), rng.randint(0, 9), rng.randint(1, 9)]; h = cnt[0] * 1000 + cnt[1] * 100 + cnt[2] * 10
        pic = E.pv_chart(cols, cnt)
        return mk(skill, g, level, 'What number is shown?', DEC(h), pic, 'pv', 'num', mh=24,
                  read='Count the counters in each column. What number is shown?',
                  mistakes=f'{"".join(map(str, cnt))}: forgot the decimal point. A 0 left out when a column is empty.',
                  say='Count the counters in each column. Write the digits; the decimal point goes after the ones.', stuck=f'Point to each column and say its name. Reteach: {"hundredths" if hund else "tenths"} on a place value chart.',
                  ell=ELL_DEC, tier2=T2_DEC, calc=dict(cols=cols, cnt=cnt),
                  steps=[S(f'{c}: {k}', k) for c, k in zip(cols, cnt)] + [S(f'The number is {hs(h)}.', hs(h))])

    if skill == 'tenthnl':
        if sup:
            k = rng.randint(1, 9)
            pic = E.vline(0, Fraction(1, 10), 10, at=k, labels=(0, 10)); h = k * 10
            st = [S('0 to 1 has 10 jumps. Each jump is 0.1.', '0.1'), S('Count the jumps to the arrow.', k), S(f'The arrow is on {hs(h)}.', hs(h))]
        elif rng.random() < .6:
            w = rng.randint(1, 9); k = rng.randint(1, 9)
            pic = E.vline(w, Fraction(1, 10), 10, at=k, labels=(0, 10)); h = w * 100 + k * 10
            st = [S(f'{w} to {w + 1} has 10 jumps. Each jump is 0.1.', '0.1'), S('Count the jumps from ' + str(w) + '.', k), S(f'The arrow is on {hs(h)}.', hs(h))]
        else:
            k = rng.choice([i for i in range(1, 10) if i != 5])
            pic = E.vline(0, Fraction(2, 10), 10, at=k, labels=(0, 5, 10)); h = k * 20
            st = [S('0 to 1 has 5 jumps, so each jump is 0.2.', '1 ÷ 5 = 0.2'), S(f'Count in 0.2 from 0: {k} jumps.', f'{k} × 0.2'), S(f'The arrow is on {hs(h)}.', hs(h))]
        return mk(skill, g, level, 'What decimal is the arrow on?', DEC(h), pic, 'line', 'num',
                  mistakes='Counted the marks, not the jumps. Did not check what each jump is worth.',
                  say='Find what each jump is worth first. Then count the jumps from the last labeled number.', stuck='Count the jumps between 2 labeled numbers. Reteach: tenths on a number line.',
                  ell='Point: "jump", "tenth", "arrow". Students count in tenths aloud.', tier2='Lay a 10-part strip on the line.', calc=dict(h=h), steps=st)

    if skill in ('div10a', 'div10b', 'div100'):
        by = 100 if skill == 'div100' else 10
        if skill == 'div10a': n = rng.randint(1, 9)
        elif skill == 'div10b': n = rng.choice([x for x in range(11, 40 if sup else 100) if x % 10])
        else: n = rng.randint(1, 9) if sup else rng.choice([x for x in range(1, 100) if x % 10])
        q = n * 100 // by                                           # the answer in hundredths
        miss = (not sup) and rng.random() < .4
        parts = ['?', '÷', str(by), '=', hs(q)] if miss else [str(n), '÷', str(by), '=', '?']
        pic = E.eqn(parts, 50)
        if sup:
            cols = (['Tens'] if n >= 10 else []) + ['Ones']
            pic = E.vstack([E.pv_chart(cols, [n // 10, n % 10] if n >= 10 else [n]), pic])
        ans = DG(n) if miss else DEC(q)
        sh = 'one place' if by == 10 else 'two places'
        return mk(skill, g, level, 'Find the missing number.' if miss else f'Divide by {by}.', ans, pic, 'eq', 'num', mh=30 if sup else None, read=spoken(parts),
                  mistakes=(f'{hs(q // 10) if by == 10 else hs(q * 10)}: moved the digits the wrong number of places. {n * by}: multiplied.' if not miss
                            else f'Divided again instead of multiplying: the missing number is {hs(q)} × {by}.'),
                  say=f'Dividing by {by}: every digit moves {sh} to the right. The decimal point stays still.',
                  stuck=f'Write {n} on a place value chart and move each digit {sh} to the right. Reteach: divide by {by}.',
                  ell='Say "move right" with a hand sweep on the chart. Students point to each digit and its new column.', tier2=f'Use digit cards on a printed chart: slide each card {sh} right.',
                  calc=dict(n=n, by=by),
                  steps=[S(f'Put {n} on a place value chart.', n), S(f'Move every digit {sh} to the right.', f'{n} ÷ {by} = {hs(q)}'),
                         S(f'The answer is {n if miss else hs(q)}.', n if miss else hs(q))])

    if skill in ('hundfr', 'hunddec'):
        dec = skill == 'hunddec'
        if sup:
            k = rng.choice([x for x in range(11, 60) if x % 10])
            return mk(skill, g, level, 'Write the shaded part as a decimal.' if dec else 'What fraction is shaded?', DEC(k) if dec else FR(k, 100), E.hgrid(k),
                      'shaded', 'num' if dec else 'frac:100', mh=30, read='The square is 1 whole in 100 parts. ' + ('Write the shaded part as a decimal.' if dec else 'What fraction is shaded?'),
                      mistakes=(f'0.{k // 10}: wrote only the full columns. {k}: forgot the decimal point.' if dec else f'{k // 10}/10: counted only the full columns. {k}/10: wrong denominator.'),
                      say='Each column is 10 hundredths (1 tenth). Count the full columns in tens, then the single squares.', stuck='Count in tens down the full columns, then count on in ones. Reteach: hundredths.',
                      ell='Point: "1 whole", "1 tenth" (a column), "1 hundredth" (a square). Students echo.', tier2='Shade a printed hundred square column by column.',
                      calc=dict(k=k),
                      steps=[S('Count the full columns: 10 hundredths each.', f'{k // 10} × 10 = {k // 10 * 10}'), S('Count the single squares.', k % 10),
                             S(f'{k} hundredths.', hs(k) if dec else f'{k}/100')])
        if dec:
            k = rng.choice([rng.randint(1, 9), rng.randint(11, 99), rng.randint(11, 99)])
            if k % 10 == 0: k += 1
            if rng.random() < .5:
                parts = [(k, 100), '=', '?']; ans = DEC(k); form = 'num'; prm = 'Write it as a decimal.'
            else:
                parts = [hs(k), '=', '?']; ans = FR(k, 100); form = 'frac:100'; prm = 'Write it as a fraction.'
        else:
            if rng.random() < .5:
                k = rng.choice([x for x in range(1, 100) if x % 10])
                return mk(skill, g, level, 'What fraction is shaded?', FR(k, 100), E.hgrid(k), 'shaded', 'frac:100', mh=30,
                          mistakes=f'{k // 10}/10: counted only the full columns.', say='Full columns are 10 hundredths each. Count on the single squares.',
                          stuck='Count in tens, then ones. Reteach: hundredths as fractions.', ell='Point: "column" (10 hundredths), "square" (1 hundredth).', tier2='Shade a printed hundred square.',
                          calc=dict(k=k), steps=[S('Count the full columns in tens.', k // 10 * 10), S('Count on the single squares.', k), S(f'{k}/100 is shaded.', f'{k}/100')])
            t = rng.randint(1, 9); k = t * 10
            parts = [(t, 10), '=', '?']; ans = FR(k, 100); form = 'frac:100'; prm = 'Write it in hundredths.'
        return mk(skill, g, level, prm, ans, E.eqn(parts, 50), 'eq', form, read=spoken(parts),
                  mistakes=f'Mixed up tenths and hundredths: {k} hundredths is {hs(k)}, not 0.{k}.' if k < 10 else 'Mixed up tenths and hundredths: 1 tenth = 10 hundredths.',
                  say='Hundredths are the second digit after the decimal point. 1 tenth = 10 hundredths.', stuck='Show it on a hundred square. Reteach: hundredths.',
                  ell=ELL_DEC, tier2='Shade a printed hundred square.', calc=dict(k=k),
                  steps=[S('Tenths: the first digit after the point. Hundredths: the second.'), S(f'{k} hundredths.', k), S(f'{eqs(parts).replace("?", ans["value"])}', ans['value'])])

    if skill in ('whole10', 'whole100'):
        hun = skill == 'whole100'
        if hun: a = rng.choice([x for x in range(11, 90) if x % 10]) if not sup else rng.choice([x for x in range(41, 80) if x % 10])
        else: a = rng.randint(1, 9) * 10
        r = 100 - a
        if sup:
            parts = [hs(a), '+', '?', '=', '1']
            pic = E.vstack([E.hgrid(a, cell=18) if hun else D.bar(10, a // 10, w=420, h=90), E.eqn(parts, 46)])
            mh = 34 if hun else 28
        else:
            mode = rng.choice(['add', 'first', 'take'])
            parts = {'add': [hs(a), '+', '?', '=', '1'], 'first': ['?', '+', hs(a), '=', '1'], 'take': ['1', '−', hs(a), '=', '?']}[mode]
            pic = E.eqn(parts, 50); mh = None
        return mk(skill, g, level, 'What makes 1 whole?' if parts[-1] == '1' else 'Subtract.', DEC(r), pic, 'eq', 'num', mh=mh, read=spoken(parts),
                  mistakes=(f'{hs(100 - a + 10) if hun else hs(r + 10)}: a bond to 10 slip. 0.{100 - a}: wrote hundredths as tenths.' if hun
                            else f'0.0{r // 10}: wrote hundredths. {r // 10}: forgot the decimal point.'),
                  say=(f'1 whole is 100 hundredths. {a} + ? = 100.' if hun else f'1 whole is 10 tenths. {a // 10} + ? = 10.'),
                  stuck=f'Shade {"a hundred square" if hun else "a 10-part bar"} and count the white parts. Reteach: make a whole with {"hundredths" if hun else "tenths"}.',
                  ell='Point: "1 whole", "part". Say "' + ('100 hundredths make 1 whole".' if hun else '10 tenths make 1 whole".'), tier2=T2_DEC,
                  calc=dict(a=a),
                  steps=[S('1 whole = ' + ('100 hundredths.' if hun else '10 tenths.'), '1'), S('Find the bond.', f'{a} + {r} = 100' if hun else f'{a // 10} + {r // 10} = 10'),
                         S(f'{hs(a)} + {hs(r)} = 1.', hs(r))])

    if skill in ('partdec', 'flexdec'):
        flex = skill == 'flexdec'
        if sup:
            o, t, u = rng.randint(1, 3), rng.randint(2, 5), rng.randint(1, 5)
            if flex:
                h = t * 10 + u; t2 = rng.randint(1, t - 1)
                parts = [hs(h), '=', hs(t2 * 10), '+', '?']; ans = h - t2 * 10
                pic = E.vstack([E.pv_chart(['Ones', 'Tenths', 'Hundredths'], [0, t, u]), E.eqn(parts, 44)])
            else:
                h = o * 100 + t * 10 + u
                parts = [hs(h), '=', str(o), '+', hs(t * 10), '+', '?']; ans = u
                pic = E.vstack([E.pv_chart(['Ones', 'Tenths', 'Hundredths'], [o, t, u]), E.eqn(parts, 44)])
            mh = 30
        else:
            o, t, u = rng.randint(2, 9), rng.randint(1, 9), rng.randint(1, 9)
            h = o * 100 + t * 10 + u
            if flex:
                if rng.random() < .4 and t >= 2:                  # 0.73 = 0.6 + 0.13
                    h = t * 10 + u; t2 = rng.randint(1, t - 1)
                    parts = [hs(h), '=', hs(t2 * 10), '+', '?']; ans = h - t2 * 10
                else:                                             # 4.56 = 1 + 3.56
                    a = rng.randint(1, o - 1); ans = h - a * 100
                    parts = [hs(h), '=', str(a), '+', '?'] if rng.random() < .5 else [hs(h), '=', '?', '+', str(a)]
            else:
                mode = rng.choice(['u', 't', 'o'])
                given = {'u': [str(o), hs(t * 10), '?'], 't': [str(o), '?', hs(u)], 'o': ['?', hs(t * 10), hs(u)]}[mode]
                parts = [hs(h), '=', given[0], '+', given[1], '+', given[2]]
                ans = {'u': u, 't': t * 10, 'o': o * 100}[mode]
            pic = E.eqn(parts, 44); mh = None
        return mk(skill, g, level, 'Complete the number sentence.', DEC(ans), pic, 'eq', 'num', mh=mh, read=spoken(parts),
                  mistakes=f'{hs(ans * 10) if ans < 100 else hs(ans // 10)}: put a digit in the wrong column. Wrote the whole number again.',
                  say=('Split it another way: the parts can use more than one column.' if flex else 'Split it into ones, tenths and hundredths.'),
                  stuck=f'Show {hs(h)} with place value counters, then move some counters into the parts given. Reteach: {"flexibly break apart" if flex else "partition"} decimals.',
                  ell=ELL_DEC, tier2=T2_DEC, calc=dict(h=h),
                  steps=[S(f'{hs(h)} is {h // 100} ones, {h // 10 % 10} tenths and {h % 10} hundredths.', hs(h)), S('Take away the parts given.'),
                         S(f'The missing part is {hs(ans)}.', hs(ans))])

    if skill == 'hqdec':
        if sup:
            d, k = rng.choice([(2, 1), (4, 1), (4, 3), (4, 2)])
            parts = [(k, d), '=', '?']
            pic = E.vstack([E.eqn(parts, 46), D.bar(d, k, w=400, h=70)])
            ans = DEC(100 * k // d); form = 'num'; mh = 28
        else:
            mode = rng.choice(['to', 'to', 'back', 'mixed'])
            d, k = rng.choice([(2, 1), (4, 1), (4, 3)])
            if mode == 'to': parts = [(k, d), '=', '?']; ans = DEC(100 * k // d); form = 'num'
            elif mode == 'back': parts = [hs(100 * k // d), '=', '?']; ans = FR(k, d); form = f'frac:{d}'
            else:
                w = rng.randint(1, 9); parts = [('m', w, k, d), '=', '?']; ans = DEC(w * 100 + 100 * k // d); form = 'num'
            pic = E.eqn(parts, 50); mh = None
        return mk(skill, g, level, 'Write it as a fraction.' if form.startswith('frac') else 'Write it as a decimal.', ans, pic, 'eq', form, mh=mh, read=spoken(parts),
                  mistakes='1/2 = 0.2 or 1/4 = 0.4: used the denominator as the decimal. 3/4 = 0.34.',
                  say='1/2 = 0.5 (5 tenths). 1/4 = 0.25 (25 hundredths). 3/4 = 0.75.', stuck='Shade 1/2 and 1/4 of a hundred square and count the squares. Reteach: halves and quarters as decimals.',
                  ell='Say the pairs: "one half, zero point five"; "one quarter, zero point two five". Students echo.', tier2='Fold a hundred square in half, then in quarters; count the squares.',
                  calc=dict(d=d, k=k), steps=[S('1 whole = 100 hundredths.', '1 = 100/100'), S(f'1/{d} of 100 is {100 // d}.', f'100 ÷ {d} = {100 // d}'),
                                              S(f'{eqs(parts).replace("?", ans["value"])}', ans['value'])])

    if skill == 'cmpdec':
        if sup:
            a, b = rng.sample(range(1, 10), 2)
            L, R = f'0.{a}', f'0.{b}'
            pic = D.two_bars(10, a, 10, b, w=400, h=56); mh = 22
            ch = '>' if a > b else '<'
        else:
            mode = rng.choice(['tenhun', 'tenhun', 'eq', 'whole'])
            if mode == 'eq':
                t = rng.randint(1, 9); L, R = f'0.{t}', f'0.{t}0'
            elif mode == 'whole':
                w = rng.randint(1, 9); x = rng.randint(1, 9); y = rng.randint(1, 9) * 10 + rng.randint(1, 9)
                L, R = f'{w}.{x}', f'{w}.{y:02d}'
            else:
                x = rng.randint(1, 9); y = rng.randint(1, 9) * 10 + rng.randint(1, 9)
                if y // 10 == x: y = (x % 9 + 1) * 10 + y % 10
                L, R = f'0.{y:02d}', f'0.{x}'
            if rng.random() < .5: L, R = R, L
            fl, fr = Fraction(L), Fraction(R)
            ch = '>' if fl > fr else '<' if fl < fr else '='
            pic = ''; mh = None
        it = mk(skill, g, level, 'Write <, > or =.', {'type': 'sign', 'value': ch, 'left': L, 'right_n': R}, pic, 'sign', mh=mh,
                read=f'Compare {L} and {R}. Write less than, greater than or equals.',
                mistakes='Compared the numbers of digits (0.45 is not greater than 0.5). Read 0.40 as greater than 0.4.',
                say='Line up the decimal points. Compare the ones, then the tenths, then the hundredths.', stuck='Write both on an Ones | Tenths | Hundredths chart. Reteach: compare decimals.',
                ell='Point: "greater than", "less than", "equal to" with the signs. Students echo.', tier2='Shade both on hundred squares and compare.',
                calc=dict(left=L, right=R),
                steps=[S('Line up the decimal points.'), S('Compare the digits from the left.', f'{L} and {R}'), S(f'{L} {ch} {R}', ch)])
        return it

    if skill == 'orddec':
        want = rng.choice(['max', 'min']); word = 'greatest' if want == 'max' else 'smallest'
        if sup:
            w = rng.randint(0, 3); ts = rng.sample(range(1, 10), 3)
            vals = [w * 100 + t * 10 for t in ts]
        else:
            w = rng.randint(0, 5)
            while True:
                t = rng.randint(1, 8)
                vals = [w * 100 + t * 10, w * 100 + t * 10 + rng.randint(1, 9), w * 100 + (t + 1) * 10, w * 100 + rng.randint(1, 9)]
                if len(set(vals)) == 4: break
            rng.shuffle(vals)
        right = vals.index(max(vals) if want == 'max' else min(vals))
        return mk(skill, g, level, f'Circle the {word} number.', {'type': 'circle', 'options': [E.dec_html(hs(v)) for v in vals], 'right': right}, '', 'cmp',
                  focus=False, mistakes='Thought more digits means greater (0.58 is less than 0.6).',
                  say='Line up the decimal points. Compare the ones, then the tenths, then the hundredths.', stuck='Write them in one place value chart, one under another. Reteach: order decimals.',
                  ell='Point: "greatest", "smallest". Students point to the tenths digits and compare.', tier2='Place each number on a 0 to 1 number line.',
                  calc=dict(want=want, vals=vals),
                  steps=[S('Line up the decimal points.'), S('In order:', ' < '.join(hs(v) for v in sorted(vals))), S(f'{hs(vals[right])} is the {word}.', hs(vals[right]))])

    if skill == 'round':
        if sup:
            w = rng.randint(0, 9); t = rng.choice([1, 2, 3, 4, 6, 7, 8, 9])
            pic = E.vline(w, Fraction(1, 10), 10, at=t, labels=(0, 10), half=True)
            v = f'{w}.{t}'; ans = w + (1 if t >= 5 else 0)
            return mk(skill, g, level, 'Round to the nearest whole number.', DG(ans), pic, 'round', read='The arrow is on a decimal. Round it to the nearest whole number.',
                      mistakes=f'{w - 1 if t < 5 else w}: rounded the wrong way. {v}: did not round.',
                      say='Is the arrow before or after the halfway mark? Before: round down. After: round up.', stuck='Which whole number is the arrow closer to? Reteach: round to the nearest whole number.',
                      ell='Point: "halfway", "closer to". Students point to the nearer whole number.', tier2='Walk it on a floor number line: which end is nearer?',
                      calc=dict(v=v),
                      steps=[S(f'The arrow is on {v}.', v), S(f'{w}.5 is halfway.', f'{w}.5'), S(f'{v} is closer to {ans}.', ans)])
        w = rng.randint(1, 49)
        if rng.random() < .6: t = rng.randint(1, 9); v = f'{w}.{t}'; up = t >= 5
        else: hh = rng.randint(1, 99); v = f'{w}.{hh:02d}'; up = hh >= 50
        ans = w + (1 if up else 0)
        return mk(skill, g, level, f'Round {v} to the nearest whole number.', DG(ans), '', 'round', focus=False,
                  mistakes=f'{w - 1 if not up else w}: rounded the wrong way. Looked at the hundredths, not the tenths.',
                  say=f'Look at the tenths digit. 5 or more: round up to {w + 1}. Less than 5: {w} stays.', stuck=f'Draw a number line from {w} to {w + 1} with {w}.5 halfway. Reteach: round to the nearest whole number.',
                  ell='Say "round up", "round down", "halfway". Students point on a number line.', tier2='Use a number line in tenths and mark the halfway point.',
                  calc=dict(v=v),
                  steps=[S(f'{v} is between {w} and {w + 1}.', f'{w} … {w + 1}'), S('Look at the tenths digit.', v.split('.')[1][0]), S(f'{v} rounds to {ans}.', ans)])

    raise NotImplementedError(skill)


# ---------------------------------------------------------------- solve: from the picture and calc, apart from make()
_OPS = {'+': '+', '−': '-', '×': '*', '÷': '/'}


def _tokens(pic): return re.findall(r'data-tok="([^"]+)"', pic or '')


def _side(toks, x):
    src = ''
    for t in toks:
        k, _, v = t.partition(':')
        if k == 'f': n, d = v.split('/'); src += f'F({int(n)},{int(d)})'
        elif k == 'm': w, f = v.split(':'); n, d = f.split('/'); src += f'(F({int(w)})+F({int(n)},{int(d)}))'
        elif k == 'n': assert re.fullmatch(r'\d+(\.\d+)?', v); src += f'F("{v}")'
        elif k == 'q': src += 'X'
        elif k == 'o': src += _OPS[v]
        else: raise ValueError(t)
    return eval(src, {'__builtins__': {}, 'F': Fraction, 'X': x})


def eq_value(pic):
    """The value of the '?' in the equation the picture shows (linear in '?')."""
    toks = _tokens(pic)
    i = toks.index('o:=')
    L, R = toks[:i], toks[i + 1:]
    g = lambda x: _side(L, x) - _side(R, x)
    g0, g1 = g(Fraction(0)), g(Fraction(1))
    x = -g0 / (g1 - g0)
    assert g(x) == 0 and g(Fraction(2)) - g0 == 2 * (g1 - g0), 'not linear'
    return x


def fmt(v, form):
    v = Fraction(v)
    kind, _, d = form.partition(':')
    if kind == 'num':
        h = v * 100; assert h.denominator == 1
        h = int(h); s = str(h // 100)
        if h % 100: s += '.' + f'{h % 100:02d}'.rstrip('0')
        return s
    d = int(d) if d else v.denominator
    n = v * d; assert n.denominator == 1
    n = int(n)
    if kind == 'frac': return f'{n}/{d}'
    w = n // d; r = n - w * d
    if kind == 'mixed':
        assert w > 0 and r > 0; return f'{w} {r}/{d}'
    if kind == 'auto':
        if r == 0: return str(w)
        return f'{r}/{d}' if w == 0 else f'{w} {r}/{d}'
    raise ValueError(form)


def _index(xs, x):
    i = min(range(len(xs)), key=lambda j: abs(xs[j] - x))
    assert abs(xs[i] - x) < 1.5, 'not on a mark'
    return i


def line_value(pic, where='arrow'):
    """The value at the arrow of a vline: from the marks and two labeled marks."""
    xs = F._ticks(pic, 0)
    labs = [(_index(xs, float(x)), Fraction(v)) for v, x in re.findall(r'data-lv="([\d/]+)" data-lx="([\d.]+)"', pic)]
    assert len(labs) >= 2
    (i1, v1), (i2, v2) = labs[0], labs[-1]
    step = (v2 - v1) / (i2 - i1)
    assert all(v == v1 + (i - i1) * step for i, v in labs)
    ia = _index(xs, float(F._attrs(pic, 'data-arrow')[0]))
    return v1 + (ia - i1) * step


def _bars(s):
    """{bar: [shaded flags]} for the bar parts of a drawing"""
    out = {}
    for tag in re.findall(r'<rect\b[^>]*data-p="[su]"[^>]*>', s or ''):
        b = int(re.search(r'data-bar="(\d+)"', tag).group(1))
        out.setdefault(b, []).append('data-p="s"' in tag)
    return out


def _opt_value(o):
    if str(o).lstrip().startswith('<svg'):
        bs = _bars(o); d = len(bs[0]); assert all(len(v) == d for v in bs.values())
        return Fraction(sum(sum(v) for v in bs.values()), d)
    v = re.search(r'data-(?:v|fr)="([^"]+)"', o).group(1)
    if ' ' in v: w, f = v.split(' '); return int(w) + Fraction(f)
    return Fraction(v)


def solve(it):
    c, pic, a = it['calc'], it.get('picture', ''), it['answer']
    how = c['how']
    if how.startswith('g2:'):
        return F.solve(dict(it, skill=how[3:], calc={k: v for k, v in c.items() if k != 'how'}))
    if how == 'eq':
        v = eq_value(pic)
        if 'data-bar=' in pic:                                    # Support: the bars show a number of the equation
            bs = _bars(pic); d = len(bs[0])
            shaded = Fraction(sum(sum(x) for x in bs.values()), d)
            left = shaded - Fraction(len(re.findall(r'data-x="1"', pic)), d)
            toks = [_side([t], 0) for t in _tokens(pic) if t[0] in 'fmn']
            assert shaded in toks or shaded == v or left == v, 'the bars do not match the equation'
        return fmt(v, c['form'])
    if how == 'line': return fmt(line_value(pic), c['form'])
    if how == 'track':
        cells = {int(i): Fraction(v) for i, v in re.findall(r'data-cv="(\d+)\|([\d/]+)"', pic)}
        qi = int(F._attrs(pic, 'data-qc')[0])
        ks = sorted(cells)
        step = (cells[ks[1]] - cells[ks[0]]) / (ks[1] - ks[0])
        assert all(cells[k] == cells[ks[0]] + (k - ks[0]) * step for k in ks)
        return fmt(cells[ks[0]] + (qi - ks[0]) * step, c['form'])
    if how == 'improper':
        bs = _bars(pic); d = len(bs[0])
        return f'{sum(sum(v) for v in bs.values())}/{d}'
    if how == 'shaded':
        bs = _bars(pic); ps = [x for v in bs.values() for x in v]
        return fmt(Fraction(sum(ps), len(ps)), c['form'])
    if how == 'pv':
        return fmt(sum(Fraction(v) for v in F._attrs(pic, 'data-pv')), 'num')
    if how == 'cmp':
        vals = [_opt_value(o) for o in a['options']]
        assert len(set(vals)) == len(vals)
        return vals.index(max(vals) if c['want'] == 'max' else min(vals))
    if how == 'sign':
        x, y = Fraction(c['left']), Fraction(c['right'])
        if pic:
            bs = _bars(pic); assert Fraction(sum(bs[0]), 10) == x and Fraction(sum(bs[1]), 10) == y
        return '<' if x < y else '>' if x > y else '='
    if how == 'round':
        v = Fraction(c['v'])
        if pic: assert line_value(pic) == v
        return str(int(v + Fraction(1, 2)))
    raise KeyError(how)
