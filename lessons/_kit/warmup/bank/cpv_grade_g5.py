"""Counting and Place Value bank, Grade 5 lessons (warmups-all, phase 2 audit). The contract is in bank/__init__.py.

The base module (cpv.py) sent "Compare and order any integers" (whole numbers to 10,000,000, CCSS 5.NBT.A.1) to its
negative-numbers question, "Powers of 10" to 56 x 1,000, and "Round any integer" to a 4-digit number rounded to the
nearest 1,000. The Grade 4 module (cpv_grade_g4.py) has a skill for each kind of lesson at a given size of numbers;
this module gives the Grade 5 lessons those skills at Grade 5 sizes (to 10,000,000), plus two of its own:

  neg5      negative numbers: 2 - 6, -5 + 8, the difference between a day and a night temperature
  pow10_5   x and / 10, 100 and 1,000 with whole numbers: 5,241 x 100, 52,410 / 10, ? x 1,000 = 34,000

Support: smaller numbers and a picture (a place value chart, a number line).
"""
from . import cpv_grade_g4 as G4

SKILLS = {'neg5': 'negative numbers: count across 0, add and subtract, the difference',
          'pow10_5': 'multiply and divide whole numbers by 10, 100 and 1,000'}

mk, dig, fmt, sn = G4.mk, G4.dig, G4.fmt, G4.sn


def skill_of(title, grade):
    t = title.lower()
    if 'negative' in t: return 'neg5'
    if 'powers of 10' in t: return 'pow10_5'
    if 'integers' in t and ('compare' in t or 'order' in t): return 'cmp4'
    return G4.skill_of(title, grade)


def make(skill, grade, level, rng, title=''):
    if skill == 'neg5': return neg5(grade, level, rng, title)
    if skill == 'pow10_5': return pow10_5(grade, level, rng, title)
    return G4.make(skill, grade, level, rng, title)


def neg5(grade, level, rng, title=''):
    sup = level == 'Support'
    if sup:
        a = rng.randint(1, 4); b = rng.randint(a + 1, a + 5)
        return mk('neg5', grade, level, f'{a} − {b} =', dig(a - b), G4.nline(-5, 5, 10, labels=list(range(-5, 6)), fs=22, W=400),
                  read=f'{a} minus {b}', mistakes=f'{b - a}: lost the minus sign. {a - b + 1}: skipped 0.',
                  say=f'Start at {a}. Jump back {a} to 0. Then {b - a} more.', stuck='Put a finger on the line and count back one mark at a time.',
                  steps=[(f'Back {a} to 0.', '0'), (f'Back {b - a} more.', sn(a - b))],
                  calc=dict(op='−', x=a, y=b), ell='Say "back" and move your finger left on the line.')
    f = rng.choice(['sub', 'add', 'diff'])
    if f == 'sub':
        a = rng.randint(1, 9); b = rng.randint(a + 2, a + 12)
        return mk('neg5', grade, level, f'{a} − {b} =', dig(a - b), read=f'{a} minus {b}',
                  mistakes=f'{b - a}: lost the minus sign.', say=f'Jump back {a} to 0, then {b - a} more.',
                  stuck='Draw a number line from −15 to 10.', steps=[(f'Back {a} to 0.', '0'), (f'Back {b - a} more.', sn(a - b))],
                  calc=dict(op='−', x=a, y=b))
    if f == 'add':
        a = -rng.randint(2, 12); b = rng.randint(1, 15)
        return mk('neg5', grade, level, f'{sn(a)} + {b} =', dig(a + b), read=f'negative {-a} plus {b}',
                  mistakes=f'{-a + b}: lost the minus sign of {sn(a)}. {sn(a - b)}: counted the wrong way.',
                  say=f'Start at {sn(a)}. Jump forward {b}.', stuck=f'Jump {-a} to reach 0 first.',
                  steps=[(f'From {sn(a)} to 0 is {-a}.', '0'), (f'{b - (-a)} more' if b >= -a else f'Stop {-a - b} before 0.', sn(a + b))],
                  calc=dict(op='+', x=a, y=b))
    hi = rng.randint(2, 12); lo = -rng.randint(2, 9)
    return mk('neg5', grade, level, f'It is {hi} °C by day and {sn(lo)} °C at night. Find the difference.',
              dict(dig(hi - lo), unit='degrees'), read=f'It is {hi} degrees by day and negative {-lo} degrees at night. Find the difference.',
              mistakes=f'{hi + lo}: took {-lo} away from {hi} (did not go past 0).', say=f'{hi} down to 0 is {hi}. 0 down to {sn(lo)} is {-lo}.',
              stuck='Draw a thermometer. Count the jumps to 0, then past it.',
              steps=[(f'{hi} to 0', hi), (f'0 to {sn(lo)}', -lo), ('Add the jumps.', hi - lo)],
              calc=dict(op='diff', x=hi, y=lo))


def pow10_5(grade, level, rng, title=''):
    sup = level == 'Support'
    if sup:
        if rng.random() < .6:
            n = rng.randint(11, 99); m = 10
            if n % 10 == 0: n += 1
            pr, v, calc = f'{n} × 10 =', n * 10, dict(n=n, mul=10, div=1)
        else:
            n = rng.randint(11, 99) * 10; v = n // 10
            pr, calc = f'{n} ÷ 10 =', dict(n=n, mul=1, div=10)
        return mk('tentimes', grade, level, pr, dig(v), G4.pv_chart([n], ncols=4), read=pr.replace('×', 'times').replace('÷', 'divided by'),
                  mistakes=f'{fmt(n)}: did not move the digits.', say='× 10: each digit moves 1 place left. ÷ 10: 1 place right.',
                  stuck='Write the number in the chart. Move each digit 1 column.',
                  steps=[('Move each digit 1 place.', ''), ('', fmt(v))], calc=calc)
    f = rng.choice(['mul', 'div', 'miss'])
    m = rng.choice([10, 100, 1000])
    if f == 'mul':
        n = rng.choice([rng.randint(11, 999), rng.randint(1001, 9999)])
        if n % 10 == 0: n += 7
        v, pr, calc = n * m, f'{n:,} × {m:,} =', dict(n=n, mul=m, div=1)
    elif f == 'div':
        q = rng.choice([rng.randint(11, 999), rng.randint(1001, 9999)])
        n = q * m; v = q
        pr, calc = f'{n:,} ÷ {m:,} =', dict(n=n, mul=1, div=m)
    else:
        q = rng.randint(2, 99); n = q * m
        v = q
        pr, calc = f'? × {m:,} = {n:,}', dict(n=n, mul=1, div=m)
    z = len(str(m)) - 1
    return mk('tentimes', grade, level, pr, dig(v), read=pr.replace('?', 'what').replace('×', 'times').replace('÷', 'divided by'),
              mistakes=f'Moved the digits {z - 1 if z > 1 else z + 1} place{"s" if z != 2 else ""} instead of {z}.',
              say=f'{m:,} has {z} zero{"s" if z > 1 else ""}: the digits move {z} place{"s" if z > 1 else ""}.',
              stuck='Write the number in a place value chart and move each digit.',
              steps=[(f'Move each digit {z} place{"s" if z > 1 else ""} {"left" if f == "mul" else "right"}.', ''), ('', fmt(v))],
              calc=calc)


def solve(it):
    c = it['calc']
    if it['skill'] == 'neg5':
        x, y = c['x'], c['y']
        return fmt(x - y if c['op'] in ('−', 'diff') else x + y)
    return G4.solve(it)
