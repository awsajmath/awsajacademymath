"""Number Fluency ladders in Common Core order (Tim 20 Dec: ladder option B "core facts first + topic of the week strip",
aligned with CCSS and with our own calendar). Grade 3 first; the other grades keep their White Rose ladders until they
get a spec.

  spec    lessons/papers/fluency/ccss/<grade>.json   (short, hand written: skills, 18 levels, topic strip by week)
  writes  lessons/papers/fluency/<grade>.json        the SAME awsaj-fluency/1 ladder file the papers already read
                                                     (paper.js Easier / Same / Harder, fluencypage.js), plus three
                                                     extra keys the on-screen tool passes on: skill_info, topic_skills, topics
  then    python3 lessons/_kit/build_number_fluency.py   turns it into lessons/player/fluency/<grade>.json as before

Run from the repo root:  python3 lessons/_kit/build_nf_ccss.py [G3 ...]   (then build_number_fluency.py, then the checks)

How to write a spec for another grade (lessons/papers/fluency/ccss/<grade>.json):
  skills        id -> {name, ccss, strand, review?, gen: {kind, ...}, lessons?: [calendar slugs that teach it]}
                Only that grade's CCSS fluency facts (plus a small share of last year's, marked review: true).
                gen kinds: addsub20, skip {steps}, mul / div / muldiv {tables, from}, onezero, missing {tables},
                and for topic skills: round, addsub1000, area, units1000 {units}. Add a kind in GEN below.
  levels        18 entries, easiest first, one per 2 school weeks: {new: [skill ids], mix: {skill id: facts}} with the
                mix adding up to per_level (40). The level name is its new skill's name, or "name" when nothing is new.
                The builder stops if a new skill's level ends before the calendar first teaches it (lessons).
  topic_skills  like skills, for the topic of the week strip (not on the ladder; Pick only)
  topics        [{weeks: [from, to], name, ccss, review?, skills: [skill ids, also existing extra skills]}] covering
                the school weeks; the builder adds each topic's calendar lessons.
Calendar: home/calendar.js (made by build_calendar.js from My Teaching's own calendar), the spec's pace (Standard).
The lessons map (slug -> level) is rebuilt for every lesson of the grade on that calendar: level = ceil(week / 2).
Lessons not on the calendar keep their level. Every fact is checked by check_number_fluency.py afterwards.
"""
import json
import math
import os
import random
import re
import sys

KIT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(KIT))
sys.path.insert(0, KIT)
from warmup import render as R          # noqa: E402  the papers' Quick facts item shape (render._fact_item)
from warmup.steps import S              # noqa: E402

SPEC = os.path.join(ROOT, 'lessons', 'papers', 'fluency', 'ccss')
OUT = os.path.join(ROOT, 'lessons', 'papers', 'fluency')


# ------------------------------------------------------------------ the calendar
def calendar(grade, pace):
    """[(week, slug)] in teaching order, from home/calendar.js (school days -> school weeks)."""
    txt = open(os.path.join(ROOT, 'home', 'calendar.js'), encoding='utf-8').read()
    cal = json.loads(txt[txt.index('{', txt.index('window.AWSAJ_CAL')):txt.rstrip().rstrip(';').rindex('}') + 1])
    days = []
    for w in sorted(cal['weekDates']):
        days += [int(w[1:])] * cal['weekDates'][w]['days']
    out = []
    for block in cal['grades'][grade + '|' + pace]:
        for k, day, _u in block['l']:
            out.append((days[day], cal['lk'][grade][k]))
    return out


def first_weeks(cal):
    fw = {}
    for w, s in cal:
        fw.setdefault(s, w)
    return fw


# ------------------------------------------------------------------ fact makers (papers' fact dicts, see warmup/render._fact_item)
def mul(a, b):
    return {'expr': f'{a} × {b}', 'answer': str(a * b), 'form': '', 'key': ('×', a, b)}


