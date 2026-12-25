"""Fractions, Decimals and Percentages bank, Grade 4 lessons (warmups-all, Phase 2). The contract is in bank/__init__.py;
the bank sends every G4 fdp lesson here (skill_of, make, solve). Long-term review stays with fdp.py (no new REVIEW).

Every one of the 51 G4 lessons has its own skill, following the lesson's own questions (lessons/_kit/defs/g4_*.py, WRM
Y5 Autumn Blocks 4 and 5 and Spring Blocks 2 and 3, CCSS 4.NF, 4.NBT and the 5.NBT decimal steps): equivalent fractions,
comparing and ordering fractions, improper fractions and mixed numbers, adding and subtracting fractions with the same
or related denominators (within 1, past 1, mixed numbers, breaking a whole), multiplying fractions and mixed numbers by
a whole number, fractions of an amount and finding the whole; decimals to 3 places on place value charts and hundred
squares, decimal fractions, complements to 1, adding and subtracting decimals, rounding, decimal sequences, multiplying
and dividing by 10, 100 and 1,000; percentages as fractions and decimals.

Core uses the lesson's numbers (related denominators to 12 or 20, mixed numbers, 2 and 3 decimal places). Support uses
smaller numbers, fewer words, 2 options where it fits, and a picture that shows the numbers: fraction bars filled in two
colors (parts taken away crossed out), a hundred square, a place value chart with counters, a column layout lined up on
the decimal point, a number line with jumps, a bar model. Sums are drawn with stacked fractions (fdp_grade_g4_draw.py).
Answers keep the lesson's form: the larger denominator, not simplified (3/4 + 1/8 = 7/8; 1/2 + 3/4 = 1 1/4 is written
1 1/4 only when the lesson asks for a mixed number).

solve() works every answer out again from item['calc'] with its own arithmetic (Fraction), apart from the generator.
"""
import re
from fractions import Fraction
from math import gcd

from .. import items as I
from . import fdp as base
from . import fdp_grade_g4_draw as P

MINUS = '−'
NAMES, HE = base.NAMES, base.HE
ORD = dict(base.ORD)
ORD.update({15: ('fifteenth', 'fifteenths'), 16: ('sixteenth', 'sixteenths'), 20: ('twentieth', 'twentieths'), 25: ('twenty-fifth', 'twenty-fifths'),
            50: ('fiftieth', 'fiftieths'), 100: ('hundredth', 'hundredths'), 1000: ('thousandth', 'thousandths')})

SKILLS = {
    'g4equnit': 'complete a fraction equivalent to a unit fraction (1/4 = ?/12)',
    'g4eqnon': 'complete a fraction equivalent to a non-unit fraction (3/5 = ?/15; 18/21 = ?/7)',
    'g4recog': 'circle the fraction equal to a given fraction; do two bars show equal fractions',
    'g4cmplt1': 'circle the greater (smaller) of two fractions less than 1',
    'g4order': 'order three fractions less than 1 (related denominators)',
    'g4cmpgt1': 'circle the greater of two improper fractions or mixed numbers',
    'g4imp2mix': 'write an improper fraction as a mixed number',
    'g4mix2imp': 'write a mixed number as an improper fraction',
    'g4addw1': 'add two fractions with related denominators, total within 1',
    'g4addgt1': 'add two fractions with related denominators, total greater than 1 (a mixed number)',
    'g4addsubsame': 'add or subtract fractions with the same denominator past 1 whole (and from wholes)',
    'g4subfr': 'subtract fractions with related denominators',
    'g4addtomix': 'add a whole number or a fraction to a mixed number',
    'g4add2mix': 'add two mixed numbers',
    'g4subfrommix': 'subtract a whole number or a fraction from a mixed number (no exchange)',
    'g4subbreak': 'subtract a fraction from a mixed number, breaking a whole',
    'g4sub2mix': 'subtract two mixed numbers',
    'g4decomp': 'decompose a fraction or mixed number into a sum: the missing part',
    'g4mulunit': 'multiply a unit fraction by a whole number',
    'g4mulnon': 'multiply a non-unit fraction by a whole number',
    'g4mulmix': 'multiply a mixed number by a whole number',
    'g4fracamt': 'find a fraction of an amount (bar model)',
    'g4calcqty': 'a fraction of a quantity in a short word problem (how many, how many are left)',
    'g4fracop': 'a fraction as an operator: 2/3 × 12 = 2/3 of 12',
    'g4findwhole': 'find the whole from a fraction of it (bar model)',
    'g4dec2dp': 'decimals to 2 places: write the number, the value of a digit, a hundred square',
    'g4eqtenths': 'tenths as fractions and decimals (7/10 = 0.7; 2 3/10 = 2.3)',
    'g4eqhund': 'hundredths as fractions and decimals (27/100 = 0.27)',
    'g4eqfd': 'halves, quarters, fifths and twentieths as decimals',
    'g4addth': 'add tenths and hundredths (rename the tenths as hundredths)',
    'g4comp1': 'complements to 1 (0.65 + ? = 1)',
    'g4known': 'use a known fact to add or subtract decimals within 1',
    'g4across1': 'add and subtract decimals across 1 (0.8 + 0.7, 1.3 − 0.7)',
    'g4addsame': 'add decimals with the same number of decimal places',
    'g4adddiff': 'add decimals with different numbers of decimal places',
    'g4subsame': 'subtract decimals with the same number of decimal places',
    'g4subdiff': 'subtract decimals with different numbers of decimal places',
    'g4effdec': 'efficient strategies: a whole and a decimal, or a number close to a whole',
    'g4decseq': 'the next term of a decimal sequence',
    'g4thpv': 'thousandths on a place value chart: write the number',
    'g4thdec': 'thousandths as decimals',
    'g4thfrac': 'thousandths as fractions; break apart a number of thousandths',
    'g4cmpdecsame': 'compare decimals with the same number of decimal places (<, > or =)',
    'g4cmpdecany': 'compare and order decimals with up to 3 decimal places',
    'g4round1': 'round to 1 decimal place',
    'g4roundw': 'round a decimal to the nearest whole number',
    'g4muldivmiss': 'multiply and divide decimals by 10, 100 and 1,000: the missing number',
    'g4pct': 'what percent is shaded (a hundred square or a bar of 10)',
    'g4pctfrac': 'percentages as fractions and fractions as percentages',
    'g4pctdec': 'percentages as decimals and decimals as percentages',
    'g4eqfdp': 'equivalent fractions, decimals and percentages',
}

TITLES = {
    'Find fractions equivalent to a unit fraction': 'g4equnit',
    'Find fractions equivalent to a non-unit fraction': 'g4eqnon',
    'Recognize equivalent fractions': 'g4recog',
    'Compare fractions less than 1': 'g4cmplt1',
    'Order fractions less than 1': 'g4order',
    'Compare and order fractions greater than 1': 'g4cmpgt1',
    'Convert improper fractions to mixed numbers': 'g4imp2mix',
    'Convert mixed numbers to improper fractions': 'g4mix2imp',
    'Add fractions within 1': 'g4addw1',
    'Add fractions with total greater than 1': 'g4addgt1',
    'Add and subtract fractions with the same denominator': 'g4addsubsame',
    'Subtract fractions': 'g4subfr',
    'Add to a mixed number': 'g4addtomix',
    'Add two mixed numbers': 'g4add2mix',
    'Subtract from a mixed number': 'g4subfrommix',
    'Subtract from a mixed number - breaking the whole': 'g4subbreak',
    'Subtract two mixed numbers': 'g4sub2mix',
    'Decompose a fraction into a sum of fractions (equations and drawings)': 'g4decomp',
    'Multiply a unit fraction by an integer': 'g4mulunit',
    'Multiply a non-unit fraction by an integer': 'g4mulnon',
    'Multiply a mixed number by an integer': 'g4mulmix',
    'Fraction of an amount': 'g4fracamt',
    'Calculate a fraction of a quantity': 'g4calcqty',
    'Use fractions as operators': 'g4fracop',
    'Find the whole': 'g4findwhole',
    'Decimals up to 2 decimal places': 'g4dec2dp',
    'Equivalent fractions and decimals (tenths)': 'g4eqtenths',
    'Equivalent fractions and decimals (hundredths)': 'g4eqhund',
    'Equivalent fractions and decimals': 'g4eqfd',
    'Add tenths and hundredths (rename tenths as hundredths)': 'g4addth',
    'Complements to 1': 'g4comp1',
    'Use known facts to add and subtract decimals within 1': 'g4known',
    'Add and subtract decimals across 1': 'g4across1',
    'Add decimals with the same number of decimal places': 'g4addsame',
    'Add decimals with different numbers of decimal places': 'g4adddiff',
    'Subtract decimals with the same number of decimal places': 'g4subsame',
    'Subtract decimals with different numbers of decimal places': 'g4subdiff',
    'Efficient strategies for adding and subtracting decimals': 'g4effdec',
    'Decimal sequences': 'g4decseq',
    'Thousandths on a place value chart': 'g4thpv',
    'Thousandths as decimals': 'g4thdec',
    'Thousandths as fractions': 'g4thfrac',
    'Order and compare decimals (same number of decimal places)': 'g4cmpdecsame',
    'Order and compare any decimals with up to 3 decimal places': 'g4cmpdecany',
    'Round to 1 decimal place': 'g4round1',
    'Round to the nearest whole number': 'g4roundw',
    'Multiply and divide decimals - missing values': 'g4muldivmiss',
    'Understand percentages': 'g4pct',
    'Percentages as fractions': 'g4pctfrac',
    'Percentages as decimals': 'g4pctdec',
    'Equivalent fractions, decimals and percentages': 'g4eqfdp',
}


def skill_of(title, grade):
    t = title.replace('Recognise', 'Recognize').strip()
    if t in TITLES: return TITLES[t]
    raise NotImplementedError(f'fdp G4: no skill for "{title}"')


# ---------------------------------------------------------------- numbers and words
def S(text, change=''): return {'text': text, 'change': str(change)}


def V(t): return t[0] + Fraction(t[1], t[2])            # (whole, num, den) -> value


def txt(t):
    w, n, d = t
    if not n: return str(w)
    return f'{w} {n}/{d}' if w else f'{n}/{d}'


def part(t):
    w, n, d = t
    if not n: return str(w)
    return ('m', w, n, d) if w else ('f', n, d)


def html(t, size=44):
    w, n, d = t
    return P.mixed_html(w, n, d, size) if w else P.frac_html(n, d, size)


def fmt(v, den, mixed=True):
    """v (a Fraction) written over den: '1 3/8' (mixed) or '11/8'; a whole number as '2'."""
    N = v * den
    assert N.denominator == 1, (v, den)
    N = int(N)
    if not mixed: return f'{N}/{den}'
    w, r = divmod(N, den)
    if not r: return str(w)
    return f'{w} {r}/{den}' if w else f'{r}/{den}'


def cm(s):
    """thousands commas in a whole or decimal number string: 9378 -> 9,378; 1234.5 -> 1,234.5."""
    if not re.fullmatch(r'\d+(\.\d+)?', s): return s
    ip, dot, fp = s.partition('.')
    return f'{int(ip):,}' + dot + fp


def pl(n, word):
    """'1 tenth', '3 tenths'."""
    return f'{n} {word[:-1] if n == 1 and word.endswith("s") else word}'


def ans(s, unit=None):
    if '/' in s: return {'type': 'fraction', 'value': s}
    a = {'type': 'digits', 'value': cm(s)}
    if unit: a['unit'] = unit
    return a


def dstr(v, dp=None):
    """A Fraction as a decimal string: the fewest places (or dp places)."""
    v = Fraction(v)
    if dp is None:
        dp = 0
        while (v * 10 ** dp).denominator != 1: dp += 1
    n = v * 10 ** dp
    assert n.denominator == 1
    ip, fp = divmod(int(n), 10 ** dp)
    return f'{ip}.{fp:0{dp}d}' if dp else str(ip)


def D(n, dp): return Fraction(n, 10 ** dp)           # n hundredths (dp=2) etc.


def fw(n, d):
    if d not in ORD: return f'{n} over {d}'
    return f'{n} {ORD[d][0] if n == 1 else ORD[d][1]}'


def words(text):
    t = re.sub(r'(\d+) (\d+)/(\d+)', lambda m: f'{m.group(1)} and {fw(int(m.group(2)), int(m.group(3)))}', text)
    t = re.sub(r'(\d+)/(\d+)', lambda m: fw(int(m.group(1)), int(m.group(2))), t)
    return t.replace(MINUS, 'minus').replace('+', 'plus').replace('×', 'times').replace('÷', 'divided by').replace('=', 'equals').replace('?', 'what')


def mk(skill, g, level, prompt, answer, pic='', *, read=None, mis='', say='', stuck='', ell='', t2='', calc=None, steps=None, minh=None, focus=True):
    it = I.item(skill, g, level, prompt, answer, pic, focus, read or words(prompt), mis, say, stuck, calc)
    it['teacher'].update(ell=ell, tier2=t2)
    it['steps'] = steps or []
    h = minh or base.min_h(pic, answer)
    if h: it['min_h_mm'] = h
    return it


def shuffle(opts, rng, right=0):
    order = list(range(len(opts))); rng.shuffle(order)
    return [opts[i] for i in order], order.index(right)


def expr(parts, fs=46): return P.expr(parts, fs)


REL_CORE = [(2, 4), (2, 6), (2, 8), (2, 10), (3, 6), (3, 9), (3, 12), (4, 8), (4, 12), (5, 10), (6, 12), (5, 20)]
REL_SUP = [(2, 4), (2, 6), (2, 8), (3, 6), (4, 8), (5, 10)]
ELL_FR = 'Point: "numerator" (top), "denominator" (bottom), "equal parts". Students point and echo.'
T2_STRIP = 'Use fraction strips or a fraction wall: lay the strips under each other and count the parts.'
ELL_DEC = 'Point to each place: "ones", "tenths", "hundredths". Students point and say the digits.'
T2_PV = 'Build the numbers with place value counters on a chart; exchange 10 for 1 when a place is full.'


