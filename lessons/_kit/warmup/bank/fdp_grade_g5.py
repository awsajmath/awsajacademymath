"""Fractions, Decimals and Percentages bank, Grade 5 lessons (warmups-all, Phase 2). The per-grade module for fdp at G5
(bank/__init__.py, PER-GRADE MODULES): skill_of, make and solve for all 40 G5 fdp lessons.

Each lesson has its own skill, following the lesson's own method and numbers (lessons/_kit/defs/g5_*.py, WRM Year 5
and 6, CCSS 5.NBT and 5.NF, with 4.NF and 6.RP for comparing and percents): decimal place value to thousandths, word
and expanded form, 10 times and 1/10 of a digit, rounding, adding, subtracting, multiplying and dividing decimals
(by whole numbers, by decimals, by powers of 10 with exponents, in context); fractions: simplifying, equivalents on a
number line, comparing by denominator and by numerator, adding and subtracting (related and any denominators, mixed
numbers, multi-step), multiplying (scaling, by whole numbers, by fractions, area with fraction sides), dividing (a
fraction by a whole number, a whole number by a unit fraction), fractions as division, fraction of an amount and
finding the whole; percents: understanding, equivalents, fractions to percents, ordering, percent of an amount (one
and multi-step) and missing values.

Core uses the lesson's numbers and a picture only where the lesson's question has one. Support uses smaller numbers,
fewer words, 2 options where there is a choice, and a picture that shows the numbers (place value charts and counters,
hundred squares, percent bars, hop lines, hundredths grids, unit-square grids, bar models, fraction bars in the common
denominator). Drawings: fdp_grade_g5_draw.py (and fdp_draw.py). Money is QR, as in the lessons.

solve() works every answer out again from item['calc'] with Fraction and Decimal arithmetic (and, where there is a
picture, from what the picture shows: shaded squares, hops, counters, parts).
"""
import re
from decimal import Decimal as Dm, ROUND_HALF_UP
from fractions import Fraction as Fr
from math import gcd

from ..cpv_words import words as nwords
from . import fdp as base
from . import fdp_draw as D
from . import fdp_grade_g5_draw as P

S, mk = base.S, base.mk

SKILLS = {
    'g5pvdec': 'place value with decimals: the value of a digit, or write the number from its parts (43.027)',
    'g5pv1': 'place value within 1: tenths, hundredths, thousandths (0.381 = 0.3 + 0.08 + 0.001)',
    'g5words': 'decimals to thousandths in word form and expanded form',
    'g5cmpdig': 'a digit is worth 10 times the place to its right and 1/10 of the place to its left',
    'g5round': 'round a decimal to the nearest whole number, tenth or hundredth',
    'g5adddec': 'add and subtract decimals (line up the points)',
    'g5pow10': 'multiply and divide by 10¹, 10², 10³',
    'g5divdec': 'divide by a decimal (how many 0.2s in 1? make the divisor whole)',
    'g5decdivint': 'divide a decimal by a whole number (7.32 ÷ 3)',
    'g5decmuldec': 'multiply tenths by tenths (0.3 × 0.4, hundredths grid)',
    'g5decmulint': 'multiply a decimal by a whole number (4.86 × 4)',
    'g5decctx': 'decimal word problems: multiply or divide',
    'g5addsimple': 'add and subtract fractions where one denominator is a multiple of the other',
    'g5cmpden': 'compare and order fractions by making the denominators the same',
    'g5cmpnum': 'compare and order fractions with the same numerator',
    'g5simplify': 'simplify a fraction (divide by a common factor)',
    'g5eqline': 'equivalent fractions on a number line (simplest form, mixed numbers)',
    'g5addany': 'add and subtract any two fractions',
    'g5addmixed': 'add mixed numbers with different denominators',
    'g5submixed': 'subtract mixed numbers with different denominators',
    'g5multistep': 'fraction problems with 2 steps (3 fractions, or a word problem)',
    'g5scale': 'multiplication as scaling: is the product greater or less than the number?',
    'g5mulff': 'multiply a fraction by a fraction',
    'g5mulfi': 'multiply a fraction or a mixed number by a whole number',
    'g5divfi': 'divide a fraction by a whole number (numerator shares; unit fractions)',
    'g5divany': 'divide any fraction by a whole number (split every part)',
    'g5area': 'area of a rectangle with fraction side lengths',
    'g5mixedq': 'mixed fraction questions (order of operations, half of a mixed number)',
    'g5fracamt': 'a fraction of an amount (5/8 of 96)',
    'g5findwhole': 'find the whole from a fraction of it (4/7 of a number is 32)',
    'g5fracdiv': 'fractions as division (3 ÷ 4 as a decimal; share 7 dates between 3)',
    'g5fdec': 'decimal and fraction equivalents (7/20 = 0.35)',
    'g5fdp': 'equivalent fractions, decimals and percents',
    'g5fpct': 'change a fraction to a percent',
    'g5order': 'compare and order fractions, decimals and percents',
    'g5pct1': 'percent of an amount: 50%, 25%, 10%, 20%, 1%',
    'g5pctm': 'percent of an amount in steps (15%, 75%, 99%)',
    'g5pctmiss': 'find the whole from a percent of it',
    'g5pctund': 'understand percents: parts out of 100',
    'g5divwu': 'divide a whole number by a unit fraction (4 ÷ 1/3)',
}

TITLES = {
    'Place value - integers and decimals': 'g5pvdec',
    'Place value within 1': 'g5pv1',
    'Read and write decimals to thousandths in word form and expanded form': 'g5words',
    'Compare digit values: a digit is worth 10 times the place to its right and 1/10 of the place to its left': 'g5cmpdig',
    'Round decimals': 'g5round',
    'Add and subtract decimals': 'g5adddec',
    'Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern': 'g5pow10',
    'Divide by a decimal': 'g5divdec',
    'Divide decimals by integers': 'g5decdivint',
    'Multiply decimals by decimals': 'g5decmuldec',
    'Multiply decimals by integers': 'g5decmulint',
    'Multiply and divide decimals in context': 'g5decctx',
    'Add and subtract simple fractions': 'g5addsimple',
    'Compare and order (denominator)': 'g5cmpden',
    'Compare and order (numerator)': 'g5cmpnum',
    'Equivalent fractions and simplifying': 'g5simplify',
    'Equivalent fractions on a number line': 'g5eqline',
    'Add and subtract any two fractions': 'g5addany',
    'Add mixed numbers': 'g5addmixed',
    'Subtract mixed numbers': 'g5submixed',
    'Multi-step problems': 'g5multistep',
    'Multiplication as scaling': 'g5scale',
    'Multiply fractions by fractions': 'g5mulff',
    'Multiply fractions by integers': 'g5mulfi',
    'Divide a fraction by an integer': 'g5divfi',
    'Divide any fraction by an integer': 'g5divany',
    'Find the area of a rectangle with fractional side lengths': 'g5area',
    'Mixed questions with fractions': 'g5mixedq',
    'Fraction of an amount': 'g5fracamt',
    'Fraction of an amount - find the whole': 'g5findwhole',
    'Fractions as division': 'g5fracdiv',
    'Decimal and fraction equivalents': 'g5fdec',
    'Equivalent fractions, decimals and percentages': 'g5fdp',
    'Fractions to percentages': 'g5fpct',
    'Order fractions, decimals and percentages': 'g5order',
    'Percentage of an amount – one step': 'g5pct1',
    'Percentage of an amount – multi-step': 'g5pctm',
    'Percentages - missing values': 'g5pctmiss',
    'Understand percentages': 'g5pctund',
    'Divide a whole number by a unit fraction': 'g5divwu',
}


def skill_of(title, grade):
    if title in TITLES: return TITLES[title]
    t = re.sub(r'\s+', ' ', title.replace('–', '-')).strip().lower()
    for k, v in TITLES.items():
        if re.sub(r'\s+', ' ', k.replace('–', '-')).strip().lower() == t: return v
    raise NotImplementedError(f'fdp G5: no skill for "{title}"')


# ---------------------------------------------------------------- words and numbers
ORD = {2: ('half', 'halves'), 3: ('third', 'thirds'), 4: ('fourth', 'fourths'), 5: ('fifth', 'fifths'), 6: ('sixth', 'sixths'),
       7: ('seventh', 'sevenths'), 8: ('eighth', 'eighths'), 9: ('ninth', 'ninths'), 10: ('tenth', 'tenths'),
       11: ('eleventh', 'elevenths'), 12: ('twelfth', 'twelfths'), 13: ('thirteenth', 'thirteenths'), 14: ('fourteenth', 'fourteenths'),
       15: ('fifteenth', 'fifteenths'), 16: ('sixteenth', 'sixteenths'), 17: ('seventeenth', 'seventeenths'), 18: ('eighteenth', 'eighteenths'),
       20: ('twentieth', 'twentieths'), 21: ('twenty-first', 'twenty-firsts'), 24: ('twenty-fourth', 'twenty-fourths'),
       25: ('twenty-fifth', 'twenty-fifths'), 27: ('twenty-seventh', 'twenty-sevenths'), 30: ('thirtieth', 'thirtieths'),
       50: ('fiftieth', 'fiftieths'), 100: ('hundredth', 'hundredths'), 1000: ('thousandth', 'thousandths')}
SUP = {1: '¹', 2: '²', 3: '³'}
NAMES = ['Mariam', 'Ahmed', 'Fatima', 'Khalid', 'Noor', 'Hamad', 'Aisha', 'Omar', 'Salma', 'Yousef']


def fw(n, d):
    if d not in ORD: return f'{n} over {d}'
    return f'{n} {ORD[d][0] if n == 1 else ORD[d][1]}'


def say(t):
    """Read aloud: 2 1/3 -> 2 and 1 third, × -> times, 10² -> 10 to the power of 2."""
    t = re.sub(r'(\d+) (\d+)/(\d+)', lambda m: f'{m.group(1)} and {fw(int(m.group(2)), int(m.group(3)))}', t)
    t = re.sub(r'(\d+)/(\d+)', lambda m: fw(int(m.group(1)), int(m.group(2))), t)
    for a, b in (('×', 'times'), ('÷', 'divided by'), ('−', 'minus'), ('+', 'plus'), ('=', 'equals'), ('%', ' percent'),
                 ('¹', ' to the power of 1'), ('²', ' to the power of 2'), ('³', ' to the power of 3'), ('m²', 'square meters'),
                 ('?', ' what'), ('○', ' what sign')):
        t = t.replace(a, f' {b} ' if a in '×÷−+=' else b)
    return re.sub(r'\s+', ' ', t).replace(' .', '.').strip()


def ds(x):
    """A decimal as printed: 4,600 / 0.052 / 3.5 (no trailing zeros)."""
    if isinstance(x, Fr): x = Dm(x.numerator) / Dm(x.denominator)
    x = Dm(x)
    s = format(x.normalize(), 'f')
    ip, fp = (s.split('.') + [''])[:2]
    return f'{int(ip):,}' + ('.' + fp if fp else '')


def qr(x):
    return f'{Dm(x):,.2f}'


def frs(v):
    v = Fr(v)
    w, f = divmod(v.numerator, v.denominator)
    if f == 0: return str(w)
    return f'{w} {f}/{v.denominator}' if w else f'{f}/{v.denominator}'


def FRA(v):
    assert Fr(v).denominator != 1, 'a fraction answer must not be whole'
    return {'type': 'fraction', 'value': frs(v)}


def DGs(x, unit=None, prefix=None):
    a = {'type': 'digits', 'value': x if isinstance(x, str) else ds(x)}
    if unit: a['unit'] = unit
    if prefix: a['prefix'] = prefix
    return a


def SIGN(s, left, right): return {'type': 'sign', 'value': s, 'left': left, 'right_n': right}


def cmp(a, b): return '<' if a < b else '>' if a > b else '='


def dec(rng, lo, hi, dp):
    """A random decimal from lo to hi with dp places."""
    return Dm(rng.randint(int(lo * 10 ** dp), int(hi * 10 ** dp))).scaleb(-dp)


def dp_of(x): return max(0, -Dm(x).normalize().as_tuple().exponent)


def _shuffle(opts, rng, right=0):
    order = list(range(len(opts))); rng.shuffle(order)
    return [opts[i] for i in order], order.index(right)


def proper(rng, d, lo=1): return rng.randint(lo, d - 1)


def coprime_num(rng, d, lo=1):
    return rng.choice([n for n in range(lo, d) if gcd(n, d) == 1])


TEACH = {
    'pv': dict(ell='Point to each column head and say it: "tens, ones, tenths, hundredths, thousandths". Students point and echo.',
               tier2='Use a place value chart and digit cards (or counters). Build the number, then read each column.'),
    'dec': dict(ell='Say each decimal in place value words ("3 and 27 hundredths"). Students repeat, then point to the point.',
                tier2='Use place value counters on a chart. Make each number, then exchange 10 for 1 when needed.'),
    'fr': dict(ell='Point: "numerator" (top), "denominator" (bottom), "equal parts". Students point and echo.',
               tier2='Use fraction strips or a fraction wall. Find each fraction and line them up.'),
    'pct': dict(ell='Point to the hundred square: "percent means out of 100". Students say "out of 100".',
                tier2='Shade a hundred square or a 10-part strip. Count the parts out of 100.'),
}


def item(skill, g, lv, prompt, answer, pic='', *, mistakes, say_, stuck, kind, calc, steps, focus=True, read=None, min_h=None):
    it = mk(skill, g, lv, prompt, answer, pic, focus=focus, mistakes=mistakes, say=say_, stuck=stuck,
            ell=TEACH[kind]['ell'], tier2=TEACH[kind]['tier2'], calc=calc, steps=steps, read=read or say(prompt))
    if min_h: it['min_h_mm'] = max(it.get('min_h_mm', 0), min_h)
    return it


# ---------------------------------------------------------------- decimal place value

def _num(dg):
    """A decimal string from {exp: digit}."""
    hi, lo = max(max(dg), 0), min(min(dg), 0)
    ip = ''.join(str(dg.get(e, 0)) for e in range(hi, -1, -1)).lstrip('0') or '0'
    fp = ''.join(str(dg.get(e, 0)) for e in range(-1, lo - 1, -1))
    return ip + ('.' + fp if fp else '')


PNAME = {3: 'thousands', 2: 'hundreds', 1: 'tens', 0: 'ones', -1: 'tenths', -2: 'hundredths', -3: 'thousandths'}
PNAME1 = {3: 'thousand', 2: 'hundred', 1: 'ten', 0: 'one', -1: 'tenth', -2: 'hundredth', -3: 'thousandth'}


def _parts_text(parts):
    return ', '.join(f'{c} {PNAME1[e] if c == 1 else PNAME[e]}' for e, c in parts)


def m_pvdec(g, sup, rng, lv):
    sk = 'g5pvdec'
    if sup:
        while True:
            dg = {1: rng.randint(1, 9), 0: rng.randint(0, 9), -1: rng.randint(0, 9), -2: rng.randint(1, 9)}
            if len(set(dg.values())) == 4: break
        num = _num(dg)
        cols = [1, 0, -1, -2]
        if rng.random() < .5:
            return item(sk, g, lv, 'Write the number.', DGs(num), P.pv_chart(cols, dg), kind='pv',
                        mistakes=f'{num.replace(".", "")}: left out the decimal point. {dg[1]}{dg[0]}{dg[-1]}.{dg[-2]}: put the point in the wrong place.',
                        say_='Read the chart from the left. The point goes after the ones.', stuck='Point to each column and say the digit. Reteach: place value with decimals.',
                        calc=dict(mode='compose', parts=[[e, d] for e, d in dg.items()]),
                        steps=[S('Read the tens and ones.', f'{dg[1]}{dg[0]}'), S('Write the point after the ones.', '.'),
                               S('Read the tenths and hundredths.', f'{dg[-1]}{dg[-2]}'), S(f'The number is {num}.', num)])
        e = rng.choice([e for e in dg if dg[e] != 0])
        v = ds(Dm(dg[e]).scaleb(e))
        return item(sk, g, lv, f'What is the value of the {dg[e]}?', DGs(v), P.pv_chart(cols, dg, hl=e), kind='pv',
                    mistakes=f'{dg[e]}: wrote the digit, not its value. {ds(Dm(dg[e]).scaleb(e + 1))} or {ds(Dm(dg[e]).scaleb(e - 1))}: the wrong column.',
                    say_='Find the column of the yellow digit. Say its value.', stuck='Name the column, then say "the digit times the column". Reteach: place value with decimals.',
                    calc=dict(mode='value', n=num, e=e, d=dg[e]),
                    steps=[S(f'The {dg[e]} is in the {PNAME[e]} column.', PNAME[e]), S(f'Its value is {dg[e]} {PNAME[e]}.', v)])
    mode = rng.choice(['value', 'value', 'compose', 'exch'])
    if mode == 'value':
        while True:
            dg = {1: rng.randint(1, 9), 0: rng.randint(0, 9), -1: rng.randint(0, 9), -2: rng.randint(0, 9), -3: rng.randint(1, 9)}
            if len(set(dg.values())) == 5: break
        num = _num(dg)
        e = rng.choice([e for e in dg if dg[e] != 0])
        v = ds(Dm(dg[e]).scaleb(e))
        return item(sk, g, lv, f'What is the value of the {dg[e]} in {num}?', DGs(v), kind='pv',
                    mistakes=f'{dg[e]}: wrote the digit, not its value. {ds(Dm(dg[e]).scaleb(e + 1))} or {ds(Dm(dg[e]).scaleb(e - 1))}: counted the places wrong.',
                    say_='Count the places from the point: tenths, hundredths, thousandths.', stuck='Write the number in a place value chart. Reteach: place value with decimals.',
                    calc=dict(mode='value', n=num, e=e, d=dg[e]),
                    steps=[S(f'Find the {dg[e]} in {num}.', num), S(f'It is in the {PNAME[e]} place.', PNAME[e]), S(f'Its value is {v}.', v)])
    zero = rng.choice([0, -1])
    parts = [(1, rng.randint(1, 9)), (0, rng.randint(1, 9)), (-1, rng.randint(1, 9)), (-2, rng.randint(1, 9))]
    parts = [(e, 0 if e == zero else c) for e, c in parts]
    if mode == 'exch':
        parts = [(e, c) for e, c in parts if e != -2] + [(-2, rng.randint(11, 19))]
    v = ds(sum(Dm(c).scaleb(e) for e, c in parts))
    pr = f'Write the number: {_parts_text(parts)}.'
    return item(sk, g, lv, pr, DGs(v), kind='pv',
                mistakes=('A 0 left out: the 0 holds its place. ' if mode == 'compose' else f'Wrote {parts[-1][1]} in one column: {parts[-1][1]} hundredths is 1 tenth and {parts[-1][1] - 10} hundredths. ')
                + 'The point after the ones.',
                say_='Put each digit in its column. Write 0 in an empty column.', stuck='Build it on a place value chart with counters. Reteach: place value with decimals.',
                calc=dict(mode='compose', parts=[[e, c] for e, c in parts]),
                steps=[S('Write each digit in its column.', _parts_text(parts))]
                + ([S('10 hundredths make 1 tenth.', f'{parts[-1][1]} hundredths = 1 tenth + {parts[-1][1] - 10} hundredths')] if mode == 'exch' else [])
                + [S(f'The number is {v}.', v)])


