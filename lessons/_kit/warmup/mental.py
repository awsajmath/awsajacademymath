"""Mental number skills: the rotating half of every Quick facts row and homework Facts section (Tim, 4 Dec,
handoff/warmups-all/MIXED_SKILLS.md). The idea of a rotating mix of key number skills is from Mr Barton's Plenty in 20;
the FORMS follow handoff/warmups-all/PLENTY_IN_20_QUESTION_TYPES.md (the answer box anywhere in the sentence,
"k more/less than n", a sequence with a gap, words to figures, non-standard ways to break apart, compare), with our own numbers
and CCSS grade ranges. About 40% of the items cross a ten or a hundred or need an exchange.

SKILLS[grade] = [(skill, name)], in groups of about 3 by position: the week's group is week % k (k = len // 3), so each
skill comes back every 2 weeks (1 for PK) and a row's mental slots are different skills.
make(skill, grade, rng, support) -> fact dict:
  show    the words and numbers printed on the fact card (□ is the answer box when it sits inside the sentence);
  expr    the same, for the teacher pages and the player prompt;
  answer  the box answer as printed; chk: an arithmetic expression verify.py works out again (cmp, rnd, frac allowed);
  form 'mental', skill, steps [{text, change}], pic (Support only, or None).
"""
import random

from . import cpv_words as W
from . import steps as STEPS

SKILLS = {
    'PK': [('more1', '1 more, 1 less'), ('bond5', 'parts of 5'), ('subit', 'how many (subitize)'), ('double', 'doubles to 6')],
    'K': [('more1', '1 more, 1 less to 20'), ('bond10', 'bonds to 5 and 10'), ('countgap', 'count on and back'),
          ('double', 'doubles to 10'), ('teen', 'teen numbers: 10 and some more'), ('addsub10', 'add and subtract within 10')],
    'G1': [('more10', '10 more, 10 less'), ('bond20', 'bonds to 10 and 20'), ('tens', 'add and subtract tens'),
           ('dblhalf', 'doubles and halves'), ('tensones', 'tens and ones'), ('countgap', 'count in 2s, 5s and 10s')],
    'G2': [('more100', '10 or 100 more or less'), ('bond100', 'bonds to 100'), ('add1s10s100s', 'add and subtract 1s, 10s, 100s'),
           ('compare', 'compare with <, > or ='), ('countgap', 'count in 5s, 10s, 50s, 100s'), ('partition', 'hundreds, tens and ones'),
           ('words', 'number words to figures')],
    'G3': [('more1000', '10, 100, 1,000 more or less'), ('round', 'round to 10 and 100'), ('x10', '× and ÷ 10'),
           ('mentalx', 'multiply and divide mentally'), ('fracof', 'unit fractions of amounts'), ('countgap', 'count in 25s, 50s, 100s, 1,000s')],
    'G4': [('more10000', 'up to 10,000 more or less'), ('round', 'round to 10, 100, 1,000'), ('x100', '× and ÷ by 10 and 100'),
           ('factor', 'factor pairs and missing factors'), ('tenths', 'tenths and hundredths'), ('compare', 'compare with <, > or =')],
    'G5': [('x1000', '× and ÷ by 10, 100, 1,000'), ('round', 'rounding'), ('decimals', 'decimal bonds and steps'),
           ('related', 'related facts (40 × 3, 240 ÷ 6)'), ('fracof', 'fractions of amounts'), ('partition', 'non-standard ways to break apart')],
}


def S(text, change=''): return {'text': text, 'change': change}


def fmt(n):
    if isinstance(n, float):
        s = f'{n:.3f}'.rstrip('0').rstrip('.')
        return s
    return f'{n:,}' if abs(n) >= 1000 else str(n)


def _box_sentence(a, op, b, c, rng, where=None):
    """a op b = c with the box in one of 4 places (Plenty in 20 forms, incl. '□ = a + b')."""
    where = where if where is not None else rng.choice(['c', 'c', 'b', 'a', 'left'])
    A, B, Cc = fmt(a), fmt(b), fmt(c)
    if where == 'c': return f'{A} {op} {B} = □', c
    if where == 'b': return f'{A} {op} □ = {Cc}', b
    if where == 'a': return f'□ {op} {B} = {Cc}', a
    return f'□ = {A} {op} {B}', c