# ---------------------------------------------------------------- equivalent fractions, compare, order
def equiv(skill, g, level, rng):
    sup = level == 'Support'
    unit = skill == 'g4equnit'
    if sup:
        a, b = rng.choice([(2, 4), (2, 6), (2, 8), (3, 6), (3, 9), (4, 8), (4, 12), (5, 10)])
        n = 1 if unit else rng.randint(1, a - 1)
        if not unit and n == 1: n = a - 1
        m = n * b // a
        return mk(skill, g, level, 'Write the bottom fraction.', ans(f'{m}/{b}'), P.two_bars(a, n, b, m),
                  read=f'The bars are the same size. What fraction of the bottom bar is shaded?',
                  mis=f'{m}/{a}: kept the top denominator. {n}/{b}: kept the top numerator.',
                  say='The bars are the same whole. Count all the bottom parts, then the shaded ones.',
                  stuck='Count the bottom parts first: that is the denominator. Reteach: equivalent fractions with bars.',
                  ell=ELL_FR, t2=T2_STRIP, calc=dict(k='eq', n=n, a=a, b=b),
                  steps=[S('Count all the parts in the bottom bar.', b), S('Count the shaded parts.', m), S(f'{n}/{a} = {m}/{b}.', f'{m}/{b}')])
    if unit:
        a = rng.randint(2, 9); f = rng.randint(2, 6 if a <= 6 else 4); b = a * f; n = 1
    else:
        a = rng.randint(3, 9); n = rng.choice([x for x in range(2, a) if gcd(x, a) == 1] or [a - 1]); f = rng.randint(2, 5); b = a * f
    if not unit and rng.random() < .3:              # divide: 18/21 = ?/7
        N, Dn = n * f, a * f
        return mk(skill, g, level, 'Complete.', ans(f'{n}/{a}'), expr([('f', N, Dn), '=', ('f', '?', a)]), read=f'{fw(N, Dn)} equals what over {a}?',
                  mis=f'{N - (Dn - a)}/{a}: took away instead of dividing. {N}/{a}: changed only the denominator.',
                  say=f'{Dn} ÷ {f} = {a}. Divide the numerator by {f} too.', stuck='Ask: what did the denominator divide by? Do the same to the top. Reteach: equivalent fractions by dividing.',
                  ell=ELL_FR, t2=T2_STRIP, calc=dict(k='eq', n=N, a=Dn, b=a),
                  steps=[S('What is the denominator divided by?', f'{Dn} ÷ {f} = {a}'), S('Divide the numerator by the same number.', f'{N} ÷ {f} = {n}'), S(f'{N}/{Dn} = {n}/{a}.', f'{n}/{a}')])
    m = n * f
    if rng.random() < .3:                           # missing denominator: 1/4 = 3/?
        return mk(skill, g, level, 'Complete.', ans(f'{m}/{b}'), expr([('f', n, a), '=', ('f', m, '?')]), read=f'{fw(n, a)} equals {m} over what?',
                  mis=f'{m}/{a + m - n}: added, not multiplied. {m}/{a}: kept the denominator.',
                  say=f'{n} × {f} = {m}. Multiply the denominator by {f} too.', stuck=f'Ask: what is the numerator multiplied by? Reteach: equivalent fractions (multiply top and bottom).',
                  ell=ELL_FR, t2=T2_STRIP, calc=dict(k='eqd', n=n, a=a, m=m),
                  steps=[S('What is the numerator multiplied by?', f'{n} × {f} = {m}'), S('Multiply the denominator by the same number.', f'{a} × {f} = {b}'), S(f'{n}/{a} = {m}/{b}.', f'{m}/{b}')])
    return mk(skill, g, level, 'Complete.', ans(f'{m}/{b}'), expr([('f', n, a), '=', ('f', '?', b)]), read=f'{fw(n, a)} equals what over {b}?',
              mis=f'{n + b - a}/{b}: added {b - a} to the top, not multiplied. {n}/{b}: kept the numerator.',
              say=f'{a} × {f} = {b}. Multiply the numerator by {f} too.', stuck=f'Ask: what is {a} multiplied by to make {b}? Reteach: equivalent fractions (multiply top and bottom).',
              ell=ELL_FR, t2=T2_STRIP, calc=dict(k='eq', n=n, a=a, b=b),
              steps=[S('What is the denominator multiplied by?', f'{a} × {f} = {b}'), S('Multiply the numerator by the same number.', f'{n} × {f} = {m}'), S(f'{n}/{a} = {m}/{b}.', f'{m}/{b}')])


def recog(skill, g, level, rng):
    sup = level == 'Support'
    if sup:
        a, b = rng.choice([(2, 4), (2, 6), (3, 6), (4, 8), (2, 8), (5, 10)])
        n = rng.randint(1, a - 1); m = n * b // a
        same = rng.random() < .5
        k = m if same else rng.choice([x for x in (m - 1, m + 1) if 0 < x < b])
        right = 0 if same else 1
        return mk(skill, g, level, 'Are the fractions equal?', {'type': 'circle', 'options': ['Yes', 'No'], 'right': right},
                  P.two_bars(a, n, b, k), read='The bars are the same size. Are the shaded fractions equal? Circle Yes or No.',
                  mis='Yes when the shading does not line up: compared the numbers of parts, not the lengths.',
                  say='The bars are the same whole. Does the shading end at the same place?', stuck='Put a ruler down the end of the top shading. Reteach: equivalent fractions.',
                  ell='Point: "equal" (same length), "not equal". Students trace the shaded parts.', t2=T2_STRIP,
                  calc=dict(k='yesno', p=[n, a], q=[k, b]),
                  steps=[S(f'The top bar shows {n}/{a}.', f'{n}/{a}'), S(f'The bottom bar shows {k}/{b}.', f'{k}/{b}'),
                         S('Equal if the shading ends at the same place.', 'Yes' if same else 'No')])
    a = rng.randint(2, 9); n = rng.choice([x for x in range(1, a) if gcd(x, a) == 1]); f = rng.randint(2, 6)
    good = (n * f, a * f)
    w1 = (n + f, a + f)                       # added the same number
    w2 = (n * f, a * (f + 1)) if rng.random() < .5 else (n * (f + 1), a * f)    # multiplied top and bottom by different numbers
    opts = [good, w1, w2]
    if len({Fraction(x, y) for x, y in opts}) < 3 or len(set(opts)) < 3:
        w1 = (n + 1, a + 1); opts = [good, w1, w2]
    opts, right = shuffle(opts, rng)
    return mk(skill, g, level, f'Circle the fraction equal to {n}/{a}.', {'type': 'circle', 'options': [P.frac_html(x, y) for x, y in opts], 'right': right},
              focus=False, mis=f'{w1[0]}/{w1[1]}: added {f} to the top and bottom. {w2[0]}/{w2[1]}: multiplied the top and bottom by different numbers.',
              say='Equal fractions: the top and the bottom are multiplied by the SAME number.', stuck='For each fraction ask: × what makes the denominator? Is the top × the same? Reteach: recognize equivalent fractions.',
              ell=ELL_FR, t2=T2_STRIP, calc=dict(k='pickeq', target=[n, a], opts=[list(o) for o in opts]),
              steps=[S(f'Look for the same × on the top and the bottom.'), S('Check each fraction.', f'{n}/{a} = {good[0]}/{good[1]} (× {f})'),
                     S(f'Circle {good[0]}/{good[1]}.', f'{good[0]}/{good[1]}')])