def m_pv1(g, sup, rng, lv):
    sk = 'g5pv1'
    if sup:
        three = rng.random() < .4
        cols = [0, -1, -2] + ([-3] if three else [])
        while True:
            dg = {0: 0, -1: rng.randint(0, 9), -2: rng.randint(1, 9)}
            if three: dg[-3] = rng.randint(1, 9)
            if len({v for e, v in dg.items() if e < 0}) == len(dg) - 1 and dg[-1] != dg[-2]: break
        num = _num(dg)
        if rng.random() < .5:
            return item(sk, g, lv, 'Write the number.', DGs(num), P.pv_chart(cols, dg), kind='pv',
                        mistakes=f'{num[2:]}: left out "0." before the tenths. A 0 left out in an empty column.',
                        say_='0 ones, then the point. Read the tenths, hundredths, thousandths.', stuck='Point to each column and say its digit. Reteach: place value within 1.',
                        calc=dict(mode='compose', parts=[[e, d] for e, d in dg.items()]),
                        steps=[S('0 ones, then the point.', '0.'), S('Write the digits in order.', num[2:]), S(f'The number is {num}.', num)])
        e = rng.choice([e for e in dg if dg[e] != 0])
        v = ds(Dm(dg[e]).scaleb(e))
        return item(sk, g, lv, f'What is the value of the {dg[e]}?', DGs(v), P.pv_chart(cols, dg, hl=e), kind='pv',
                    mistakes=f'{dg[e]}: wrote the digit, not its value. {ds(Dm(dg[e]).scaleb(e + 1))}: one column too far left.',
                    say_='Find the yellow digit. Which column is it in?', stuck='Say the column name. Reteach: place value within 1.',
                    calc=dict(mode='value', n=num, e=e, d=dg[e]),
                    steps=[S(f'The {dg[e]} is in the {PNAME[e]} column.', PNAME[e]), S(f'Its value is {v}.', v)])
    mode = rng.choice(['value', 'compose', 'part'])
    while True:
        dg = {-1: rng.randint(1, 9), -2: rng.randint(0 if mode == 'compose' else 1, 9), -3: rng.randint(1, 9)}
        if len(set(dg.values())) == 3: break
    if mode == 'compose' and rng.random() < .5: dg[-1], dg[-2] = 0, dg[-1]
    num = _num(dg)
    if mode == 'value':
        e = rng.choice([-1, -2, -3])
        v = ds(Dm(dg[e]).scaleb(e))
        return item(sk, g, lv, f'What is the value of the {dg[e]} in {num}?', DGs(v), kind='pv',
                    mistakes=f'{dg[e]}: wrote the digit. {ds(Dm(dg[e]).scaleb(e - 1))} or {ds(Dm(dg[e]).scaleb(e + 1))}: the wrong place.',
                    say_='After the point: tenths, hundredths, thousandths.', stuck='Write the number in a chart. Reteach: place value within 1.',
                    calc=dict(mode='value', n=num, e=e, d=dg[e]),
                    steps=[S(f'The {dg[e]} is in the {PNAME[e]} place.', PNAME[e]), S(f'Its value is {v}.', v)])
    if mode == 'compose':
        parts = [(e, dg[e]) for e in (-1, -2, -3)]
        return item(sk, g, lv, f'Write the number: {_parts_text(parts)}.', DGs(num), kind='pv',
                    mistakes=f'A 0 left out: {dg[-1]}{dg[-2]}{dg[-3]} needs 0 ones first. A missing 0 in an empty place.',
                    say_='0 ones, the point, then tenths, hundredths, thousandths.', stuck='Build it with counters on a chart. Reteach: place value within 1.',
                    calc=dict(mode='compose', parts=[[e, c] for e, c in parts]),
                    steps=[S('0 ones, then the point.', '0.'), S('Write each digit in its place.', _parts_text(parts)), S(f'The number is {num}.', num)])
    a, c = ds(Dm(dg[-1]).scaleb(-1)), ds(Dm(dg[-3]).scaleb(-3))
    v = ds(Dm(dg[-2]).scaleb(-2))
    return item(sk, g, lv, f'{num} = {a} + ? + {c}', DGs(v), kind='pv',
                mistakes=f'{dg[-2]}: wrote the digit, not its value. 0.{dg[-2]}: the wrong place.',
                say_='Break apart: each digit is a part. Which part is missing?', stuck='Write the number in a chart and read each column. Reteach: place value within 1.',
                calc=dict(mode='part', n=num, a=a, c=c),
                steps=[S('Break apart the number by place.', f'{a} + {v} + {c}'), S(f'The missing part is {v}.', v)])


# ---------------------------------------------------------------- word form
UNITW = {1: ('tenth', 'tenths'), 2: ('hundredth', 'hundredths'), 3: ('thousandth', 'thousandths')}


def _wordform(w, n, k):
    fr_ = f'{nwords(n)} {UNITW[k][0] if n == 1 else UNITW[k][1]}'
    return f'{nwords(w)} and {fr_}' if w else fr_