def make(skill, grade, rng, support=False):
    g = grade
    f = None
    cross = rng.random() < .4                       # about 40% cross a ten or a hundred
    if skill == 'more1':
        hi = 5 if g == 'PK' or support else 20
        n = rng.randint(1, hi - 1); more = rng.random() < .55
        if not more: n = max(n, 2)
        v = n + 1 if more else n - 1
        f = dict(show=f'1 {"more" if more else "less"} than {n}', answer=v, chk=f'{n} {"+" if more else "-"} 1',
                 steps=[S(f'Say {n}. Count {"on" if more else "back"} 1.', f'{n} → {v}'), S(f'The answer is {v}.', str(v))],
                 pic=('frame2', n, 1) if support and more and n + 1 <= 10 else None)
    elif skill in ('bond5', 'bond10', 'bond20', 'bond100'):
        tot = {'bond5': 5, 'bond10': rng.choice([5, 10]) if not support else 5, 'bond20': rng.choice([10, 20]), 'bond100': 100}[skill]
        if skill == 'bond10' and not support: tot = 10 if rng.random() < .7 else 5
        if skill == 'bond100':
            a = rng.randint(1, 9) * 10 if support or not cross else rng.randint(11, 89)
        else:
            a = rng.randint(1, tot - 1) if skill != 'bond20' or tot == 10 else rng.randint(11, 19) if not cross else rng.randint(1, 9)
        b = tot - a
        show, ans = _box_sentence(a, '+', b, tot, rng, where=rng.choice(['b', 'a', 'b', 'left' if skill != 'bond5' else 'b']))
        if ans == tot: show, ans = f'{a} + □ = {tot}', b
        f = dict(show=show, answer=ans, chk=f'{tot} - {a if ans == b else b}',
                 steps=[S(f'The whole is {tot}.', str(tot)), S(f'{a if ans == b else b} and what make {tot}?', f'{tot} − {a if ans == b else b}'),
                        S(f'The missing part is {ans}.', str(ans))],
                 pic=('frame2', a, b) if support and tot <= 10 else None)
    elif skill == 'subit':
        n = rng.randint(1, 3 if support else 6)
        f = dict(show='How many?', answer=n, chk=f'{n}', steps=[S('Look. Do not count one by one.', ''), S(f'I see {n}.', str(n))],
                 pic=('dots', n), form_count=True)
    elif skill in ('double', 'dblhalf'):
        hi = {'PK': 3, 'K': 5, 'G1': 10}.get(g, 10)
        a = rng.randint(1, min(hi, 5) if support else hi)
        if skill == 'dblhalf' and rng.random() < .5:
            n = 2 * rng.randint(2, 10 if not support else 5)
            f = dict(show=f'Half of {n}', answer=n // 2, chk=f'{n} / 2', steps=[S('Half: 2 equal parts.', f'{n} ÷ 2'), S(f'Half of {n} is {n // 2}.', str(n // 2))])
        else:
            show, ans = (f'Double {a}', 2 * a) if skill == 'dblhalf' or rng.random() < .5 else _box_sentence(a, '+', a, 2 * a, rng, where='c')
            f = dict(show=show, answer=ans, chk=f'{a} * 2', steps=[S(f'Double {a}: {a} and {a}.', f'{a} + {a}'), S(f'The answer is {2 * a}.', str(2 * a))],
                     pic=('frame2', a, a) if support and 2 * a <= 10 else None)
    elif skill == 'countgap':
        st = {'K': [1, 1, 2, 10], 'G1': [2, 5, 10], 'G2': [5, 10, 50, 100], 'G3': [25, 50, 100, 1000]}[g]
        s = rng.choice(st[:2] if support else st)
        back = rng.random() < .25
        start = rng.randint(1 if s == 1 else 0, 8 if s == 1 else 6) * (s if s > 1 else 1) + (rng.randint(1, 9) if s == 1 and g != 'K' else 0)
        if back: start += 3 * s
        seq = [start + (-i if back else i) * s for i in range(4)]
        gap = rng.randint(1, 3)
        show = ', '.join('□' if i == gap else fmt(x) for i, x in enumerate(seq))
        f = dict(show=show, answer=seq[gap], chk=f'{seq[0]} {"-" if back else "+"} {gap} * {s}',
                 steps=[S(f'Find the jump: {"−" if back else "+"}{s}.', f'{fmt(seq[0])} → {fmt(seq[1]) if gap != 1 else fmt(seq[2])}'),
                        S(f'The missing number is {fmt(seq[gap])}.', fmt(seq[gap]))])
    elif skill == 'teen':
        o = rng.randint(1, 9)
        show, ans = rng.choice([(f'10 + {o} = □', 10 + o), (f'10 + □ = {10 + o}', o), (f'{10 + o} = 10 + □', o)])
        f = dict(show=show, answer=ans, chk=f'{10 + o} - 10' if ans == o else f'10 + {o}',
                 steps=[S(f'{10 + o} is 10 and {o} more.', f'10 + {o}'), S(f'The answer is {ans}.', str(ans))], pic=('frames', 10 + o) if support else None)
    elif skill == 'addsub10':
        t = rng.randint(3, 10 if not support else 6); a = rng.randint(1, t - 1)
        if rng.random() < .5:
            show, ans = _box_sentence(a, '+', t - a, t, rng)
            chk = {a: f'{t} - {t - a}', t - a: f'{t} - {a}'}.get(ans, f'{a} + {t - a}') if ans != t else f'{a} + {t - a}'
        else:
            show, ans = _box_sentence(t, '−', a, t - a, rng, where=rng.choice(['c', 'c', 'b']))
            chk = f'{t} - {a}' if ans == t - a else f'{t} - {t - a}'
        f = dict(show=show, answer=ans, chk=chk, steps=[S('Use the fact family.', f'{a} + {t - a} = {t}'), S(f'The box is {ans}.', str(ans))])
    elif skill in ('more10', 'more100', 'more1000', 'more10000'):
        d = {'more10': [10], 'more100': [10, 10, 100], 'more1000': [10, 100, 1000], 'more10000': [100, 1000, 10000]}[skill]
        d = rng.choice(d[:1] if support else d)
        lo, hi = {'more10': (11, 89), 'more100': (110, 989), 'more1000': (1100, 9899), 'more10000': (11000, 98999)}[skill]
        if support: lo, hi = {'more10': (11, 59), 'more100': (21, 99), 'more1000': (110, 989), 'more10000': (1100, 9899)}[skill]
        more = rng.random() < .55
        n = rng.randint(lo, hi)
        if cross:                                   # make the next place change (394 + 10, 1,004 − 10)
            p = d * 10
            n = (n // p) * p + (p - d + rng.randint(0, d - 1) if more else rng.randint(0, d - 1))
            n = max(n, lo if not more else n)
            if not more and n < d: n += p
        v = n + d if more else n - d
        show = rng.choice([f'{fmt(d)} {"more" if more else "less"} than {fmt(n)}', f'{fmt(n)} {"+" if more else "−"} {fmt(d)} = □'])
        f = dict(show=show, answer=v, chk=f'{n} {"+" if more else "-"} {d}',
                 steps=[S(STEPS.more_less(d, n, v, more), f'{"+" if more else "−"}{fmt(d)}'),
                        S(f'{fmt(n)} → {fmt(v)}.', fmt(v))],
                 pic=('b10', n // 10, n % 10) if support and n < 100 else None)
    elif skill == 'tens':
        a, b = rng.randint(1, 9) * 10, rng.randint(1, 9) * 10
        if a + b > 100 or rng.random() < .5:
            a, b = max(a, b), min(a, b)
            if a == b: a += 10 if a < 90 else 0; b -= 10 if a == b else 0
            show, ans = _box_sentence(a, '−', b, a - b, rng, where=rng.choice(['c', 'b'])); chk = f'{a} - {b}' if ans == a - b else f'{a} - {a - b}'
        else:
            show, ans = _box_sentence(a, '+', b, a + b, rng); chk = f'{a} + {b}' if ans == a + b else (f'{a + b} - {b}' if ans == a else f'{a + b} - {a}')
        f = dict(show=show, answer=ans, chk=chk, steps=[S('Count in tens.', f'{a // 10} tens and {b // 10} tens'), S(f'The box is {ans}.', str(ans))])
    elif skill == 'tensones':
        t, o = rng.randint(1, 9), rng.randint(1, 9)
        n = 10 * t + o
        show, ans = rng.choice([(f'{t} tens and {o} ones = □', n), (f'{n} = {10 * t} + □', o), (f'{n} = □ + {o}', 10 * t), (f'{o} + {10 * t} = □', n)])
        f = dict(show=show, answer=ans, chk={n: f'{t} * 10 + {o}', o: f'{n} - {10 * t}', 10 * t: f'{n} - {o}'}[ans],
                 steps=[S(f'{n} is {t} tens and {o} ones.', f'{10 * t} + {o}'), S(f'The box is {ans}.', str(ans))],
                 pic=('b10', t, o) if support else None)
    elif skill == 'add1s10s100s':
        n = rng.randint(101, 899)
        d = rng.choice([1, 10, 100]) * rng.randint(1, 4 if support else 9)
        plus = rng.random() < .55
        if cross and d < 100:
            if plus: n = n // 100 * 100 + rng.randint(91 if d < 10 else 70, 99) if d < 10 else n // 100 * 100 + rng.randint(7, 9) * 10 + n % 10
            else: n = n // 100 * 100 + (rng.randint(0, 3) if d < 10 else rng.randint(0, 2) * 10 + n % 10)
            if not plus and n - d < 0: n += 100
        if not plus and n - d < 0: plus = True
        v = n + d if plus else n - d
        show, ans = _box_sentence(n, '+' if plus else '−', d, v, rng, where=rng.choice(['c', 'c', 'left', 'b']))
        chk = f'{n} {"+" if plus else "-"} {d}' if ans == v else (f'{v} - {n}' if plus else f'{n} - {v}')
        f = dict(show=show, answer=ans, chk=chk, steps=[S(f'Which digit changes? {"Add" if plus else "Take"} {d}.', f'{n} {"+" if plus else "−"} {d}'),
                                                       S(f'The box is {ans}.', str(ans))])
    elif skill == 'compare':
        if g == 'G4':
            a = rng.randint(10000, 99999); b = int(str(a)[0] + str(a)[2] + str(a)[1] + str(a)[3:]) if rng.random() < .5 else a + rng.choice([-1000, 1000, -100, 100])
        else:
            a = rng.randint(100, 999)
            k = rng.choice(['swap', 'same_h', 'expanded', 'random'])
            if k == 'swap': b = int(str(a)[::-1]) if str(a)[-1] != '0' else a + 10
            elif k == 'same_h': b = a // 100 * 100 + rng.randint(0, 99)
            elif k == 'expanded': b = a if rng.random() < .4 else a + rng.choice([-10, 10, -1, 1])
            else: b = rng.randint(100, 999)
            if k == 'expanded':
                parts = ' + '.join(str(x) for x in (b // 100 * 100, b // 10 % 10 * 10, b % 10) if x)
                show = f'{fmt(a)} □ {parts}'
                sign = '<' if a < b else '>' if a > b else '='
                f = dict(show=show, answer=sign, chk=f'cmp({a}, {b})', steps=[S(f'Work out the right side: {b}.', f'{parts} = {b}'),
                                                                              S(f'{a} {sign} {b}.', sign)])
        if not f:
            sign = '<' if a < b else '>' if a > b else '='
            f = dict(show=f'{fmt(a)} □ {fmt(b)}', answer=sign, chk=f'cmp({a}, {b})',
                     steps=[S('Compare the first digits, then the next.', f'{fmt(a)} and {fmt(b)}'), S(f'{fmt(a)} {sign} {fmt(b)}.', sign)])
    elif skill == 'partition':
        if g == 'G5':
            n = rng.randint(10000, 99999); th = n // 1000 * 1000; rest = n - th
            k = rng.randint(1, th // 1000 - 1) * 1000 if th >= 2000 else 0
            show = f'{fmt(n)} = {fmt(th - k)} + □'
            f = dict(show=show, answer=k + rest, chk=f'{n} - {th - k}', steps=[S('Take the known part away.', f'{fmt(n)} − {fmt(th - k)}'), S(f'The box is {fmt(k + rest)}.', fmt(k + rest))])
        else:
            h, t, o = rng.randint(2, 9), rng.randint(1, 9), rng.randint(1, 9)
            n = 100 * h + 10 * t + o
            show, ans = rng.choice([(f'{n} = {100 * h} + □ + {o}', 10 * t), (f'{n} = □ + {10 * t} + {o}', 100 * h),
                                    (f'{n} = {100 * (h - 1)} + □ + {o}', 100 + 10 * t), (f'{o} + {100 * h} + {10 * t} = □', n)])
            f = dict(show=show, answer=ans, chk={10 * t: f'{n} - {100 * h} - {o}', 100 * h: f'{n} - {10 * t} - {o}', 100 + 10 * t: f'{n} - {100 * (h - 1)} - {o}', n: f'{100 * h} + {10 * t} + {o}'}[ans],
                     steps=[S('Take the known parts away.', show.replace('□', '?')), S(f'The box is {ans}.', str(ans))])
    elif skill == 'words':
        n = rng.choice([rng.randint(101, 999), rng.randint(1, 9) * 100 + rng.randint(1, 9), rng.randint(1, 9) * 100 + rng.randint(11, 19)])
        if support: n = rng.randint(21, 99)
        f = dict(show=f'{W.words(n)} = □', answer=n, chk=f'words({n})', wrap=True,
                 steps=[S('Read each part: hundreds, then tens and ones.', W.words(n)), S(f'In figures: {n}.', str(n))])
    elif skill == 'round':
        to = rng.choice({'G3': [10, 100], 'G4': [10, 100, 1000], 'G5': [1000, 10000, 1]}[g] if not support else [10, 100])
        if to == 1:
            v = round(rng.randint(10, 999) + rng.randint(1, 9) / 10, 1)
            if v * 10 % 10 == 5: v = round(v + .1, 1)
            ans = int(v + .5)
            f = dict(show=f'Round {fmt(v)} to the nearest whole number', answer=ans, chk=f'rnd({v}, 1)', wrap=True,
                     steps=[S('Look at the tenths digit.', fmt(v)), S(f'{fmt(v)} rounds to {ans}.', str(ans))])
        else:
            lo = rng.randint(1, 9 if to < 1000 else 90) * to * (10 if to == 10 and g != 'G3' else 1)
            v = lo + rng.randint(1, to - 1)
            if (v - lo) * 2 == to: v += 1
            ans = (v + to // 2) // to * to
            f = dict(show=f'Round {fmt(v)} to the nearest {fmt(to)}', answer=ans, chk=f'rnd({v}, {to})', wrap=True,
                     steps=[S(f'{fmt(v)} is between {fmt(v // to * to)} and {fmt(v // to * to + to)}.', ''), S(f'It rounds to {fmt(ans)}.', fmt(ans))])
    elif skill in ('x10', 'x100', 'x1000'):
        ms = {'x10': [10], 'x100': [10, 100], 'x1000': [10, 100, 1000]}[skill]
        m = rng.choice(ms[:1] if support else ms)
        if skill == 'x1000' and rng.random() < .5 and not support:
            a = round(rng.randint(1, 999) / 10, 1)
            v = round(a * m, 3)
            f = dict(show=f'{fmt(a)} × {fmt(m)} = □', answer=fmt(v), chk=f'{a} * {m}',
                     steps=[S(f'× {fmt(m)}: the digits move {len(str(m)) - 1} places left.', f'{fmt(a)} → {fmt(v)}'), S(f'The answer is {fmt(v)}.', fmt(v))])
        else:
            a = rng.randint(2, 99 if not support else 9)
            if rng.random() < .5:
                show, ans = _box_sentence(a, '×', m, a * m, rng, where=rng.choice(['c', 'c', 'a'])); chk = f'{a} * {m}' if ans == a * m else f'{a * m} / {m}'
            else:
                show, ans = _box_sentence(a * m, '÷', m, a, rng, where='c'); chk = f'{a * m} / {m}'
            f = dict(show=show, answer=ans, chk=chk, steps=[S(f'× or ÷ {fmt(m)}: the digits move {len(str(m)) - 1} place{"s" if m > 10 else ""}.', show.replace('□', '?')),
                                                          S(f'The box is {fmt(ans)}.', fmt(ans))])
    elif skill == 'mentalx':
        t, n = rng.randint(2, 5 if support else 9), rng.randint(2, 9)
        if rng.random() < .5:
            show, ans = f'{t} × {fmt(n * 10)} = □', t * n * 10; chk = f'{t} * {n * 10}'
        else:
            show, ans = f'{fmt(t * n * 10)} ÷ {t} = □', n * 10; chk = f'{t * n * 10} / {t}'
        f = dict(show=show, answer=ans, chk=chk, steps=[S(f'Use the fact {t} × {n} = {t * n}.', f'{t} × {n}'), S(f'10 times bigger: {ans}.', fmt(ans))])
    elif skill == 'related':
        t, n = rng.randint(2, 9), rng.randint(2, 9)
        k = rng.choice([10, 100]) if not support else 10
        if rng.random() < .5:
            show, ans, chk = f'{fmt(t * k)} × {n} = □', t * k * n, f'{t * k} * {n}'
        else:
            show, ans, chk = f'{fmt(t * n * k)} ÷ {n} = □', t * k, f'{t * n * k} / {n}'
        f = dict(show=show, answer=ans, chk=chk, steps=[S(f'Use the fact {t} × {n} = {t * n}.', f'{t} × {n}'), S(f'{k} times bigger: {fmt(ans)}.', fmt(ans))])
    elif skill == 'fracof':
        d = rng.choice([2, 3, 4, 5] if support or g == 'G3' else [3, 4, 5, 8, 10])
        num = 1 if g == 'G3' or support else rng.randint(1, d - 1)
        whole = d * rng.randint(2, 6 if support else 12)
        ans = whole // d * num
        f = dict(show=f'{num}/{d} of {fmt(whole)} = □', answer=ans, chk=f'frac({num}, {d}) * {whole}',
                 steps=[S(f'Divide {whole} into {d} equal parts.', f'{whole} ÷ {d} = {whole // d}'),
                        S(f'Take {num} part{"s" if num > 1 else ""}.', f'{whole // d} × {num} = {ans}')])
    elif skill == 'factor':
        a, b = rng.randint(2, 12), rng.randint(2, 12)
        show, ans = rng.choice([(f'□ × {b} = {a * b}', a), (f'{a} × □ = {a * b}', b), (f'{a * b} = {a} × □', b)])
        f = dict(show=show, answer=ans, chk=f'{a * b} / {b}' if ans == a else f'{a * b} / {a}',
                 steps=[S(f'Which number times {b if ans == a else a} makes {a * b}?', f'{a * b} ÷ {b if ans == a else a}'), S(f'The box is {ans}.', str(ans))])
    elif skill == 'tenths':
        if rng.random() < .5:
            k = rng.randint(1, 9)
            show, ans, chk = f'{k}/10 = 0.□', k, f'{k}'
            f = dict(show=show, answer=ans, chk=chk, steps=[S(f'{k} tenths is 0.{k}.', f'0.{k}'), S(f'The box is {k}.', str(k))])
        else:
            a = rng.randint(1, 9)
            f = dict(show=f'0.{a} + □ = 1', answer=fmt(round(1 - a / 10, 1)), chk=f'1 - {a / 10}',
                     steps=[S(f'{a} tenths and how many tenths make 10 tenths?', f'10 − {a} = {10 - a}'), S(f'The box is 0.{10 - a}.', f'0.{10 - a}')])
    elif skill == 'decimals':
        if rng.random() < .5:
            a = rng.randint(1, 99) if not support else rng.randint(1, 9) * 10
            f = dict(show=f'{fmt(a / 100)} + □ = 1', answer=fmt(round(1 - a / 100, 2)), chk=f'1 - {a / 100}',
                     steps=[S('Make 1 whole: 100 hundredths.', f'100 − {a} = {100 - a}'), S(f'The box is {fmt(round(1 - a / 100, 2))}.', fmt(round(1 - a / 100, 2)))])
        else:
            a = round(rng.randint(10, 99) / 10, 1)
            if cross: a = round(int(a) + .9, 1)
            v = round(a + .1, 1)
            f = dict(show=f'{fmt(a)} + 0.1 = □', answer=fmt(v), chk=f'{a} + 0.1',
                     steps=[S('Add 1 tenth.', f'{fmt(a)} + 0.1'), S(f'The answer is {fmt(v)}.', fmt(v))])
    if f is None: raise ValueError(skill)
    f.setdefault('pic', None)
    f['answer'] = fmt(f['answer']) if not isinstance(f['answer'], str) else f['answer']
    f.update(expr=f['show'], form='count' if f.pop('form_count', False) else 'mental', skill=skill)
    if f['form'] == 'count': f['pic'] = ('dots', int(f['answer']))
    return f


def skill_group(grade, week):
    """The week's mental skills: group week % 3 of the grade's list (each skill returns every 3 weeks at the latest)."""
    sk = [s for s, _ in SKILLS[grade]]
    k = max(1, len(sk) // 3)                       # groups of about 3: each skill returns every k (2 or 3) weeks
    grp = [s for i, s in enumerate(sk) if i % k == week % k]
    return grp or sk


if __name__ == '__main__':
    for g in SKILLS:
        rng = random.Random(1)
        for s, _ in SKILLS[g]:
            f = make(s, g, rng)
            print(g, s, '|', f['show'], '=>', f['answer'], '| chk', f['chk'])