def cmplt1(skill, g, level, rng):
    sup = level == 'Support'
    want = rng.choice(['max', 'min']); word = 'greater' if want == 'max' else 'smaller'
    if sup:
        if rng.random() < .5:
            d = rng.choice([4, 5, 6, 8]); x, y = rng.sample(range(1, d), 2); fr = [(x, d), (y, d)]; how = 'Same denominator: compare the numerators.'
        else:
            n = 1; ds = rng.sample([2, 3, 4, 5, 6, 8], 2); fr = [(1, ds[0]), (1, ds[1])]; how = 'Same numerator: more parts means smaller parts.'
        opts = [D_bar(x, y) for x, y in fr]
        vals = [Fraction(x, y) for x, y in fr]
        right = vals.index(max(vals) if want == 'max' else min(vals))
        return mk(skill, g, level, f'Circle the {word} fraction.', {'type': 'circle', 'options': opts, 'right': right, 'stack': True},
                  focus=False, mis='Picked the other bar: compared the denominators like whole numbers.',
                  say='The bars are the same size. Compare the shaded parts.', stuck='Point to the end of each shading. Reteach: compare fractions.',
                  ell='Point: "greater" (more shaded), "smaller". Students point.', t2=T2_STRIP,
                  calc=dict(k='cmp', vals=[[0, x, y] for x, y in fr], want=want),
                  steps=[S(how), S(f'{fr[right][0]}/{fr[right][1]} is {word}. Circle it.', f'{fr[right][0]}/{fr[right][1]}')])
    kind = rng.choice(['same', 'num', 'rel', 'rel'])
    if kind == 'same':
        d = rng.randint(7, 12); x, y = rng.sample(range(1, d), 2); fr = [(x, d), (y, d)]; how = 'Same denominator: compare the numerators.'
    elif kind == 'num':
        n = rng.randint(2, 6); ds = rng.sample(range(n + 1, 16), 2); fr = [(n, ds[0]), (n, ds[1])]; how = 'Same numerator: the more parts in the whole, the smaller each part.'
    else:
        while True:
            a, b = rng.choice(REL_CORE); m = b // a
            x = rng.randint(1, a - 1); y = rng.randint(1, b - 1)
            if x * m != y: break
        fr = [(x, a), (y, b)]; rng.shuffle(fr); how = f'Make the denominators the same: {x}/{a} = {x * m}/{b}.'
    vals = [Fraction(x, y) for x, y in fr]
    right = vals.index(max(vals) if want == 'max' else min(vals))
    return mk(skill, g, level, f'Circle the {word} fraction.', {'type': 'circle', 'options': [P.frac_html(x, y) for x, y in fr], 'right': right},
              focus=False, mis=f'{fr[1 - right][0]}/{fr[1 - right][1]}: compared the numerators or the denominators like whole numbers.',
              say=how, stuck='Draw both fractions as bars of the same size. Reteach: compare fractions less than 1.',
              ell='Point to the top numbers, then the bottom numbers: "same" or "different".', t2=T2_STRIP,
              calc=dict(k='cmp', vals=[[0, x, y] for x, y in fr], want=want),
              steps=[S(how), S('Compare.', ' < '.join(f'{x}/{y}' for x, y in sorted([(x * b // y, b) for x, y in fr] if kind == 'rel' else fr, key=lambda p: Fraction(*p)))),
                     S(f'{fr[right][0]}/{fr[right][1]} is {word}. Circle it.', f'{fr[right][0]}/{fr[right][1]}')])


def D_bar(n, d): return base.D.bar_option(d, n, label=(n, d))


def order(skill, g, level, rng):
    sup = level == 'Support'
    if sup:
        d = rng.choice([4, 5, 6, 8]); ns = rng.sample(range(1, d), 3)
        want = rng.choice(['max', 'min']); word = 'greatest' if want == 'max' else 'smallest'
        vals = [Fraction(x, d) for x in ns]
        right = vals.index(max(vals) if want == 'max' else min(vals))
        return mk(skill, g, level, f'Circle the {word} fraction.', {'type': 'circle', 'options': [D_bar(x, d) for x in ns], 'right': right, 'stack': True},
                  focus=False, mis='Picked a bar with less (or more) shaded.', say='Same denominator: compare the numerators.',
                  stuck='Count the shaded parts on each bar. Reteach: order fractions with the same denominator.',
                  ell='Point: "greatest" (most shaded), "smallest" (least shaded).', t2=T2_STRIP,
                  calc=dict(k='cmp', vals=[[0, x, d] for x in ns], want=want),
                  steps=[S('Same denominator: compare the numerators.', ', '.join(f'{x}/{d}' for x in ns)), S(f'Circle {ns[right]}/{d}.', f'{ns[right]}/{d}')])
    while True:
        a, b = rng.choice([(2, 4), (2, 8), (2, 10), (3, 6), (3, 9), (3, 12), (4, 8), (4, 12), (5, 10), (6, 12)])
        m = b // a
        fr = [(rng.randint(1, a - 1), a)] + [(y, b) for y in rng.sample(range(1, b), 2)]
        vals = [Fraction(x, y) for x, y in fr]
        if len(set(vals)) == 3 and sorted(vals) != [Fraction(x, y) for x, y in sorted(fr, key=lambda t: t[0])]: break
    rng.shuffle(fr)
    asc = sorted(fr, key=lambda t: Fraction(*t))
    by_num = sorted(fr, key=lambda t: (t[0], t[1]))            # ordered by the numerators (a common mistake)
    rev = asc[::-1]
    opts = [asc, by_num, rev]
    if len({tuple(o) for o in opts}) < 3:
        opts = [asc, rev, [asc[1], asc[0], asc[2]]]
    s = lambda o: ', '.join(f'{x}/{y}' for x, y in o)
    opts, right = shuffle(opts, rng)
    return mk(skill, g, level, f'Order {s(fr)}. Start with the smallest.', {'type': 'choice', 'options': [s(o) for o in opts], 'right': right},
              mis='Ordered the numerators, not the sizes. Or started with the greatest.', say=f'Make the denominators the same ({ORD[b][1]}), then compare the numerators.',
              stuck=f'Write each fraction in {ORD[b][1]}. Reteach: order fractions less than 1.', ell='Point: "smallest", "greatest". Students say the fractions in order.', t2=T2_STRIP,
              calc=dict(k='order', opts=[[list(t) for t in o] for o in opts]),
              steps=[S(f'Write them all in {ORD[b][1]}.', ', '.join(f'{x * (b // y)}/{b}' for x, y in fr)), S('Order the numerators.', s(asc))])


def cmpgt1(skill, g, level, rng):
    sup = level == 'Support'
    want = 'max'
    if sup:
        if rng.random() < .5:
            d = rng.choice([3, 4, 5, 6]); x, y = rng.sample(range(d + 1, 3 * d), 2); fr = [(0, x, d), (0, y, d)]; how = 'Same denominator: compare the numerators.'
        else:
            d = rng.choice([4, 5, 6, 8]); w1 = rng.randint(1, 2); w2 = w1 + 1
            n1, n2 = rng.randint(2, d - 1), rng.randint(1, d - 2)
            fr = [(w1, n1, d), (w2, n2, d)]; rng.shuffle(fr); how = 'Compare the wholes first.'
    else:
        kind = rng.choice(['imp', 'same_w', 'mix_imp'])
        if kind == 'imp':
            while True:
                a, b = rng.choice([(2, 4), (3, 6), (4, 8), (5, 10), (3, 9), (4, 12), (2, 6)]); m = b // a
                x = rng.randint(a + 1, 2 * a - 1); y = rng.randint(b + 1, 2 * b - 1)
                if x * m != y: break
            fr = [(0, x, a), (0, y, b)]; how = f'Make the denominators the same: {x}/{a} = {x * m}/{b}.'
        elif kind == 'same_w':
            while True:
                a, b = rng.choice(REL_CORE); m = b // a; w = rng.randint(1, 5)
                x = rng.randint(1, a - 1); y = rng.randint(1, b - 1)
                if x * m != y: break
            fr = [(w, x, a), (w, y, b)]; how = f'Same wholes. Compare the fractions: {x}/{a} = {x * m}/{b}.'
        else:
            while True:
                d = rng.choice([3, 4, 5, 6, 8]); w = rng.randint(1, 3); n = rng.randint(1, d - 1)
                y = rng.randint(w * d + 1, (w + 1) * d - 1)
                if y != w * d + n: break
            fr = [(w, n, d), (0, y, d)]; how = f'Write the mixed number as an improper fraction: {w} {n}/{d} = {w * d + n}/{d}.'
        rng.shuffle(fr)
    vals = [V(t) for t in fr]
    right = vals.index(max(vals))
    pic, mh = '', None
    if sup:                       # each number as whole bars and a part, the same bars for both so they compare
        nb = max(-(-(t[0] * t[2] + t[1]) // t[2]) for t in fr)
        pic = P.svg.side_by_side(*[P.bars(t[2], nb, [(t[0] * t[2] + t[1], P.SHADE)], w=200, h=26, gap=6) for t in fr], gap=40)
        mh = 26
    return mk(skill, g, level, 'Circle the greater number.', {'type': 'circle', 'options': [html(t) for t in fr], 'right': right},
              pic, minh=mh, focus=False, mis=f'{txt(fr[1 - right])}: compared the numerators only, or forgot the wholes.',
              say=how, stuck='Change both to the same form (both mixed numbers or both improper fractions). Reteach: compare fractions greater than 1.',
              ell='Point: "whole", "part". Students say each number aloud: "2 and 3 quarters".', t2='Use bars: draw each number as whole bars and a part.',
              calc=dict(k='cmp', vals=[list(t) for t in fr], want=want),
              steps=[S(how), S(f'{txt(fr[right])} is greater. Circle it.', txt(fr[right]))])


# ---------------------------------------------------------------- improper fractions and mixed numbers
def convert(skill, g, level, rng):
    sup = level == 'Support'
    to_mixed = skill == 'g4imp2mix'
    if sup:
        d = rng.choice([2, 3, 4, 5]); w = rng.randint(1, 3 if d <= 3 else 2); r = rng.randint(1, d - 1)
    else:
        d = rng.randint(2, 12); w = rng.randint(2, 9 if d <= 6 else 5); r = rng.randint(1, d - 1)
    N = w * d + r
    nb = w + 1
    pic = P.bars(d, nb, [(N, P.SHADE)], w=380, h=46, gap=10) if sup else expr([('f', N, d) if to_mixed else ('m', w, r, d), '='])
    if to_mixed:
        prompt = f'Write {N}/{d} as a mixed number.' if sup else 'Write as a mixed number.'
        return mk(skill, g, level, prompt, ans(f'{w} {r}/{d}'), pic, read=f'Write {fw(N, d)} as a mixed number.',
                  mis=f'{r} {w}/{d}: swapped the whole and the remainder. {w + 1} {r}/{d}: counted a whole too many.',
                  say=f'How many {ORD[d][1]} make 1 whole? {d}. {N} ÷ {d} = {w} r {r}.', stuck=f'Circle groups of {d} {ORD[d][1]}: each group is 1 whole. Reteach: convert improper fractions.',
                  ell='Point: "whole" (a full bar), "part". Students count the full bars.', t2=f'Use fraction pieces: make wholes from groups of {d}.',
                  calc=dict(k='conv', t=[0, N, d], to='mixed'),
                  steps=[S(f'{d}/{d} = 1 whole.', f'{d}/{d} = 1'), S('Divide the numerator by the denominator.', f'{N} ÷ {d} = {w} r {r}'),
                         S(f'{w} wholes and {r}/{d} left.', f'{w} {r}/{d}')])
    prompt = f'Write {w} {r}/{d} as an improper fraction.' if sup else 'Write as an improper fraction.'
    return mk(skill, g, level, prompt, ans(f'{N}/{d}'), pic, read=f'Write {w} and {fw(r, d)} as an improper fraction.',
              mis=f'{w * d}/{d}: forgot to add the {r}. {w + r}/{d}: added the whole and the numerator.',
              say=f'Each whole is {d}/{d}. Multiply, then add: {w} × {d} + {r}.', stuck=f'Count the {ORD[d][1]} in the bars, one bar at a time. Reteach: convert mixed numbers.',
              ell='Point: "whole" (a full bar), "part". Students count all the shaded parts.', t2=f'Use fraction pieces: break each whole into {d} {ORD[d][1]}.',
              calc=dict(k='conv', t=[w, r, d], to='improper'),
              steps=[S(f'Each whole is {d} {ORD[d][1]}.', f'{w} × {d} = {w * d}'), S(f'Add the {r} {ORD[d][1] if r > 1 else ORD[d][0]}.', f'{w * d} + {r} = {N}'),
                     S(f'{w} {r}/{d} = {N}/{d}.', f'{N}/{d}')])


# ---------------------------------------------------------------- add and subtract fractions
def _rel(rng, pairs, cond):
    for _ in range(500):
        a, b = rng.choice(pairs); m = b // a
        x = rng.randint(1, a - 1); y = rng.randint(1, b - 1)
        if cond(x * m, y, b): return a, b, m, x, y
    raise RuntimeError('fdp G4: no related fractions')


def addrel(skill, g, level, rng):
    sup = level == 'Support'
    gt1 = skill == 'g4addgt1'
    cond = (lambda X, y, b: b < X + y < 2 * b) if gt1 else (lambda X, y, b: X + y < b)
    a, b, m, x, y = _rel(rng, REL_SUP if sup else REL_CORE, cond)
    X = x * m; tot = X + y
    terms = [(0, x, a), (0, y, b)]
    if rng.random() < .5: terms.reverse()
    res = fmt(Fraction(tot, b), b, True)
    parts = [part(terms[0]), '+', part(terms[1]), '=']
    pic = expr(parts, 40 if sup else 46)
    if sup: pic = P.vstack(pic, P.bars(b, 2 if gt1 else 1, [(X, P.SHADE), (y, P.SHADE2)], w=380, h=50, gap=10))
    prompt = 'Add.'            # the answer boxes (a whole box and a fraction) show a mixed number is wanted
    return mk(skill, g, level, prompt, ans(res), pic, read=f'{words(txt(terms[0]))} plus {words(txt(terms[1]))}. What is the total?' + (' Write a mixed number.' if gt1 else ''),
              mis=f'{x + y}/{a + b}: added the denominators. {x + y}/{b}: did not change {x}/{a} to {ORD[b][1]}.' + (f' {tot}/{b}: did not write it as a mixed number.' if gt1 else ''),
              say=f'Change {x}/{a} to {ORD[b][1]} first: {x}/{a} = {X}/{b}. Then add the numerators.',
              stuck=f'Split each {ORD[a][0]} of a bar into {m}. Reteach: add fractions with related denominators.',
              ell=ELL_FR, t2=T2_STRIP, calc=dict(k='fop', terms=[list(t) for t in terms], ops=['+'], mixed=True),
              steps=[S(f'Make the denominators the same.', f'{x}/{a} = {X}/{b}'), S('Add the numerators.', f'{X}/{b} + {y}/{b} = {tot}/{b}')]
              + ([S(f'{b}/{b} is 1 whole.', f'{tot}/{b} = {res}')] if gt1 else []) + [S('The answer.', res)])


def subrel(skill, g, level, rng):
    sup = level == 'Support'
    big_first = rng.random() < .5
    if big_first:          # 3/4 − 3/8
        a, b, m, x, y = _rel(rng, REL_SUP if sup else REL_CORE, lambda X, y, b: X > y)
        terms = [(0, x, a), (0, y, b)]; A, B = x * m, y
    else:                  # 9/15 − 1/5: the bigger denominator first
        a, b, m, y, x = _rel(rng, REL_SUP if sup else REL_CORE, lambda Y, x, b: x > Y)
        terms = [(0, x, b), (0, y, a)]; A, B = x, y * m
    res = fmt(Fraction(A - B, b), b, True)
    pic = expr([part(terms[0]), MINUS, part(terms[1]), '='], 40 if sup else 46)
    if sup: pic = P.vstack(pic, P.bars(b, 1, [(A, P.SHADE)], cross=range(A - B, A), w=380, h=50))
    conv = f'{x}/{a} = {A}/{b}' if big_first else f'{y}/{a} = {B}/{b}'
    return mk(skill, g, level, 'Subtract.', ans(res), pic, read=f'{words(txt(terms[0]))} minus {words(txt(terms[1]))}. What is the answer?',
              mis=f'{abs(terms[0][1] - terms[1][1])}/{abs(b - a) or b}: subtracted the denominators. {abs(terms[0][1] - terms[1][1])}/{b}: did not change to {ORD[b][1]} first.',
              say=f'Change to {ORD[b][1]} first: {conv}. Then subtract the numerators.', stuck=f'Shade the first fraction on a bar in {ORD[b][1]}, cross out the second. Reteach: subtract fractions.',
              ell=ELL_FR, t2='Use a fraction strip in ' + ORD[b][1] + ': shade, cross out, count what is left.',
              calc=dict(k='fop', terms=[list(t) for t in terms], ops=[MINUS], mixed=True),
              steps=[S('Make the denominators the same.', conv), S('Subtract the numerators.', f'{A}/{b} − {B}/{b} = {A - B}/{b}'), S('The answer.', res)])


def addsubsame(skill, g, level, rng):
    sup = level == 'Support'
    if sup:
        d = rng.choice([3, 4, 5, 6]); kind = rng.choice(['add', 'sub'])
    else:
        d = rng.randint(3, 12); kind = rng.choice(['add', 'sub', 'whole', 'three'])
    if kind == 'add':
        x = rng.randint(2, d - 1); y = rng.randint(d - x + 1, d - 1) if d - x + 1 <= d - 1 else d - 1
        if x + y <= d: x, y = d - 1, 2 if d > 2 else 1
        terms, ops = [(0, x, d), (0, y, d)], ['+']
    elif kind == 'sub':
        x = rng.randint(d + 1, 2 * d - 1 if sup else 3 * d - 1); y = rng.randint(1, d - 1)
        if x - y == d: y = y - 1 if y > 1 else y + 1
        terms, ops = [(0, x, d), (0, y, d)], [MINUS]
    elif kind == 'whole':
        w = rng.randint(2, 4); y = rng.randint(1, d - 1)
        terms, ops = [(w, 0, d), (0, y, d)], [MINUS]
    else:
        ns = [rng.randint(1, d - 1) for _ in range(3)]
        if sum(ns) % d == 0: ns[0] = ns[0] % (d - 1) + 1 if ns[0] < d - 1 else 1
        terms, ops = [(0, n, d) for n in ns], ['+', '+']
    v = V(terms[0])
    for o, t in zip(ops, terms[1:]): v = v + V(t) if o == '+' else v - V(t)
    if (v * d) % d == 0 or v <= 0: return addsubsame(skill, g, level, rng)
    res = fmt(v, d, True)
    parts = [part(terms[0])]
    for o, t in zip(ops, terms[1:]): parts += [o, part(t)]
    pic = expr(parts + ['='], 40 if sup else 46)
    N0 = int(V(terms[0]) * d)
    if sup:
        nb = -(-max(N0, int(v * d)) // d)
        if ops[0] == '+': pic = P.vstack(pic, P.bars(d, nb, [(N0, P.SHADE), (terms[1][1], P.SHADE2)], w=360, h=46, gap=10))
        else: pic = P.vstack(pic, P.bars(d, nb, [(N0, P.SHADE)], cross=range(N0 - terms[1][1], N0), w=360, h=46, gap=10))
    tot = int(v * d)
    return mk(skill, g, level, 'Add.' if ops[0] == '+' else 'Subtract.', ans(res), pic,
              read=' '.join(words(txt(t)) + (' plus' if o == '+' else ' minus' if o else '') for t, o in zip(terms, ops + [''])) + '. What is the answer?'
              + (' Write a mixed number.' if tot > d else ''),
              mis=f'{tot}/{d * len(terms)}: {"added" if ops[0] == "+" else "subtracted"} the denominators too. {tot}/{d}: did not write it as a mixed number.' if tot > d else
                  f'{tot}/0 or {tot}/{2 * d}: changed the denominator. The denominator stays {d}.',
              say=f'Same denominator: {"add" if ops[0] == "+" else "subtract"} the numerators. {d}/{d} is 1 whole.',
              stuck=f'Use bars in {ORD[d][1]}. Fill one bar before you start the next. Reteach: add and subtract fractions with the same denominator.',
              ell=f'Say the fractions in words: the word "{ORD[d][1]}" stays the same.', t2=T2_STRIP,
              calc=dict(k='fop', terms=[list(t) for t in terms], ops=ops, mixed=True),
              steps=([S(f'Write the whole number in {ORD[d][1]}.', f'{terms[0][0]} = {N0}/{d}')] if kind == 'whole' else [])
              + [S(f'The denominator stays {d}. Work with the numerators.', f'{tot}/{d}'), S(f'{d}/{d} is 1 whole.', res)])


def mixedop(skill, g, level, rng):
    """Add to / subtract from a mixed number, two mixed numbers, breaking a whole."""
    sup = level == 'Support'
    add = skill in ('g4addtomix', 'g4add2mix')
    for _ in range(2000):
        if sup:
            d = rng.choice([3, 4, 5, 6, 8]); a = b = d; m = 1
        else:
            if rng.random() < .35: d = rng.randint(3, 12); a = b = d; m = 1
            else: a, b = rng.choice(REL_CORE); m = b // a; d = b
        w1 = rng.randint(1, 3 if sup else 6); n1 = rng.randint(1, a - 1)
        if skill == 'g4addtomix':
            if rng.random() < .3: t2 = (rng.randint(1, 3 if sup else 6), 0, d)
            else: t2 = (0, rng.randint(1, b - 1), b)
        elif skill == 'g4subfrommix':
            if rng.random() < .3: t2 = (rng.randint(1, w1), 0, d) if w1 > 1 else (0, rng.randint(1, b - 1), b)
            else: t2 = (0, rng.randint(1, b - 1), b)
        elif skill == 'g4subbreak':
            t2 = (0, rng.randint(1, b - 1), b)
        else:
            t2 = (rng.randint(1, 3 if sup else 5), rng.randint(1, b - 1), b)
            if not add and t2[0] > w1: continue
        t1 = (w1, n1, a)
        if rng.random() < .5 and not sup and a != b and skill in ('g4add2mix', 'g4sub2mix'):
            t1, t2 = (w1, rng.randint(1, b - 1), b), (t2[0], rng.randint(1, a - 1), a)
        f1 = Fraction(t1[1], t1[2]); f2 = Fraction(t2[1], t2[2])
        v = V(t1) + V(t2) if add else V(t1) - V(t2)
        if v <= 0 or (v * d).denominator != 1: continue
        if (v * d) % d == 0: continue
        exch = (f1 + f2 >= 1) if add else (f2 > f1)
        if skill in ('g4addtomix', 'g4subfrommix') and exch: continue
        if skill == 'g4subbreak' and not exch: continue
        if skill == 'g4add2mix' and sup and exch: continue
        if skill == 'g4sub2mix' and (sup and exch or V(t1) - V(t2) < 1 and not sup and rng.random() < .7): continue
        if skill == 'g4subbreak' and sup and t1[0] > 3: continue
        break
    if not t1[1] or not t2[1]:                      # "4 1/3 + 2": one fraction, so its denominator stays
        d = a = b = t1[2] if t1[1] else t2[2]; m = 1
        t1, t2 = ((t[0], t[1], d if not t[1] else t[2]) for t in (t1, t2))
    op = '+' if add else MINUS
    res = fmt(v, d, True)
    pic = expr([part(t1), op, part(t2), '='], 40 if sup else 44)
    if sup:
        N1, N2 = int(V(t1) * d), int(V(t2) * d)
        nb = -(-max(N1, N1 + N2 if add else N1) // d)
        if nb <= 4:
            bar = P.bars(d, nb, [(N1, P.SHADE), (N2, P.SHADE2)] if add else [(N1, P.SHADE)], cross=() if add else range(N1 - N2, N1), w=340, h=40, gap=8)
            pic = P.vstack(pic, bar)
    conv = []
    if t1[2] != t2[2]:
        lo = t1 if t1[2] < t2[2] else t2
        conv = [S(f'Make the denominators the same.', f'{lo[1]}/{lo[2]} = {lo[1] * d // lo[2]}/{d}')]
    fsum = f1 + f2 if add else f1 - f2
    if add:
        body = [S('Add the wholes.', f'{t1[0]} + {t2[0]} = {t1[0] + t2[0]}'), S('Add the fractions.', fmt(fsum, d, False))]
        if not f1 or not f2: body[1] = S('The fraction stays.', fmt(fsum, d, False))
        if fsum >= 1: body.append(S(f'{d}/{d} is 1 more whole.', res))
    else:
        if exch: body = [S('Break 1 whole into ' + ORD[d][1] + '.', f'{t1[0]} {int(f1 * d)}/{d} = {t1[0] - 1} {int(f1 * d) + d}/{d}')]
        else: body = []
        body += [S('Subtract the wholes.', f'{t1[0] - (1 if exch else 0)} − {t2[0]} = {t1[0] - (1 if exch else 0) - t2[0]}'),
                 S('Subtract the fractions.', f'{int(f1 * d) + (d if exch else 0)}/{d} − {int(f2 * d)}/{d} = {int((f1 - f2) * d) + (d if exch else 0)}/{d}')]
        if not f2: body[-1] = S('No fraction to take away. The fraction stays.', fmt(f1, d, False))
    body.append(S('The answer.', res))
    word = 'Add.' if add else 'Subtract.'
    lead = {'g4addtomix': 'the wholes stay', 'g4add2mix': 'add the wholes, then the fractions', 'g4subfrommix': 'subtract the wholes or the fractions',
            'g4subbreak': 'break 1 whole into ' + ORD[d][1], 'g4sub2mix': 'subtract the wholes, then the fractions'}[skill]
    wrong = (f'{t1[0] + t2[0]} {t1[1] + t2[1]}/{t1[2] + t2[2]}: added the denominators.' if add else
             f'{abs(t1[0] - t2[0])} {abs(int(f1 * d) - int(f2 * d))}/{d}: took the smaller fraction from the bigger one (did not break a whole).' if exch else
             f'{int(f1 * d) - int(f2 * d)}/{d}: dropped the whole number.')
    return mk(skill, g, level, word, ans(res), pic, read=f'{words(txt(t1))} {"plus" if add else "minus"} {words(txt(t2))}. What is the answer?',
              mis=wrong + (f' Forgot to change {ORD[min(t1[2], t2[2])][1]} to {ORD[d][1]}.' if t1[2] != t2[2] else ''),
              say=f'Same denominators first. Then {lead}.', stuck=f'Break apart the mixed numbers into wholes and parts on bars. Reteach: {"add" if add else "subtract"} with mixed numbers.',
              ell='Point: "wholes", "fractions". Students say the mixed numbers: "2 and 3 fifths".', t2=f'Use fraction bars in {ORD[d][1]}: whole bars for the wholes.',
              calc=dict(k='fop', terms=[list(t1), list(t2)], ops=[op], mixed=True), steps=conv + body)


def decomp(skill, g, level, rng):
    sup = level == 'Support'
    if sup or rng.random() < .6:
        d = rng.choice([4, 5, 6, 8]) if sup else rng.randint(5, 12)
        n = rng.randint(3, d - 1); x = rng.randint(1, n - 1)
        three = not sup and n - x >= 2 and rng.random() < .4
        if three:
            y = rng.randint(1, n - x - 1); terms = [(0, x, d), (0, y, d)]
        else: terms = [(0, x, d)]
        miss = n - sum(t[1] for t in terms)
        parts = [('f', n, d), '=']
        for t in terms: parts += [part(t), '+']
        parts += ['?']
        pic = expr(parts, 40 if sup else 44)
        if sup: pic = P.vstack(pic, P.bars(d, 1, [(x, P.SHADE), (miss, P.SHADE2)], w=360, h=50))
        return mk(skill, g, level, 'Complete.', ans(f'{miss}/{d}'), pic, read=f'{fw(n, d)} equals ' + ' plus '.join(fw(t[1], d) for t in terms) + ' plus what?',
                  mis=f'{miss}/{d - x}: changed the denominator. {n + x}/{d}: added, not found the missing part.',
                  say=f'The parts add up to {n}/{d}. The denominator stays {d}.', stuck=f'Color a bar in {d} parts: {x} in one color, the rest of the {n} in another. Reteach: decompose fractions.',
                  ell='Point: "part", "part", "whole". Students say the sum aloud.', t2=T2_STRIP,
                  calc=dict(k='miss_sum', whole=[0, n, d], parts=[list(t) for t in terms], den=d),
                  steps=[S(f'The parts make {n}/{d}.', f'{n}/{d}'), S('Find the missing numerator.', f'{n} − {sum(t[1] for t in terms)} = {miss}'), S('The missing part.', f'{miss}/{d}')])
    d = rng.choice([3, 4, 5, 6, 8]); w = rng.randint(1, 3); n = rng.randint(1, d - 1)
    parts = [('m', w, n, d), '='] + sum([[('f', d, d), '+'] for _ in range(w)], []) + ['?']
    return mk(skill, g, level, 'Complete.', ans(f'{n}/{d}'), expr(parts, 40),
              read=f'{w} and {fw(n, d)} equals ' + ' plus '.join([fw(d, d)] * w) + ' plus what?',
              mis=f'{w}/{d}: wrote the wholes. {w * d + n}/{d}: wrote the whole number as one fraction.',
              say=f'Each {d}/{d} is 1 whole. What is left after the wholes?', stuck='Draw the wholes as full bars, then the part. Reteach: decompose a mixed number.',
              ell='Point: "whole", "part".', t2=T2_STRIP, calc=dict(k='miss_sum', whole=[w, n, d], parts=[[0, d, d]] * w, den=d),
              steps=[S(f'{d}/{d} is 1 whole.', ' + '.join([f'{d}/{d}'] * w) + f' = {w}'), S('The part left.', f'{n}/{d}')])


# ---------------------------------------------------------------- multiply fractions by a whole number
def mulfr(skill, g, level, rng):
    sup = level == 'Support'
    if skill == 'g4mulmix':
        if sup:
            d = rng.choice([4, 5, 6, 8]); k = rng.randint(2, 3); w = rng.randint(1, 2); n = rng.randint(1, (d - 1) // k)
        else:
            while True:
                d = rng.randint(3, 10); k = rng.randint(2, 5); w = rng.randint(1, 4); n = rng.randint(1, d - 1)
                if (k * n) % d: break
        t = (w, n, d)
    else:
        unit = skill == 'g4mulunit'
        if sup:
            d = rng.choice([4, 5, 6, 8, 10]); n = 1 if unit else rng.randint(2, 3); k = rng.randint(2, max(2, min(4, (d - 1) // n)))
            if k * n >= d: k = 2; d = max(d, 2 * n + 1)
        else:
            d = rng.randint(3, 12); n = 1 if unit else rng.choice([x for x in range(2, d) if gcd(x, d) == 1] or [2])
            k = rng.randint(2, 12)
            if (k * n) % d == 0: k += 1
        t = (0, n, d)
    v = k * V(t)
    over = v > 1
    res = fmt(v, d, True)
    if sup:
        rep = []
        for i in range(k): rep += [part(t), '+'] if i < k - 1 else [part(t), '=']
        pic = expr(rep, 36 if k <= 3 else 32)
        prompt = f'Find {k} × {txt(t)}.'
    else:
        pic = expr([str(k), '×', part(t), '='] if rng.random() < .5 else [part(t), '×', str(k), '='], 46)
        prompt = 'Multiply.'
    n_ = int(k * t[1])
    return mk(skill, g, level, prompt, ans(res), pic, read=f'{k} times {words(txt(t))}. What is the answer?' + (' Write a mixed number.' if over and not sup else ''),
              mis=f'{n_}/{k * d}: multiplied the denominator too.' + (f' {int(v * d)}/{d}: did not write it as a mixed number.' if over and t[0] == 0 else '')
              + (f' {k * t[0]} {t[1]}/{d}: multiplied only the whole.' if t[0] else ''),
              say=f'Multiply the numerator by {k}. The denominator stays {d}.' + (' Multiply the whole and the fraction, then add.' if t[0] else ''),
              stuck=f'Write it as an addition: {" + ".join([txt(t)] * min(k, 4))}{" ..." if k > 4 else ""}. Reteach: multiply fractions by a whole number.',
              ell=f'Say "{k} groups of {words(txt(t))}". Students repeat and count the parts.', t2='Use fraction pieces: make the same piece ' + str(k) + ' times.',
              calc=dict(k='mul', t=list(t), by=k, mixed=True),
              steps=([S('Break apart the mixed number.', f'{k} × {t[0]} = {k * t[0]}, {k} × {t[1]}/{d} = {k * t[1]}/{d}')] if t[0] else
                     [S('Multiply the numerator.', f'{k} × {t[1]} = {k * t[1]}'), S(f'The denominator stays {d}.', f'{k * t[1]}/{d}')])
              + [S('The answer.', res)])


# ---------------------------------------------------------------- fractions of amounts
def fracof(skill, g, level, rng):
    sup = level == 'Support'
    if sup:
        d = rng.choice([2, 3, 4, 5]); per = rng.randint(2, 6); k = rng.choice([x for x in range(1, d) if gcd(x, d) == 1])
    else:
        d = rng.randint(3, 10); per = rng.randint(3, 12); k = rng.choice([x for x in range(1, d) if gcd(x, d) == 1])
    n = d * per
    steps = [S(f'Find 1/{d}: divide by {d}.', f'{n} ÷ {d} = {per}')] + ([S(f'Multiply by {k}.', f'{per} × {k} = {per * k}')] if k > 1 else []) + [S(f'{k}/{d} of {n} = {per * k}.', per * k)]
    common = dict(mis=f'{per}: found 1/{d} only. {n // k if k > 1 and n % k == 0 else n - per}: divided by the wrong number.',
                  say='Divide by the denominator, multiply by the numerator.', stuck=f'Draw a bar in {d} equal parts and write {n} above it. Reteach: fractions of an amount.',
                  ell='Point: "whole", "equal parts", "1 part". Students say "1 part is ...".', t2=f'Share {n} counters into {d} equal groups, then take {k}.')
    if skill == 'g4fracop':
        if sup:
            pic = base.D.groups(n, d, rng.choice(['counter', 'star', 'apple'])) if n <= 20 else P.amount_bar(n, d, k)
            return mk(skill, g, level, f'Find {k}/{d} × {n}.', ans(str(per * k)), pic, read=f'{fw(k, d)} times {n}. What is the answer?',
                      calc=dict(k='of', n=n, d=d, num=k), steps=steps, **common)
        pic = expr([('f', k, d), '×', str(n), '='] if rng.random() < .5 else [str(n), '×', ('f', k, d), '='], 46)
        return mk(skill, g, level, 'Multiply.', ans(str(per * k)), pic, read=f'{fw(k, d)} times {n}. What is the answer?',
                  calc=dict(k='of', n=n, d=d, num=k), steps=[S(f'{k}/{d} × {n} is the same as {k}/{d} of {n}.')] + steps, **common)
    if skill == 'g4calcqty' and not sup:
        name = rng.choice(NAMES); mode = rng.choice(['part', 'left'])
        thing = rng.choice([('students', 'walk to school'), ('books', 'are new'), ('cars', 'are white'), ('balloons', 'are red')])
        if mode == 'part':
            return mk(skill, g, level, f'There are {n} {thing[0]}. {k}/{d} of them {thing[1]}. How many {thing[0]} {thing[1]}?', ans(str(per * k)),
                      focus=False, calc=dict(k='of', n=n, d=d, num=k), steps=steps, **common)
        return mk(skill, g, level, f'{name} has {n} stickers. {name} gives away {k}/{d} of them. How many are left?', ans(str(n - per * k)), focus=False,
                  calc=dict(k='of', n=n, d=d, num=k, left=True), steps=steps + [S('Take them away from the whole.', f'{n} − {per * k} = {n - per * k}')],
                  **{**common, 'mis': f'{per * k}: found the stickers given away, not the ones left. {per}: found 1/{d} only.'})
    if sup:
        return mk(skill, g, level, f'Find {k}/{d} of {n}.', ans(str(per * k)), P.amount_bar(n, d, k), read=f'Find {fw(k, d)} of {n}.',
                  calc=dict(k='of', n=n, d=d, num=k), steps=steps, **common)
    return mk(skill, g, level, f'Find {k}/{d} of {n}.', ans(str(per * k)), focus=False, read=f'Find {fw(k, d)} of {n}.',
              calc=dict(k='of', n=n, d=d, num=k), steps=steps, **common)


def findwhole(skill, g, level, rng):
    sup = level == 'Support'
    if sup:
        d = rng.choice([2, 3, 4, 5]); k = 1 if rng.random() < .6 else min(2, d - 1); per = rng.randint(2, 9)
    else:
        d = rng.randint(3, 10); k = rng.choice([x for x in range(1, d) if gcd(x, d) == 1]); per = rng.randint(3, 15)
    part_ = k * per; whole = d * per
    prompt = f'{k}/{d} of a number is {part_}. Find the whole.'
    return mk(skill, g, level, prompt, ans(str(whole)), P.whole_bar(d, k, part_) if sup else '', focus=sup,
              read=f'{fw(k, d)} of a number is {part_}. Find the whole number.',
              mis=f'{per}: found 1 part, not the whole. {part_ * d}: multiplied {part_} by {d} (that is {k} parts × {d}).' if k > 1 else f'{per}: wrote 1 part. {part_ // d if part_ % d == 0 else part_ + d}: divided, not multiplied.',
              say=f'{part_} is {k} part{"s" if k > 1 else ""}. Find 1 part, then all {d} parts.', stuck=f'Draw a bar in {d} parts; write {part_} under the {k} shaded part{"s" if k > 1 else ""}. Reteach: find the whole.',
              ell='Point: "part", "whole". Students say "1 part is ...".', t2='Use a bar model with a counter in each part.',
              calc=dict(k='whole', d=d, num=k, part=part_),
              steps=([S('Find 1 part.', f'{part_} ÷ {k} = {per}')] if k > 1 else [S('1 part is', per)]) + [S(f'The whole is {d} parts.', f'{per} × {d} = {whole}')])


# ---------------------------------------------------------------- decimals: place value and decimal fractions
def dec2dp(skill, g, level, rng):
    sup = level == 'Support'
    if sup:
        if rng.random() < .5:
            k = rng.randint(3, 97)
            if k % 10 == 0: k += 3
            return mk(skill, g, level, 'Write the shaded part as a decimal.', ans(dstr(D(k, 2))), P.hgrid(k), minh=26,
                      read='The square is 1 whole. Write the shaded part as a decimal.',
                      mis=f'{dstr(D(k % 10 * 10 + k // 10, 2))}: swapped the tenths and the hundredths. {k}: forgot the decimal point.',
                      say='Each column is 1 tenth. Each small square is 1 hundredth.', stuck='Count the full columns (tenths), then the single squares. Reteach: hundredths.',
                      ell=ELL_DEC, t2=T2_PV, calc=dict(k='grid', n=k, den=100, out='dec'),
                      steps=[S('Count the full columns: tenths.', k // 10), S('Count the other squares: hundredths.', k % 10), S('Write the decimal.', dstr(D(k, 2)))])
        o, t, h = rng.randint(0, 3), rng.randint(0, 9), rng.randint(1, 9)
        num = o * 100 + t * 10 + h
        return mk(skill, g, level, 'Write the number.', ans(dstr(D(num, 2))), P.pvchart(['O', 't', 'h'], [o, t, h]),
                  mis=f'{o}.{h}{t}: swapped the tenths and the hundredths.' + (f' {o}.{h}: missed the 0 tenths.' if t == 0 else ''),
                  say='Count the counters in each column. Write a digit for every column.', stuck='Write the digits under the chart, then put the point after the ones. Reteach: decimals to 2 places.',
                  ell=ELL_DEC, t2=T2_PV, calc=dict(k='pv', cols=['O', 't', 'h'], counts=[o, t, h]),
                  steps=[S('Ones, tenths, hundredths.', f'{o}, {t}, {h}'), S('Write the number.', dstr(D(num, 2)))])
    o, t, h = rng.randint(0, 9), rng.randint(0, 9), rng.randint(1, 9)
    if rng.random() < .3: t = 0
    num = o * 100 + t * 10 + h
    if rng.random() < .5:
        return mk(skill, g, level, f'Write the number: {pl(o, "ones")}, {pl(t, "tenths")} and {pl(h, "hundredths")}.', ans(dstr(D(num, 2))), focus=False,
                  mis=f'{o}.{h}: missed the 0 tenths.' if t == 0 else f'{o}.{h}{t}: swapped the tenths and the hundredths.',
                  say='Ones, then the point, then tenths, then hundredths.', stuck='Write the digits in a place value chart first. Reteach: decimals to 2 places.',
                  ell=ELL_DEC, t2=T2_PV, calc=dict(k='pv', cols=['O', 't', 'h'], counts=[o, t, h]),
                  steps=[S('Ones, tenths, hundredths.', f'{o}, {t}, {h}'), S('Write the number.', dstr(D(num, 2)))])
    dig = rng.randint(1, 9)
    place = rng.choice(['t', 'h'])
    t2_, h2 = (dig, rng.randint(1, 9)) if place == 't' else (rng.randint(0, 9), dig)
    while dig in (o,) or (place == 'h' and t2_ == dig) or (place == 't' and h2 == dig): dig = dig % 9 + 1; t2_, h2 = (dig, h2) if place == 't' else (t2_, dig)
    s = f'{o}.{t2_}{h2}'
    names = {'O': pl(dig, 'ones'), 't': pl(dig, 'tenths'), 'h': pl(dig, 'hundredths')}
    opts = [names['O'], names['t'], names['h']]
    right = ['O', 't', 'h'].index(place)
    return mk(skill, g, level, f'What is the value of the {dig} in {s}?', {'type': 'choice', 'options': opts, 'right': right}, focus=False,
              mis='Tenths: read the first digit after the point as the hundredths, or the other way round.',
              say='After the point: tenths first, then hundredths.', stuck='Put the number in a place value chart. Reteach: decimals to 2 places.',
              ell=ELL_DEC, t2=T2_PV, calc=dict(k='digit', s=s, dig=dig, opts=['O', 't', 'h']),
              steps=[S('Find the digit in the chart.', s), S('Its place.', opts[right])])


def eqdec(skill, g, level, rng):
    """tenths, hundredths, and halves/quarters/fifths as decimals."""
    sup = level == 'Support'
    if skill == 'g4eqtenths':
        if sup:
            k = rng.randint(1, 9)
            return mk(skill, g, level, 'Write the shaded part as a decimal.', ans(dstr(D(k, 1))), base.D.bar(10, k),
                      read='The bar is 1 whole. Write the shaded part as a decimal.',
                      mis=f'{k}: forgot the decimal point. 0.{k}0 is right too but not needed. 1.{k}: wrote a 1 for the whole.',
                      say='The bar has 10 equal parts. Each part is 1 tenth: 0.1.', stuck='Count the shaded parts: that many tenths. Reteach: tenths as decimals.',
                      ell=ELL_DEC, t2=T2_PV, calc=dict(k='bar10', n=k),
                      steps=[S('Count the shaded tenths.', k), S(f'{k}/10 = 0.{k}.', f'0.{k}')])
        kind = rng.choice(['f2d', 'm2d', 'd2f'])
        k = rng.randint(1, 9); w = rng.randint(1, 9)
        if kind == 'f2d':
            return mk(skill, g, level, 'Write as a decimal.', ans(dstr(D(k, 1))), expr([('f', k, 10), '=']), read=f'Write {fw(k, 10)} as a decimal.',
                      mis=f'0.0{k}: wrote hundredths. {k}.0: wrote ones.', say='Tenths go in the first place after the point.', stuck='Write it in a place value chart. Reteach: tenths as decimals.',
                      ell=ELL_DEC, t2=T2_PV, calc=dict(k='f2d', t=[0, k, 10]), steps=[S(f'{k} tenths.', f'{k}/10'), S('The first place after the point.', f'0.{k}')])
        if kind == 'm2d':
            return mk(skill, g, level, 'Write as a decimal.', ans(dstr(w + D(k, 1))), expr([('m', w, k, 10), '=']), read=f'Write {w} and {fw(k, 10)} as a decimal.',
                      mis=f'{w}.0{k}: wrote hundredths. 0.{k}: dropped the whole.', say='The whole number goes before the point, the tenths after it.',
                      stuck='Write the wholes in the ones column and the tenths in the tenths column. Reteach: tenths as decimals.',
                      ell=ELL_DEC, t2=T2_PV, calc=dict(k='f2d', t=[w, k, 10]), steps=[S(f'{w} ones and {k} tenths.'), S('Write the decimal.', f'{w}.{k}')])
        return mk(skill, g, level, f'Write 0.{k} as a fraction.', ans(f'{k}/10'), focus=False, read=f'Write 0 point {k} as a fraction.',
                  mis=f'{k}/100: wrote hundredths. 1/{k}: wrote it upside down.', say='0.1 is 1 tenth. The denominator is 10.',
                  stuck='Say the decimal in words: "... tenths". Reteach: tenths as fractions.', ell=ELL_DEC, t2=T2_PV,
                  calc=dict(k='d2f', s=f'0.{k}'), steps=[S(f'0.{k} is {k} tenths.', f'{k}/10')])
    if skill == 'g4eqhund':
        if sup:
            k = rng.randint(2, 98)
            return mk(skill, g, level, 'Write the shaded part as a decimal.', ans(dstr(D(k, 2))), P.hgrid(k), minh=26,
                      read='The square is 1 whole. Write the shaded part as a decimal.',
                      mis=f'{k}: forgot the decimal point. 0.{k}0: wrote thousandths.' if k >= 10 else f'0.{k}: wrote {k} tenths, not {k} hundredths.',
                      say='100 small squares make 1 whole. Each square is 0.01.', stuck='Count the full columns (tenths), then the single squares. Reteach: hundredths as decimals.',
                      ell=ELL_DEC, t2=T2_PV, calc=dict(k='grid', n=k, den=100, out='dec'),
                      steps=[S(f'{k} of 100 squares are shaded.', f'{k}/100'), S('Write the decimal.', dstr(D(k, 2)))])
        kind = rng.choice(['f2d', 'f2d', 'm2d', 'd2f'])
        k = rng.randint(1, 99); w = rng.randint(1, 9)
        if k % 10 == 0: k += 1
        if kind == 'f2d':
            return mk(skill, g, level, 'Write as a decimal.', ans(dstr(D(k, 2))), expr([('f', k, 100), '=']), read=f'Write {k} hundredths as a decimal.',
                      mis=f'0.{k}0: wrote thousandths.' if k >= 10 else f'0.{k}: wrote {k} tenths.', say='Hundredths fill 2 places after the point.',
                      stuck='Write it in a place value chart: tenths, hundredths. Reteach: hundredths as decimals.', ell=ELL_DEC, t2=T2_PV,
                      calc=dict(k='f2d', t=[0, k, 100]), steps=[S(f'{k} hundredths.', f'{k}/100'), S('2 places after the point.', dstr(D(k, 2)))])
        if kind == 'm2d':
            return mk(skill, g, level, 'Write as a decimal.', ans(dstr(w + D(k, 2))), expr([('m', w, k, 100), '=']), read=f'Write {w} and {k} hundredths as a decimal.',
                      mis=f'{w}.{k}0 or {w}.{k}: put the hundredths in the wrong places.' if k < 10 else f'0.{k}: dropped the whole.',
                      say='Wholes before the point. Hundredths fill 2 places after it.', stuck='Write it in a place value chart. Reteach: hundredths as decimals.',
                      ell=ELL_DEC, t2=T2_PV, calc=dict(k='f2d', t=[w, k, 100]), steps=[S(f'{w} ones and {k} hundredths.'), S('Write the decimal.', dstr(w + D(k, 2)))])
        s = dstr(D(k, 2))
        return mk(skill, g, level, f'Write {s} as a fraction.', ans(f'{k}/100'), focus=False, read=f'Write {s} as a fraction.',
                  mis=f'{k}/10: wrote tenths.', say='2 places after the point: hundredths. The denominator is 100.',
                  stuck='Say the decimal in words: "... hundredths". Reteach: hundredths as fractions.', ell=ELL_DEC, t2=T2_PV,
                  calc=dict(k='d2f', s=s), steps=[S(f'{s} is {k} hundredths.', f'{k}/100')])
    # g4eqfd: halves, quarters, fifths (and twentieths, twenty-fifths on Core)
    if sup:
        n, d = rng.choice([(1, 2), (1, 4), (3, 4), (1, 5), (2, 5), (3, 5), (4, 5)])
        k = 100 * n // d
        return mk(skill, g, level, f'Write {n}/{d} as a decimal.', ans(dstr(Fraction(n, d))), P.hgrid(k), minh=26,
                  read=f'{fw(n, d)} of the square is shaded. Write {fw(n, d)} as a decimal.',
                  mis=f'0.{d} or {n}.{d}: wrote the digits of the fraction. {k}: forgot the point.', say=f'Count the shaded squares: {k} hundredths.',
                  stuck='Count the columns (tenths) and the squares (hundredths). Reteach: fractions and decimals.', ell=ELL_DEC, t2=T2_PV,
                  calc=dict(k='f2d', t=[0, n, d]), steps=[S(f'{n}/{d} = {k}/100.', f'{k}/100'), S('Write the decimal.', dstr(Fraction(n, d)))])
    n, d = rng.choice([(1, 2), (1, 4), (3, 4), (1, 5), (2, 5), (3, 5), (4, 5), (3, 20), (7, 20), (9, 20), (11, 20), (1, 25), (6, 25), (13, 50), (1, 50)])
    f = 100 // d
    return mk(skill, g, level, 'Write as a decimal.', ans(dstr(Fraction(n, d))), expr([('f', n, d), '=']), read=f'Write {fw(n, d)} as a decimal.',
              mis=f'0.{n}: read the numerator as tenths. 0.{d}: wrote the denominator.', say=f'Make the denominator 100: multiply by {f}.',
              stuck=f'Write {n}/{d} as hundredths first ({n * f}/100). Reteach: equivalent fractions and decimals.', ell=ELL_DEC, t2=T2_PV,
              calc=dict(k='f2d', t=[0, n, d]), steps=[S(f'× {f} on the top and the bottom.', f'{n}/{d} = {n * f}/100'), S('Write the decimal.', dstr(Fraction(n, d)))])


def addth(skill, g, level, rng):
    sup = level == 'Support'
    t = rng.randint(1, 5 if sup else 9); h = rng.randint(1, 9) if sup else rng.randint(1, 99 - 10 * t)
    if h % 10 == 0 and h > 9: h += 1
    if 10 * t + h > 99: h = 99 - 10 * t
    terms = [(0, t, 10), (0, h, 100)]
    if rng.random() < .4: terms.reverse()
    res = f'{10 * t + h}/100'
    pic = expr([part(terms[0]), '+', part(terms[1]), '='], 40 if sup else 46)
    if sup: pic = P.vstack(pic, P.hgrid(10 * t, h, cell=15))
    return mk(skill, g, level, 'Add. Write the answer in hundredths.', ans(res), pic, minh=30 if sup else None,
              read=f'{words(txt(terms[0]))} plus {words(txt(terms[1]))}. Write the answer in hundredths.',
              mis=f'{t + h}/110: added the numerators and the denominators. {t + h}/100: did not rename the tenths.',
              say=f'1 tenth is 10 hundredths. {t}/10 = {10 * t}/100.', stuck='Shade the tenths as columns of a hundred square, then the hundredths. Reteach: tenths and hundredths.',
              ell=ELL_DEC, t2='Use a hundred square: color the tenths in columns and the hundredths as squares.',
              calc=dict(k='fop', terms=[list(x) for x in terms], ops=['+'], mixed=True),
              steps=[S('Rename the tenths as hundredths.', f'{t}/10 = {10 * t}/100'), S('Add the hundredths.', f'{10 * t} + {h} = {10 * t + h}'), S('The answer.', res)])


def comp1(skill, g, level, rng):
    sup = level == 'Support'
    if sup:
        k = rng.choice([rng.randint(1, 9) * 10, rng.randint(11, 89)])
        return mk(skill, g, level, 'How much more makes 1?', ans(dstr(D(100 - k, 2))), P.hgrid(k), minh=26,
                  read='The square is 1 whole. How much more makes 1? Write a decimal.',
                  mis=f'{dstr(D(k, 2))}: wrote the shaded part. {dstr(D(110 - k, 2)) if k % 10 else ""}: the tenths make 9, not 10, when there are hundredths.'.replace(' : ', ' '),
                  say='Count the white squares. 100 hundredths make 1.', stuck='Count the white columns, then the white squares. Reteach: complements to 1.',
                  ell='Point: "shaded", "white", "1 whole".', t2='Use a hundred square: shade the rest with another color, counting.',
                  calc=dict(k='comp', s=dstr(D(k, 2)), grid=k), steps=[S('The shaded part.', dstr(D(k, 2))), S('The white part makes 1.', f'1 − {dstr(D(k, 2))} = {dstr(D(100 - k, 2))}')])
    dp = rng.choice([1, 2, 2, 3])
    k = rng.randint(1, 10 ** dp - 1)
    if k % 10 == 0 and dp > 1: k += 1
    s = dstr(D(k, dp))
    if rng.random() < .5:
        prompt, read = f'{s} + ? = 1', f'{s} plus what equals 1?'
    else:
        prompt, read = f'1 {MINUS} {s} =', f'1 minus {s} equals what?'
    r = dstr(1 - D(k, dp))
    return mk(skill, g, level, prompt, ans(r), focus=False, read=read,
              mis=f'{dstr(D(10 ** dp + 10 - k, dp)) if k % 10 else r}: the last digits make 10, the others make 9.' if dp > 1 else f'{s}: wrote the number given.',
              say=f'Use the bond to {10 ** dp}: {k} + {10 ** dp - k} = {10 ** dp}.', stuck=f'Think of {s} as {k} {["", "tenths", "hundredths", "thousandths"][dp]}. Reteach: complements to 1.',
              ell='Say "1 whole" and point to a full hundred square.', t2='Use a hundred square or a 0 to 1 number line.',
              calc=dict(k='comp', s=s), steps=[S(f'{s} is {k} {["", "tenths", "hundredths", "thousandths"][dp]}.'), S(f'Bond to {10 ** dp}.', f'{10 ** dp} − {k} = {10 ** dp - k}'), S('The answer.', r)])


def known(skill, g, level, rng):
    sup = level == 'Support'
    add = rng.random() < .55
    if sup:
        dp = 1; a = rng.randint(1, 8); b = rng.randint(1, 9 - a) if add else rng.randint(1, a - 1) if a > 1 else 1
        if not add and a == 1: a, b = 5, 2
    else:
        dp = rng.choice([1, 2, 2, 2])
        if dp == 1: a = rng.randint(2, 8); b = rng.randint(1, 9 - a) if add else rng.randint(1, a - 1)
        else:
            while True:
                a = rng.randint(11, 89); b = rng.randint(11, 89)
                if (add and a + b <= 99) or (not add and b < a): break
    op = '+' if add else MINUS
    r = a + b if add else a - b
    sa, sb, sr = dstr(D(a, dp)), dstr(D(b, dp)), dstr(D(r, dp))
    pic = ''
    if sup:
        pic = P.hgrid(10 * a, 10 * b, cell=15) if add else P.hgrid(10 * a, cross=10 * b, cell=15)
    return mk(skill, g, level, f'{a} {op} {b} = {r}. So {sa} {op} {sb} =', ans(sr), pic, minh=24 if sup else None, focus=bool(pic),
              read=f'{a} {"plus" if add else "minus"} {b} equals {r}. So {sa} {"plus" if add else "minus"} {sb} equals what?',
              mis=f'{dstr(D(r, dp + 1))} or {dstr(D(r, dp - 1)) if dp > 1 else r}: put the digits in the wrong places.',
              say=f'Same digits, now in {"tenths" if dp == 1 else "hundredths"}.', stuck=f'Say it in words: "{a} {"tenths" if dp == 1 else "hundredths"} {"plus" if add else "minus"} {b} ...". Reteach: known facts with decimals.',
              ell='Point: "tenths", "hundredths". Students read both facts aloud.', t2='Use place value counters: the same counters, worth tenths or hundredths.',
              calc=dict(k='dop', terms=[sa, sb], ops=[op]),
              steps=[S('The known fact.', f'{a} {op} {b} = {r}'), S(f'These are {"tenths" if dp == 1 else "hundredths"}.', f'{sa} {op} {sb} = {sr}')])


def across1(skill, g, level, rng):
    sup = level == 'Support'
    add = rng.random() < .6
    if sup or rng.random() < .6:
        dp = 1
        if add: a = rng.randint(3, 9); b = rng.randint(11 - a, 9)
        else: a = rng.randint(11, 17); b = rng.randint(a - 9, 9)
    else:
        dp = 2
        if add:
            a = rng.randint(41, 95); b = rng.randint(101 - a, 95)
        else:
            a = rng.randint(101, 160); b = rng.randint(a - 99 if a > 99 else 11, 95)
            if b >= a: b = a - 5
    if a % 10 == 0 and dp == 2: a += 1
    op = '+' if add else MINUS
    r = a + b if add else a - b
    sa, sb, sr = dstr(D(a, dp)), dstr(D(b, dp)), dstr(D(r, dp))
    pic = ''
    if sup:
        one = Fraction(1)
        A, B, R = D(a, 1), D(b, 1), D(r, 1)
        hops = [(A, one, f'+{dstr(one - A)}'), (one, R, f'+{dstr(R - one)}')] if add else [(A, one, f'−{dstr(A - one)}'), (one, R, f'−{dstr(one - R)}')]
        pic = P.dline(Fraction(0), Fraction(2), 20, labels=[Fraction(0), Fraction(1), Fraction(2), A], hops=hops, box=R, fs=24)
    return mk(skill, g, level, f'{sa} {op} {sb} =', ans(sr), pic, focus=bool(pic), minh=22 if sup else None,
              read=f'{sa} {"plus" if add else "minus"} {sb} equals what?',
              mis=(f'0.{a + b}: wrote {a + b} tenths after the point. 10 tenths make 1 whole.' if add and dp == 1 else
                   f'{dstr(D(r - 10 ** dp, dp)) if add and r > 10 ** dp else sr}: forgot the 1 whole.') if add else f'{dstr(D(abs(a % 10 ** dp - b), dp))}: took the smaller digits from the bigger ones.',
              say='Make 1 first: jump to 1, then jump the rest.', stuck='Use a number line from 0 to 2 in tenths. Reteach: add and subtract across 1.',
              ell='Point: "1 whole" on the line. Students count the jumps.', t2='Use two ten frames: fill the first one (1 whole), then the second.',
              calc=dict(k='dop', terms=[sa, sb], ops=[op]),
              steps=[S('Jump to 1.', f'{sa} {op} {dstr(abs(1 - D(a, dp)))} = 1'), S('Jump the rest.', f'1 {op} {dstr(abs(D(r, dp) - 1))} = {sr}')])


def coldec(skill, g, level, rng):
    """column addition and subtraction of decimals (same or different numbers of decimal places)."""
    sup = level == 'Support'
    add = skill in ('g4addsame', 'g4adddiff')
    diff = skill in ('g4adddiff', 'g4subdiff')
    for _ in range(500):
        if sup:
            da = db = 1
            if diff: da, db = rng.choice([(2, 1), (1, 2)])
            ia, ib = rng.randint(1, 9), rng.randint(1, 9)
        else:
            da = db = rng.choice([1, 2, 2, 3])
            if diff: da, db = rng.choice([(2, 1), (1, 2), (3, 2), (2, 3), (3, 1), (1, 0), (0, 2)])
            ia, ib = rng.randint(1, 49), rng.randint(1, 49)
        fa, fb = rng.randint(1, 10 ** da - 1) if da else 0, rng.randint(1, 10 ** db - 1) if db else 0
        if (da and fa % 10 == 0) or (db and fb % 10 == 0): continue
        A, B = ia + D(fa, da), ib + D(fb, db)
        if not add and A <= B: A, B, da, db, ia, ib = B, A, db, da, ib, ia
        if A == B: continue
        sa, sb = dstr(A, da), dstr(B, db)
        if sup:
            dpm = max(da, db); ua, ub = int(A * 10 ** dpm), int(B * 10 ** dpm)
            if add and any((ua // 10 ** p % 10) + (ub // 10 ** p % 10) >= 10 for p in range(dpm + 1)): continue
            if not add and any((ua // 10 ** p % 10) < (ub // 10 ** p % 10) for p in range(dpm + 1)): continue
        break
    op = '+' if add else MINUS
    R = A + B if add else A - B
    dpm = max(da, db)
    sr = dstr(R)
    pic = P.column([sa, sb], op, fs=40, ph=dpm if diff else None) if sup else ''
    prompt = (('Add.' if add else 'Subtract.') if sup else f'{sa} {op} {sb} =')
    return mk(skill, g, level, prompt, ans(sr), pic, focus=bool(pic), read=f'{sa} {"plus" if add else "minus"} {sb} equals what?',
              mis=('Lined up the last digits, not the decimal points.' if diff else 'Forgot to exchange 10 in a column for 1 in the next.') +
                  (f' {dstr(R, dpm)} is the same number.' if dstr(R, dpm) != sr else ''),
              say='Line up the decimal points.' + (' Write placeholder zeros so the numbers have the same places.' if diff else '') + (' Exchange when a column has 10 or more.' if add else ' Exchange when you cannot subtract.'),
              stuck='Write the numbers in a place value chart, points in a line. Reteach: ' + ('add' if add else 'subtract') + ' decimals in columns.',
              ell=ELL_DEC, t2=T2_PV, calc=dict(k='dop', terms=[sa, sb], ops=[op]),
              steps=([S('Write placeholder zeros.', f'{dstr(A, dpm)} {op} {dstr(B, dpm)}')] if diff else [])
              + [S('Line up the points. Work from the right.', f'{dstr(A, dpm)} {op} {dstr(B, dpm)}'), S('The answer.', sr)])


def effdec(skill, g, level, rng):
    sup = level == 'Support'
    kind = rng.choice(['wplus', 'wminus'] if sup else ['wplus', 'wminus', 'near'])
    if kind == 'wplus':
        w = rng.randint(2, 6 if sup else 20); x = rng.randint(1, 4 if sup else 8) + (D(rng.randint(1, 9), 1) if sup else D(rng.randint(1, 99), 2))
        terms = [str(w), dstr(x)]
        if rng.random() < .5: terms.reverse()
        r = w + x; op = '+'
        hops = [(Fraction(w), Fraction(w + int(x)), f'+{int(x)}'), (Fraction(w + int(x)), r, f'+{dstr(x - int(x))}')]
    elif kind == 'wminus':
        w = rng.randint(6, 10 if sup else 30); x = rng.randint(1, min(w - 2, 4 if sup else 8)) + (D(rng.randint(1, 9), 1) if sup else D(rng.randint(1, 99), 2))
        terms = [str(w), dstr(x)]; r = w - x; op = MINUS
        hops = [(Fraction(w), Fraction(w - int(x)), f'−{int(x)}'), (Fraction(w - int(x)), r, f'−{dstr(x - int(x))}')]
    else:
        n = rng.randint(2, 9); near = n - D(1, 2) if rng.random() < .6 else n - D(1, 1)
        y = rng.randint(1, 9) + D(rng.randint(1, 9), 1)
        terms = [dstr(near), dstr(y)]; r = near + y; op = '+'; hops = []
    sr = dstr(r)
    pic = ''
    if sup:
        lo, hi = int(min(Fraction(terms[0]) if op == '+' else r, Fraction(terms[0]))), int(max(r, Fraction(terms[0]))) + 1
        lo = min(lo, int(r)); start = Fraction(min(Fraction(t) for t in terms)) if op == '+' else Fraction(terms[0])
        if op == '+':
            big = max(Fraction(t) for t in terms); small = min(Fraction(t) for t in terms)
            hops = [(big, big + int(small), f'+{int(small)}'), (big + int(small), r, f'+{dstr(small - int(small))}')] if int(small) else [(big, r, f'+{dstr(small)}')]
            lo = int(big)
        hi = max(lo + 1, int(max(r, Fraction(terms[0]))) + (0 if max(r, Fraction(terms[0])) == int(max(r, Fraction(terms[0]))) else 1))
        lo = min(lo, int(r))
        pic = P.dline(Fraction(lo), Fraction(hi), hi - lo, labels=[Fraction(v) for v in range(lo, hi + 1)], hops=[h for h in hops if h[0] != h[1]], box=r, fs=24)
    tip = {'wplus': 'Start with the greater number. Add the ones, then the tenths and hundredths.',
           'wminus': 'Subtract the whole number part first, then the decimal part.',
           'near': f'{terms[0]} is close to a whole. Add the whole, then take away the difference.'}[kind]
    return mk(skill, g, level, f'{terms[0]} {op} {terms[1]} =', ans(sr), pic, focus=bool(pic), minh=22 if sup else None,
              read=f'{terms[0]} {"plus" if op == "+" else "minus"} {terms[1]} equals what?',
              mis='Lined up the last digits (added the whole number to the tenths).' if kind != 'near' else 'Forgot to take away the difference after rounding.',
              say=tip, stuck='Draw a number line and make the jumps. Reteach: efficient strategies with decimals.',
              ell='Point to the whole number part and the decimal part. Students say "ones", "tenths".', t2='Use a number line with whole numbers marked.',
              calc=dict(k='dop', terms=terms, ops=[op]),
              steps=[S(tip), S('The answer.', sr)])


def decseq(skill, g, level, rng):
    sup = level == 'Support'
    if sup:
        dp = 1; st = rng.choice([1, 2]); x0 = rng.randint(1, 50)
    else:
        dp = rng.choice([1, 2, 2]); st = rng.choice([1, 2, 3, 4, 5, 6, 9]) if dp == 1 else rng.choice([1, 2, 3, 4, 5, 12, 15, 25])
        x0 = rng.randint(10, 200) if dp == 1 else rng.randint(100, 2000)
    down = rng.random() < (.3 if sup else .45)
    if down: x0 = max(x0, 4 * st + 3)
    step = D(st, dp) * (-1 if down else 1)
    xs = [D(x0, dp) + i * step for i in range(4)]
    cells = [dstr(x, dp) for x in xs[:3]] + ['']
    sr = dstr(xs[3])
    return mk(skill, g, level, 'Find the next term.', ans(sr), P.seq(cells), minh=16,
              read='Find the rule. Find the next term: ' + ', '.join(cells[:3]) + '.',
              mis=f'{dstr(xs[2], dp)}{st}: wrote the digits on, not added. Did not exchange 10 tenths (or hundredths).' if not down else 'Added instead of subtracting.',
              say=f'Find the step between two terms: {"subtract" if down else "add"} {dstr(D(st, dp))}.', stuck='Write the step on each jump. Reteach: decimal sequences.',
              ell='Point: "rule", "term", "next". Students say "add ..." or "subtract ...".', t2='Use a number line in tenths (or hundredths).',
              calc=dict(k='seq', terms=cells[:3]),
              steps=[S('The rule.', f'{"subtract" if down else "add"} {dstr(D(st, dp))}'), S('The next term.', f'{cells[2]} {"−" if down else "+"} {dstr(D(st, dp))} = {sr}')])


def thou(skill, g, level, rng):
    sup = level == 'Support'
    o = rng.randint(0, 2 if sup else 9) if skill == 'g4thpv' else 0
    t, h, th = rng.randint(0, 9), rng.randint(0, 9), rng.randint(1, 9)
    if sup: t, h = rng.randint(1, 6), rng.randint(0, 6); th = rng.randint(1, 6)
    if rng.random() < .3 and not sup: h = 0
    num = o * 1000 + t * 100 + h * 10 + th
    s = dstr(D(num, 3))
    cols = ['O', 't', 'h', 'th']
    chart = P.pvchart(cols, [o, t, h, th])
    common = dict(ell=ELL_DEC + ' Add "thousandths".', t2=T2_PV)
    if skill == 'g4thpv':
        if sup or rng.random() < .5:
            return mk(skill, g, level, 'Write the number.', ans(s), chart, mis=f'{o}.{t}{th}: missed the 0 hundredths.' if h == 0 else f'{o}.{th}{h}{t}: read the chart from the right.',
                      say='Count each column. Write a digit for every column, 0 for an empty one.', stuck='Write the digits under the chart first. Reteach: thousandths on a place value chart.',
                      calc=dict(k='pv', cols=cols, counts=[o, t, h, th]), steps=[S('Ones, tenths, hundredths, thousandths.', f'{o}, {t}, {h}, {th}'), S('Write the number.', s)], **common)
        bits = [pl(o, 'ones')] if o else []
        bits += [pl(t, 'tenths')] if t else []
        bits += [pl(h, 'hundredths')] if h else []
        bits += [pl(th, 'thousandths')]
        return mk(skill, g, level, 'Write the number: ' + ', '.join(bits[:-1]) + (' and ' if len(bits) > 1 else '') + bits[-1] + '.', ans(s), focus=False,
                  mis='Missed a 0 placeholder for an empty place.', say='Write a digit for every place. 0 holds an empty place.', stuck='Write it in a place value chart. Reteach: thousandths.',
                  calc=dict(k='pv', cols=cols, counts=[o, t, h, th]), steps=[S('Ones, tenths, hundredths, thousandths.', f'{o}, {t}, {h}, {th}'), S('Write the number.', s)], **common)
    if skill == 'g4thdec':
        if sup:
            return mk(skill, g, level, 'Write the number as a decimal.', ans(s), chart, mis=f'0.{t}{th}: missed the 0 hundredths.' if h == 0 else '0.' + str(num) + '0: wrote too many places.',
                      say='3 places after the point: tenths, hundredths, thousandths.', stuck='Write a digit under each column. Reteach: thousandths as decimals.',
                      calc=dict(k='pv', cols=cols, counts=[o, t, h, th]), steps=[S('Tenths, hundredths, thousandths.', f'{t}, {h}, {th}'), S('Write the decimal.', s)], **common)
        if rng.random() < .5:
            return mk(skill, g, level, 'Write as a decimal.', ans(s), expr([('f', num, 1000), '=']), read=f'Write {num} thousandths as a decimal.',
                      mis=f'0.{num}0: wrote 4 places.' if num >= 100 else f'0.{num}: wrote too few places.', say='Thousandths fill 3 places after the point.',
                      stuck='Write it in a place value chart. Reteach: thousandths as decimals.', calc=dict(k='f2d', t=[0, num, 1000]),
                      steps=[S(f'{num} thousandths.', f'{num}/1000'), S('3 places after the point.', s)], **common)
        t = t or rng.randint(1, 9)
        num = t * 100 + h * 10 + th; s = dstr(D(num, 3))
        terms = [(0, t, 10), (0, h, 100), (0, th, 1000)]
        terms = [x for x in terms if x[1]]
        parts = []
        for x in terms: parts += [part(x), '+']
        parts[-1] = '='
        return mk(skill, g, level, 'Write the sum as a decimal.', ans(s), expr(parts, 40), read=' plus '.join(words(txt(x)) for x in terms) + '. Write the sum as a decimal.',
                  mis='Missed a 0 for an empty place.', say='Tenths, hundredths, thousandths: one digit in each place.', stuck='Write each fraction in its column of a place value chart. Reteach: thousandths as decimals.',
                  calc=dict(k='fsum2d', terms=[list(x) for x in terms]), steps=[S('One digit in each place.', ', '.join(txt(x) for x in terms)), S('Write the decimal.', s)], **common)
    # g4thfrac
    if sup:
        return mk(skill, g, level, 'Write the number as a fraction.', ans(f'{num}/1000'), chart, mis=f'{num}/100: wrote hundredths.',
                  say=f'The number is {s}: {num} thousandths.', stuck='Write the decimal first, then read it as thousandths. Reteach: thousandths as fractions.',
                  calc=dict(k='pvfrac', cols=cols, counts=[o, t, h, th]), steps=[S('Write the decimal.', s), S(f'{num} thousandths.', f'{num}/1000')], **common)
    if rng.random() < .5:
        return mk(skill, g, level, f'Write {s} as a fraction.', ans(f'{num}/1000'), focus=False, mis=f'{num}/100: wrote hundredths.',
                  say='3 places after the point: thousandths. The denominator is 1,000.', stuck='Say the decimal in words: "... thousandths". Reteach: thousandths as fractions.',
                  calc=dict(k='d2f', s=s), steps=[S(f'{s} is {num} thousandths.', f'{num}/1000')], **common)
    t = t or 2; h = h or 4
    num = t * 100 + h * 10 + th
    parts = [('f', num, 1000), '=', ('f', t, 10), '+', ('f', h, 100), '+', ('f', '?', 1000)]
    return mk(skill, g, level, 'Complete.', ans(f'{th}/1000'), expr(parts, 38), read=f'{num} thousandths equals {fw(t, 10)} plus {fw(h, 100)} plus what?',
              mis=f'{h * 10 + th}/1000: kept the hundredths too.', say='Break apart: tenths, hundredths, thousandths.', stuck='Write the number in a place value chart. Reteach: thousandths as fractions.',
              calc=dict(k='miss_sum', whole=[0, num, 1000], parts=[[0, t, 10], [0, h, 100]], den=1000),
              steps=[S('Break apart the number.', f'{t}/10 + {h}/100 + {th}/1000'), S('The missing part.', f'{th}/1000')], **common)


def cmpdec(skill, g, level, rng):
    sup = level == 'Support'
    same = skill == 'g4cmpdecsame'
    if sup:
        a = rng.randint(11, 98); b = rng.randint(11, 98)
        if same:
            sa, sb = dstr(D(a, 2), 2), dstr(D(b, 2), 2)
        else:
            a = rng.randint(1, 9) * 10; sa = dstr(D(a, 2)); b = rng.choice([x for x in range(a - 9, a + 10) if x % 10 and 0 < x < 100]); sb = dstr(D(b, 2))
        if rng.random() < .15 and same: b = a; sb = sa
        pic = P.hgrids([a, b], cell=16)
        sign = '<' if a < b else '>' if a > b else '='
        return mk(skill, g, level, 'Write <, > or =.', {'type': 'sign', 'value': sign, 'left': sa, 'right_n': sb}, pic, minh=24,
                  read=f'Compare {sa} and {sb}. Write less than, greater than or equal.',
                  mis='Compared the number of digits, not the place values.', say='Compare the tenths first, then the hundredths.',
                  stuck='Look at the hundred squares: which has more shaded? Reteach: compare decimals.', ell='Point: "greater", "less". Students show with their hands.', t2=T2_PV,
                  calc=dict(k='sign', l=sa, r=sb), steps=[S('Compare the tenths.', f'{sa[2]} and {sb[2]}'), S('Write the sign.', f'{sa} {sign} {sb}')])
    if rng.random() < .6:
        if same:
            dp = rng.choice([2, 3]); x = rng.randint(10 ** dp // 10, 10 ** dp - 1)
            p = rng.randint(0, dp - 1)
            y = x + rng.choice([-1, 1]) * rng.randint(1, 4) * 10 ** p
            if y <= 0 or y >= 10 ** dp: y = x + 10 ** p if x + 10 ** p < 10 ** dp else x - 10 ** p
            w = rng.randint(0, 9)
            sa, sb = dstr(w + D(x, dp), dp), dstr(w + D(y, dp), dp)
        else:
            w = rng.randint(0, 9); da, db = rng.sample([1, 2, 3], 2)
            x = rng.randint(1, 10 ** da - 1); A = w + D(x, da)
            # B shares the first digits so the length of the number does not decide it
            B = A + rng.choice([-1, 1]) * D(rng.randint(1, 9), max(da, db))
            if B <= w or B >= w + 1: B = A + D(1, max(da, db))
            sa, sb = dstr(A, da), dstr(B, db) if (B * 10 ** db).denominator == 1 else dstr(B)
            if rng.random() < .15: sb = dstr(A, da + 1)       # equal: 0.6 and 0.60
        sign = '<' if Fraction(sa) < Fraction(sb) else '>' if Fraction(sa) > Fraction(sb) else '='
        return mk(skill, g, level, 'Write <, > or =.', {'type': 'sign', 'value': sign, 'left': sa, 'right_n': sb},
                  read=f'Compare {sa} and {sb}. Write less than, greater than or equal.',
                  mis='Thought the longer number is greater. Compare place by place from the left.', say='Line up the points. Compare from the left: ones, tenths, hundredths, thousandths.',
                  stuck='Write both numbers in a place value chart, one under the other. Reteach: compare decimals.', ell='Point: "greater", "less".', t2=T2_PV,
                  calc=dict(k='sign', l=sa, r=sb), steps=[S('Line up the points. Compare from the left.'), S('Write the sign.', f'{sa} {sign} {sb}')])
    want = rng.choice(['max', 'min']); word = 'greatest' if want == 'max' else 'smallest'
    w = rng.randint(0, 5)
    if same:
        dp = rng.choice([2, 3]); xs = rng.sample(range(10 ** dp // 10, 10 ** dp), 3); vals = [w + D(x, dp) for x in xs]; ss = [dstr(v, dp) for v in vals]
    else:
        d1 = rng.randint(1, 9)
        cands = [w + D(d1, 1), w + D(d1 * 10 + rng.randint(1, 9), 2), w + D(d1 * 100 + rng.randint(0, 9) * 10 + rng.randint(1, 9), 3),
                 w + D((d1 - 1) * 100 + rng.randint(10, 99), 3) if d1 > 1 else w + D(d1 * 100 + 5, 3)]
        vals = rng.sample(cands, 3)
        ss = [dstr(v) for v in vals]
        if len(set(vals)) < 3: vals = [w + D(d1, 1), w + D(d1 * 10 + 7, 2), w + D(d1 * 100 + 31, 3)]; ss = [dstr(v) for v in vals]
    right = vals.index(max(vals) if want == 'max' else min(vals))
    return mk(skill, g, level, f'Circle the {word} number.', {'type': 'circle', 'options': ss, 'right': right}, focus=False,
              mis='Picked the number with the most digits.', say='Compare from the left: the first place that is different decides.',
              stuck='Write the numbers in a place value chart, points in a line. Reteach: order decimals.', ell=f'Point: "{word}". Students point to each digit as they compare.', t2=T2_PV,
              calc=dict(k='pickdec', vals=ss, want=want), steps=[S('Line up the points. Compare from the left.'), S(f'The {word}.', ss[right])])


def rounding(skill, g, level, rng):
    sup = level == 'Support'
    if skill == 'g4round1':
        w = rng.randint(1, 9 if sup else 19); t = rng.randint(0, 9); h = rng.randint(1, 9)
        if not sup and rng.random() < .2: t = 9; h = rng.randint(5, 9)
        x = w + D(t * 10 + h, 2)
        r = dstr(_rnd(x, 1), 1)
        pic = ''
        if sup:
            lo = w + D(t, 1); pic = P.dline(lo, lo + D(1, 1), 10, labels=[lo, lo + D(1, 1)], arrow=x, fs=26)
        return mk(skill, g, level, f'Round {dstr(x)} to 1 decimal place.', ans(r), pic, focus=bool(pic), minh=20 if sup else None,
                  read=f'Round {dstr(x)} to 1 decimal place: the nearest tenth.',
                  mis=f'{dstr(w + D(t, 1), 1)}: always rounded down.' if h >= 5 else f'{dstr(w + D(t + 1, 1), 1)}: rounded up when the hundredths are less than 5.',
                  say='Look at the hundredths digit: 5 or more, round up.', stuck='Find the two tenths it is between on a number line. Reteach: round to 1 decimal place.',
                  ell='Point: "round up", "round down", "nearest".', t2='Use a number line in hundredths between the two tenths.',
                  calc=dict(k='round', x=dstr(x), dp=1),
                  steps=[S('Between which tenths?', f'{dstr(w + D(t, 1), 1)} and {dstr(w + D(t + 1, 1), 1)}'), S('Look at the hundredths.', h), S('Round.', r)])
    w = rng.randint(1, 9 if sup else 50)
    if sup or rng.random() < .6:
        t = rng.randint(1, 9); x = w + D(t, 1)
    else:
        x = w + D(rng.randint(1, 99), 2)
    r = dstr(_rnd(x, 0), 0)
    pic = P.dline(Fraction(w), Fraction(w + 1), 10, labels=[Fraction(w), Fraction(w + 1)], arrow=x, fs=26) if sup else ''
    return mk(skill, g, level, f'Round {dstr(x)} to the nearest whole number.', ans(r), pic, focus=bool(pic), minh=20 if sup else None,
              read=f'Round {dstr(x)} to the nearest whole number.', mis=f'{w}: always rounded down. {dstr(x)}: did not round.',
              say='Look at the tenths digit: 5 or more, round up.', stuck=f'Is it closer to {w} or {w + 1}? Use a number line. Reteach: round to the nearest whole number.',
              ell='Point: "closer to", "round up", "round down".', t2='Use a number line in tenths between the two whole numbers.',
              calc=dict(k='round', x=dstr(x), dp=0),
              steps=[S('Between which whole numbers?', f'{w} and {w + 1}'), S('Look at the tenths.', dstr(x).split('.')[1][0]), S('Round.', r)])


def _rnd(x, dp):
    q = x * 10 ** dp
    return Fraction(int(q + Fraction(1, 2)), 10 ** dp)


PV2 = {1: 'Tens', 0: 'Ones', -1: 'Tenths', -2: 'Hundredths'}


def pv2(vals, cols=(1, 0, -1, -2), cw=136, fs=32, hfs=20):
    """A place value chart with one row of digits for each number (Fractions), the decimal point between Ones and
    Tenths: the start number over the answer, so the places the digits move can be counted."""
    pad, hh, rh = 6, 40, 54
    b = ''
    for i, e in enumerate(cols):
        x = pad + i * cw
        b += f'<rect x="{x}" y="{pad}" width="{cw}" height="{hh}" fill="#e8f0fa" stroke="{P.INK}" stroke-width="2.5"/>'
        b += P.T(x + cw / 2, pad + hh / 2 + hfs * .35, PV2[e], hfs)
    for r, v in enumerate(vals):
        y = pad + hh + r * rh
        nz = [e for e in cols if int(v * Fraction(10) ** -e) % 10]
        lo, hi = min(nz + [0]), max(nz + [0])
        for i, e in enumerate(cols):
            x = pad + i * cw
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="#fff" stroke="{P.INK}" stroke-width="2.5"/>'
            if lo <= e <= hi: b += P.T(x + cw / 2, y + rh / 2 + fs * .35, str(int(v * Fraction(10) ** -e) % 10), fs)
        b += f'<circle cx="{pad + (cols.index(0) + 1) * cw}" cy="{y + rh - 10}" r="6" fill="{P.INK}"/>'
    return P.svg._svg(2 * pad + cw * len(cols), 2 * pad + hh + rh * len(vals), b)


def muldivmiss(skill, g, level, rng):
    sup = level == 'Support'
    p = rng.choice([10, 100]) if sup else rng.choice([10, 100, 1000])
    mul = rng.random() < .5
    if sup:
        x = rng.randint(11, 99); dp = 1 if p == 10 else 2
        a = D(x, dp)                      # 3.6 × 10 = 36 ; 0.36 × 100 = 36
        c = a * p
        if mul:
            prompt, opts = f'{dstr(a)} × ? = {dstr(c)}', ['10', '100']
            right = opts.index(str(p))
            calc = dict(k='miss', a=dstr(a), op='×', c=dstr(c), opts=opts)
        else:
            prompt, opts = f'{dstr(c)} ÷ ? = {dstr(a)}', ['10', '100']
            right = opts.index(str(p))
            calc = dict(k='miss', a=dstr(c), op='÷', c=dstr(a), opts=opts)
        return mk(skill, g, level, f'Circle the missing number. {prompt}', {'type': 'circle', 'options': opts, 'right': right},
                  pv2([a, c] if mul else [c, a]), focus=False,
                  read=f'{words(prompt)}. Circle 10 or 100.',
                  mis='Counted the digits, not how many places they moved.', say='× 10: the digits move 1 place left. × 100: 2 places.',
                  stuck='Write both numbers in a place value chart and count the places the digits move. Reteach: multiply and divide by 10 and 100.',
                  ell='Point: "multiply" (bigger), "divide" (smaller). Students show 1 or 2 places with fingers.', t2='Use a place value chart and slide the digits.',
                  calc=calc, steps=[S('How many places did the digits move?', '1' if p == 10 else '2'), S('The missing number.', str(p))])
    x = rng.randint(101, 9999)
    if x % 10 == 0: x += 7
    dp = rng.choice([1, 2, 3])
    a = D(x, dp)
    kind = rng.choice(['factor', 'start_div', 'start_mul'])
    if kind == 'factor':
        c = a * p
        prompt = f'{dstr(a)} × ? = {dstr(c)}' if mul else f'{dstr(c)} ÷ ? = {dstr(a)}'
        r = str(p)
        calc = dict(k='miss', a=dstr(a) if mul else dstr(c), op='×' if mul else '÷', c=dstr(c) if mul else dstr(a))
    elif kind == 'start_div':        # ? ÷ 10 = 4.32
        c = a; r = dstr(a * p); prompt = f'? ÷ {p:,} = {dstr(c)}'
        calc = dict(k='start', op='÷', b=p, c=dstr(c))
    else:                            # ? × 100 = 59.4
        c = a; r = dstr(a / p); prompt = f'? × {p:,} = {dstr(c)}'
        calc = dict(k='start', op='×', b=p, c=dstr(c))
    return mk(skill, g, level, f'Find the missing number. {prompt}', ans(r), focus=False, read=words(prompt),
              mis='Used the same operation, not the inverse.' if kind != 'factor' else 'Counted the zeros wrong: count how many places the digits moved.',
              say='Use the inverse: × and ÷ undo each other.' if kind != 'factor' else 'Count the places the digits moved: 1 place is 10, 2 places is 100, 3 places is 1,000.',
              stuck='Write both numbers in a place value chart. Reteach: multiply and divide by 10, 100 and 1,000.',
              ell='Point: "multiply", "divide", "inverse". Students show the move with their hands.', t2='Use a place value chart and slide the digits.',
              calc=calc, steps=[S('Use the inverse, or count the places.', prompt), S('The missing number.', r)])


def pct(skill, g, level, rng):
    sup = level == 'Support'
    if skill == 'g4pct':
        if rng.random() < .4 or sup and rng.random() < .5:
            k = rng.randint(1, 9)
            return mk(skill, g, level, 'What percent is shaded?', ans(str(10 * k), '%'), base.D.bar(10, k), read='The bar is 100%. It has 10 equal parts. What percent is shaded?',
                      mis=f'{k}%: counted the parts, not tenths of 100.', say='10 equal parts: each part is 10%.', stuck='Count in tens: 10%, 20%, ... Reteach: understand percentages.',
                      ell='Say "percent: out of 100". Students count in tens.', t2='Lay the bar on a hundred square: each part is 10 squares.',
                      calc=dict(k='bar10pct', n=k), steps=[S('Each part is 10%.'), S('Count the shaded parts in tens.', f'{k} × 10 = {10 * k}'), S('The answer.', f'{10 * k}%')])
        k = rng.randint(1, 9) * 10 + (0 if sup else rng.randint(1, 9))
        return mk(skill, g, level, 'What percent is shaded?', ans(str(k), '%'), P.hgrid(k), minh=26, read='The square has 100 small squares. What percent is shaded?',
                  mis=f'{100 - k}%: counted the white squares.', say='Percent means out of 100. Count the shaded squares.', stuck='Count the full columns in tens, then the single squares. Reteach: understand percentages.',
                  ell='Say "percent: out of 100". Students count the columns in tens.', t2='Count the columns: 10, 20, 30 ... then the squares.',
                  calc=dict(k='grid', n=k, den=100, out='pct'), steps=[S('Count the shaded squares.', k), S('Out of 100.', f'{k}%')])
    if skill == 'g4pctfrac':
        k = rng.randint(1, 99) if not sup else rng.randint(11, 89)
        if sup:
            return mk(skill, g, level, f'Write {k}% as a fraction.', ans(f'{k}/100'), P.hgrid(k), minh=26, mis=f'{k}/10: wrote tenths.',
                      say='Percent means out of 100: the denominator is 100.', stuck='Count the shaded squares out of 100. Reteach: percentages as fractions.',
                      ell='Say "percent: out of 100".', t2='Use a hundred square.', calc=dict(k='p2f', p=k), steps=[S(f'{k}% is {k} out of 100.', f'{k}/100')])
        if rng.random() < .5:
            return mk(skill, g, level, f'Write {k}% as a fraction.', ans(f'{k}/100'), focus=False, mis=f'{k}/10: wrote tenths. 1/{k}: wrote it upside down.',
                      say='Percent means out of 100.', stuck='Draw a hundred square and shade it. Reteach: percentages as fractions.', ell='Say "percent: out of 100".', t2='Use a hundred square.',
                      calc=dict(k='p2f', p=k), steps=[S(f'{k}% is {k} out of 100.', f'{k}/100')])
        n, d = rng.choice([(x, 10) for x in range(1, 10)] + [(1, 2), (1, 4), (3, 4), (1, 5), (2, 5), (3, 5), (4, 5)])
        return mk(skill, g, level, 'Write as a percent.', ans(str(100 * n // d), '%'), expr([('f', n, d), '=']), read=f'Write {fw(n, d)} as a percent.',
                  mis=f'{n}%: wrote the numerator. {n}{d}%: wrote the digits together.', say=f'Make the denominator 100: × {100 // d}.',
                  stuck='Write the fraction in hundredths first. Reteach: fractions as percentages.', ell='Say "percent: out of 100".', t2='Use a hundred square.',
                  calc=dict(k='f2p', t=[0, n, d]), steps=[S('Write in hundredths.', f'{n}/{d} = {100 * n // d}/100'), S('Percent.', f'{100 * n // d}%')])
    if skill == 'g4pctdec':
        k = rng.randint(1, 99) if not sup else rng.randint(11, 89)
        if sup:
            return mk(skill, g, level, f'Write {k}% as a decimal.', ans(dstr(D(k, 2))), P.hgrid(k), minh=26, mis=f'{k}: forgot the point. 0.{k}0: too many places.' if k >= 10 else f'0.{k}: wrote tenths.',
                      say=f'{k}% is {k} hundredths.', stuck='Count the shaded squares as hundredths. Reteach: percentages as decimals.',
                      ell='Say "percent: out of 100".', t2='Use a hundred square.', calc=dict(k='p2d', p=k), steps=[S(f'{k}% = {k}/100.'), S('Write the decimal.', dstr(D(k, 2)))])
        if rng.random() < .6:
            if rng.random() < .3: k = rng.randint(1, 9)
            return mk(skill, g, level, f'Write {k}% as a decimal.', ans(dstr(D(k, 2))), focus=False,
                      mis=f'0.{k}: wrote {k} tenths, not {k} hundredths.' if k < 10 else f'{k}.0: forgot to divide by 100.', say=f'{k}% is {k} hundredths: 2 places after the point.',
                      stuck='Write it as a fraction out of 100 first. Reteach: percentages as decimals.', ell='Say "percent: out of 100".', t2='Use a hundred square.',
                      calc=dict(k='p2d', p=k), steps=[S(f'{k}% = {k}/100.'), S('Write the decimal.', dstr(D(k, 2)))])
        s = dstr(D(k, 2))
        return mk(skill, g, level, f'Write {s} as a percent.', ans(str(k), '%'), focus=False, mis=f'{s}%: did not multiply by 100.' if k >= 10 else f'{k * 10}%: read the hundredths as tenths.',
                  say=f'{s} is {k} hundredths: {k} out of 100.', stuck='Write it in a place value chart: count the hundredths. Reteach: decimals as percentages.',
                  ell='Say "percent: out of 100".', t2='Use a hundred square.', calc=dict(k='d2p', s=s), steps=[S(f'{s} = {k}/100.'), S('Percent.', f'{k}%')])
    # g4eqfdp
    n, d = rng.choice([(1, 2), (1, 4), (3, 4), (1, 5), (2, 5), (3, 5), (4, 5)] + ([] if sup else [(x, 10) for x in (3, 7, 9)] + [(x, 20) for x in (3, 7, 9)] + [(x, 25) for x in (2, 6, 8)]))
    k = 100 * n // d
    if sup:
        return mk(skill, g, level, f'Write {n}/{d} as a percent.', ans(str(k), '%'), P.hgrid(k), minh=26, read=f'{fw(n, d)} of the square is shaded. Write {fw(n, d)} as a percent.',
                  mis=f'{n}% or {d}%: wrote a digit of the fraction.', say=f'Count the shaded squares: {k} out of 100.', stuck='Count the columns in tens. Reteach: fractions, decimals and percentages.',
                  ell='Say "percent: out of 100".', t2='Use a hundred square.', calc=dict(k='f2p', t=[0, n, d]), steps=[S(f'{n}/{d} = {k}/100.'), S('Percent.', f'{k}%')])
    kind = rng.choice(['f2p', 'f2d', 'd2p'])
    if kind == 'f2p':
        return mk(skill, g, level, 'Write as a percent.', ans(str(k), '%'), expr([('f', n, d), '=']), read=f'Write {fw(n, d)} as a percent.',
                  mis=f'{n}%: wrote the numerator.', say=f'Make the denominator 100: × {100 // d}.', stuck='Write it in hundredths first. Reteach: fractions, decimals and percentages.',
                  ell='Say "percent: out of 100".', t2='Use a hundred square.', calc=dict(k='f2p', t=[0, n, d]), steps=[S(f'{n}/{d} = {k}/100.'), S('Percent.', f'{k}%')])
    if kind == 'f2d':
        return mk(skill, g, level, 'Write as a decimal.', ans(dstr(Fraction(n, d))), expr([('f', n, d), '=']), read=f'Write {fw(n, d)} as a decimal.',
                  mis=f'0.{n}: read the numerator as tenths.', say=f'Make the denominator 100: × {100 // d}.', stuck='Write it in hundredths first. Reteach: fractions, decimals and percentages.',
                  ell='Say "percent: out of 100".', t2='Use a hundred square.', calc=dict(k='f2d', t=[0, n, d]), steps=[S(f'{n}/{d} = {k}/100.'), S('Decimal.', dstr(Fraction(n, d)))])
    s = dstr(Fraction(n, d))
    return mk(skill, g, level, f'Write {s} as a percent.', ans(str(k), '%'), focus=False, mis=f'{s}%: did not multiply by 100.',
              say=f'{s} = {k} hundredths: {k} out of 100.', stuck='Write the decimal in hundredths. Reteach: fractions, decimals and percentages.',
              ell='Say "percent: out of 100".', t2='Use a hundred square.', calc=dict(k='d2p', s=s), steps=[S(f'{s} = {k}/100.'), S('Percent.', f'{k}%')])


# ---------------------------------------------------------------- dispatch
GEN = {'g4equnit': equiv, 'g4eqnon': equiv, 'g4recog': recog, 'g4cmplt1': cmplt1, 'g4order': order, 'g4cmpgt1': cmpgt1,
       'g4imp2mix': convert, 'g4mix2imp': convert, 'g4addw1': addrel, 'g4addgt1': addrel, 'g4addsubsame': addsubsame,
       'g4subfr': subrel, 'g4addtomix': mixedop, 'g4add2mix': mixedop, 'g4subfrommix': mixedop, 'g4subbreak': mixedop,
       'g4sub2mix': mixedop, 'g4decomp': decomp, 'g4mulunit': mulfr, 'g4mulnon': mulfr, 'g4mulmix': mulfr,
       'g4fracamt': fracof, 'g4calcqty': fracof, 'g4fracop': fracof, 'g4findwhole': findwhole, 'g4dec2dp': dec2dp,
       'g4eqtenths': eqdec, 'g4eqhund': eqdec, 'g4eqfd': eqdec, 'g4addth': addth, 'g4comp1': comp1, 'g4known': known,
       'g4across1': across1, 'g4addsame': coldec, 'g4adddiff': coldec, 'g4subsame': coldec, 'g4subdiff': coldec,
       'g4effdec': effdec, 'g4decseq': decseq, 'g4thpv': thou, 'g4thdec': thou, 'g4thfrac': thou, 'g4cmpdecsame': cmpdec,
       'g4cmpdecany': cmpdec, 'g4round1': rounding, 'g4roundw': rounding, 'g4muldivmiss': muldivmiss, 'g4pct': pct,
       'g4pctfrac': pct, 'g4pctdec': pct, 'g4eqfdp': pct}


def make(skill, grade, level, rng, title=''):
    if skill not in GEN: return base.make(skill, grade, level, rng, title)
    return GEN[skill](skill, grade, level, rng)


# ---------------------------------------------------------------- solve: work the answer out again from calc
def _lcm(a, b): return a * b // gcd(a, b)


def _val(t): return Fraction(t[0]) + Fraction(t[1], t[2])


def _ffmt(v, den, mixed):
    n = v * den
    if n.denominator != 1: raise ValueError(f'{v} is not in {den}ths')
    n = int(n)
    w, r = n // den, n % den
    if not mixed: return f'{n}/{den}'
    if r == 0: return str(w)
    return f'{r}/{den}' if w == 0 else f'{w} {r}/{den}'


def _dec(v):
    v = Fraction(v)
    k = 0
    while (v * 10 ** k).denominator != 1:
        k += 1
        if k > 6: raise ValueError('not a decimal')
    q = int(v * 10 ** k)
    if not k: return str(q)
    s = str(q).rjust(k + 1, '0')
    return s[:-k] + '.' + s[-k:]


def solve(it):
    r = _solve(it)
    return cm(r) if isinstance(r, str) and it['answer']['type'] == 'digits' else r


def _solve(it):
    c = it['calc']; k = c.get('k')
    a = it['answer']
    if k is None: return base.solve(it)
    if k == 'eq': return _ffmt(Fraction(c['n'], c['a']), c['b'], False)
    if k == 'eqd':
        f = Fraction(c['m'], c['n']); assert f.denominator == 1
        return f'{c["m"]}/{c["a"] * int(f)}'
    if k == 'yesno': return 0 if Fraction(*c['p']) == Fraction(*c['q']) else 1
    if k == 'pickeq':
        t = Fraction(*c['target'])
        hits = [i for i, o in enumerate(c['opts']) if Fraction(*o) == t]
        assert len(hits) == 1 and [list(map(int, x.split('/'))) for x in re.findall(r'data-fr="([^"]+)"', ' '.join(a['options']))] == c['opts']
        return hits[0]
    if k == 'cmp':
        vals = [_val(t) for t in c['vals']]
        assert len(set(vals)) == len(vals)
        return vals.index(max(vals) if c['want'] == 'max' else min(vals))
    if k == 'order':
        for i, o in enumerate(c['opts']):
            vs = [Fraction(*t) for t in o]
            if all(vs[j] < vs[j + 1] for j in range(len(vs) - 1)): return i
        raise ValueError('no option in order')
    if k == 'conv':
        v = _val(c['t']); d = c['t'][2]
        return _ffmt(v, d, c['to'] == 'mixed')
    if k == 'fop':
        terms = c['terms']
        den = 1
        for t in terms: den = _lcm(den, t[2])
        v = _val(terms[0])
        for o, t in zip(c['ops'], terms[1:]): v = v + _val(t) if o == '+' else v - _val(t)
        assert v > 0
        return _ffmt(v, den, c['mixed'])
    if k == 'miss_sum':
        v = _val(c['whole']) - sum(_val(t) for t in c['parts'])
        return _ffmt(v, c['den'], True)
    if k == 'mul':
        return _ffmt(c['by'] * _val(c['t']), c['t'][2], c['mixed'])
    if k == 'of':
        one = Fraction(c['n'], c['d']); assert one.denominator == 1
        got = one * c['num']
        return str(int(c['n'] - got if c.get('left') else got))
    if k == 'whole':
        one = Fraction(c['part'], c['num']); return str(int(one * c['d']))
    if k == 'grid':
        shaded = it['picture'].count('data-sq="s"'); assert shaded == c['n']
        return f'{shaded}' if c['out'] == 'pct' else _dec(Fraction(shaded, 100))
    if k == 'bar10':
        ps = base._parts(it['picture']); assert len(ps) == 10
        return _dec(Fraction(sum(s for s, _ in ps), 10))
    if k == 'bar10pct':
        ps = base._parts(it['picture']); assert len(ps) == 10
        return str(Fraction(sum(s for s, _ in ps), 10) * 100)
    if k == 'pv':
        place = {'O': 1, 't': Fraction(1, 10), 'h': Fraction(1, 100), 'th': Fraction(1, 1000)}
        if it.get('picture'):
            got = [it['picture'].count(f'data-c="{col}"') for col in c['cols']]
            assert got == c['counts'], (got, c['counts'])
        v = sum(place[col] * n for col, n in zip(c['cols'], c['counts']))
        s = _dec(v)
        dp = {'h': 2, 'th': 3}.get(c['cols'][-1], 1)
        while len(s.split('.')[1]) < dp: s += '0'
        return s
    if k == 'pvfrac':
        place = {'O': 1000, 't': 100, 'h': 10, 'th': 1}
        got = [it['picture'].count(f'data-c="{col}"') for col in c['cols']]
        assert got == c['counts']
        return f'{sum(place[col] * n for col, n in zip(c["cols"], c["counts"]))}/1000'
    if k == 'digit':
        ip, fp = c['s'].split('.')
        where = {'O': ip[-1], 't': fp[0], 'h': fp[1]}
        hits = [i for i, p in enumerate(c['opts']) if where[p] == str(c['dig'])]
        assert len(hits) == 1
        return hits[0]
    if k == 'f2d': return _dec(_val(c['t']))
    if k == 'd2f':
        ip, fp = c['s'].split('.'); den = 10 ** len(fp)
        return f'{int(ip) * den + int(fp)}/{den}'
    if k == 'fsum2d': return _dec(sum(_val(t) for t in c['terms']))
    if k == 'comp':
        if 'grid' in c: assert it['picture'].count('data-sq="s"') == c['grid']
        return _dec(1 - Fraction(c['s']))
    if k == 'dop':
        v = Fraction(c['terms'][0])
        for o, t in zip(c['ops'], c['terms'][1:]): v = v + Fraction(t) if o == '+' else v - Fraction(t)
        return _dec(v)
    if k == 'seq':
        xs = [Fraction(t) for t in c['terms']]
        st = xs[1] - xs[0]; assert xs[2] - xs[1] == st
        nxt = xs[2] + st
        dp = max(len(t.split('.')[1]) if '.' in t else 0 for t in c['terms'])
        s = _dec(nxt)
        if dp and '.' not in s: s += '.'
        if dp: s = s + '0' * (dp - len(s.split('.')[1]))
        return s if a['value'] == s else _dec(nxt)
    if k == 'sign':
        x, y = Fraction(c['l']), Fraction(c['r'])
        return '<' if x < y else '>' if x > y else '='
    if k == 'pickdec':
        vs = [Fraction(s) for s in c['vals']]; assert len(set(vs)) == len(vs)
        return vs.index(max(vs) if c['want'] == 'max' else min(vs))
    if k == 'round':
        x = Fraction(c['x']); q = x * 10 ** c['dp']
        fl = q.numerator // q.denominator
        r = fl + (1 if q - fl >= Fraction(1, 2) else 0)
        s = str(r)
        if c['dp']:
            s = s.rjust(c['dp'] + 1, '0'); s = s[:-c['dp']] + '.' + s[-c['dp']:]
        return s
    if k == 'miss':
        A, C = Fraction(c['a']), Fraction(c['c'])
        f = C / A if c['op'] == '×' else A / C
        s = _dec(f)
        return c['opts'].index(s) if 'opts' in c else s
    if k == 'start':
        C = Fraction(c['c'])
        return _dec(C * c['b'] if c['op'] == '÷' else C / c['b'])
    if k == 'p2f': return f'{c["p"]}/100'
    if k == 'p2d': return _dec(Fraction(c['p'], 100))
    if k == 'd2p': return _dec(Fraction(c['s']) * 100)
    if k == 'f2p': return _dec(_val(c['t']) * 100)
    raise KeyError(k)