def m_words(g, sup, rng, lv):
    sk = 'g5words'
    if sup:
        if rng.random() < .5:
            k = rng.choice([1, 2])
            n = rng.randint(1, 9) if k == 1 or rng.random() < .5 else rng.randint(11, 99)
            if k == 2 and n % 10 == 0: n += 1
            x = ds(Dm(n).scaleb(-k))
            right = _wordform(0, n, k)
            wrong = _wordform(0, n, 2 if k == 1 else 1) if n < 10 else _wordform(0, n % 10 or 1, 1) if False else f'{nwords(n // 10)} and {nwords(n % 10)} tenths'
            if wrong == right: wrong = _wordform(0, n, 3)
            opts, r = _shuffle([right, wrong], rng)
            dg = {0: 0, -1: n // 10, -2: n % 10} if k == 2 else {0: 0, -1: n}
            return item(sk, g, lv, f'Which is {x} in words?', {'type': 'choice', 'options': opts, 'right': r}, P.pv_chart([0, -1, -2], dg),
                        kind='dec', focus=False,
                        mistakes='The other choice: the wrong place name. The last digit names the place.',
                        say_='Read the digits after the point as one number. The last digit says the place.', stuck='Write the number in a chart. Reteach: decimals in word form.',
                        calc=dict(mode='pick', x=x),
                        steps=[S(f'The last digit of {x} is in the {UNITW[k][1]} place.', UNITW[k][1]), S(f'{x} is {right}.', right)])
        w = rng.randint(1, 9); t = rng.randint(1, 9); h = rng.randint(1, 9)
        terms = [str(w), ds(Dm(t).scaleb(-1)), ds(Dm(h).scaleb(-2))]
        v = ds(Dm(w) + Dm(t).scaleb(-1) + Dm(h).scaleb(-2))
        return item(sk, g, lv, ' + '.join(terms) + ' =', DGs(v), P.pv_chart([0, -1, -2], {}), kind='dec', focus=False,
                    mistakes=f'{w + t + h}: added the digits. {w}.{h}{t}: put the digits in the wrong places.',
                    say_='Each part goes in its own column: ones, tenths, hundredths.', stuck='Put each part in a place value chart. Reteach: expanded form.',
                    calc=dict(mode='exp', terms=terms),
                    steps=[S('Put each part in its column.', ' + '.join(terms)), S(f'The number is {v}.', v)])
    if rng.random() < .55:
        k = rng.choice([2, 3, 3])
        w = rng.choice([0, rng.randint(1, 9), rng.randint(1, 9)])
        n = rng.randint(1, 99) if k == 2 else rng.choice([rng.randint(1, 99), rng.randint(101, 999)])
        while n % 10 == 0: n += 1
        phrase = _wordform(w, n, k)
        v = ds(Dm(w) + Dm(n).scaleb(-k))
        return item(sk, g, lv, f'Write the number: {phrase}.', DGs(v), kind='dec', focus=False,
                    mistakes=f'{w}.{n}: forgot the 0 that holds a place (it is {UNITW[k][1]}). "and" is the decimal point.',
                    say_=f'"and" is the point. {UNITW[k][1].capitalize()}: {k} digits after the point.', stuck='Write it in a place value chart. Reteach: decimals in word form.',
                    calc=dict(mode='words', phrase=phrase),
                    steps=[S('"and" is the decimal point.', f'{w}.'), S(f'{UNITW[k][1].capitalize()}: {k} places after the point.', f'{n} {UNITW[k][1]}'), S(f'The number is {v}.', v)])
    w = rng.randint(1, 9)
    ds_ = [rng.randint(1, 9), rng.randint(0, 9), rng.randint(1, 9)]
    if ds_[1] == 0 or rng.random() < .3: ds_[rng.choice([0, 1])] = 0
    terms = [str(w)] + [ds(Dm(d).scaleb(-(i + 1))) for i, d in enumerate(ds_) if d]
    v = ds(Dm(w) + sum(Dm(d).scaleb(-(i + 1)) for i, d in enumerate(ds_)))
    return item(sk, g, lv, ' + '.join(terms) + ' =', DGs(v), kind='dec', focus=False,
                mistakes='A 0 left out for an empty place. The digits put in the wrong places.',
                say_='Each part is one column. Write 0 in a column with no part.', stuck='Write each part in a place value chart. Reteach: expanded form.',
                calc=dict(mode='exp', terms=terms),
                steps=[S('Put each part in its column.', ' + '.join(terms)), S('Write 0 in an empty column.'), S(f'The number is {v}.', v)])


# ---------------------------------------------------------------- 10 times, 1/10 of
def m_cmpdig(g, sup, rng, lv):
    sk = 'g5cmpdig'
    mode = rng.choice(['times', 'tenth'] if sup else ['times', 'tenth', 'which'])
    if mode in ('times', 'tenth'):
        times = mode == 'times'
        d = rng.randint(2, 9)
        e = rng.choice([-2, -1, 0] if sup and times else [-1, 0, 1] if sup else [-3, -2, -1, 1, 2] if times else [-2, -1, 1, 2, 3])
        x = Dm(d).scaleb(e); e2 = e + 1 if times else e - 1
        v = ds(Dm(d).scaleb(e2))
        pr = f'10 × {ds(x)} =' if times else f'1/10 of {ds(x)} ='
        pic = P.pv_chart([1, 0, -1, -2] if sup else [], {e: d}, extra_row={e2: '?'}) if sup else ''
        return item(sk, g, lv, pr, DGs(v), pic, kind='pv', focus=sup,
                    mistakes=(f'{ds(x)}0 or {ds(x)}: added a 0 at the end of a decimal. ' if e < 0 else '') + (f'{ds(Dm(d).scaleb(e - 1))}: divided, not multiplied.' if times else f'{ds(Dm(d).scaleb(e + 1))}: multiplied, not divided.'),
                    say_='10 times: the digit moves 1 place left. 1/10 of: 1 place right.', stuck='Move a digit card along a place value chart. Reteach: compare digit values.',
                    calc=dict(mode=mode, x=ds(x)),
                    steps=[S(f'{ds(x)} is {d} {PNAME[e]}.', PNAME[e]), S(f'{"10 times" if times else "1/10 of"}: the digit moves 1 place {"left" if times else "right"}.', PNAME[e2]),
                           S(f'The answer is {v}.', v)])
    t = rng.randint(1, 9)
    times = rng.random() < .5
    e = rng.choice([-1, 0, 1])
    want = e + 1 if times else e - 1

    def mk_num(pos):
        while True:
            dg = {p: rng.choice([x for x in range(0 if p != 2 else 1, 10) if x != t]) for p in (2, 1, 0, -1, -2)}
            dg[pos] = t
            if len(set(dg.values())) == 5: return _num(dg)
    N = mk_num(e)
    other = e - 1 if times else e + 1
    opts = [mk_num(want), mk_num(e), mk_num(other)]
    if len(set(opts + [N])) < 4: return m_cmpdig(g, sup, rng, lv)
    opts, r = _shuffle(opts, rng)
    pr = f'Which number has {"an" if t == 8 else "a"} {t} worth {"10 times" if times else "1/10 of"} the {t} in {N}?'
    return item(sk, g, lv, pr, {'type': 'choice', 'options': opts, 'right': r}, kind='pv', focus=False,
                mistakes=f'The {t} in the same place: that is the same value. The {t} one place the other way: {"1/10 of" if times else "10 times"} the value.',
                say_='Find the place of the digit. 10 times: 1 place left. 1/10 of: 1 place right.', stuck='Write all the numbers in a place value chart, points lined up. Reteach: compare digit values.',
                calc=dict(mode='which', t=t, n=N, times=times),
                steps=[S(f'The {t} in {N} is in the {PNAME[e]} place.', PNAME[e]), S(f'{"10 times" if times else "1/10 of"} that is the {PNAME[want]} place.', PNAME[want]),
                       S(f'Choose the number with a {t} in the {PNAME[want]} place.', opts[r])])


# ---------------------------------------------------------------- rounding
PLACEW = {0: 'whole number', 1: 'tenth', 2: 'hundredth'}


def m_round(g, sup, rng, lv):
    sk = 'g5round'
    if sup:
        if rng.random() < .65:
            a = rng.randint(1, 19); b = rng.choice([1, 2, 3, 4, 6, 7, 8, 9])
            x = Dm(a) + Dm(b).scaleb(-1); to = 0
            pic = P.dline(str(a), str(a + 1), b, mid=f'{a}.5', at_label=ds(x))
        else:
            a = rng.randint(1, 9); t = rng.randint(0, 8); h = rng.choice([1, 2, 3, 4, 6, 7, 8, 9])
            x = Dm(a) + Dm(t).scaleb(-1) + Dm(h).scaleb(-2); to = 1
            lo = Dm(a) + Dm(t).scaleb(-1)
            pic = P.dline(ds(lo), ds(lo + Dm('0.1')) if (lo + Dm('0.1')) % 1 else f'{ds(lo + Dm("0.1"))}.0', h, mid=f'{ds(lo)}5', at_label=ds(x))
        v = x.quantize(Dm(1).scaleb(-to), rounding=ROUND_HALF_UP)
        vs = f'{v:,.{to}f}'
        return item(sk, g, lv, f'Round {ds(x)} to the nearest {PLACEW[to]}.', DGs(vs), pic, kind='dec',
                    mistakes=f'Rounded the wrong way: look which end the arrow is closer to.',
                    say_='Which end is the arrow closer to? Halfway or more rounds up.', stuck='Count the marks to each end. Reteach: rounding decimals.',
                    calc=dict(x=ds(x), to=to),
                    steps=[S('Find the two ends.', f'{pic and ""}'), S('Is the arrow before or after halfway?'), S(f'{ds(x)} rounds to {vs}.', vs)])
    to = rng.choice([0, 1, 2])
    dp = rng.choice([1, 2]) if to == 0 else rng.choice([2, 3]) if to == 1 else 3
    while True:
        x = dec(rng, 1, 99, dp) if rng.random() < .8 else dec(rng, 0, 1, dp)
        if x.as_tuple().digits[-1] != 0 and dp_of(x) == dp: break
    v = x.quantize(Dm(1).scaleb(-to), rounding=ROUND_HALF_UP)
    vs = f'{v:,.{to}f}'
    dn = x.quantize(Dm(1).scaleb(-to), rounding='ROUND_DOWN')
    return item(sk, g, lv, f'Round {ds(x)} to the nearest {PLACEW[to]}.', DGs(vs), kind='dec', focus=False,
                mistakes=f'{dn:,.{to}f} or {dn + Dm(1).scaleb(-to):,.{to}f}: rounded the wrong way. Kept too many or too few places.',
                say_=f'Look at the digit after the {PLACEW[to] if to else "ones"} place. 5 or more rounds up.', stuck='Put the number on a number line between the two ends. Reteach: rounding decimals.',
                calc=dict(x=ds(x), to=to),
                steps=[S(f'It is between {dn:,.{to}f} and {dn + Dm(1).scaleb(-to):,.{to}f}.'), S('Look at the next digit: 5 or more rounds up.'),
                       S(f'{ds(x)} rounds to {vs}.', vs)])


# ---------------------------------------------------------------- decimal operations
def m_adddec(g, sup, rng, lv):
    sk = 'g5adddec'
    add = rng.random() < .5
    for _ in range(500):
        if sup:
            da, db = rng.choice([(1, 2), (2, 1), (2, 2), (1, 1)])
            a, b = dec(rng, 1, 9.9, da), dec(rng, .5, 8, db)
        else:
            da, db = rng.choice([(1, 2), (2, 1), (3, 2), (2, 3), (1, 3), (2, 2)])
            a, b = dec(rng, 2, 30, da), dec(rng, .5, 20, db)
        if dp_of(a) != da or dp_of(b) != db: continue
        if not add and b >= a: a, b = b, a; da, db = db, da
        r = a + b if add else a - b
        if r % 1 == 0 or dp_of(r) != max(da, db) or r < Dm('0.5'): continue
        break
    op = '+' if add else '−'
    pr = f'{ds(a)} {op} {ds(b)} ='
    pic = P.column(ds(a), ds(b), op) if sup else ''
    v = ds(r)
    return item(sk, g, lv, ('Add.' if add else 'Subtract.') if sup else pr, DGs(v), pic, kind='dec', focus=sup, read=say(pr),
                mistakes='Lined up the last digits, not the points. ' + ('Forgot to exchange 10 for 1.' if add else 'Took the smaller digit from the bigger one in a column.'),
                say_='Line up the decimal points. Fill empty places with 0.', stuck='Write both numbers in a place value chart, points lined up. Reteach: add and subtract decimals.',
                calc=dict(a=ds(a), b=ds(b), op=op),
                steps=[S('Line up the decimal points.', f'{ds(a)} and {ds(b)}'), S('Fill empty places with 0.'),
                       S(f'{"Add" if add else "Subtract"} each column, from the right.', f'{pr} {v}'), S(f'The answer is {v}.', v)])


def m_pow10(g, sup, rng, lv):
    sk = 'g5pow10'
    if sup and rng.random() < .4:
        e = rng.choice([2, 3])
        right, wrong = f'{10 ** e:,}', str(10 * e)
        opts, r = _shuffle([right, wrong], rng)
        return item(sk, g, lv, f'10{SUP[e]} = ?', {'type': 'choice', 'options': opts, 'right': r}, P.note(' × '.join(['10'] * e)),
                    kind='pv', focus=False,
                    read=f'10 to the power of {e} equals what?',
                    mistakes=f'{wrong}: multiplied 10 by {e}. The exponent says how many 10s to multiply.',
                    say_=f'10{SUP[e]} = {" × ".join(["10"] * e)}.', stuck='Write the 10s and multiply. Count the zeros. Reteach: powers of 10.',
                    calc=dict(mode='pow', e=e),
                    steps=[S(f'10{SUP[e]} means {e} tens multiplied.', ' × '.join(['10'] * e)), S(f'10{SUP[e]} = {right}.', right)])
    mul = rng.random() < .5
    e = rng.choice([1, 2]) if sup else rng.choice([1, 2, 3])
    for _ in range(200):
        if sup: x = dec(rng, 1, 9.9, 1) if mul else Dm(rng.randint(2, 99)) * (10 if rng.random() < .3 else 1)
        else: x = rng.choice([dec(rng, 1, 9.9, 1), dec(rng, .1, 9.99, 2), Dm(rng.randint(12, 999))])
        if x % 10 == 0 and not mul and sup: pass
        r = x.scaleb(e if mul else -e)
        if dp_of(r) <= 4 and r < 100000 and dp_of(x) == len(str(x).split('.')[1]) if '.' in str(x) else True: break
    op = '×' if mul else '÷'
    pr = f'{ds(x)} {op} 10{SUP[e]} ='
    v = ds(r)
    pic = P.note(f'10{SUP[e]} = {10 ** e:,}') if sup else ''
    return item(sk, g, lv, pr, DGs(v), pic, kind='pv', focus=False,
                mistakes=(f'Added {e} zeros to the end of a decimal. ' if mul else 'Took zeros off a number that has none. ') + f'Moved {e - 1 or e + 1} places, not {e}.',
                say_=f'The exponent is {e}: the digits move {e} place{"s" if e > 1 else ""} {"left" if mul else "right"}.', stuck='Use a place value chart and slide the digits. Reteach: multiply and divide by 10, 100, 1,000.',
                calc=dict(mode='op', x=ds(x), e=e, op=op),
                steps=[S(f'10{SUP[e]} = {10 ** e:,}.', f'{10 ** e:,}'), S(f'{"×" if mul else "÷"} {10 ** e:,}: the digits move {e} place{"s" if e > 1 else ""} {"left" if mul else "right"}.'),
                       S(f'{pr} {v}', v)])


def m_divdec(g, sup, rng, lv):
    sk = 'g5divdec'
    if sup:
        b = rng.choice([Dm('0.2'), Dm('0.5'), Dm('0.2'), Dm('0.1')])
        a = rng.choice([1, 2]) if b != Dm('0.1') else 1
        st = int(b * 10)
        q = int(Dm(a) / b)
        return item(sk, g, lv, f'How many {ds(b)}s are in {a}?', DGs(q), P.hops(a, 10, st), kind='dec',
                    read=f'How many {ds(b)}s are in {a}? Count the hops.',
                    mistakes=f'{ds(Dm(a) * b)}: multiplied. {a * 10}: counted the marks, not the hops.',
                    say_=f'Each hop is {ds(b)}. Count the hops from 0 to {a}.', stuck='Point to each hop and count aloud. Reteach: divide by a decimal.',
                    calc=dict(a=str(a), b=ds(b)),
                    steps=[S(f'Each hop is {ds(b)}.', ds(b)), S(f'Count the hops to {a}.', q), S(f'{a} ÷ {ds(b)} = {q}.', q)])
    mode = rng.choice(['make', 'make', 'whole', 'coins', 'hund'])
    if mode == 'coins':
        b = rng.choice([Dm('0.25'), Dm('0.5')]); a = rng.randint(2, 6); q = int(Dm(a) / b)
        return item(sk, g, lv, f'How many QR {qr(b)} coins make QR {a}?', DGs(q), kind='dec', focus=False,
                    mistakes=f'{ds(Dm(a) * b)}: multiplied. {a}: forgot each coin is less than QR 1.',
                    say_=f'How many {qr(b)}s in {a}? Make the divisor whole: × 100.', stuck='Use play coins: count QR 1 at a time. Reteach: divide by a decimal.',
                    calc=dict(a=str(a), b=ds(b)),
                    steps=[S(f'Make the divisor a whole number: × 100.', f'{a * 100} ÷ {int(b * 100)}'), S(f'{a * 100} ÷ {int(b * 100)} = {q}.', q), S(f'{q} coins.', q)])
    if mode == 'whole':
        b = rng.choice([Dm('0.1'), Dm('0.2'), Dm('0.5'), Dm('0.25')]); a = rng.randint(2, 9); q = Dm(a) / b
    elif mode == 'hund':
        b = rng.choice([Dm('0.12'), Dm('0.15'), Dm('0.25'), Dm('0.04'), Dm('0.06')]); q = Dm(rng.randint(2, 6)); a = b * q
    else:
        b = Dm(rng.randint(2, 9)).scaleb(-1); q = Dm(rng.randint(2, 12)); a = b * q
    m = 10 ** max(dp_of(a), dp_of(b))
    pr = f'{ds(a)} ÷ {ds(b)} ='
    return item(sk, g, lv, pr, DGs(ds(q)), kind='dec', focus=False,
                mistakes=f'{ds(a * b)}: multiplied. {ds(Dm(a) / Dm(b) / 10)} or {ds(Dm(a) / Dm(b) * 10)}: moved the point the wrong number of places.',
                say_=f'Make the divisor a whole number: multiply both by {m}.', stuck='Ask "how many groups of the divisor fit?" and draw them. Reteach: divide by a decimal.',
                calc=dict(a=ds(a), b=ds(b)),
                steps=[S(f'Multiply both numbers by {m}.', f'{ds(a * m)} ÷ {ds(b * m)}'), S('Divide.', f'{ds(a * m)} ÷ {ds(b * m)} = {ds(q)}'), S(f'{pr} {ds(q)}', ds(q))])


def m_decdivint(g, sup, rng, lv):
    sk = 'g5decdivint'
    if sup:
        k = rng.randint(2, 4)
        while True:
            hund = rng.random() < .3
            qd = {0: rng.randint(0 if hund else 1, 2), -1: rng.randint(1, 3)} if not hund else {-1: rng.randint(0, 2), -2: rng.randint(1, 3)}
            if all(v * k <= 9 for v in qd.values()) and any(qd.values()): break
        cols = sorted(qd, reverse=True)
        q = sum(Dm(v).scaleb(e) for e, v in qd.items())
        a = q * k
        pic = P.pv_counters(cols, [qd] * k)
        pr = f'{ds(a)} ÷ {k} ='
        return item(sk, g, lv, f'Use the counters. {pr}', DGs(ds(q)), pic, kind='dec', read=f'The counters are shared into {k} equal groups. {say(pr)}',
                    mistakes=f'{ds(a)}: counted all the counters, not 1 group. A wrong place for the point.',
                    say_=f'The counters are in {k} equal groups. Read 1 group.', stuck='Share real place value counters into groups, one at a time. Reteach: divide decimals by integers.',
                    calc=dict(a=ds(a), k=k),
                    steps=[S(f'Share {ds(a)} into {k} equal groups.', f'{k} rows'), S('Read 1 group.', ds(q)), S(f'{pr} {ds(q)}', ds(q))])
    k = rng.randint(2, 9)
    while True:
        q = dec(rng, 1.01, 4.99, 2) if rng.random() < .7 else dec(rng, 1.1, 9.9, 1)
        if q.as_tuple().digits[-1] != 0 and dp_of(q) in (1, 2): break
    if rng.random() < .25 and dp_of(q) == 2: q = Dm(int(q)) + Dm(q.as_tuple().digits[-1]).scaleb(-2)     # a 0 in the tenths
    a = q * k
    pr = f'{ds(a)} ÷ {k} ='
    return item(sk, g, lv, pr, DGs(ds(q)), kind='dec', focus=False,
                mistakes=f'{ds(q * 10)}: lost the decimal point. A 0 left out of the tenths (if 0 tenths fit).',
                say_='Short division: divide each column, exchange what is left over.', stuck='Use place value counters and share them into groups. Reteach: divide decimals by integers.',
                calc=dict(a=ds(a), k=k),
                steps=[S('Line up the point in the answer.'), S(f'Divide each column by {k}. Exchange what is left.', f'{ds(a)} ÷ {k}'), S(f'{pr} {ds(q)}', ds(q))])


def m_decmuldec(g, sup, rng, lv):
    sk = 'g5decmuldec'
    while True:
        x = rng.randint(2, 9) if sup else rng.choice([rng.randint(2, 9), rng.randint(11, 49)])
        y = rng.randint(2, 9)
        if (x * y) % 10 and x % 10: break
    a, b = Dm(x).scaleb(-1), Dm(y).scaleb(-1)
    v = ds(a * b)
    pr = f'{ds(a)} × {ds(b)} ='
    pic = P.hundredths_grid(x, y) if sup else ''
    return item(sk, g, lv, pr, DGs(v), pic, kind='dec', focus=sup, min_h=32 if sup else None, read=('Use the grid. ' if sup else '') + say(pr),
                mistakes=f'{ds(Dm(x * y).scaleb(-1))}: tenths × tenths is hundredths, not tenths. {x * y}: left out the point.',
                say_='Tenths times tenths makes hundredths.', stuck='Shade a hundredths grid: tenths across, tenths down. Reteach: multiply decimals by decimals.',
                calc=dict(a=ds(a), b=ds(b)),
                steps=[S('Use a whole-number fact.', f'{x} × {y} = {x * y}'), S('Tenths × tenths = hundredths.', f'{x * y} hundredths'), S(f'{pr} {v}', v)])


def m_decmulint(g, sup, rng, lv):
    sk = 'g5decmulint'
    if sup:
        k = rng.randint(2, 3)
        while True:
            qd = {0: rng.randint(0, 3), -1: rng.randint(1, 4)}
            if (qd[-1] * k) % 10: break
        a = qd[0] + Dm(qd[-1]).scaleb(-1)
        cols = [0, -1]
        pic = P.pv_counters(cols, [qd] * k)
        v = ds(a * k)
        pr = f'{ds(a)} × {k} ='
        return item(sk, g, lv, f'Use the counters. {pr}', DGs(v), pic, kind='dec',
                    mistakes=f'{ds(a)}: wrote 1 group only. {qd[0] * k}.{qd[-1] * k}: forgot to exchange 10 tenths for 1 one.',
                    say_=f'{k} groups of {ds(a)}. Count the ones, then the tenths. 10 tenths make 1 one.', stuck='Use real place value counters; exchange 10 tenths for 1 one. Reteach: multiply decimals by integers.',
                    calc=dict(a=ds(a), k=k),
                    steps=[S(f'There are {k} groups of {ds(a)}.', f'{k} rows'), S('Count the ones and the tenths. Exchange 10 tenths for 1 one.'), S(f'{pr} {v}', v)])
    k = rng.randint(2, 9)
    while True:
        a = dec(rng, 1.01, 9.99, 2) if rng.random() < .7 else dec(rng, 1.1, 9.9, 1)
        p = a * k
        if a.as_tuple().digits[-1] != 0 and dp_of(p) == dp_of(a): break
    v = ds(a * k); pr = f'{ds(a)} × {k} ='
    return item(sk, g, lv, pr, DGs(v), kind='dec', focus=False,
                mistakes=f'{ds(a * k * 10)}: lost the decimal point. Forgot an exchange (10 hundredths for 1 tenth).',
                say_=f'Estimate first: about {int(a + Dm("0.5")) * k}. Then use the column method.', stuck='Use place value counters: make the number, then make it again. Reteach: multiply decimals by integers.',
                calc=dict(a=ds(a), k=k),
                steps=[S('Estimate.', f'about {int(a + Dm("0.5"))} × {k} = {int(a + Dm("0.5")) * k}'), S('Multiply each column. Exchange 10 for 1.', f'{ds(a)} × {k}'), S(f'{pr} {v}', v)])


CTX = [('banana', 'bananas', 'kg', 'mass', '0.1', '0.3'), ('cake', 'cakes', 'kg', 'mass', '0.2', '0.9'), ('ribbon', 'ribbons', 'm', 'length', '0.5', '1.5'),
       ('bottle of milk', 'bottles of milk', 'QR', 'cost', '1', '4'), ('notebook', 'notebooks', 'QR', 'cost', '1', '6')]


def m_decctx(g, sup, rng, lv):
    sk = 'g5decctx'
    one, many, unit, what, lo, hi = rng.choice(CTX)
    mul = rng.random() < .5
    n = rng.randint(2, 4) if sup else rng.randint(3, 9)
    dp = 1 if sup else 2
    while True:
        each = dec(rng, float(lo), float(hi), 2 if unit == 'QR' and not sup else dp)
        if each.as_tuple().digits[-1] != 0 or unit == 'QR': break
    tot = each * n
    money = unit == 'QR'
    fmt = (lambda x: f'QR {qr(x)}') if money else (lambda x: f'{ds(x)} {unit}')
    ans = DGs(qr(tot) if money else ds(tot), prefix='QR') if money and mul else None
    if mul:
        pr = (f'1 {one} is {fmt(each)}. Find the {what} of {n} {many}.' if not money else f'1 {one} costs {fmt(each)}. Find the cost of {n}.')
        a = DGs(qr(tot), prefix='QR') if money else DGs(ds(tot), unit=unit)
        pic = P.bar_model(n, '?', [fmt(each).replace(' ', ' ')] * n) if sup else ''
        v = qr(tot) if money else ds(tot)
        return item(sk, g, lv, pr, a, pic, kind='dec', focus=sup,
                    mistakes=f'{ds(each / n) if (each / n) == (each / n).quantize(Dm("0.001")) else "A division"}: divided, not multiplied. A wrong place for the point.',
                    say_=f'{n} equal parts of {fmt(each)}: multiply.', stuck='Draw a bar model: one box for each item. Reteach: multiply and divide decimals in context.',
                    calc=dict(op='×', a=ds(each), k=n, money=money),
                    steps=[S(f'{n} {many}, each {fmt(each)}: multiply.', f'{ds(each)} × {n}'), S(f'{ds(each)} × {n} = {v}.', v), S(f'The answer is {fmt(tot)}.', v)])
    if money:
        pr = f'{n} friends share QR {qr(tot)} equally. How much does each get?'
        a = DGs(qr(each), prefix='QR')
    else:
        pr = f'{n} {many} have a {what} of {fmt(tot)} in all. Find the {what} of 1.'
        a = DGs(ds(each), unit=unit)
    pic = P.bar_model(n, fmt(tot).replace(' ', ' '), ['?'] + [''] * (n - 1)) if sup else ''
    v = a['value']
    return item(sk, g, lv, pr, a, pic, kind='dec', focus=sup,
                mistakes=f'{ds(tot * n)}: multiplied, not divided. A wrong place for the point.',
                say_=f'The whole is shared into {n} equal parts: divide.', stuck='Draw a bar model: the whole on top, equal parts under it. Reteach: multiply and divide decimals in context.',
                calc=dict(op='÷', a=ds(tot), k=n, money=money),
                steps=[S(f'Share {fmt(tot)} into {n} equal parts: divide.', f'{ds(tot)} ÷ {n}'), S(f'{ds(tot)} ÷ {n} = {v}.', v), S(f'Each is {fmt(each)}.', v)])


# ---------------------------------------------------------------- fractions: add and subtract
def _fs(n, d): return f'{n}/{d}'


def m_addsimple(g, sup, rng, lv):
    sk = 'g5addsimple'
    for _ in range(2000):
        d1 = rng.choice([2, 3, 4, 5] if sup else [2, 3, 4, 5, 6])
        m = 2 if sup else rng.choice([2, 3, 4])
        Dn = d1 * m
        if Dn > (10 if sup else 16): continue
        x, y = Fr(proper(rng, d1), d1), Fr(proper(rng, Dn), Dn)
        if x.denominator != d1 or y.denominator != Dn: continue
        add = rng.random() < .5
        if rng.random() < .5: x, y = y, x
        r = x + y if add else x - y
        if not 0 < r < 1 or r.denominator != Dn: continue
        break
    op = '+' if add else '−'
    pr = f'{_fs(x.numerator, x.denominator)} {op} {_fs(y.numerator, y.denominator)} ='
    xa, ya = int(x * Dn), int(y * Dn)
    pic = D.expr_bar([(x.numerator, x.denominator), op, (y.numerator, y.denominator), '=', '?'], Dn, xa, ya, 'add' if add else 'take') if sup else ''
    return item(sk, g, lv, ('Add.' if add else 'Subtract.') if sup else pr, FRA(r), pic, kind='fr', focus=sup, read=say(pr),
                mistakes=f'{x.numerator + y.numerator if add else abs(x.numerator - y.numerator)}/{x.denominator + y.denominator if add else Dn}: {"added" if add else "subtracted"} the numerators without making the denominators the same.',
                say_=f'Make the denominators the same: {Dn}. Then {"add" if add else "subtract"} the numerators.', stuck=f'Use fraction strips: change the {ORD[d1][1]} into {ORD[Dn][1]}. Reteach: add and subtract simple fractions.',
                calc=dict(x=str(x), y=str(y), op=op),
                steps=[S(f'Make the denominators the same: {Dn}.', f'{xa}/{Dn} {op} {ya}/{Dn}'), S(f'{"Add" if add else "Subtract"} the numerators.', f'{xa} {op} {ya} = {int(r * Dn)}'),
                       S(f'{pr} {frs(r)}', frs(r))])


def m_addany(g, sup, rng, lv):
    sk = 'g5addany'
    for _ in range(4000):
        if sup:
            d1, d2 = rng.choice([(2, 3), (3, 4), (2, 5), (3, 2), (4, 3), (5, 2), (4, 6), (6, 4)])
        else:
            d1, d2 = rng.sample(range(2, 9), 2)
            if d1 % d2 == 0 or d2 % d1 == 0: continue
        L = d1 * d2 // gcd(d1, d2)
        if L > (12 if sup else 40): continue
        x, y = Fr(coprime_num(rng, d1), d1), Fr(coprime_num(rng, d2), d2)
        add = rng.random() < (.65 if sup else .5)
        r = x + y if add else x - y
        if r <= 0 or r.denominator != L or r.denominator == 1: continue
        if r >= (1 if sup else 2): continue
        break
    op = '+' if add else '−'
    pr = f'{x} {op} {y} ='
    xa, ya = int(x * L), int(y * L)
    pic = D.expr_bar([(x.numerator, x.denominator), op, (y.numerator, y.denominator), '=', '?'], L, xa, ya, 'add' if add else 'take') if sup else ''
    return item(sk, g, lv, ('Add.' if add else 'Subtract.') if sup else pr, FRA(r), pic, kind='fr', focus=sup, read=say(pr),
                mistakes=f'{x.numerator + y.numerator if add else abs(x.numerator - y.numerator)}/{x.denominator + y.denominator if add else abs(x.denominator - y.denominator) or 1}: {"added" if add else "subtracted"} the denominators.'
                + (' Left the answer as an improper fraction.' if r > 1 else ''),
                say_=f'Find a common denominator: {L}. Change both fractions, then {"add" if add else "subtract"}.', stuck=f'Count in {ORD.get(d1, ("", ""))[1] or d1} and {ORD.get(d2, ("", ""))[1] or d2} until both reach the same number. Reteach: add and subtract any two fractions.',
                calc=dict(x=str(x), y=str(y), op=op),
                steps=[S(f'A common denominator is {L}.', L), S('Change both fractions.', f'{x} = {xa}/{L}, {y} = {ya}/{L}'),
                       S(f'{"Add" if add else "Subtract"} the numerators.', f'{xa}/{L} {op} {ya}/{L} = {int(r * L)}/{L}')]
                + ([S('Write it as a mixed number.', frs(r))] if r > 1 else []) + [S(f'{pr} {frs(r)}', frs(r))])


def m_addmixed(g, sup, rng, lv, sub=False):
    sk = 'g5submixed' if sub else 'g5addmixed'
    for _ in range(5000):
        if sup:
            d1 = rng.choice([2, 3, 4]); d2 = 2 * d1
            if rng.random() < .5: d1, d2 = d2, d1
        else:
            d1, d2 = rng.sample(range(2, 9), 2)
        L = d1 * d2 // gcd(d1, d2)
        if L > (8 if sup else 24): continue
        f1, f2 = Fr(coprime_num(rng, d1), d1), Fr(coprime_num(rng, d2), d2)
        if sub:
            w1 = rng.randint(2, 3) if sup else rng.randint(3, 7); w2 = rng.randint(1, w1 - 1)
            if sup and f1 < f2: continue
            if not sup and f1 >= f2 and rng.random() < .65: continue
        else:
            w1, w2 = (rng.randint(1, 2), 1) if sup else (rng.randint(1, 5), rng.randint(1, 4))
            if sup and f1 + f2 >= 1: continue
        x, y = w1 + f1, w2 + f2
        r = x - y if sub else x + y
        if r <= 0 or r.denominator != L: continue
        break
    op = '−' if sub else '+'
    pr = f'{frs(x)} {op} {frs(y)} ='
    pic = ''
    if sup:
        a, b = int(f1 * L), int(f2 * L)
        pic = P.mixed_bars([(w1, a, w2, b)], L) if sub else P.mixed_bars([(w1, a, 0, 0), (w2, b, 0, 0)], L, ops=[None, '+'])
    regroup = sub and f1 < f2
    fsum = f1 - f2 if sub else f1 + f2
    steps = [S(f'Make the denominators the same: {L}.', f'{frs(f1)} = {int(f1 * L)}/{L}, {frs(f2)} = {int(f2 * L)}/{L}')]
    if regroup: steps.append(S('Break 1 whole into parts.', f'{w1} {int(f1 * L)}/{L} = {w1 - 1} {int(f1 * L) + L}/{L}'))
    steps += [S(f'{"Subtract" if sub else "Add"} the wholes.', f'{w1 - (1 if regroup else 0)} {op} {w2} = {w1 - (1 if regroup else 0) - w2 if sub else w1 + w2}'),
              S(f'{"Subtract" if sub else "Add"} the parts.', f'{int((f1 + (1 if regroup else 0)) * L)}/{L} {op} {int(f2 * L)}/{L} = {int((fsum + (1 if regroup else 0)) * L)}/{L}')]
    if not sub and fsum >= 1: steps.append(S('Change the improper fraction to a whole and a part.', frs(fsum)))
    steps.append(S(f'{pr} {frs(r)}', frs(r)))
    return item(sk, g, lv, pr, FRA(r), pic, kind='fr', focus=sup,
                mistakes=(f'{w1 - w2} and {frs(abs(f1 - f2))}: took the smaller part from the bigger one (break a whole instead). ' if regroup else '')
                + (f'{w1 + w2} {int(fsum * L)}/{L}: did not change the improper part to a whole. ' if not sub and fsum >= 1 else '')
                + 'Added or subtracted the denominators.',
                say_=f'Wholes first, then the parts with the same denominator ({L}).', stuck='Draw the wholes as bars and the parts as strips. Reteach: ' + ('subtract mixed numbers.' if sub else 'add mixed numbers.'),
                calc=dict(x=str(x), y=str(y), op=op), steps=steps)


def m_submixed(g, sup, rng, lv): return m_addmixed(g, sup, rng, lv, sub=True)


def m_multistep(g, sup, rng, lv):
    sk = 'g5multistep'
    if sup:
        for _ in range(2000):
            Dn = rng.randint(5, 10); a, b = rng.randint(1, Dn - 2), rng.randint(1, Dn - 2)
            if a + b > Dn: continue
            c = rng.randint(1, a + b - 1)
            r = a + b - c
            if gcd(r, Dn) == 1 and r < Dn and c not in (a, b) and r not in (a, b): break
        expr = f'{a}/{Dn} + {b}/{Dn} − {c}/{Dn}'
        cols = {i: D.SHADE for i in range(a)}; cols.update({i: D.SHADE2 for i in range(a, a + b)})
        pic = D.svg._svg(468, 124, D.bar_body(14, 14, 440, 96, Dn, cols=cols, cross=range(a + b - c, a + b)))
        return item(sk, g, lv, f'{expr} =', FRA(Fr(r, Dn)), pic, kind='fr',
                    mistakes=f'{a + b + c}/{Dn}: added all three. {r}/{3 * Dn}: added the denominators.',
                    say_='Same denominator: add, then subtract the numerators.', stuck='Shade the parts, then cross out. Count what is left. Reteach: multi-step problems.',
                    calc=dict(expr=expr),
                    steps=[S('Add the first two.', f'{a} + {b} = {a + b}'), S('Subtract.', f'{a + b} − {c} = {r}'), S(f'{expr} = {r}/{Dn}', f'{r}/{Dn}')])
    if rng.random() < .55:
        for _ in range(5000):
            L = rng.choice([6, 8, 10, 12])
            dvs = [x for x in range(2, L + 1) if L % x == 0]
            ds3 = [rng.choice(dvs) for _ in range(3)]
            if len(set(ds3)) < 2 or L not in ds3 and max(ds3) * 2 != L and rng.random() < .5: continue
            fs = [Fr(coprime_num(rng, d), d) for d in ds3]
            ops = rng.choice([('+', '−'), ('−', '+'), ('+', '+')])
            r = fs[0]
            for o, f in zip(ops, fs[1:]): r = r + f if o == '+' else r - f
            if r <= 0 or r.denominator != L or (fs[0] - fs[1] < 0 and ops[0] == '−'): continue
            break
        expr = f'{fs[0]} {ops[0]} {fs[1]} {ops[1]} {fs[2]}'
        return item(sk, g, lv, f'{expr} =', FRA(r), kind='fr', focus=False,
                    mistakes='Added or subtracted the denominators. Worked right to left. ' + ('Left an improper fraction.' if r > 1 else ''),
                    say_=f'Make all the denominators {L} first. Then work from left to right.', stuck=f'Change each fraction to {ORD[L][1]} on a fraction wall. Reteach: multi-step problems.',
                    calc=dict(expr=expr),
                    steps=[S(f'Make all the denominators {L}.', ' '.join(f'{int(f * L)}/{L}' if isinstance(f, Fr) else f for f in [fs[0], ops[0], fs[1], ops[1], fs[2]])),
                           S('Work from left to right.', f'{int(r * L)}/{L}')] + ([S('Write it as a mixed number.', frs(r))] if r > 1 else []) + [S(f'The answer is {frs(r)}.', frs(r))])
    for _ in range(5000):
        L = rng.choice([4, 6, 8, 10, 12])
        dvs = [x for x in range(2, L + 1) if L % x == 0]
        W = rng.randint(3, 5) + Fr(coprime_num(rng, (dd := rng.choice(dvs))), dd)
        a = Fr(coprime_num(rng, (d2 := rng.choice(dvs))), d2)
        b = rng.randint(0, 1) + Fr(coprime_num(rng, (d3 := rng.choice(dvs))), d3)
        r = W - a - b
        if r > 0 and r.denominator == L and r.denominator != 1: break
    name = rng.choice(NAMES)
    pr = f'A rope is {frs(W)} m. {name} cuts off {frs(a)} m and {frs(b)} m. How much is left?'
    return item(sk, g, lv, pr, FRA(r), kind='fr', focus=False,
                mistakes=f'{frs(W - a)}: did only 1 step. {frs(W - a + b)}: added the second piece.',
                say_='Step 1: take away the first piece. Step 2: take away the second piece.', stuck='Draw a bar for the rope and cut off the pieces. Reteach: multi-step problems.',
                calc=dict(expr=f'{frs(W)} − {frs(a)} − {frs(b)}'),
                steps=[S(f'Make the denominators {L}.'), S('Take away the first piece.', f'{frs(W)} − {frs(a)} = {frs(W - a)}'),
                       S('Take away the second piece.', f'{frs(W - a)} − {frs(b)} = {frs(r)}'), S(f'{frs(r)} m is left.', frs(r))])


# ---------------------------------------------------------------- fractions: compare
def _cmp_core(sk, g, lv, x, y, how, stuck, steps):
    s = cmp(x, y)
    return item(sk, g, lv, 'Write <, > or =.', SIGN(s, frs(x), frs(y)), kind='fr', focus=False, read=f'{say(frs(x))}, {say(frs(y))}. Write less than, greater than or equals.',
                mistakes=f'{"<" if s == ">" else ">"}: compared the {"numerators" if "denominator" in how else "denominators"} like whole numbers.',
                say_=how, stuck=stuck, calc=dict(x=str(x), y=str(y)), steps=steps)


def _circle_frac(sk, g, lv, vals, want, how, stuck):
    word = 'greatest' if want == 'max' else 'smallest'
    pick = max(vals) if want == 'max' else min(vals)
    return item(sk, g, lv, f'Circle the {word} fraction.', {'type': 'circle', 'options': [D.frac_html(v.numerator, v.denominator) for v in vals], 'right': vals.index(pick)},
                kind='fr', focus=False,
                mistakes='Compared the numerators or the denominators like whole numbers.', say_=how, stuck=stuck,
                calc=dict(vals=[str(v) for v in vals], want=want),
                steps=[S(how), S('Put them in order.', ' < '.join(str(v) for v in sorted(vals))), S(f'{pick} is the {word}. Circle it.', str(pick))])


def _circle_bars(sk, g, lv, x, y, how, stuck):
    opts = [D.bar_option(v.denominator, v.numerator, label=(v.numerator, v.denominator)) for v in (x, y)]
    return item(sk, g, lv, 'Circle the greater fraction.', {'type': 'circle', 'options': opts, 'right': 0 if x > y else 1, 'stack': True},
                kind='fr', focus=False, mistakes='The other bar: compared the numbers, not the shaded lengths.', say_=how, stuck=stuck,
                calc=dict(vals=[str(x), str(y)], want='max'),
                steps=[S('The bars are the same whole.'), S('Compare the shaded parts.', f'{x} and {y}'), S(f'{max(x, y)} is greater. Circle it.', str(max(x, y)))])


def m_cmpden(g, sup, rng, lv):
    sk = 'g5cmpden'
    how = 'Make the denominators the same. Then compare the numerators.'
    stuck = 'Change one fraction on a fraction wall so the parts match. Reteach: compare and order fractions (denominator).'
    if sup:
        while True:
            d1 = rng.choice([2, 3, 4]); x = Fr(coprime_num(rng, d1), d1); y = Fr(proper(rng, 2 * d1), 2 * d1)
            if y.denominator == 2 * d1 and x != y: break
        if rng.random() < .5: x, y = y, x
        return _circle_bars(sk, g, lv, x, y, how, stuck)
    if rng.random() < .6:
        while True:
            d1 = rng.randint(2, 6); m = rng.choice([2, 3]); Dn = d1 * m
            x, y = Fr(coprime_num(rng, d1), d1), Fr(coprime_num(rng, Dn), Dn)
            if x != y and abs(x - y) <= Fr(1, 3): break
        if rng.random() < .5: x, y = y, x
        L = max(x.denominator, y.denominator)
        return _cmp_core(sk, g, lv, x, y, how, stuck,
                         [S(f'Make the denominators {L}.', f'{int(x * L)}/{L} and {int(y * L)}/{L}'), S('Compare the numerators.', f'{int(x * L)} {cmp(x, y)} {int(y * L)}'),
                          S(f'{x} {cmp(x, y)} {y}', cmp(x, y))])
    while True:
        L = rng.choice([8, 12, 10, 6, 9])
        dvs = rng.sample([x for x in range(2, L + 1) if L % x == 0], 3) if len([x for x in range(2, L + 1) if L % x == 0]) >= 3 else None
        if not dvs: continue
        vals = [Fr(coprime_num(rng, d), d) for d in dvs]
        if len(set(vals)) == 3 and all(v.denominator == d for v, d in zip(vals, dvs)): break
    return _circle_frac(sk, g, lv, vals, rng.choice(['max', 'min']), f'Make all the denominators {L}. Compare the numerators.', stuck)


def m_cmpnum(g, sup, rng, lv):
    sk = 'g5cmpnum'
    how = 'Same numerator: the greater the denominator, the smaller the parts.'
    stuck = 'Draw bars of the same size in the two fractions. Reteach: compare and order fractions (numerator).'
    if sup:
        n = rng.choice([1, 1, 2])
        a, b = rng.sample(range(n + 1, 7), 2)
        return _circle_bars(sk, g, lv, Fr(n, a), Fr(n, b), how, stuck)
    mode = rng.choice(['sign', 'sign', 'double', 'order'])
    if mode == 'order':
        n = rng.randint(2, 5); dvs = rng.sample(range(n + 1, 13), 3)
        vals = [Fr(n, d) for d in dvs]
        if len({v.numerator for v in vals}) > 1: return m_cmpnum(g, sup, rng, lv)
        return _circle_frac(sk, g, lv, vals, rng.choice(['max', 'min']), how, stuck)
    if mode == 'sign':
        while True:
            n = rng.randint(1, 6); a, b = rng.sample(range(n + 1, 13), 2)
            x, y = Fr(n, a), Fr(n, b)
            if x.numerator == y.numerator == n: break
        return _cmp_core(sk, g, lv, x, y, how, stuck,
                         [S(f'Same numerator: {n}.'), S('Compare the denominators: more parts means smaller parts.', f'{a} and {b}'), S(f'{x} {cmp(x, y)} {y}', cmp(x, y))])
    while True:
        n = rng.randint(2, 4); a = rng.randint(n + 1, 7); b = rng.randint(2 * n + 1, 15)
        x, y = Fr(n, a), Fr(2 * n, b)
        if x.numerator == n and y.numerator == 2 * n and 2 * a != b: break
    if rng.random() < .5: x, y = y, x
    return _cmp_core(sk, g, lv, x, y, 'Make the numerators the same. Then compare the denominators.', stuck,
                     [S('Make the numerators the same.', f'{n}/{a} = {2 * n}/{2 * a}'), S('Compare the denominators.', f'{2 * a} and {b}'), S(f'{x} {cmp(x, y)} {y}', cmp(x, y))])


def m_simplify(g, sup, rng, lv):
    sk = 'g5simplify'
    while True:
        q = rng.randint(2, 5) if sup else rng.randint(2, 12); p = coprime_num(rng, q)
        m = rng.randint(2, 3) if sup else rng.randint(2, 6)
        if p * m < q * m <= (12 if sup else 60): break
    n, d = p * m, q * m
    w = rng.randint(1, 5) if not sup and rng.random() < .25 else 0
    x = f'{w} {n}/{d}' if w else f'{n}/{d}'
    pic = D.two_bars(d, n, q, 0, lab1=(n, d), lab2='?') if sup else ''
    v = w + Fr(p, q)
    return item(sk, g, lv, f'Simplify {x}.', FRA(v), pic, kind='fr', focus=sup,
                mistakes=f'{n // gcd(n, 2) if n % 2 == 0 and m % 2 == 0 and m != 2 else n}/{d // 2 if m % 2 == 0 and m != 2 else d}: not in simplest form yet. Divided the top and bottom by different numbers.',
                say_=f'Find a common factor of {n} and {d}. Divide the top and the bottom by it.', stuck=f'List the factors of {n} and {d}; circle the greatest one in both. Reteach: equivalent fractions and simplifying.',
                calc=dict(w=w, n=n, d=d),
                steps=[S(f'The greatest common factor of {n} and {d} is {m}.', m), S(f'Divide the top and the bottom by {m}.', f'{n} ÷ {m} = {p}, {d} ÷ {m} = {q}'), S(f'{x} = {frs(v)}', frs(v))])


def m_eqline(g, sup, rng, lv):
    sk = 'g5eqline'
    if sup:
        while True:
            a = rng.choice([2, 3, 4, 5]); b = a * rng.choice([2, 3])
            if b <= 12: break
        k = coprime_num(rng, a); mm = k * b // a
        pic = D.eq_lines(a, k, b, fs=26 if b > 8 else 28)
        return item(sk, g, lv, f'Find the {ORD[b][1]} in line with {k}/{a}.', {'type': 'fraction', 'value': f'{mm}/{b}'}, pic, kind='fr',
                    mistakes=f'{k}/{b}: kept the numerator. {mm}/{a}: kept the denominator.',
                    say_=f'Follow the dashed line down. Count the {ORD[b][1]} from 0.', stuck='Count the jumps on the bottom line up to the dashed line. Reteach: equivalent fractions on a number line.',
                    calc=dict(mode='two', a=a, k=k, b=b),
                    steps=[S(f'Find {k}/{a} on the top line.'), S('Go straight down.'), S(f'Count the {ORD[b][1]}.', mm), S(f'{k}/{a} = {mm}/{b}', f'{mm}/{b}')])
    if rng.random() < .6:
        while True:
            d = rng.choice([6, 8, 9, 10, 12]); k = rng.randint(2, d - 1)
            if gcd(k, d) > 1: break
        pic = D.nline(d, at=k, fs=30)
        v = Fr(k, d)
        return item(sk, g, lv, 'Write the arrow in simplest form.', FRA(v), pic, kind='fr', read='Write the fraction at the arrow in simplest form.',
                    mistakes=f'{k}/{d}: did not simplify. {k}/{d + 1}: counted the marks, not the parts.',
                    say_='Count the equal parts from 0 to 1. Then divide the top and bottom by a common factor.', stuck='Count the gaps, not the lines. Reteach: equivalent fractions on a number line.',
                    calc=dict(mode='one'),
                    steps=[S('Count the equal parts from 0 to 1.', d), S('Count the parts to the arrow.', k), S('Simplify.', f'{k}/{d} = {frs(v)}')])
    while True:
        d = rng.choice([4, 6, 8]); k = rng.randint(d + 1, 2 * d - 1)
        if gcd(k, d) > 1: break
    v = Fr(k, d)
    return item(sk, g, lv, 'Write the arrow as a mixed number.', FRA(v), D.nline(d, at=k, wholes=2, fs=30), kind='fr', read='Write the arrow as a mixed number in simplest form.',
                mistakes=f'{k}/{d}: an improper fraction, not a mixed number. 1 {k - d}/{d}: did not simplify.',
                say_=f'1 whole is {d}/{d}. Count on past 1.', stuck='Count the parts after 1. Reteach: equivalent fractions on a number line.',
                calc=dict(mode='one'),
                steps=[S(f'The line is in {ORD[d][1]}.', d), S('The arrow is past 1.', f'{k}/{d} = 1 {k - d}/{d}'), S('Simplify.', frs(v))])


# ---------------------------------------------------------------- fractions: multiply and divide
def m_scale(g, sup, rng, lv):
    sk = 'g5scale'
    if sup:
        while True:
            d = rng.randint(2, 4); n = rng.randint(1, 2 * d - 1)
            if n != d and gcd(n, d) == 1: break
        N = rng.randint(4, 20)
        f = Fr(n, d)
        right = 0 if f > 1 else 1
        return item(sk, g, lv, f'Is {f} × {N} greater or less than {N}?', {'type': 'choice', 'options': ['greater', 'less'], 'right': right},
                    D.nline(d, at=n, wholes=2, fs=30), kind='fr',
                    mistakes='"greater": thought multiplying always makes a number greater.' if f < 1 else '"less": thought a fraction always makes it smaller.',
                    say_=f'Is {f} less than 1 or greater than 1? Look at the arrow.', stuck='Multiply by 1 first: the same. Then less than 1, greater than 1. Reteach: multiplication as scaling.',
                    calc=dict(n=n, d=d, N=N),
                    steps=[S(f'{f} is {"greater" if f > 1 else "less"} than 1.'), S(f'So {f} × {N} is {"greater" if f > 1 else "less"} than {N}.', 'greater' if f > 1 else 'less')])
    while True:
        one = rng.random() < .1                        # now and then the fraction is 1 (=)
        d = rng.randint(2, 8); n = d if one else rng.randint(1, 2 * d)
        if one or (gcd(n, d) == 1 and n != d): break
    N = rng.randint(4, 40)
    left = f'{n}/{d} × {N}'
    s = cmp(Fr(n, d), 1)
    return item(sk, g, lv, 'Do not multiply. Write <, > or =.', SIGN(s, left, str(N)), kind='fr', focus=False,
                read=f'{say(left)}, {N}. Do not multiply. Write less than, greater than or equals.',
                mistakes=f'{">" if s != ">" else "<"}: thought multiplying always makes a number greater (or smaller).',
                say_=f'Compare {n}/{d} with 1. Less than 1: the product is less.', stuck='Use a number line: is the fraction before or after 1? Reteach: multiplication as scaling.',
                calc=dict(n=n, d=d, N=N),
                steps=[S(f'Compare {n}/{d} with 1.', f'{n}/{d} {s} 1'), S(f'So {left} {s} {N}.', s)])


def m_mulff(g, sup, rng, lv):
    sk = 'g5mulff'
    for _ in range(3000):
        d1, d2 = (rng.randint(2, 5), rng.randint(2, 5)) if sup else (rng.randint(2, 9), rng.randint(2, 9))
        x, y = Fr(coprime_num(rng, d1), d1), Fr(coprime_num(rng, d2), d2)
        r = x * y
        if r.denominator == d1 * d2 and r.numerator == x.numerator * y.numerator: break
    pr = f'{x} × {y} ='
    pic = P.area_grid(x, y, unit=220) if sup else ''
    return item(sk, g, lv, f'Use the grid. {pr}' if sup else pr, FRA(r), pic, kind='fr', focus=sup, min_h=32 if sup else None,
                mistakes=f'{x.numerator * y.numerator}/{d1 + d2}: added the denominators. {x.numerator + y.numerator}/{d1 * d2}: added the numerators.',
                say_='Multiply the numerators. Multiply the denominators.', stuck='Draw a square: cut it one way for the first fraction and the other way for the second. Reteach: multiply fractions by fractions.',
                calc=dict(x=str(x), y=str(y)),
                steps=[S('Multiply the numerators.', f'{x.numerator} × {y.numerator} = {r.numerator}'), S('Multiply the denominators.', f'{d1} × {d2} = {d1 * d2}'), S(f'{pr} {r}', str(r))])


def m_mulfi(g, sup, rng, lv):
    sk = 'g5mulfi'
    if sup:
        for _ in range(2000):
            d = rng.randint(5, 10); n = rng.randint(1, 3); k = rng.randint(2, 3)
            if n * k < d and gcd(n * k, d) == 1 and gcd(n, d) == 1: break
        pr = f'{n}/{d} × {k} ='
        return item(sk, g, lv, pr, FRA(Fr(n * k, d)), P.gbar(d, [n] * k), kind='fr',
                    mistakes=f'{n * k}/{d * k}: multiplied the denominator too. {n}/{d * k}: divided.',
                    say_=f'{k} groups of {n}/{d}. The denominator stays {d}.', stuck='Shade the groups on a fraction strip. Reteach: multiply fractions by integers.',
                    calc=dict(x=f'{n}/{d}', k=k),
                    steps=[S(f'{k} groups of {n} {ORD[d][1]}.', f'{n} × {k} = {n * k}'), S(f'The denominator stays {d}.', d), S(f'{pr} {n * k}/{d}', f'{n * k}/{d}')])
    if rng.random() < .55:
        for _ in range(2000):
            d = rng.randint(3, 9); n = coprime_num(rng, d); k = rng.randint(2, 6)
            r = Fr(n * k, d)
            if r > 1 and r.denominator == d: break
        x = Fr(n, d)
    else:
        for _ in range(2000):
            d = rng.randint(2, 8); n = coprime_num(rng, d); k = rng.randint(2, 4); w = rng.randint(1, 3)
            x = w + Fr(n, d); r = x * k
            if r.denominator == d: break
    pr = f'{frs(x)} × {k} ='
    return item(sk, g, lv, pr, FRA(r), kind='fr', focus=False,
                mistakes=f'{frs(Fr(int(x) * k) + Fr(x.numerator % x.denominator, x.denominator))}: multiplied the whole only. Multiplied the denominator too. Left an improper fraction.',
                say_='Multiply the whole, then the fraction. Change an improper fraction to a mixed number.', stuck='Break apart the mixed number: wholes and part. Reteach: multiply fractions by integers.',
                calc=dict(x=str(x), k=k),
                steps=([S('Multiply the whole.', f'{int(x)} × {k} = {int(x) * k}')] if x > 1 else [])
                + [S('Multiply the fraction.', f'{frs(x - int(x))} × {k} = {(x - int(x)) * k}')] + [S(f'{pr} {frs(r)}', frs(r))])


def m_divfi(g, sup, rng, lv):
    sk = 'g5divfi'
    if not sup and rng.random() < .35:
        d = rng.randint(2, 9); k = rng.randint(2, 4)
        pr = f'1/{d} ÷ {k} ='
        return item(sk, g, lv, pr, FRA(Fr(1, d * k)), kind='fr', focus=False,
                    mistakes=f'{k}/{d}: multiplied. 1/{d}: did not divide.',
                    say_=f'1 {ORD[d][0]} will not share into {k}. Split every part into {k}.', stuck=f'Fold a {ORD[d][0]} strip into {k}. Reteach: divide a fraction by an integer.',
                    calc=dict(x=f'1/{d}', k=k),
                    steps=[S(f'Split every {ORD[d][0]} into {k}.', f'{d} × {k} = {d * k} parts'), S(f'{pr} 1/{d * k}', f'1/{d * k}')])
    for _ in range(3000):
        k = rng.randint(2, 3) if sup else rng.randint(2, 5)
        m = rng.randint(1, 3); d = rng.randint(m * k + 1, 10 if sup else 17)
        if gcd(m, d) == 1 and gcd(m * k, d) == 1: break
    n = m * k
    pr = f'{n}/{d} ÷ {k} ='
    return item(sk, g, lv, pr, FRA(Fr(m, d)), P.gbar(d, [m] * k) if sup else '', kind='fr', focus=sup,
                mistakes=f'{m}/{d // k if d % k == 0 else d * k}: divided the denominator too. {n * k}/{d}: multiplied.',
                say_=f'Share the {n} parts into {k} equal groups. The denominator stays {d}.', stuck='Shade the parts on a strip and ring equal groups. Reteach: divide a fraction by an integer.',
                calc=dict(x=f'{n}/{d}', k=k),
                steps=[S(f'Share {n} {ORD[d][1]} into {k} groups.', f'{n} ÷ {k} = {m}'), S(f'The denominator stays {d}.'), S(f'{pr} {m}/{d}', f'{m}/{d}')])


def m_divany(g, sup, rng, lv):
    sk = 'g5divany'
    for _ in range(3000):
        d = rng.randint(2, 5) if sup else rng.randint(2, 9); k = rng.randint(2, 3) if sup else rng.randint(2, 5)
        n = rng.randint(1, d - 1)
        if gcd(n, d) == 1 and gcd(n, k) == 1 and (n % k or n == 1) and d * k <= (15 if sup else 45): break
    pr = f'{n}/{d} ÷ {k} ='
    return item(sk, g, lv, pr, FRA(Fr(n, d * k)), P.split_bar(d, n, k) if sup else '', kind='fr', focus=sup,
                mistakes=f'{n * k}/{d}: multiplied. {n}/{d}: did not divide. {n}/{d + k}: added.',
                say_=f'Split every {ORD[d][0]} into {k}. The parts are {ORD.get(d * k, ("", f"1/{d * k}s"))[1]}.', stuck=f'Fold a strip in {ORD[d][1]}, then fold each part into {k}. Reteach: divide any fraction by an integer.',
                calc=dict(x=f'{n}/{d}', k=k),
                steps=[S(f'Split every part into {k}.', f'{d} × {k} = {d * k}'), S(f'{n} of the new parts is one share.', f'{n}/{d * k}'), S(f'{pr} {n}/{d * k}', f'{n}/{d * k}')])


THINGS = ['tile', 'mat', 'card', 'rug', 'garden']


def m_area(g, sup, rng, lv):
    sk = 'g5area'
    for _ in range(3000):
        if sup:
            L = Fr(coprime_num(rng, (a := rng.randint(2, 5))), a); W = Fr(coprime_num(rng, (b := rng.randint(2, 4))), b)
        else:
            L = Fr(coprime_num(rng, (a := rng.randint(2, 8))), a) + (1 if rng.random() < .3 else 0)
            W = Fr(coprime_num(rng, (b := rng.randint(2, 6))), b)
        r = L * W
        if r.denominator == L.denominator * W.denominator and r.denominator != 1: break
    if sup:
        return item(sk, g, lv, 'Shaded area =', FRA(r), P.area_grid(L, W, unit=220), kind='fr', min_h=32,
                    read=f'The big square is 1 unit by 1 unit. The shaded part is {say(frs(L))} by {say(frs(W))}. Find the shaded area.',
                    mistakes=f'{L.numerator + W.numerator}/{L.denominator + W.denominator}: added. {L.numerator * W.numerator}/{L.denominator + W.denominator}: added the denominators.',
                    say_='Area = length × width. Count the shaded parts out of all the parts.', stuck='Count the small parts in the whole square, then the shaded ones. Reteach: area with fraction sides.',
                    calc=dict(l=str(L), w=str(W)),
                    steps=[S('Area = length × width.', f'{frs(L)} × {frs(W)}'), S('Count: shaded parts over all the parts.', f'{L.numerator * W.numerator}/{L.denominator * W.denominator}'), S(f'The area is {frs(r)} square units.', frs(r))])
    th = rng.choice(THINGS)
    pr = f'A {th} is {frs(L)} m long and {frs(W)} m wide. Find its area in m².'
    return item(sk, g, lv, pr, FRA(r), kind='fr', focus=False,
                mistakes=f'{frs(L + W)}: added the sides. {frs(2 * (L + W))}: found the perimeter.',
                say_='Area = length × width. Multiply the fractions.', stuck='Draw the rectangle in a unit square grid. Reteach: area with fraction sides.',
                calc=dict(l=str(L), w=str(W)),
                steps=[S('Area = length × width.', f'{frs(L)} × {frs(W)}')] + ([S('Change the mixed number.', f'{frs(L)} = {L}')] if L > 1 else [])
                + [S('Multiply the numerators and the denominators.', str(r)), S(f'The area is {frs(r)} m².', frs(r))])


def m_mixedq(g, sup, rng, lv):
    sk = 'g5mixedq'
    if sup:
        mul = rng.random() < .5
        it = (m_mulfi if mul else m_divfi)(g, True, rng, lv)
        it['calc']['op'] = '×' if mul else '÷'
        return it
    form = rng.choice(['xplus', 'paren_x', 'paren_div', 'half'])
    for _ in range(4000):
        d = rng.randint(3, 9); a = coprime_num(rng, d); b = coprime_num(rng, d); k = rng.randint(2, 4)
        if form == 'xplus': expr = f'{a}/{d} + {a}/{d} × {k}'; r = Fr(a, d) + Fr(a, d) * k
        elif form == 'paren_x': expr = f'({a}/{d} + {b}/{d}) × {k}'; r = (Fr(a, d) + Fr(b, d)) * k
        elif form == 'paren_div': expr = f'({a}/{d} + {b}/{d}) ÷ {k}'; r = (Fr(a, d) + Fr(b, d)) / k
        else:
            w = rng.randint(1, 4); x = w + Fr(a, d); expr = f'1/2 × {frs(x)}'; r = x / 2
        if r.denominator != 1 and r.denominator == (d * (k if form == 'paren_div' else 2 if form == 'half' else 1)) // gcd(1, 1) and r < 10: break
    note = {'xplus': 'Do × before +.', 'paren_x': 'Parentheses first.', 'paren_div': 'Parentheses first.', 'half': 'Half of the mixed number.'}[form]
    return item(sk, g, lv, f'{expr} =', FRA(r), kind='fr', focus=False,
                mistakes=('Added first, then multiplied: × comes before +. ' if form == 'xplus' else 'Did not work out the parentheses first. ' if form != 'half' else 'Halved the whole only. ')
                + 'Left an improper fraction.',
                say_=note + ' Write the answer as a mixed number if it is more than 1.', stuck='Write each step on its own line. Reteach: mixed questions with fractions.',
                calc=dict(expr=expr),
                steps=[S(note, expr), S('Work it out.', str(r)), S(f'The answer is {frs(r)}.', frs(r))])


# ---------------------------------------------------------------- fractions of amounts
def m_fracamt(g, sup, rng, lv):
    sk = 'g5fracamt'
    if sup:
        d = rng.randint(3, 6); k = coprime_num(rng, d, 1 if d == 3 else 2); per = rng.randint(2, 9); N = d * per
        return item(sk, g, lv, f'Find {k}/{d} of {N}.', DGs(k * per), D.amount_bar(N, d, k), kind='fr',
                    mistakes=f'{per}: found 1 part only. {N // k if N % k == 0 else N - per}: divided by the numerator.',
                    say_=f'Divide by {d} to find 1 part. Then take {k} parts.', stuck=f'Write the value of 1 part in each box of the bar. Reteach: fraction of an amount.',
                    calc=dict(k=k, d=d, n=N),
                    steps=[S('Find 1 part: divide by the denominator.', f'{N} ÷ {d} = {per}'), S(f'Take {k} parts.', f'{per} × {k} = {k * per}'), S(f'{k}/{d} of {N} is {k * per}.', k * per)])
    d = rng.randint(3, 12); k = coprime_num(rng, d, 2 if d > 3 else 1); per = rng.randint(3, 40 if d <= 6 else 20); N = d * per
    unit = rng.choice(['', '', 'QR', 'g', 'm'])
    what = f'QR {N:,}' if unit == 'QR' else f'{N:,} {unit}'.strip()
    a = DGs(f'{k * per:,}', prefix='QR') if unit == 'QR' else DGs(f'{k * per:,}', unit=unit or None)
    return item(sk, g, lv, f'Find {k}/{d} of {what}.', a, kind='fr', focus=False,
                mistakes=f'{per}: found 1/{d} only. {N * k // d if False else N - k * per}: found the parts that are left.',
                say_='Divide by the denominator. Multiply by the numerator.', stuck='Draw a bar in ' + str(d) + ' equal parts with the whole above. Reteach: fraction of an amount.',
                calc=dict(k=k, d=d, n=N),
                steps=[S('Divide by the denominator.', f'{N:,} ÷ {d} = {per}'), S('Multiply by the numerator.', f'{per} × {k} = {k * per:,}'), S(f'{k}/{d} of {what} is {k * per:,}.', f'{k * per:,}')])


def m_findwhole(g, sup, rng, lv):
    sk = 'g5findwhole'
    if sup: d = rng.randint(3, 6); k = rng.randint(1, min(3, d - 1)); p = rng.randint(2, 10)
    else: d = rng.randint(3, 12); k = coprime_num(rng, d); p = rng.randint(2, 15 if d < 8 else 12)
    if gcd(k, d) != 1: k = 1
    v = k * p
    pr = f'{k}/{d} of a number is {v}. Find the number.'
    pic = P.bar_model(d, '?', None, k, brace=(k, str(v))) if sup else ''
    return item(sk, g, lv, pr, DGs(f'{d * p:,}'), pic, kind='fr', focus=sup,
                mistakes=f'{v * k // d if v * k % d == 0 else p}: found the fraction of {v}, not the whole. {p}: found 1 part only.',
                say_=f'{v} is {k} parts. Find 1 part, then all {d} parts.', stuck='Draw a bar: write the known value under its parts. Reteach: find the whole.',
                calc=dict(k=k, d=d, v=v),
                steps=[S(f'{k} parts = {v}.', v), S('Find 1 part.', f'{v} ÷ {k} = {p}'), S(f'The whole is {d} parts.', f'{p} × {d} = {d * p}'), S(f'The number is {d * p:,}.', f'{d * p:,}')])


def m_fracdiv(g, sup, rng, lv):
    sk = 'g5fracdiv'
    if sup:
        while True:
            k = rng.randint(2, 5); m = rng.randint(1, min(4, k - 1))
            if gcd(m, k) == 1: break
        pr = f'{k} children share {m} pizza{"s" if m > 1 else ""}. How much does each get?'
        return item(sk, g, lv, pr, FRA(Fr(m, k)), P.pies(m, k), kind='fr',
                    mistakes=f'{k}/{m}: wrote it upside down. 1/{k}: one slice from one pizza only.',
                    say_=f'Each child gets 1 slice of each pizza: {m} slices of 1/{k}.', stuck='Cut paper circles and share them out. Reteach: fractions as division.',
                    calc=dict(n=m, d=k, mode='share'),
                    steps=[S(f'Cut each pizza into {k}.', f'1/{k}'), S(f'Each child gets 1 slice of each pizza: {m} slices.', m), S(f'{m} ÷ {k} = {m}/{k}', f'{m}/{k}')])
    if rng.random() < .55:
        while True:
            d = rng.choice([2, 4, 5, 8, 20, 25]); n = rng.randint(1, 2 * d)
            if n % d and gcd(n, d) == 1: break
        v = Fr(n, d)
        return item(sk, g, lv, f'Write {n} ÷ {d} as a decimal.', DGs(ds(v)), kind='fr', focus=False,
                    mistakes=f'{d} ÷ {n}: divided the other way. 0.{n}: wrote the numerator after the point.',
                    say_=f'{n} ÷ {d} = {n}/{d}. Use short division: exchange ones for tenths.', stuck=f'Make the denominator 10, 100 or 1,000 first. Reteach: fractions as division.',
                    calc=dict(n=n, d=d, mode='dec'),
                    steps=[S(f'{n} ÷ {d} is the fraction {n}/{d}.', f'{n}/{d}'), S('Divide: exchange ones for tenths, tenths for hundredths.'), S(f'{n} ÷ {d} = {ds(v)}', ds(v))])
    while True:
        k = rng.randint(2, 6); n = rng.randint(k + 1, 4 * k)
        if n % k and gcd(n % k, k) == 1: break
    th = rng.choice(['dates', 'cakes', 'pizzas'])
    pr = f'{k} children share {n} {th} equally. How many {th} does each get?'
    return item(sk, g, lv, pr, FRA(Fr(n, k)), kind='fr', focus=False,
                mistakes=f'{n // k}: left out the part left over. {k}/{n}: divided the other way.',
                say_=f'{n} ÷ {k} = {n}/{k}. Write it as a mixed number.', stuck='Share real objects: whole ones first, then cut what is left. Reteach: fractions as division.',
                calc=dict(n=n, d=k, mode='share'),
                steps=[S(f'{n} ÷ {k} = {n}/{k}.', f'{n}/{k}'), S('Change to a mixed number.', frs(Fr(n, k))), S(f'Each child gets {frs(Fr(n, k))}.', frs(Fr(n, k)))])


# ---------------------------------------------------------------- decimals, fractions and percents
def _shaded(pic): return len(re.findall(r'data-p="s"', pic))


def m_fdec(g, sup, rng, lv):
    sk = 'g5fdec'
    if sup:
        if rng.random() < .6:
            k = rng.choice([x for x in range(3, 98) if x % 10]); pic = P.hundred(k); v = ds(Dm(k).scaleb(-2))
            word = 'hundredth'
        else:
            k = rng.randint(1, 9); pic = P.pct_bar(10, k, labels=False); v = ds(Dm(k).scaleb(-1)); word = 'tenth'
        return item(sk, g, lv, 'Write the shaded part as a decimal.', DGs(v), pic, kind='dec', min_h=32 if word == 'hundredth' else None,
                    mistakes=f'{k}: left out the point. {ds(Dm(k).scaleb(-1 if word == "hundredth" else -2))}: the wrong place.',
                    say_=f'Each small part is 1 {word}. Count the shaded parts.', stuck='Count the shaded tens first, then the ones. Reteach: decimal and fraction equivalents.',
                    calc=dict(mode='pic', parts=100 if word == 'hundredth' else 10),
                    steps=[S(f'Each part is 1 {word}.'), S('Count the shaded parts.', k), S(f'{k} {word}s = {v}', v)])
    if rng.random() < .55:
        while True:
            d = rng.choice([2, 4, 5, 20, 25, 50, 8]); n = coprime_num(rng, d)
            if d > 2 or n == 1: break
        v = Fr(n, d); m = (1000 if d == 8 else 100) // d
        return item(sk, g, lv, f'Write {n}/{d} as a decimal.', DGs(ds(v)), kind='dec', focus=False,
                    mistakes=f'0.{n}: wrote the numerator after the point. {n}.{d}: wrote the fraction with a point.',
                    say_=f'Make the denominator {1000 if d == 8 else 100}: multiply the top and bottom by {m}.', stuck='Use a hundred square: shade the fraction and count. Reteach: decimal and fraction equivalents.',
                    calc=dict(mode='f2d', n=n, d=d),
                    steps=[S(f'Multiply the top and bottom by {m}.', f'{n}/{d} = {n * m}/{d * m}'), S(f'{d * m:,}ths to a decimal.', ds(v))])
    k = rng.choice([1, 2, 2, 3])
    n = rng.choice([x for x in range(1, 10 ** k) if gcd(x, 10) == 1 and (k == 1 or x >= 10 ** (k - 2))])
    x = ds(Dm(n).scaleb(-k))
    return item(sk, g, lv, f'Write {x} as a fraction.', {'type': 'fraction', 'value': f'{n}/{10 ** k}'}, kind='dec', focus=False,
                mistakes=f'{n}/{10 ** (k + 1)} or {n}/{10 ** (k - 1) if k > 1 else 1}: the wrong place.',
                say_=f'The last digit is in the {UNITW[k][1]} place: the denominator is {10 ** k:,}.', stuck='Read the decimal in place value words. Reteach: decimal and fraction equivalents.',
                calc=dict(mode='d2f', x=x),
                steps=[S(f'Read it: {n} {UNITW[k][0] if n == 1 else UNITW[k][1]}.'), S(f'{x} = {n}/{10 ** k}', f'{n}/{10 ** k}')])


def m_fdp(g, sup, rng, lv):
    sk = 'g5fdp'
    if sup:
        if rng.random() < .5:
            k = rng.randint(1, 9)
            return item(sk, g, lv, 'Write the shaded part as a decimal.', DGs(ds(Dm(k).scaleb(-1))), P.pct_bar(10, k), kind='pct',
                        mistakes=f'{k * 10}: wrote the percent. 0.0{k}: the wrong place.',
                        say_=f'Each part is 10%, or 1 tenth. {k} parts are shaded.', stuck='Count the shaded tenths. Reteach: equivalent fractions, decimals and percents.',
                        calc=dict(mode='picdec', parts=10),
                        steps=[S(f'{k} parts of 10 are shaded.', f'{k * 10}%'), S(f'{k} tenths = {ds(Dm(k).scaleb(-1))}', ds(Dm(k).scaleb(-1)))])
        k = rng.choice([x for x in range(5, 96) if x % 10])
        return item(sk, g, lv, 'What percent is shaded?', DGs(str(k), unit='%'), P.hundred(k), kind='pct', min_h=32,
                    mistakes=f'{100 - k}: counted the parts that are not shaded.', say_='Count the shaded squares out of 100.', stuck='Count full rows of 10, then the rest. Reteach: equivalent fractions, decimals and percents.',
                    calc=dict(mode='picpct', parts=100),
                    steps=[S('Count the shaded squares.', k), S(f'{k} out of 100 = {k}%', k)])
    mode = rng.choice(['p2d', 'd2p', 'f2p'])
    if mode == 'p2d':
        p = rng.choice([rng.randint(1, 9), rng.randint(11, 99)])
        return item(sk, g, lv, f'Write {p}% as a decimal.', DGs(ds(Dm(p).scaleb(-2))), kind='pct', focus=False,
                    mistakes=f'{ds(Dm(p).scaleb(-1))}: {p}% is {p} hundredths, not tenths. {p}: did not change it.',
                    say_='Percent means out of 100: hundredths.', stuck='Shade the percent on a hundred square. Reteach: equivalent fractions, decimals and percents.',
                    calc=dict(mode='p2d', p=p),
                    steps=[S(f'{p}% = {p}/100.', f'{p}/100'), S(f'{p} hundredths = {ds(Dm(p).scaleb(-2))}', ds(Dm(p).scaleb(-2)))])
    if mode == 'd2p':
        x = rng.choice([Dm(rng.randint(1, 9)).scaleb(-1), Dm(rng.choice([z for z in range(1, 100) if z % 10])).scaleb(-2)])
        p = int(x * 100)
        return item(sk, g, lv, f'Write {ds(x)} as a percent.', DGs(str(p), unit='%'), kind='pct', focus=False,
                    mistakes=f'{ds(x).replace("0.", "")}%: {ds(x)} is {p} hundredths.' if p % 10 == 0 else f'{ds(x)}%: did not multiply by 100.',
                    say_='Write it as hundredths. Hundredths are percents.', stuck='Shade it on a hundred square. Reteach: equivalent fractions, decimals and percents.',
                    calc=dict(mode='d2p', x=ds(x)),
                    steps=[S(f'{ds(x)} = {p}/100.', f'{p}/100'), S(f'{p}/100 = {p}%', p)])
    d = rng.choice([2, 4, 5, 10, 20, 25, 50]); n = coprime_num(rng, d)
    p = 100 * n // d
    return item(sk, g, lv, f'Write {n}/{d} as a percent.', DGs(str(p), unit='%'), kind='pct', focus=False,
                mistakes=f'{n}%: wrote the numerator. {d}%: wrote the denominator.',
                say_=f'Make the denominator 100: multiply the top and bottom by {100 // d}.', stuck='Use a hundred square. Reteach: equivalent fractions, decimals and percents.',
                calc=dict(mode='f2p', n=n, d=d),
                steps=[S(f'× {100 // d} top and bottom.', f'{n}/{d} = {p}/100'), S(f'{p}/100 = {p}%', p)])


def m_fpct(g, sup, rng, lv):
    sk = 'g5fpct'
    d = rng.choice([2, 4, 5, 10]) if sup else rng.choice([4, 5, 10, 20, 25, 50])
    n = coprime_num(rng, d)
    p = 100 * n // d
    pic = P.pct_bar(d, n) if sup else ''
    return item(sk, g, lv, f'Change {n}/{d} to a percentage.', DGs(str(p), unit='%'), pic, kind='pct', focus=sup,
                mistakes=f'{n}%: wrote the numerator. {n * 10 if d != 10 else n}%: multiplied by 10, not by {100 // d}.',
                say_=f'Make the denominator 100: × {100 // d} top and bottom.', stuck='Shade a hundred square. Reteach: fractions to percentages.',
                calc=dict(n=n, d=d),
                steps=[S(f'Multiply the top and bottom by {100 // d}.', f'{n}/{d} = {p}/100'), S(f'{p} hundredths = {p}%', p)])


def _amt(v, kind):
    """v hundredths written as a fraction (n, d), a decimal or a percent."""
    if kind == 'f': f = Fr(v, 100); return (f.numerator, f.denominator)
    if kind == 'd': return ds(Dm(v).scaleb(-2))
    return f'{v}%'


def _amt_txt(a): return f'{a[0]}/{a[1]}' if isinstance(a, tuple) else a


def m_order(g, sup, rng, lv):
    sk = 'g5order'
    how = 'Write each amount as hundredths (a percent). Then compare.'
    stuck = 'Shade each amount on a hundred square. Reteach: order fractions, decimals and percents.'
    if sup:
        while True:
            a, b = rng.sample(range(1, 10), 2)
            ka, kb = rng.sample(['f', 'd', 'p'], 2)
            if ka == 'f' and Fr(a, 10).denominator == 10 and rng.random() < .5: continue
            break
        A, B = _amt(a * 10, ka), _amt(b * 10, kb)
        opts = [P.pct_option(a, A), P.pct_option(b, B)]
        return item(sk, g, lv, 'Circle the greater amount.', {'type': 'circle', 'options': opts, 'right': 0 if a > b else 1, 'stack': True}, kind='pct', focus=False,
                    mistakes='The other one: compared the digits, not the amounts.', say_='Compare the shaded parts. Each part is 10%.', stuck=stuck,
                    calc=dict(vals=[_amt_txt(A), _amt_txt(B)], want='max'),
                    steps=[S('Write both as percents.', f'{a * 10}% and {b * 10}%'), S(f'{max(a, b) * 10}% is greater. Circle it.')])
    if rng.random() < .5:
        while True:
            va = rng.choice([x for x in range(5, 100, 5)] + [rng.randint(1, 99)]); vb = va + rng.choice([-15, -10, -5, -2, 0, 2, 5, 10, 15, 30])
            ka, kb = rng.sample(['f', 'd', 'p'], 2)
            if not 1 <= vb <= 99: continue
            if 'f' in (ka, kb) and Fr(va if ka == 'f' else vb, 100).denominator == 100: continue
            break
        A, B = _amt_txt(_amt(va, ka)), _amt_txt(_amt(vb, kb))
        return item(sk, g, lv, 'Write <, > or =.', SIGN(cmp(va, vb), A, B), kind='pct', focus=False, read=f'{say(A)}, {say(B)}. Write less than, greater than or equals.',
                    mistakes='Compared the digits, not the amounts (0.4 is 40%, more than 14%).', say_=how, stuck=stuck,
                    calc=dict(a=A, b=B),
                    steps=[S('Write both as percents.', f'{va}% and {vb}%'), S(f'{A} {cmp(va, vb)} {B}', cmp(va, vb))])
    while True:
        base_ = rng.randint(15, 80)
        vs = [base_ + x for x in rng.sample([-12, -8, -5, -3, 0, 3, 5, 8, 12], 3)]
        kinds = ['f', 'd', 'p']; rng.shuffle(kinds)
        fi = kinds.index('f')
        if Fr(vs[fi], 100).denominator == 100 or len(set(vs)) < 3: continue
        break
    want = rng.choice(['max', 'min']); word = 'greatest' if want == 'max' else 'smallest'
    amts = [_amt(v, k) for v, k in zip(vs, kinds)]
    opts = [D.frac_html(*a) if isinstance(a, tuple) else a for a in amts]
    pick = vs.index(max(vs) if want == 'max' else min(vs))
    return item(sk, g, lv, f'Circle the {word} amount.', {'type': 'circle', 'options': opts, 'right': pick}, kind='pct', focus=False,
                mistakes='Compared the digits, not the amounts.', say_=how, stuck=stuck,
                calc=dict(vals=[_amt_txt(a) for a in amts], want=want),
                steps=[S('Write each as a percent.', ', '.join(f'{v}%' for v in vs)), S(f'The {word} is {_amt_txt(amts[pick])}. Circle it.', _amt_txt(amts[pick]))])


def m_pct1(g, sup, rng, lv):
    sk = 'g5pct1'
    if sup:
        p = rng.choice([50, 25, 10]); d = 100 // p; N = d * rng.randint(2, 20 if d < 10 else 9)
        return item(sk, g, lv, f'Find {p}% of {N}.', DGs(str(N // d)), D.amount_bar(N, d, 1), kind='pct',
                    mistakes=f'{N // p if N % p == 0 else N * 2}: divided by {p}. {N - N // d}: found the rest.',
                    say_=f'{p}% = 1/{d}. Divide by {d}.', stuck=f'Split the bar into {d} equal parts. Reteach: percent of an amount.',
                    calc=dict(p=p, n=N),
                    steps=[S(f'{p}% is 1/{d}.', f'1/{d}'), S(f'Divide by {d}.', f'{N} ÷ {d} = {N // d}'), S(f'{p}% of {N} is {N // d}.', N // d)])
    p = rng.choice([50, 25, 10, 1, 20])
    step = {50: 2, 25: 4, 10: 10, 1: 100, 20: 10}[p]
    N = step * rng.randint(12 if p != 1 else 2, {50: 1000, 25: 500, 10: 500, 1: 90, 20: 100}[p])
    money = rng.random() < .3
    v = N * p // 100
    what = f'QR {N:,}' if money else f'{N:,}'
    return item(sk, g, lv, f'Find {p}% of {what}.', DGs(f'{v:,}', prefix='QR' if money else None), kind='pct', focus=False,
                mistakes=f'Divided by {p}, not by {100 // p}.' if p != 20 else 'Divided by 20: 20% is 2 groups of 10%.',
                say_={50: 'Halve it.', 25: 'Halve it, then halve again.', 10: 'Divide by 10.', 1: 'Divide by 100.', 20: 'Find 10%, then double it.'}[p],
                stuck='Use a bar model of 100% split into equal parts. Reteach: percent of an amount.',
                calc=dict(p=p, n=N),
                steps=[S({50: '50% = 1/2: divide by 2.', 25: '25% = 1/4: divide by 4.', 10: '10% = 1/10: divide by 10.', 1: '1% = 1/100: divide by 100.', 20: '10% then × 2.'}[p]),
                       S(f'{p}% of {N:,} = {v:,}', f'{v:,}')])


def m_pctm(g, sup, rng, lv):
    sk = 'g5pctm'
    if sup:
        p = rng.choice([20, 30, 40, 60, 70]); N = 10 * rng.randint(5, 50)
        v = N * p // 100
        return item(sk, g, lv, f'Find {p}% of {N}.', DGs(f'{v:,}'), D.amount_bar(N, 10, p // 10), kind='pct',
                    mistakes=f'{N // 10}: found 10% only. {N - v}: found the rest.',
                    say_=f'Find 10%: {N} ÷ 10 = {N // 10}. Then {p // 10} lots.', stuck='Write 10% in each part of the bar. Reteach: percent of an amount (multi-step).',
                    calc=dict(p=p, n=N),
                    steps=[S('Find 10%.', f'{N} ÷ 10 = {N // 10}'), S(f'{p}% is {p // 10} groups of 10%.', f'{N // 10} × {p // 10} = {v}'), S(f'{p}% of {N} is {v}.', v)])
    while True:
        p = rng.choice([5, 15, 30, 40, 60, 70, 75, 90, 99, 45, 35])
        N = rng.choice([20 * rng.randint(3, 50), 100 * rng.randint(2, 90)])
        if (p * N) % 100 == 0: break
    v = p * N // 100
    how = {5: 'Find 10%, then halve it.', 15: '10% + 5%.', 30: '3 groups of 10%.', 40: '4 groups of 10%.', 60: '6 groups of 10%.', 70: '7 groups of 10%.',
           75: '50% + 25%.', 90: '100% − 10%.', 99: '100% − 1%.', 45: '50% − 5%.', 35: '25% + 10%.'}[p]
    return item(sk, g, lv, f'Find {p}% of {N:,}.', DGs(f'{v:,}'), kind='pct', focus=False,
                mistakes=f'{N // 10:,}: found 10% only. Divided by {p}.',
                say_=f'Build {p}% from percents you know: {how}', stuck='Make a table: 100%, 50%, 10%, 5%, 1%. Reteach: percent of an amount (multi-step).',
                calc=dict(p=p, n=N),
                steps=[S(f'{p}% = {how}'), S('Find each part and combine.', f'{v:,}'), S(f'{p}% of {N:,} is {v:,}.', f'{v:,}')])


def m_pctmiss(g, sup, rng, lv):
    sk = 'g5pctmiss'
    if sup:
        p = rng.choice([50, 25, 20, 10]); d = 100 // p; v = rng.randint(3, 20)
        pic = P.bar_model(d, '?', [f'{p}%'] * d if d <= 5 else None, 1, brace=(1, str(v)))
        return item(sk, g, lv, f'{p}% of a number is {v}. Find the number.', DGs(str(v * d)), pic, kind='pct',
                    mistakes=f'{v // d if v % d == 0 else v}: divided, not multiplied. {v}: wrote the part.',
                    say_=f'{v} is 1 part. 100% is {d} parts.', stuck='Fill every part of the bar with the same number, then add. Reteach: percentages, missing values.',
                    calc=dict(p=p, v=v),
                    steps=[S(f'{p}% = {v}: 1 part.', v), S(f'100% is {d} parts.', f'{v} × {d} = {v * d}'), S(f'The number is {v * d}.', v * d)])
    while True:
        p = rng.choice([50, 25, 10, 20, 30, 40, 60, 75, 12, 15, 5])
        W = rng.choice([10 * rng.randint(2, 200), 4 * rng.randint(5, 100), 100 * rng.randint(1, 20)])
        if (p * W) % 100 == 0 and W <= 2000 and p * W // 100 >= 2: break
    v = p * W // 100
    return item(sk, g, lv, f'{p}% of a number is {v:,}. Find the number.', DGs(f'{W:,}'), kind='pct', focus=False,
                mistakes=f'{v * p // 100 if v * p % 100 == 0 else "A small number"}: found {p}% of {v}, not the whole. Divided by {p}.',
                say_=f'Find 1% or 10% first, then 100%.', stuck='Draw a bar for 100% and mark the part you know. Reteach: percentages, missing values.',
                calc=dict(p=p, v=v),
                steps=[S(f'{p}% = {v:,}.', v), S(f'Find {"10%" if p % 10 == 0 else "1%" if p not in (25, 75, 50, 5) else "25%" if p in (25, 75) else "50%" if p == 50 else "5%"}.'),
                       S(f'100% = {W:,}.', f'{W:,}')])


def m_pctund(g, sup, rng, lv):
    sk = 'g5pctund'
    if sup:
        if rng.random() < .6:
            k = rng.choice([x for x in range(5, 96)])
            return item(sk, g, lv, 'What percent is shaded?', DGs(str(k), unit='%'), P.hundred(k), kind='pct', min_h=32,
                        mistakes=f'{100 - k}%: counted the white squares. {k / 100}: wrote a decimal.', say_='There are 100 squares. Count the shaded ones.',
                        stuck='Count the full rows of 10, then the rest. Reteach: understand percentages.',
                        calc=dict(mode='pic', not_=False, parts=100),
                        steps=[S('There are 100 squares.', 100), S('Count the shaded squares.', k), S(f'{k} out of 100 is {k}%.', k)])
        d = rng.choice([4, 5, 10]); k = rng.randint(1, d - 1)
        return item(sk, g, lv, 'What percent is shaded?', DGs(str(k * 100 // d), unit='%'), P.pct_bar(d, k), kind='pct',
                    mistakes=f'{k}%: counted the parts, not the percent.', say_=f'Each part is {100 // d}%. Count in {100 // d}s.', stuck='Count on in the percent of 1 part. Reteach: understand percentages.',
                    calc=dict(mode='pic', not_=False, parts=d),
                    steps=[S(f'Each part is {100 // d}%.', f'{100 // d}%'), S(f'{k} parts are shaded.', k), S(f'{k} × {100 // d}% = {k * 100 // d}%', k * 100 // d)])
    mode = rng.choice(['not', 'bar', 'word'])
    if mode == 'not':
        k = rng.randint(11, 89)
        return item(sk, g, lv, 'What percent is not shaded?', DGs(str(100 - k), unit='%'), P.hundred(k), kind='pct', min_h=32,
                    mistakes=f'{k}%: found the shaded part.', say_='The whole is 100%. Take away the shaded part.', stuck='Count the white squares. Reteach: understand percentages.',
                    calc=dict(mode='pic', not_=True, parts=100),
                    steps=[S('Count the shaded squares.', f'{k}%'), S('100% − shaded.', f'100 − {k} = {100 - k}'), S(f'{100 - k}% is not shaded.', 100 - k)])
    if mode == 'bar':
        d = rng.choice([4, 5, 10, 20]); k = rng.randint(1, d - 1)
        return item(sk, g, lv, 'The bar is 100%. What percent is shaded?', DGs(str(k * 100 // d), unit='%'), P.pct_bar(d, k, labels=False), kind='pct',
                    mistakes=f'{k}%: counted the parts. {100 // d}%: found 1 part only.', say_=f'100% ÷ {d} parts = {100 // d}% each.', stuck='Write the percent in each part. Reteach: understand percentages.',
                    calc=dict(mode='pic', not_=False, parts=d),
                    steps=[S(f'Each part is 100% ÷ {d} = {100 // d}%.', f'{100 // d}%'), S(f'{k} parts are shaded.', f'{k} × {100 // d} = {k * 100 // d}'), S(f'{k * 100 // d}% is shaded.', k * 100 // d)])
    a = rng.randint(15, 55); b = rng.randint(10, 85 - a)
    return item(sk, g, lv, f'{a}% walk to school. {b}% come by bus. The rest come by car. What percent come by car?', DGs(str(100 - a - b), unit='%'), kind='pct', focus=False,
                mistakes=f'{a + b}%: added, but did not take away from 100%.', say_='The whole class is 100%.', stuck='Draw a bar of 100% and split it. Reteach: understand percentages.',
                calc=dict(mode='word', a=a, b=b),
                steps=[S('Add the parts you know.', f'{a}% + {b}% = {a + b}%'), S('Take it from 100%.', f'100 − {a + b} = {100 - a - b}'), S(f'{100 - a - b}% come by car.', 100 - a - b)])


def m_divwu(g, sup, rng, lv):
    sk = 'g5divwu'
    if sup:
        while True:
            n = rng.randint(1, 3); d = rng.randint(2, 5)
            if n * d <= 15: break
        pr = f'{n} ÷ 1/{d} ='
        return item(sk, g, lv, f'Count the hops. {pr}', DGs(str(n * d)), P.hops(n, d, 1), kind='fr',
                    mistakes=f'{d}: counted the hops to 1 only. 1/{n * d} or {n}/{d}: multiplied.',
                    say_=f'How many {ORD[d][1]} are in {n}? Count the hops of 1/{d}.', stuck='Point to each hop and count. Reteach: divide a whole number by a unit fraction.',
                    calc=dict(n=n, d=d),
                    steps=[S(f'Each hop is 1/{d}.'), S(f'There are {d} hops in 1 whole, {n} wholes.', f'{n} × {d}'), S(f'{pr} {n * d}', n * d)])
    n = rng.randint(2, 9); d = rng.randint(2, 8)
    if rng.random() < .5:
        pr = f'{n} ÷ 1/{d} ='
    else:
        pr = rng.choice([f'A ribbon is {n} m long. Each piece is 1/{d} m. How many pieces?', f'There are {n} L of juice. Each cup holds 1/{d} L. How many cups?'])
    return item(sk, g, lv, pr, DGs(str(n * d)), kind='fr', focus=False,
                mistakes=f'{n}/{d}: multiplied by 1/{d}. {d}: found the {ORD[d][1]} in 1 only.',
                say_=f'How many {ORD[d][1]} in 1? {d}. In {n}? {n} × {d}.', stuck='Draw a number line and hop in unit fractions. Reteach: divide a whole number by a unit fraction.',
                calc=dict(n=n, d=d),
                steps=[S(f'There are {d} {ORD[d][1]} in 1.', d), S(f'In {n} there are {n} × {d}.', f'{n} × {d} = {n * d}'), S(f'The answer is {n * d}.', n * d)])


MAKERS = {
    'g5pvdec': m_pvdec, 'g5pv1': m_pv1, 'g5words': m_words, 'g5cmpdig': m_cmpdig, 'g5round': m_round, 'g5adddec': m_adddec,
    'g5pow10': m_pow10, 'g5divdec': m_divdec, 'g5decdivint': m_decdivint, 'g5decmuldec': m_decmuldec, 'g5decmulint': m_decmulint,
    'g5decctx': m_decctx, 'g5addsimple': m_addsimple, 'g5cmpden': m_cmpden, 'g5cmpnum': m_cmpnum, 'g5simplify': m_simplify,
    'g5eqline': m_eqline, 'g5addany': m_addany, 'g5addmixed': m_addmixed, 'g5submixed': m_submixed, 'g5multistep': m_multistep,
    'g5scale': m_scale, 'g5mulff': m_mulff, 'g5mulfi': m_mulfi, 'g5divfi': m_divfi, 'g5divany': m_divany, 'g5area': m_area,
    'g5mixedq': m_mixedq, 'g5fracamt': m_fracamt, 'g5findwhole': m_findwhole, 'g5fracdiv': m_fracdiv, 'g5fdec': m_fdec,
    'g5fdp': m_fdp, 'g5fpct': m_fpct, 'g5order': m_order, 'g5pct1': m_pct1, 'g5pctm': m_pctm, 'g5pctmiss': m_pctmiss,
    'g5pctund': m_pctund, 'g5divwu': m_divwu,
}


def make(skill, grade, level, rng, title=''):
    if skill not in MAKERS: raise NotImplementedError(skill)
    it = MAKERS[skill](grade, level == 'Support', rng, level)
    it['skill'] = skill
    return it


# ---------------------------------------------------------------- solve: work every answer out again
def _q(s):
    """A number as printed (1,234.5, 3/4, 2 1/3, 45%) -> Fraction."""
    s = str(s).replace(',', '').replace(' ', ' ').strip()
    if s.endswith('%'): return Fr(s[:-1].strip()) / 100
    if ' ' in s and '/' in s:
        w, f = s.split(' '); return int(w) + Fr(f)
    return Fr(s)


def _dec_str(f):
    """A Fraction with a terminating decimal -> its printed decimal (no trailing zeros, commas)."""
    f = Fr(f)
    k = 0
    while (f * 10 ** k).denominator != 1:
        k += 1; assert k <= 8, 'not a terminating decimal'
    n = f * 10 ** k
    s = str(abs(n.numerator)).rjust(k + 1, '0')
    ip, fp = s[:len(s) - k] if k else s, s[len(s) - k:] if k else ''
    fp = fp.rstrip('0')
    return f'{int(ip):,}' + ('.' + fp if fp else '')


def _mixed(f):
    f = Fr(f)
    w, r = divmod(f.numerator, f.denominator)
    assert r, 'whole'
    return f'{w} {r}/{f.denominator}' if w else f'{r}/{f.denominator}'


def _place(num, e):
    """The digit of the printed number num at place 10^e."""
    ip, fp = (num.replace(',', '').split('.') + [''])[:2]
    if e >= 0: return int(ip[-(e + 1)]) if e < len(ip) else 0
    return int(fp[-e - 1]) if -e <= len(fp) else 0


WN = {w: i for i, w in enumerate('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split())}
WT = {w: 10 * i for i, w in enumerate('zero ten twenty thirty forty fifty sixty seventy eighty ninety'.split()) if i >= 2}
WU = {'tenth': 1, 'tenths': 1, 'hundredth': 2, 'hundredths': 2, 'thousandth': 3, 'thousandths': 3}


def _wint(ws):
    total, cur = 0, 0
    for w in ws:
        if w in WN: cur += WN[w]
        elif w in WT: cur += WT[w]
        elif w == 'hundred': cur *= 100
        elif w == 'thousand': total += cur * 1000; cur = 0
        else: raise ValueError(w)
    return total + cur


def _parse_words(s):
    ws = s.replace('-', ' ').split()
    if 'and' in ws:
        i = ws.index('and'); whole, rest = _wint(ws[:i]), ws[i + 1:]
    else: whole, rest = 0, ws
    k = WU[rest[-1]]
    return whole + Fr(_wint(rest[:-1]), 10 ** k)


def _eval(expr):
    """Work out an expression of fractions, mixed numbers and whole numbers with + − × ÷ and parentheses."""
    toks = re.findall(r'\d+ \d+/\d+|\d+/\d+|\d+|[()+−×÷]', expr)
    pos = [0]
    def atom():
        t = toks[pos[0]]; pos[0] += 1
        if t == '(':
            v = add(); assert toks[pos[0]] == ')'; pos[0] += 1; return v
        return _q(t)
    def mul():
        v = atom()
        while pos[0] < len(toks) and toks[pos[0]] in '×÷':
            o = toks[pos[0]]; pos[0] += 1; w = atom()
            v = v * w if o == '×' else v / w
        return v
    def add():
        v = mul()
        while pos[0] < len(toks) and toks[pos[0]] in '+−':
            o = toks[pos[0]]; pos[0] += 1; w = mul()
            v = v + w if o == '+' else v - w
        return v
    v = add(); assert pos[0] == len(toks)
    return v


def _counters(pic):
    out = {}
    for gi, e in re.findall(r'data-ctr="(\d+):(-?\d+)"', pic):
        out.setdefault(int(gi), Fr(0)); out[int(gi)] += Fr(10) ** int(e)
    return out


def _bar_value(o):
    ps = base._parts(o)
    return Fr(round(sum(w for s, w in ps if s) / sum(w for _, w in ps) * 1000), 1000)


def solve(it):
    c, sk, pic, a = it['calc'], it['skill'], it.get('picture', ''), it['answer']
    if sk in ('g5pvdec', 'g5pv1'):
        if c['mode'] == 'compose':
            v = sum(Fr(n) * Fr(10) ** e for e, n in c['parts'])
            if pic:
                shown = {int(e): int(d) for e, d in re.findall(r'data-pv="(-?\d+):(\d)"', pic)}
                assert sum(Fr(d) * Fr(10) ** e for e, d in shown.items()) == v
            return _dec_str(v)
        if c['mode'] == 'value':
            d = _place(c['n'], c['e']); assert d == c['d']
            return _dec_str(Fr(d) * Fr(10) ** c['e'])
        return _dec_str(_q(c['n']) - _q(c['a']) - _q(c['c']))
    if sk == 'g5words':
        if c['mode'] == 'words': return _dec_str(_parse_words(c['phrase']))
        if c['mode'] == 'exp': return _dec_str(sum(_q(t) for t in c['terms']))
        good = [i for i, o in enumerate(a['options']) if _parse_words(o) == _q(c['x'])]
        assert len(good) == 1; return good[0]
    if sk == 'g5cmpdig':
        if c['mode'] == 'times': return _dec_str(10 * _q(c['x']))
        if c['mode'] == 'tenth': return _dec_str(_q(c['x']) / 10)
        t = c['t']
        def where(num):
            ip, fp = (num.split('.') + [''])[:2]
            es = [len(ip) - 1 - i for i, ch in enumerate(ip) if ch == str(t)] + [-(j + 1) for j, ch in enumerate(fp) if ch == str(t)]
            assert len(es) == 1; return es[0]
        want = Fr(10) ** where(c['n']) * (10 if c['times'] else Fr(1, 10))
        good = [i for i, o in enumerate(a['options']) if Fr(10) ** where(o) == want]
        assert len(good) == 1; return good[0]
    if sk == 'g5round':
        x, to = _q(c['x']), c['to']
        u = Fr(1, 10 ** to)
        n = x / u
        r = (n.numerator * 2 + n.denominator) // (2 * n.denominator) * u        # half up
        s = _dec_str(r) if r.denominator != 1 or to == 0 else f'{int(r):,}'
        if to and '.' not in s: s += '.'
        if to: s = s + '0' * (to - len(s.split('.')[1]))
        return s
    if sk == 'g5adddec':
        return _dec_str(_q(c['a']) + _q(c['b']) if c['op'] == '+' else _q(c['a']) - _q(c['b']))
    if sk == 'g5pow10':
        if c['mode'] == 'pow':
            v = 1
            for _ in range(c['e']): v *= 10
            good = [i for i, o in enumerate(a['options']) if _q(o) == v]; assert len(good) == 1; return good[0]
        p = Fr(10) ** c['e']
        return _dec_str(_q(c['x']) * p if c['op'] == '×' else _q(c['x']) / p)
    if sk == 'g5divdec':
        q = _q(c['a']) / _q(c['b']); assert q.denominator == 1
        if pic: assert len(re.findall(r'data-hop=', pic)) == q
        return _dec_str(q)
    if sk in ('g5decdivint', 'g5decmulint'):
        if pic:
            groups = _counters(pic); assert len(set(groups.values())) == 1 and len(groups) == c['k']
            assert (groups[0] * c['k'] if sk == 'g5decdivint' else groups[0]) == (_q(c['a']))
        return _dec_str(_q(c['a']) / c['k'] if sk == 'g5decdivint' else _q(c['a']) * c['k'])
    if sk == 'g5decmuldec':
        v = _q(c['a']) * _q(c['b'])
        if pic: assert Fr(_shaded(pic), 100) == v
        return _dec_str(v)
    if sk == 'g5decctx':
        v = _q(c['a']) * c['k'] if c['op'] == '×' else _q(c['a']) / c['k']
        return f'{float(v):,.2f}' if c['money'] else _dec_str(v)
    if sk in ('g5addsimple', 'g5addany', 'g5addmixed', 'g5submixed'):
        v = _q(c['x']) + _q(c['y']) if c['op'] == '+' else _q(c['x']) - _q(c['y'])
        if pic and sk == 'g5addmixed':
            fr_ = [Fr(*map(int, x.split('/'))) for x in re.findall(r'data-frac="(\d+/\d+)"', pic)]
            assert len(re.findall(r'data-whole=', pic)) + sum(fr_) == v
        return _mixed(v)
    if sk == 'g5multistep':
        v = _eval(c['expr'])
        if pic:
            ps = base._parts(pic); x = len(re.findall(r'data-x="1"', pic))
            assert Fr(sum(s for s, _ in ps) - x, len(ps)) == v
        return _mixed(v)
    if sk in ('g5cmpden', 'g5cmpnum', 'g5order'):
        if a['type'] == 'sign':
            l, r = (_q(c['x']), _q(c['y'])) if 'x' in c else (_q(c['a']), _q(c['b']))
            return cmp(l, r)
        vals = [_q(v) for v in c['vals']]
        if all(str(o).lstrip().startswith('<svg') for o in a['options']):
            bv = [_bar_value(o) for o in a['options']]
            assert all(abs(float(b - v)) < .002 for b, v in zip(bv, vals))
        else:
            shown = []
            for o in a['options']:
                m = re.search(r'data-fr="(\d+/\d+)"', o)
                shown.append(_q(m.group(1)) if m else _q(o))
            assert shown == vals
        assert len(set(vals)) == len(vals)
        return vals.index(max(vals) if c['want'] == 'max' else min(vals))
    if sk == 'g5simplify':
        return _mixed(c['w'] + Fr(c['n'], c['d']))
    if sk == 'g5eqline':
        if c['mode'] == 'two':
            bot = base._ticks(pic, 1)
            gx = float(re.search(r'data-guide="([\d.]+)"', pic).group(1))
            m = base._index(bot, gx)
            assert Fr(c['k'], c['a']) == Fr(m, len(bot) - 1)
            return f'{m}/{len(bot) - 1}'
        xs = base._ticks(pic, 0)
        ax = float(re.search(r'data-arrow="([\d.]+)"', pic).group(1))
        wholes = len(re.findall(r'data-num', pic)) or 1
        labels = [int(x) for x in re.findall(r'>(\d+)</text>', pic)]
        span = max(labels) if labels else 1
        return _mixed(Fr(base._index(xs, ax), len(xs) - 1) * span)
    if sk == 'g5scale':
        f = Fr(c['n'], c['d'])
        if a['type'] == 'choice':
            want = 'greater' if f * c['N'] > c['N'] else 'less'
            return a['options'].index(want)
        return cmp(f * c['N'], c['N'])
    if sk == 'g5mulff':
        v = _q(c['x']) * _q(c['y'])
        if pic: assert Fr(_shaded(pic), len(re.findall(r'data-p="[su]"', pic))) == v
        return _mixed(v)
    if sk in ('g5mulfi', 'g5divfi', 'g5divany', 'g5mixedq') and 'k' in c:
        x = _q(c['x'])
        mul = c.get('op', '×' if sk == 'g5mulfi' else '÷') == '×'
        v = x * c['k'] if mul else x / c['k']
        if pic and 'data-grp' in pic:
            grp = len(set(re.findall(r'data-grp="(\d+)"', pic)))
            assert grp == c['k'] and Fr(_shaded(pic), len(base._parts(pic))) == (x * c['k'] if mul else x)
        if pic and 'data-sub' in pic:
            assert Fr(len(re.findall(r'data-share', pic)), len(re.findall(r'data-sub', pic))) == v
        return _mixed(v)
    if sk == 'g5mixedq':
        return _mixed(_eval(c['expr']))
    if sk == 'g5area':
        v = _q(c['l']) * _q(c['w'])
        if pic:
            units = len(re.findall(r'data-unit=', pic))
            cells = len(re.findall(r'data-p="[su]"', pic))
            assert Fr(_shaded(pic), cells // units) == v
        return _mixed(v)
    if sk == 'g5fracamt':
        v = Fr(c['k'], c['d']) * c['n']; assert v.denominator == 1
        return f'{int(v):,}'
    if sk == 'g5findwhole':
        v = Fr(c['v']) / Fr(c['k'], c['d']); assert v.denominator == 1
        return f'{int(v):,}'
    if sk == 'g5fracdiv':
        v = Fr(c['n'], c['d'])
        if pic:
            pies = len(set(re.findall(r'data-pie="(\d+)"', pic))); sl = len(re.findall(r'data-p="s"', pic)); per = len(base._parts(pic)) // pies
            assert Fr(sl, per) == v
        return _dec_str(v) if c['mode'] == 'dec' else _mixed(v)
    if sk == 'g5fdec':
        if c['mode'] == 'pic': return _dec_str(Fr(_shaded(pic), c['parts']))
        if c['mode'] == 'f2d': return _dec_str(Fr(c['n'], c['d']))
        v = _q(c['x'])
        k = len(c['x'].split('.')[1])
        return f'{v * 10 ** k}/{10 ** k}'
    if sk == 'g5fdp':
        if c['mode'] == 'picdec': return _dec_str(Fr(_shaded(pic), c['parts']))
        if c['mode'] == 'picpct': return str(Fr(_shaded(pic), c['parts']) * 100)
        if c['mode'] == 'p2d': return _dec_str(Fr(c['p'], 100))
        if c['mode'] == 'd2p': return str(_q(c['x']) * 100)
        return str(Fr(c['n'], c['d']) * 100)
    if sk == 'g5fpct':
        v = Fr(c['n'], c['d']) * 100; assert v.denominator == 1
        if pic: assert Fr(_shaded(pic), len(base._parts(pic))) * 100 == v
        return str(v)
    if sk in ('g5pct1', 'g5pctm'):
        v = Fr(c['p'], 100) * c['n']; assert v.denominator == 1
        return f'{int(v):,}'
    if sk == 'g5pctmiss':
        v = Fr(c['v']) * 100 / c['p']; assert v.denominator == 1
        return f'{int(v):,}'
    if sk == 'g5pctund':
        if c['mode'] == 'word': return str(100 - c['a'] - c['b'])
        ps = base._parts(pic); assert len(ps) == c['parts']
        v = Fr(sum(s for s, _ in ps), len(ps)) * 100
        return str(100 - v if c['not_'] else v)
    if sk == 'g5divwu':
        v = Fr(c['n']) / Fr(1, c['d'])
        if pic: assert len(re.findall(r'data-hop=', pic)) == v
        return str(v)
    raise KeyError(sk)