def div(a, b):
    return {'expr': (a, b), 'answer': str(a // b), 'form': 'div-sign', 'key': ('÷', a, b)}


def g_addsub20(g):
    out = []
    for a in range(2, 10):
        for b in range(2, 10):
            if a + b >= 11:
                out.append({'expr': f'{a} + {b}', 'answer': str(a + b), 'key': ('+', a, b)})
                out.append({'expr': f'{a + b} − {b}', 'answer': str(a), 'key': ('−', a + b, b)})
    return out


def g_skip(g):
    out = []
    for st in g['steps']:
        top = 100 if st < 10 else 200
        for k in range(0, top // st - 3):
            n = [st * (k + i) for i in range(4)]
            e = ', '.join(str(x) for x in n[:3]) + ','
            out.append({'expr': e, 'answer': str(n[3]), 'form': 'seq', 'key': ('seq', e)})
    return out


def g_mul(g):
    out, seen = [], set()
    for t in g['tables']:
        for n in range(g.get('from', 1), 11):
            for a, b in ((t, n), (n, t)):
                if (a, b) not in seen:
                    seen.add((a, b)); out.append(mul(a, b))
    return out


def g_div(g):
    out, seen = [], set()
    for t in g['tables']:
        for n in range(max(1, g.get('from', 1)), 11):
            for a, b in ((t * n, t), (t * n, n)):
                if (a, b) not in seen:
                    seen.add((a, b)); out.append(div(a, b))
    return out


def g_muldiv(g):
    return g_mul(g) + g_div(g)


def g_onezero(g):
    out = []
    for n in range(1, 11):
        for f, why in ((mul(n, 1), f'{n} × 1: {n} one time is {n}.'), (mul(1, n), f'1 × {n}: one group of {n} is {n}.'),
                       (mul(n, 0), f'{n} × 0: {n} groups of nothing is 0.'), (mul(0, n), f'0 × {n}: no groups make 0.'),
                       (div(n, 1), f'{n} ÷ 1: {n} in one group is {n}.'), (div(0, n), f'0 ÷ {n}: nothing to share is 0.')):
            f['steps'] = [S(why, f'= {f["answer"]}')]
            out.append(f)
        if n > 1:
            f = div(n, n); f['steps'] = [S(f'{n} ÷ {n}: a number divided by itself is 1.', '= 1')]; out.append(f)
    return out


def g_missing(g):
    out = []
    for t in g['tables']:
        for n in range(2, 11):
            c = t * n
            for e in (f'□ × {t} = {c}', f'{t} × □ = {c}'):
                out.append({'expr': e, 'answer': str(n), 'form': 'mental', 'key': ('m', e),
                            'steps': [S(f'Think of the {t} times table.', f'{t}, {2 * t}, {3 * t} …'),
                                      S(f'Which number times {t} makes {c}?', f'{n} × {t} = {c}'),
                                      S(f'The missing number is {n}.', str(n))]})
    return out


def fmt(n):
    return f'{n:,}'


# topic skills: the on-screen tool's own fact shape {s, t, a}
def t_round(g, rng):
    out, seen = [], set()
    while len(out) < 40:
        to = 10 if len(out) % 2 == 0 else 100
        n = rng.randint(11, 99) if to == 10 and rng.random() < 0.4 else rng.randint(101, 989)
        if n % to == 0 or (n, to) in seen: continue
        seen.add((n, to)); r = (n + to // 2) // to * to
        out.append({'t': f'Round {fmt(n)} to the nearest {to}', 'a': fmt(r)})
    return out


def t_addsub1000(g, rng):
    out, seen = [], set()
    while len(out) < 40:
        a = rng.randint(11, 89) * 10 + (rng.randint(1, 9) if rng.random() < 0.4 else 0)
        b = rng.choice([rng.randint(1, 9) * 10, rng.randint(1, 7) * 100])
        plus = len(out) % 2 == 0
        r = a + b if plus else a - b
        if not 100 <= r < 1000 or (a, b, plus) in seen: continue
        seen.add((a, b, plus))
        out.append({'t': f'{fmt(a)} {"+" if plus else "−"} {fmt(b)}', 'a': fmt(r)})
    return out


def t_area(g, rng):
    out = [{'t': f'{r} rows of {c} squares = □ squares', 'a': str(r * c)} for r in range(2, 10) for c in range(2, 11) if r != c or r < 6]
    rng.shuffle(out)
    return out[:40]


def t_units1000(g, rng):
    out, seen = [], set()
    while len(out) < 40:
        u = g['units'][len(out) % len(g['units'])]
        a, b = rng.randint(2, 19) * 50, rng.randint(1, 18) * 10 * rng.choice([1, 5])
        plus = rng.random() < 0.5
        r = a + b if plus else a - b
        if not 0 < r < 1000 or (a, b, plus, u) in seen: continue
        seen.add((a, b, plus, u))
        out.append({'t': f'{fmt(a)} {u} {"+" if plus else "−"} {fmt(b)} {u} = □ {u}', 'a': fmt(r)})
    return out


GEN = {'addsub20': g_addsub20, 'skip': g_skip, 'mul': g_mul, 'div': g_div, 'muldiv': g_muldiv, 'onezero': g_onezero,
       'missing': g_missing, 'round': t_round, 'addsub1000': t_addsub1000, 'area': t_area, 'units1000': t_units1000}


# ------------------------------------------------------------------ Grades 2, 4 and 5 (nfb, 20 Dec): fact makers for their specs
# Core kinds return the papers' fact dicts (each with its own steps); topic kinds (t_nb_*) return {t, a} like t_round.
from fractions import Fraction as Fr   # noqa: E402
from math import gcd                   # noqa: E402


def nb_num(x):
    """A whole number with commas, a decimal with no trailing zero, or a fraction in lowest terms ("3/4", "1 1/2")."""
    x = Fr(x)
    if x.denominator == 1: return fmt(int(x))
    d = x.denominator
    if all(p in (2, 5) for p in _pf(d)):                     # a decimal
        s = f'{float(x):.6f}'.rstrip('0').rstrip('.'); i, _, f = s.partition('.')
        return fmt(int(i)) + '.' + f
    return f'{x.numerator}/{d}'


def _pf(n):
    out, p = [], 2
    while n > 1:
        while n % p == 0: out.append(p); n //= p
        p += 1
    return out


def nb_dec(x):
    """A decimal (tenths, hundredths, thousandths) as text: 0.45, 3.7, 12."""
    x = Fr(x)
    if x.denominator == 1: return fmt(int(x))
    s = f'{float(x):.6f}'.rstrip('0').rstrip('.'); i, _, f = s.partition('.')
    return fmt(int(i)) + '.' + f


def nb_frac(x, mixed=False):
    x = Fr(x)
    if x.denominator == 1: return str(x.numerator)
    if mixed and x > 1: w = x.numerator // x.denominator; r = x - w; return f'{w} {r.numerator}/{r.denominator}'
    return f'{x.numerator}/{x.denominator}'


def nf(expr, ans, steps, form=''):
    """One core fact: expr as the paper shows it (form '' adds " ="; 'mental' keeps the box □ where it is)."""
    return {'expr': expr, 'answer': ans, 'form': form, 'key': ('nb', expr), 'steps': [S(t, c) for t, c in steps]}


def g_nb_addsub10(g):
    out = []
    for a in range(1, 10):
        for b in range(1, 11 - a):
            out.append(nf(f'{a} + {b}', str(a + b), [(f'{a} and {b} make {a + b}.', f'{a} + {b} = {a + b}')]))
            out.append(nf(f'{a + b} − {b}', str(a), [(f'Think of the bond: {b} and {a} make {a + b}.', f'{a + b} − {b} = {a}')]))
    return out


def g_nb_doubles(g):
    out = []
    for a in range(1, 11):
        out.append(nf(f'{a} + {a}', str(2 * a), [(f'A double: {a} and {a}.', f'{a} + {a} = {2 * a}')]))
        out.append(nf(f'{2 * a} − {a}', str(a), [(f'Half of {2 * a} is {a}.', f'{a} + {a} = {2 * a}'), (f'So {2 * a} − {a} = {a}.', str(a))]))
        if a < 10:
            for x, y in ((a, a + 1), (a + 1, a)):
                out.append(nf(f'{x} + {y}', str(2 * a + 1), [(f'Near double: {a} + {a} = {2 * a}.', f'{2 * a}'), ('One more.', f'{2 * a} + 1 = {2 * a + 1}')]))
            out.append(nf(f'{2 * a + 1} − {a}', str(a + 1), [(f'Near double: {a} + {a + 1} = {2 * a + 1}.', f'{2 * a + 1}'), (f'So {2 * a + 1} − {a} = {a + 1}.', str(a + 1))]))
    return out


def g_nb_make10(g):
    out = []
    for a in (9, 8, 7):
        for b in range(2, 10):
            if a + b < 11 or (b in (9, 8, 7) and b > a): continue
            for x, y in ((a, b), (b, a)) if a != b else ((a, b),):
                n = 10 - a
                out.append(nf(f'{x} + {y}', str(a + b), [(f'Make 10: {a} needs {n}.', f'{a} + {n} = 10'), (f'{b} is {n} and {b - n}.', f'10 + {b - n} = {a + b}')]))
    return out


def g_nb_sub20(g):
    out = []
    for a in range(2, 10):
        for b in range(2, 10):
            if a + b >= 11:
                t = a + b; back = t - 10
                out.append(nf(f'{t} − {b}', str(a), [(f'Take {back} to get to 10.', f'{t} − {back} = 10'), (f'Take {b - back} more.', f'10 − {b - back} = {a}')]))
    return out


def g_nb_all20(g):
    out = []
    for a in range(1, 10):
        for b in range(1, 10):
            out.append(nf(f'{a} + {b}', str(a + b), [(f'{a} and {b} make {a + b}.', f'{a} + {b} = {a + b}')]))
            out.append(nf(f'{a + b} − {b}', str(a), [(f'Think: {b} + □ = {a + b}.', f'{b} + {a} = {a + b}'), (f'So {a + b} − {b} = {a}.', str(a))]))
    return out


def g_nb_moreless(g):
    rng, out, seen = random.Random('nb-ml-' + str(g['steps'])), [], set()
    while len(out) < g.get('n', 120):
        st = g['steps'][len(out) % len(g['steps'])]
        n = rng.randint(g['lo'], g['hi']); more = rng.random() < 0.5
        r = n + st if more else n - st
        if r < 0 or r > g.get('max', 10 ** 9) or (n, st, more) in seen: continue
        seen.add((n, st, more))
        out.append(nf(f'{fmt(st)} {"more" if more else "less"} than {fmt(n)}', fmt(r),
                      [(f'{fmt(st)} {"more" if more else "less"}: only the {PLACE_NAME[st]} digit changes.', f'{fmt(n)} {"+" if more else "−"} {fmt(st)}'),
                       (f'{fmt(st)} {"more" if more else "less"} than {fmt(n)} is {fmt(r)}.', fmt(r))], 'mental'))
    return out


PLACE_NAME = {1: 'ones', 10: 'tens', 100: 'hundreds', 1000: 'thousands', 10000: 'ten thousands', 100000: 'hundred thousands', 1000000: 'millions'}


def g_nb_skip1000(g):
    rng, out, seen = random.Random('nb-skip'), [], set()
    for st in g['steps']:
        starts = [k for k in range(0, 1000, st if st < 100 else 10)]
        rng.shuffle(starts)
        got = 0
        for s0 in starts:
            back = got % 3 == 2
            n = [s0 - st * i for i in range(4)] if back else [s0 + st * i for i in range(4)]
            if min(n) < 0 or max(n) >= 1000: continue
            e = ', '.join(str(x) for x in n[:3]) + ','
            if e in seen: continue
            seen.add(e); got += 1
            out.append({'expr': e, 'answer': str(n[3]), 'form': 'seq', 'key': ('seq', e),
                        'steps': [S(f'Count {"back" if back else "on"} in {st}s.', f'{n[0]}, {n[1]}, {n[2]}'),
                                  S(f'{n[2]} {"−" if back else "+"} {st} = {n[3]}.', str(n[3]))]})
            if got >= g.get('each', 40): break
    return out


def g_nb_as110(g):
    """Add and subtract 1s or 10s to a 2-digit number, no new ten or hundred (64 + 3, 68 − 4, 46 + 30, 76 − 20)."""
    out = []
    for n in range(11, 100):
        t, o = divmod(n, 10)
        for b in range(1, 10):
            if o + b <= 9: out.append(nf(f'{n} + {b}', str(n + b), [(f'Add the ones: {o} + {b} = {o + b}.', f'{n} + {b}'), (f'The tens stay {t}.', str(n + b))]))
            if o - b >= 0 and b <= o: out.append(nf(f'{n} − {b}', str(n - b), [(f'Take the ones: {o} − {b} = {o - b}.', f'{n} − {b}'), (f'The tens stay {t}.', str(n - b))]))
            if t + b <= 9: out.append(nf(f'{n} + {10 * b}', str(n + 10 * b), [(f'Add the tens: {t} + {b} = {t + b} tens.', f'{n} + {10 * b}'), (f'The ones stay {o}.', str(n + 10 * b))]))
            if t - b >= 1: out.append(nf(f'{n} − {10 * b}', str(n - 10 * b), [(f'Take the tens: {t} − {b} = {t - b} tens.', f'{n} − {10 * b}'), (f'The ones stay {o}.', str(n - 10 * b))]))
    return out


def g_nb_as100(g):
    out = []
    for n in range(101, 1000, 7):
        h = n // 100
        for b in range(1, 10):
            if h + b <= 9: out.append(nf(f'{n} + {100 * b}', str(n + 100 * b), [(f'Add the hundreds: {h} + {b} = {h + b}.', f'{n} + {100 * b}'), ('The tens and ones stay.', str(n + 100 * b))]))
            if h - b >= 1: out.append(nf(f'{n} − {100 * b}', str(n - 100 * b), [(f'Take the hundreds: {h} − {b} = {h - b}.', f'{n} − {100 * b}'), ('The tens and ones stay.', str(n - 100 * b))]))
    return out


def g_nb_across(g):
    """Add or subtract 1s across a 10 (27 + 8, 35 − 8)."""
    out = []
    for n in range(11, 100):
        o = n % 10
        for b in range(2, 10):
            if o + b > 10 and n + b < 100:
                up = 10 - o
                out.append(nf(f'{n} + {b}', str(n + b), [(f'Make the next ten: {n} + {up} = {n + up}.', f'{b} = {up} + {b - up}'), (f'Add the rest: {n + up} + {b - up}.', str(n + b))]))
            if 0 < o < b and n - b > 0:
                out.append(nf(f'{n} − {b}', str(n - b), [(f'Back to the ten: {n} − {o} = {n - o}.', f'{b} = {o} + {b - o}'), (f'Take the rest: {n - o} − {b - o}.', str(n - b))]))
    return out


def g_nb_dd(g):
    """Two 2-digit numbers within 100 (34 + 25, 72 − 38)."""
    rng, out, seen = random.Random('nb-dd'), [], set()
    while len(out) < 160:
        a, b = rng.randint(12, 89), rng.randint(11, 79)
        plus = len(out) % 2 == 0
        if plus and (a + b > 100 or (a, b, 1) in seen): continue
        if not plus and (b >= a or (a, b, 0) in seen): continue
        seen.add((a, b, int(plus)))
        bt, bo = b // 10 * 10, b % 10
        if plus:
            out.append(nf(f'{a} + {b}', str(a + b), [(f'Add the tens: {a} + {bt} = {a + bt}.', f'{a + bt}'), (f'Add the ones: {a + bt} + {bo} = {a + b}.', str(a + b))]))
        else:
            out.append(nf(f'{a} − {b}', str(a - b), [(f'Take the tens: {a} − {bt} = {a - bt}.', f'{a - bt}'), (f'Take the ones: {a - bt} − {bo} = {a - b}.', str(a - b))]))
    return out


def g_nb_bond(g):
    """Bonds to a whole: g['wholes'] = [[whole, step], ...] (35 + □ = 100; 100 − 40; 650 + □ = 1,000; □ + 7,300 = 10,000)."""
    out = []
    for W, st in g['wholes']:
        for a in range(st, W, st):
            b = W - a
            e = f'{fmt(a)} + □ = {fmt(W)}' if (a // st) % 2 else f'□ + {fmt(a)} = {fmt(W)}'
            out.append(nf(e, fmt(b), [(f'Count up from {fmt(a)} to {fmt(W)}.', f'{fmt(a)} → {fmt(W)}'), (f'{fmt(a)} + {fmt(b)} = {fmt(W)}.', fmt(b))], 'mental'))
            if W == 100 and a % 10 == 0:
                out.append(nf(f'100 − {a}', str(b), [(f'{a} + {b} = 100.', f'{a} + {b} = 100'), (f'So 100 − {a} = {b}.', str(b))]))
    return out


def g_nb_x10(g):
    """× by 10, 100, 1,000 (and ÷ when g['div']): whole numbers, answers to 1,000,000."""
    out = []
    for m in (10, 100, 1000):
        k = len(str(m)) - 1
        for n in list(range(2, 100)) + list(range(101, 1000, 13)):
            p = n * m
            if p > 1000000 or n in (11, 12): continue      # no 11 or 12 facts (Tim: no 11s or 12s anywhere)
            if g.get('mul', True):
                out.append(nf(f'{fmt(n)} × {fmt(m)}', fmt(p), [(f'× {fmt(m)}: each digit moves {k} place{"s" * (k > 1)} to the left.', f'{fmt(n)} → {fmt(p)}'), (f'{fmt(n)} × {fmt(m)} = {fmt(p)}.', fmt(p))]))
            if g.get('div'):
                out.append(nf(f'{fmt(p)} ÷ {fmt(m)}', fmt(n), [(f'÷ {fmt(m)}: each digit moves {k} place{"s" * (k > 1)} to the right.', f'{fmt(p)} → {fmt(n)}'), (f'{fmt(p)} ÷ {fmt(m)} = {fmt(n)}.', fmt(n))]))
    return out


def g_nb_usefacts(g):
    """Use a × fact with tens and hundreds (40 × 3, 300 × 7, 40 × 30): 4.NBT.B.5 / 5.NBT.B.5."""
    out = []
    for a in range(2, 10):
        for b in range(2, 10):
            for ma, mb in g['shapes']:
                x, y = a * ma, b * mb
                e = f'{fmt(x)} × {fmt(y)}'
                zeros = len(str(ma)) - 1 + len(str(mb)) - 1
                out.append(nf(e, fmt(x * y), [(f'Use the fact {a} × {b} = {a * b}.', f'{a} × {b} = {a * b}'),
                                              (f'Put on {zeros} zero{"s" * (zeros > 1)} for the tens and hundreds.', fmt(x * y))]))
    return out


def g_nb_as1000s(g):
    """Add and subtract 1,000s, 100s and 10s mentally (4,600 + 2,300; 7,500 − 800; 34,000 + 5,000): 4.NBT.B.4."""
    rng, out, seen = random.Random('nb-as1000s'), [], set()
    while len(out) < 160:
        kind = len(out) % 4
        if kind == 0: a, b = rng.randint(11, 89) * 100, rng.randint(1, 9) * 100 + rng.choice([0, 1000, 2000])
        elif kind == 1: a, b = rng.randint(11, 99) * 1000, rng.randint(1, 9) * 1000
        elif kind == 2: a, b = rng.randint(101, 999) * 10, rng.randint(1, 9) * 10 * rng.choice([1, 10])
        else: a, b = rng.randint(12, 98) * 1000, rng.randint(1, 9) * 1000 + rng.randint(1, 9) * 100
        plus = rng.random() < 0.5
        r = a + b if plus else a - b
        if r <= 0 or r >= 100000 or (a, b, plus) in seen: continue
        seen.add((a, b, plus))
        op = '+' if plus else '−'
        out.append(nf(f'{fmt(a)} {op} {fmt(b)}', fmt(r), [(f'{"Add" if plus else "Take"} {fmt(b)} in parts: thousands, then hundreds and tens.', f'{fmt(a)} {op} {fmt(b)}'), (f'{fmt(a)} {op} {fmt(b)} = {fmt(r)}.', fmt(r))]))
    return out


def g_nb_factor(g):
    """Factor pairs to 100 (4 × □ = 64, 72 = 8 × □): 4.OA.B.4. No 11s or 12s; no 1 × n."""
    out = []
    for n in range(4, 101):
        for a in range(2, int(n ** 0.5) + 1):
            if n % a: continue
            b = n // a
            if 11 in (a, b) or 12 in (a, b): continue
            for x, y, e in ((a, b, f'{a} × □ = {n}'), (b, a, f'{n} = {b} × □')):
                out.append(nf(e, str(y), [(f'Which number times {x} makes {n}?', f'{x} × ? = {n}'), (f'{x} × {y} = {n}, so {x} and {y} are a factor pair of {n}.', str(y))], 'mental'))
    return out


def g_nb_tenths(g):
    """Tenths and hundredths: 3/10 = □/100, 40/100 = □/10 (4.NF.C.5); add 3/10 + 25/100 (4.NF.C.5); 7/100 = 0.07 (4.NF.C.6)."""
    out, mode = [], g['mode']
    if mode == 'equiv':
        for a in range(1, 10):
            out.append(nf(f'{a}/10 = □/100', str(10 * a), [(f'1 tenth is 10 hundredths.', f'1/10 = 10/100'), (f'{a} tenths = {10 * a} hundredths.', str(10 * a))], 'mental'))
            out.append(nf(f'{10 * a}/100 = □/10', str(a), [(f'10 hundredths make 1 tenth.', f'10/100 = 1/10'), (f'{10 * a} hundredths = {a} tenths.', str(a))], 'mental'))
            out.append(nf(f'□/10 = {10 * a}/100', str(a), [(f'10 hundredths make 1 tenth.', f'10/100 = 1/10'), (f'{10 * a}/100 = {a}/10.', str(a))], 'mental'))
    elif mode == 'add':
        for a in range(1, 10):
            for b in range(1, 100, 3):
                if 10 * a + b > 100: continue
                out.append(nf(f'{a}/10 + {b}/100 = □/100', str(10 * a + b), [(f'Change {a}/10 to hundredths: {10 * a}/100.', f'{a}/10 = {10 * a}/100'), (f'{10 * a} + {b} = {10 * a + b} hundredths.', str(10 * a + b))], 'mental'))
    else:   # decimals
        for a in range(1, 10):
            out.append(nf(f'{a}/10 = □', f'0.{a}', [(f'{a} tenths: write {a} in the tenths place.', f'0.{a}')], 'mental'))
            out.append(nf(f'0.{a} = □/10', str(a), [(f'The {a} is in the tenths place.', f'0.{a} = {a}/10')], 'mental'))
        for b in list(range(1, 10)) + list(range(11, 100, 4)):
            d = f'0.{b:02d}'
            out.append(nf(f'{b}/100 = □', d, [(f'{b} hundredths: the last digit goes in the hundredths place.', d)], 'mental'))
            out.append(nf(f'{d} = □/100', str(b), [(f'{d} is {b} hundredths.', f'{b}/100')], 'mental'))
    return out


def g_nb_m21(g):
    """2-digit × 1-digit mentally (37 × 8 = 30 × 8 + 7 × 8). No 11 or 12."""
    out = []
    for n in range(13, 100, 2 if g.get('thin') else 1):
        if n % 10 == 0: continue
        t, o = n // 10 * 10, n % 10
        for b in range(2, 10):
            out.append(nf(f'{n} × {b}', str(n * b), [(f'Split {n}: {t} and {o}.', f'{t} × {b} = {t * b}, {o} × {b} = {o * b}'), (f'{t * b} + {o * b} = {n * b}.', fmt(n * b))]))
    return out


def g_nb_pow10(g):
    """Powers of 10 (5.NBT.A.2): 10³ = 1,000; 4 × 10² = 400; 45 × 1,000; 3,600 ÷ 100."""
    SUP = '⁰¹²³⁴⁵⁶'
    out = []
    for k in range(1, 7):
        out.append(nf(f'10{SUP[k]}', fmt(10 ** k), [(f'10{SUP[k]} means {k} tens multiplied: a 1 and {k} zero{"s" * (k > 1)}.', ' × '.join(['10'] * k)), (f'10{SUP[k]} = {fmt(10 ** k)}.', fmt(10 ** k))]))
        for a in range(2, 10):
            if k <= 4: out.append(nf(f'{a} × 10{SUP[k]}', fmt(a * 10 ** k), [(f'10{SUP[k]} = {fmt(10 ** k)}.', fmt(10 ** k)), (f'{a} × {fmt(10 ** k)}: put on {k} zero{"s" * (k > 1)}.', fmt(a * 10 ** k))]))
    for f in g_nb_x10({'div': True}):
        if f['answer'].replace(',', '').isdigit() and len(out) < 400: out.append(f)
    return out


def g_nb_xdec(g):
    """Decimals × and ÷ by 10, 100, 1,000 (3.7 × 100 = 370; 45 ÷ 100 = 0.45; 2.5 × 10² = 250): 5.NBT.A.2."""
    SUP = {10: '10¹', 100: '10²', 1000: '10³'}
    rng, out, seen = random.Random('nb-xdec'), [], set()
    while len(out) < 180:
        m = (10, 100, 1000)[len(out) % 3]; k = len(str(m)) - 1
        if rng.random() < 0.5:
            x = Fr(rng.randint(1, 999), rng.choice([10, 100]))
            if x.denominator == 1: continue
            r = x * m; mul = True
        else:
            r = Fr(rng.randint(1, 999), rng.choice([10, 100, 1000]))
            x = r * m
            if r.denominator == 1 or x.denominator not in (1, 10) or x > 9999: continue
            mul = False
        sm = SUP[m] if rng.random() < 0.3 else fmt(m)
        e = f'{nb_dec(x)} {"×" if mul else "÷"} {sm}'
        if e in seen: continue
        seen.add(e)
        out.append(nf(e, nb_dec(r), [(f'{"×" if mul else "÷"} {fmt(m)}: each digit moves {k} place{"s" * (k > 1)} to the {"left" if mul else "right"}.', f'{nb_dec(x)} → {nb_dec(r)}'), (f'{e} = {nb_dec(r)}.', nb_dec(r))]))
    return out


def g_nb_dexp(g):
    """Decimal place value (5.NBT.A.3a): 4.27 = 4 + 0.2 + □; 3 + 0.4 + 0.05 = □."""
    rng, out, seen = random.Random('nb-dexp'), [], set()
    while len(out) < 120:
        w, t, h, th = rng.randint(0, 19), rng.randint(1, 9), rng.randint(1, 9), rng.randint(0, 9) if rng.random() < 0.4 else 0
        n = w + Fr(t, 10) + Fr(h, 100) + Fr(th, 1000)
        parts = ([str(w)] if w else []) + [f'0.{t}', f'0.0{h}'] + ([f'0.00{th}'] if th else [])
        if n in seen: continue
        seen.add(n)
        if len(out) % 2:
            out.append(nf(' + '.join(parts) + ' = □', nb_dec(n), [('Put each part in its place: ones, tenths, hundredths, thousandths.', ' + '.join(parts)), (f'= {nb_dec(n)}', nb_dec(n))], 'mental'))
        else:
            i = rng.randrange(len(parts)); miss = parts[i]; q = parts[:i] + ['□'] + parts[i + 1:]
            out.append(nf(f'{nb_dec(n)} = ' + ' + '.join(q), miss, [(f'Read each digit of {nb_dec(n)} by its place.', ' + '.join(parts)), (f'The missing part is {miss}.', miss)], 'mental'))
    return out


def g_nb_dcr(g):
    """Compare decimals to thousandths (0.45 □ 0.405) and round decimals (4.37 to the nearest tenth): 5.NBT.A.3b, A.4."""
    rng, out, seen = random.Random('nb-dcr'), [], set()
    while len(out) < 140:
        if len(out) % 2 == 0:
            a = Fr(rng.randint(1, 999), 1000) + rng.choice([0, 0, rng.randint(1, 9)])
            k = rng.choice(['swap', 'drop', 'near'])
            if k == 'drop': b = Fr(int(a * 100), 100)
            elif k == 'swap':
                s = nb_dec(a); i, _, f = s.partition('.'); f = (f + '00')[:3]
                b = Fr(int(i)) + Fr(int(f[1] + f[0] + f[2]), 1000)
            else: b = a + Fr(rng.choice([-1, 1]) * rng.choice([1, 10, 100]), 1000)
            if b <= 0 or a == b or (a, b) in seen: continue
            seen.add((a, b)); r = '<' if a < b else '>'
            out.append(nf(f'{nb_dec(a)} □ {nb_dec(b)}', r, [('Line up the decimal points. Compare tenths, then hundredths, then thousandths.', f'{nb_dec(a)} and {nb_dec(b)}'), (f'{nb_dec(a)} {r} {nb_dec(b)}', r)], 'mental'))
        else:
            to = rng.choice([1, 10, 100]); name = {1: 'whole number', 10: 'tenth', 100: 'hundredth'}[to]
            n = Fr(rng.randint(1001, 99999), 1000) if to == 100 else Fr(rng.randint(101, 9999), 100)
            if (n * to).denominator == 1 or (n, to) in seen: continue
            seen.add((n, to)); q = n * to; r = Fr(int(q) + (1 if q - int(q) >= Fr(1, 2) else 0), to)
            out.append(nf(f'Round {nb_dec(n)} to the nearest {name}', nb_dec(r), [(f'Look at the digit after the {name if to > 1 else "ones"} place: 5 or more rounds up.', nb_dec(n)), (f'{nb_dec(n)} rounds to {nb_dec(r)}.', nb_dec(r))], 'mental'))
    return out


def g_nb_fadd(g):
    """Add and subtract fractions with unlike denominators (1/2 + 1/4, 3/4 − 1/3): 5.NF.A.1. Answers in lowest terms, less than 1."""
    out, seen = [], set()
    dens = [2, 3, 4, 5, 6, 8, 10, 12]
    for b in dens:
        for d in dens:
            if b >= d: continue
            if d % b and b * d > 12: continue      # one denominator a multiple of the other, or a small product (1/2 + 1/3)
            for a in range(1, b):
                if gcd(a, b) > 1: continue
                for c in range(1, d):
                    if gcd(c, d) > 1: continue
                    x, y = Fr(a, b), Fr(c, d)
                    L = b * d // gcd(b, d)
                    for e, r, op in ((f'{a}/{b} + {c}/{d}', x + y, '+'), (f'{a}/{b} − {c}/{d}', x - y, '−'), (f'{c}/{d} + {a}/{b}', x + y, '+')):
                        if not 0 < r < 1 or e in seen: continue
                        seen.add(e)
                        out.append(nf(e, nb_frac(r), [(f'Make the denominators the same: {L}ths.', f'{a}/{b} = {a * L // b}/{L}, {c}/{d} = {c * L // d}/{L}'),
                                                      (f'{"Add" if op == "+" else "Subtract"} the numerators, then simplify.', nb_frac(r))]))
    return out


def g_nb_fxw(g):
    """Fraction × whole number with a whole number answer (3/4 × 8 = 6; 12 × 2/3 = 8): 5.NF.B.4a."""
    out = []
    for b in (2, 3, 4, 5, 6, 8, 10):
        for a in range(1, b):
            if gcd(a, b) > 1: continue
            for k in range(1, 11 if b <= 5 else 8):
                n = b * k
                if n > 100: continue
                r = a * k
                out.append(nf(f'{a}/{b} × {n}' if (a + k) % 2 else f'{n} × {a}/{b}', str(r),
                              [(f'1/{b} of {n} is {n} ÷ {b} = {k}.', f'{n} ÷ {b} = {k}'), (f'{a} of those parts: {a} × {k} = {r}.', str(r))]))
    return out


def g_nb_fxf(g):
    """Fraction × fraction (1/2 × 1/3 = 1/6; 2/3 × 3/4 = 1/2): 5.NF.B.4. Answers in lowest terms."""
    out, seen = [], set()
    for b in range(2, 7):
        for d in range(2, 7):
            for a in range(1, b):
                for c in range(1, d):
                    if gcd(a, b) > 1 or gcd(c, d) > 1: continue
                    e = f'{a}/{b} × {c}/{d}'
                    if e in seen: continue
                    seen.add(e); r = Fr(a * c, b * d)
                    st = [(f'Multiply the numerators and the denominators.', f'{a} × {c} = {a * c}, {b} × {d} = {b * d}')]
                    if r != Fr(a * c, b * d) or gcd(a * c, b * d) > 1: st.append((f'Simplify {a * c}/{b * d}.', nb_frac(r)))
                    else: st.append((f'= {nb_frac(r)}', nb_frac(r)))
                    out.append(nf(e, nb_frac(r), st))
    return out


def g_nb_fdiv(g):
    """Fractions as division (3 ÷ 4 = 3/4; 7 ÷ 2 = 3 1/2): 5.NF.B.3."""
    out = []
    for b in range(2, 11):
        for a in range(1, 2 * b + 1):
            if gcd(a, b) > 1: continue
            r = Fr(a, b)
            ans = nb_frac(r, mixed=True)
            st = [(f'{a} shared by {b}: each gets {a}/{b}.', f'{a} ÷ {b} = {a}/{b}')]
            if a > b: st.append((f'{a}/{b} is {a // b} whole{"s" * (a // b > 1)} and {a % b}/{b}.', ans))
            out.append(nf(f'{a} ÷ {b}', ans, st))
            if a < b: out.append(nf(f'{a}/{b} = □ ÷ {b}', str(a), [(f'A fraction is a division: {a}/{b} = {a} ÷ {b}.', str(a))], 'mental'))
    return out


# topic of the week strip (on-screen {t, a})
def t_nb_compare(g, rng):
    out, seen = [], set()
    while len(out) < 40:
        a = rng.randint(g['lo'], g['hi']); s = list(str(a)); i, j = sorted(rng.sample(range(len(s)), 2)); s[i], s[j] = s[j], s[i]
        b = int(''.join(s)) if rng.random() < 0.7 else a + rng.choice([-1, 1]) * rng.choice([1, 10, 100])
        if b < g['lo'] or b == a or (a, b) in seen: continue
        seen.add((a, b)); out.append({'t': f'{fmt(a)} □ {fmt(b)}', 'a': '<' if a < b else '>'})
    return out


def t_nb_units100(g, rng):
    out, seen = [], set()
    while len(out) < 40:
        u = g['units'][len(out) % len(g['units'])]
        a, b = rng.randint(12, 90), rng.randint(3, 60); plus = rng.random() < 0.5
        r = a + b if plus else a - b
        if not 0 < r <= 100 or (a, b, plus, u) in seen: continue
        seen.add((a, b, plus, u)); out.append({'t': f'{a} {u} {"+" if plus else "−"} {b} {u} = □ {u}', 'a': str(r)})
    return out


def t_nb_rows(g, rng):
    out = [{'t': ' + '.join([str(c)] * r) + ' = □', 'a': str(r * c)} for r in range(2, 6) for c in range(2, 6)]
    out += [{'t': ' + '.join([str(c)] * r) + ' = □', 'a': str(r * c)} for r in (2, 3) for c in (10, 5)]
    rng.shuffle(out)
    return out


def t_nb_roundbig(g, rng):
    out, seen = [], set()
    while len(out) < 40:
        to = g['to'][len(out) % len(g['to'])]
        n = rng.randint(max(g['lo'], to + 1), g['hi'])
        if n % to == 0 or (n, to) in seen: continue
        seen.add((n, to)); out.append({'t': f'Round {fmt(n)} to the nearest {fmt(to)}', 'a': fmt((n + to // 2) // to * to)})
    return out


def t_nb_m21(g, rng):
    return [{'t': f['expr'], 'a': f['answer']} for f in rng.sample(g_nb_m21({}), 40)]


def t_nb_div1(g, rng):
    out, seen = [], set()
    while len(out) < 40:
        d = rng.randint(2, 9); q = rng.randint(13, 99 if d < 5 else 60 if rng.random() < 0.8 else 99)
        if q % 10 == 0 or q in (11, 12) or (d, q) in seen or d * q > 999: continue
        seen.add((d, q)); out.append({'t': f'{d * q} ÷ {d}', 'a': str(q)})
    return out


def t_nb_fxw4(g, rng):
    out, seen = [], set()
    while len(out) < 40:
        b = rng.choice([2, 3, 4, 5, 6, 8, 10]); a = rng.randint(1, b - 1); n = rng.randint(2, 9)
        if len(out) % 2 == 0:
            t, ans = f'{n} × {a}/{b} = □/{b}', str(n * a)
        else:
            k = rng.randint(2, 9); t, ans = f'1/{b} × {b * k} = □', str(k)
        if t in seen: continue
        seen.add(t); out.append({'t': t, 'a': ans})
    return out


def t_nb_dcmp4(g, rng):
    out, seen = [], set()
    while len(out) < 40:
        a = Fr(rng.randint(1, 99), 100); b = Fr(rng.randint(1, 9), 10) if rng.random() < 0.6 else Fr(rng.randint(1, 99), 100)
        if a == b or (a, b) in seen: continue
        seen.add((a, b)); out.append({'t': f'{nb_dec(a)} □ {nb_dec(b)}', 'a': '<' if a < b else '>'})
    return out


def t_nb_angle(g, rng):
    out, seen = [], set()
    while len(out) < 40:
        W = (90, 180, 360)[len(out) % 3]; a = rng.randint(1, W // 5 - 1) * 5
        if (W, a) in seen: continue
        seen.add((W, a)); out.append({'t': f'{W}° − {a}° = □°', 'a': str(W - a)})
    return out


def t_nb_rect(g, rng):
    out, seen = [], set()
    while len(out) < 40:
        u = rng.choice(['cm', 'm']); a, b = rng.randint(2, 10), rng.randint(2, 10)
        area = len(out) % 2 == 0
        if (a, b, area) in seen or a == b and rng.random() < 0.6: continue
        seen.add((a, b, area))
        out.append({'t': f'Rectangle {a} {u} by {b} {u}: area = □ {u}²', 'a': str(a * b)} if area else
                   {'t': f'Rectangle {a} {u} by {b} {u}: perimeter = □ {u}', 'a': str(2 * (a + b))})
    return out


def t_nb_mult(g, rng):
    out, seen = [], set()
    while len(out) < 40:
        t = rng.randint(3, 9); k = rng.randint(1, 7)
        n = [t * (k + i) for i in range(4)]
        e = ', '.join(str(x) for x in n[:3]) + ', □'
        if e in seen: continue
        seen.add(e); out.append({'t': e, 'a': str(n[3])})
    return out


def t_nb_morebig(g, rng):
    return [{'t': f['expr'], 'a': f['answer']} for f in g_nb_moreless(dict(g, n=40))]


def t_nb_div2(g, rng):
    out, seen = [], set()
    while len(out) < 40:
        d = rng.randint(2, 9) * 10; q = rng.randint(2, 9) * rng.choice([1, 10, 100])
        if (d, q) in seen: continue
        seen.add((d, q)); out.append({'t': f'{fmt(d * q)} ÷ {d}', 'a': fmt(q)})
    return out


def t_nb_dmul(g, rng):
    out, seen = [], set()
    while len(out) < 40:
        a = Fr(rng.randint(1, 9), rng.choice([10, 100])); b = rng.randint(2, 9)
        t, ans = (f'{nb_dec(a)} × {b}', nb_dec(a * b)) if len(out) % 2 == 0 else (f'{nb_dec(a * b)} ÷ {b}', nb_dec(a))
        if t in seen: continue
        seen.add(t); out.append({'t': t, 'a': ans})
    return out


def t_nb_mixed(g, rng):
    out, seen = [], set()
    while len(out) < 40:
        b = rng.randint(2, 8); w = rng.randint(1, 4); a = rng.randint(1, b - 1)
        n = w * b + a
        t, ans = (f'{n}/{b} = □', f'{w} {a}/{b}') if len(out) % 2 == 0 else (f'{w} {a}/{b} = □/{b}', str(n))
        if t in seen: continue
        seen.add(t); out.append({'t': t, 'a': ans})
    return out


def t_nb_ufdiv(g, rng):
    out, seen = [], set()
    while len(out) < 40:
        b = rng.randint(2, 8); n = rng.randint(2, 9)
        t, ans = (f'1/{b} ÷ {n} = □', f'1/{b * n}') if len(out) % 2 == 0 else (f'{n} ÷ 1/{b} = □', str(n * b))
        if t in seen: continue
        seen.add(t); out.append({'t': t, 'a': ans})
    return out


def t_nb_vol(g, rng):
    out, seen = [], set()
    while len(out) < 40:
        a, b, c = rng.randint(2, 6), rng.randint(2, 6), rng.randint(2, 10)
        if (a, b, c) in seen: continue
        seen.add((a, b, c)); out.append({'t': f'Box {a} cm by {b} cm by {c} cm: volume = □ cm³', 'a': str(a * b * c)})
    return out


def t_nb_ops(g, rng):
    out, seen = [], set()
    while len(out) < 40:
        a, b, c = rng.randint(2, 9), rng.randint(2, 9), rng.randint(2, 9)
        k = len(out) % 4
        t, v = [(f'{a} + {b} × {c}', a + b * c), (f'({a} + {b}) × {c}', (a + b) * c), (f'{a * c + b} − {b} × {c}', a * c + b - b * c),
                (f'{b * c} ÷ {c} + {a}', b + a)][k]
        if v < 0 or t in seen: continue
        seen.add(t); out.append({'t': t, 'a': str(v)})
    return out


def t_nb_dadd(g, rng):
    out, seen = [], set()
    while len(out) < 40:
        a, b = Fr(rng.randint(11, 99), 10), Fr(rng.randint(11, 79), 10); plus = len(out) % 2 == 0
        if not plus and b >= a: continue
        t = f'{nb_dec(a)} {"+" if plus else "−"} {nb_dec(b)}'
        if t in seen: continue
        seen.add(t); out.append({'t': t, 'a': nb_dec(a + b if plus else a - b)})
    return out


GEN.update({'nb_addsub10': g_nb_addsub10, 'nb_doubles': g_nb_doubles, 'nb_make10': g_nb_make10, 'nb_sub20': g_nb_sub20,
            'nb_all20': g_nb_all20, 'nb_moreless': g_nb_moreless, 'nb_skip1000': g_nb_skip1000, 'nb_as110': g_nb_as110,
            'nb_as100': g_nb_as100, 'nb_across': g_nb_across, 'nb_dd': g_nb_dd, 'nb_bond': g_nb_bond, 'nb_x10': g_nb_x10,
            'nb_usefacts': g_nb_usefacts, 'nb_as1000s': g_nb_as1000s, 'nb_factor': g_nb_factor, 'nb_tenths': g_nb_tenths,
            'nb_m21': g_nb_m21, 'nb_pow10': g_nb_pow10, 'nb_xdec': g_nb_xdec, 'nb_dexp': g_nb_dexp, 'nb_dcr': g_nb_dcr,
            'nb_fadd': g_nb_fadd, 'nb_fxw': g_nb_fxw, 'nb_fxf': g_nb_fxf, 'nb_fdiv': g_nb_fdiv,
            't_nb_compare': t_nb_compare, 't_nb_units100': t_nb_units100, 't_nb_rows': t_nb_rows, 't_nb_roundbig': t_nb_roundbig,
            't_nb_m21': t_nb_m21, 't_nb_div1': t_nb_div1, 't_nb_fxw4': t_nb_fxw4, 't_nb_dcmp4': t_nb_dcmp4, 't_nb_angle': t_nb_angle,
            't_nb_rect': t_nb_rect, 't_nb_mult': t_nb_mult, 't_nb_morebig': t_nb_morebig, 't_nb_div2': t_nb_div2,
            't_nb_dmul': t_nb_dmul, 't_nb_mixed': t_nb_mixed, 't_nb_ufdiv': t_nb_ufdiv, 't_nb_vol': t_nb_vol, 't_nb_ops': t_nb_ops,
            't_nb_dadd': t_nb_dadd})


def easy(f):
    """Support facts: smaller numbers first (a factor or an addend of 5 or less)."""
    nums = [int(x) for x in re.findall(r'\d+', str(f['expr']).replace('□', ''))]
    if f.get('form', '').startswith('div'): nums = [f['expr'][1], int(f['answer'])]
    return min(nums) <= 5 if nums else True


def spread(lists):
    """Interleave the skills' facts in proportion (a bigger share comes up more often all through the level)."""
    tagged = [((i + 0.5) / len(li), j, f) for j, li in enumerate(lists) for i, f in enumerate(li)]
    return [f for _, _, f in sorted(tagged, key=lambda x: (x[0], x[1]))]


def shares(mix, total):
    """Scale a level's mix (facts per skill, adding to per_level) to another total, every skill keeping at least 1."""
    s = sum(mix.values()); raw = {k: v * total / s for k, v in mix.items()}
    out = {k: max(1, int(v)) for k, v in raw.items()}
    for k in sorted(raw, key=lambda k: raw[k] - int(raw[k]), reverse=True):
        if sum(out.values()) >= total: break
        out[k] += 1
    while sum(out.values()) > total:
        k = max(out, key=out.get); out[k] -= 1
    return out


def build(grade):
    sp = json.load(open(os.path.join(SPEC, grade + '.json'), encoding='utf-8'))
    old = json.load(open(os.path.join(OUT, grade + '.json'), encoding='utf-8'))
    WPL, NW = sp['weeks_per_level'], sp['weeks']
    cal = calendar(grade, sp.get('pace', 'Standard')); fw = first_weeks(cal)
    pools, cursor = {}, {}
    for sid, sk in sp['skills'].items():
        p = GEN[sk['gen']['kind']](sk['gen'])
        for f in p:
            f.update(stage=sid, stage_name=sk['name'], src='Common Core ' + sk['ccss'], pic=None,
                     strand='review' if sk.get('review') else 'core')
        random.Random(f'nf-ccss-{grade}-{sid}').shuffle(p)
        pools[sid] = p; cursor[sid] = {False: 0, True: 0}
    problems, report = [], []
    levels = []
    for i, L in enumerate(sp['levels']):
        k = i + 1; weeks = list(range(WPL * i + 1, WPL * k + 1))
        new = L.get('new', [])
        name = sp['skills'][new[0]]['name'] if new else L['name']
        for sid in new:
            taught = [fw[s] for s in sp['skills'][sid].get('lessons', []) if s in fw]
            if taught:
                t = min(taught)
                if weeks[-1] < t: problems.append(f'Level {k} ({name}) ends in week {weeks[-1]}, before its lessons (week {t})')
                report.append((k, weeks, name, t))
            else:
                report.append((k, weeks, name, None))
        lv = dict(level=k, weeks=weeks, name=name, stages=list(L['mix']), new=new,
                  ccss=sorted({sp['skills'][s]['ccss'] for s in L['mix']}))
        for support, total, tag in ((False, sp['per_level'], f'l{k}'), (True, sp['per_level_support'], f'l{k}s')):
            want = L['mix'] if not support else shares(L['mix'], total)
            seen, lists = set(), []
            for sid, n in want.items():
                pool = pools[sid]
                if support:
                    pe = [f for f in pool if easy(f)]
                    pool = pe if len(pe) >= n else pool
                got, c, tries = [], cursor[sid][support], 0
                while len(got) < n and tries < len(pool):
                    f = pool[c % len(pool)]; c += 1; tries += 1
                    if f['key'] in seen: continue
                    seen.add(f['key']); got.append(dict(f, role='current step' if sid in new else 'spaced review'))
                cursor[sid][support] = c
                if len(got) < n: problems.append(f'Level {k}{" Support" if support else ""}: {sid} has only {len(got)} of {n} facts')
                lists.append(got)
            items = []
            for j, f in enumerate(spread(lists)):
                it = R._fact_item(j + 1, f, f'fluency-{grade.lower()}-{tag}', 'f')
                it['id'] = f'fluency-{grade.lower()}-{tag}-{j + 1}'
                it.pop('steps_detail', None)
                m = re.fullmatch(r'(?:(\d+) )?(\d+)/(\d+)', str(f['answer']))   # a fraction answer (G5): stacked boxes on the paper
                if m: it.update(kind='fraction', frac_boxes=[len(m.group(1) or ''), len(m.group(2)), len(m.group(3))])
                items.append(it)
            lv['items_support' if support else 'items'] = items
        levels.append(lv)
    # lessons map: the level whose weeks hold the lesson (first week on the calendar); the rest keep their level
    pre = grade.lower() + '-'
    lessons = dict(old.get('lessons', {}))
    moved = 0
    for s, w in fw.items():
        if not s.startswith(pre): continue
        lvl = max(1, min(len(levels), math.ceil(w / WPL)))
        if lessons.get(s) != lvl: moved += 1
        lessons[s] = lvl
    # topic skills (on-screen fact shape) and the strip
    tsk = []
    for sid, sk in sp.get('topic_skills', {}).items():
        facts = [dict(f, s=sid) for f in GEN[sk['gen']['kind']](sk['gen'], random.Random(f'nf-ccss-{grade}-{sid}'))]
        facts = [{'s': f['s'], 't': f['t'], 'a': f['a']} for f in facts]
        tsk.append({'id': sid, 'name': sk['name'], 'strand': sk['strand'], 'ccss': sk['ccss'], 'levels': [], 'facts': facts, 'topic': 1})
    topics, covered = [], set()
    for T in sp.get('topics', []):
        a, b = T['weeks']; covered.update(range(a, b + 1))
        ls = [s for s, w in fw.items() if a <= w <= b]   # every calendar lesson of those weeks (G3 borrows some g1-/g2- lessons)
        topics.append(dict(T, lessons=ls))
    miss = [w for w in range(1, NW + 1) if w not in covered]
    if miss: problems.append(f'topic strip has no topic for weeks {miss}')
    info = {sid: {'strand': sk['strand'], 'ccss': sk['ccss'], **({'review': 1} if sk.get('review') else {})} for sid, sk in sp['skills'].items()}
    out = {'format': 'awsaj-fluency/1', 'grade': grade, 'weeks_per_level': WPL,
           'about': 'Fluency level ladder in Common Core order (Tim 20 Dec, option B: core facts first + topic of the week '
                    'strip). Easier / Same / Harder swap the Quick facts row for facts of a lower or higher level. Built by '
                    'lessons/_kit/build_nf_ccss.py from lessons/papers/fluency/ccss/' + grade + '.json.',
           'levels': levels, 'lessons': lessons, 'skill_info': info, 'topic_skills': tsk, 'topics': topics}
    return out, problems, report, moved


def main(argv):
    grades = argv or sorted(f[:-5] for f in os.listdir(SPEC) if f.endswith('.json'))
    bad = 0
    for g in grades:
        out, problems, report, moved = build(g)
        for k, weeks, name, t in report:
            print(f'  Level {k:2} weeks {weeks[0]:2}-{weeks[-1]:2}  {name:42}  ' + (f'lessons first teach it in week {t}' if t else 'review / practice'))
        for p in problems: print('PROBLEM', g, p)
        bad += len(problems)
        path = os.path.join(OUT, g + '.json')
        json.dump(out, open(path, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        print(f'{g}: {len(out["levels"])} levels, {sum(len(L["items"]) for L in out["levels"])} Core facts, '
              f'{len(out["topics"])} topic strip entries, {len(out["lessons"])} lessons ({moved} moved to their calendar level); '
              f'{os.path.getsize(path) // 1024} KB')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main(sys.argv[1:])
