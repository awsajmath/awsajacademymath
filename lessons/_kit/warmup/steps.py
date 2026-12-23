"""Show steps for warm-up and homework items (DESIGN_RULES 4b, Tim 4 Dec): one short step per press, top to bottom,
each saying what we do and why with the number change beside it; the last step states the answer.

steps_item(item) and steps_fact(fact) return a list of dicts {text, change}: `text` is the plain-English step, `change`
the number change shown beside it ('' if none). The paper player's `steps` field gets 'text  (change)' strings.
"""
import re

PLACE = {1: 'ones', 10: 'tens', 100: 'hundreds', 1000: 'thousands', 10000: 'ten thousands', 100000: 'hundred thousands'}


def S(text, change=''):
    return {'text': text, 'change': change}


def more_less(d, n, v, more):
    """The first step of "10 more than 192". One digit changes: "change the tens digit". When the next digit changes too
    (192 -> 202) that line is false, so the step says what is added and names every digit that changes."""
    word = 'more' if more else 'less'
    if n // (d * 10) == v // (d * 10): return f'{d:,} {word}: change the {PLACE.get(d, "")} digit.'
    ch = [p for p in PLACE if n // p % 10 != v // p % 10]
    names = [PLACE[p] for p in ch]
    lst = names[0] if len(names) == 1 else ', '.join(names[:-1]) + ' and ' + names[-1]
    one = '1' if d == 1 else '1 ' + PLACE[d][:-1]
    return f'{d:,} {word}: {"add" if more else "take away"} {one}. The {lst} digits change.'


def _nums(s):
    return [int(x.replace(',', '')) for x in re.findall(r'-?\d[\d,]*', s or '')]


def _svg_texts(svg):
    return [t.replace(',', '') for t in re.findall(r'>\s*(-?[\d,]+)\s*</text>', svg or '')]


def _plain(h):
    return re.sub(r'<[^>]+>', ' ', h or '')


def steps_fact(f):
    e, a, form = f['expr'], f['answer'], f.get('form', '')
    if form == 'count':
        return [S('Touch each dot and count.', f'1 … {a}'), S(f'There are {a}.', a)]
    if isinstance(e, tuple):
        x, y = (f'{v:,}' if isinstance(v, int) else v for v in e)
        how = {'div-bar': f'The bar means divide: {x} ÷ {y}.', 'div-bracket': f'{y} outside, {x} inside: {x} ÷ {y}.'}.get(form, f'{x} ÷ {y}: how many {y}s make {x}?')
        return [S(how, f'{x} ÷ {y}'), S(f'Think of the times table: {y} × ? = {x}.', f'{y} × {a} = {x}'), S(f'{x} ÷ {y} = {a}.', a)]
    if form == 'seq':
        n = _nums(e); d = n[1] - n[0]
        return [S(f'Find the jump: {n[0]:,} to {n[1]:,}.', f'+{d}'), S(f'Jump again from {n[-1]:,}.', f'{n[-1]:,} + {d} = {a}')]
    if ' + ' in e:
        p, q = [int(x.replace(',', '')) if '.' not in x else float(x) for x in e.split(' + ')]
        if isinstance(p, int) and isinstance(q, int) and p < 10 and q < 10 and p + q > 10:
            need = 10 - p
            return [S(f'Make 10: {p} needs {need}.', f'{p} + {need} = 10'), S(f'{q} is {need} and {q - need}.', f'{q} = {need} + {q - need}'),
                    S(f'10 and {q - need} more.', f'10 + {q - need} = {p + q}')]
        if p == q:
            return [S(f'A double: {p} and {p}.', f'{p} + {p}'), S(f'Double {p} is {a}.', a)]
        if isinstance(p, int) and p % 10 == 0 and q < 10:
            return [S(f'{p} is {p // 10} tens. {q} is {q} ones.', f'{p // 10} tens, {q} ones'), S(f'Tens and ones make {a}.', a)]
        return [S(f'Start at the bigger number: {max(p, q):,}.', f'{max(p, q):,}'), S(f'Add {min(p, q):,}.', f'{max(p, q):,} + {min(p, q):,} = {a}')]
    if ' − ' in e:
        p, q = [float(x) if '.' in x else int(x.replace(',', '')) for x in e.split(' − ')]
        if isinstance(p, int) and 10 < p < 20 and q < 10 and p - q < 10:
            back = p - 10
            return [S(f'Take {back} to get to 10.', f'{p} − {back} = 10'), S(f'Take {q - back} more.', f'10 − {q - back} = {a}')]
        return [S(f'Start at {p}. Take away {q}.', f'{p} − {q}'), S(f'{p} − {q} = {a}.', a)]
    if ' × ' in e:
        p, q = [int(x.replace(',', '')) for x in e.split(' × ')]
        if q in (10, 100, 1000) or p in (10, 100, 1000):
            m, b = (q, p) if q in (10, 100, 1000) else (p, q)
            k = len(str(m)) - 1
            return [S(f'× {m:,}: each digit moves {k} place{"s" if k > 1 else ""} left.', f'{b:,} → {a}'), S(f'{e} = {a}.', a)]
        return [S(f'{p} groups of {q}.', f'{p} × {q}'), S(f'Count in {q}s {p} times.', ', '.join(str(q * i) for i in range(1, min(p, 6) + 1)) + (' …' if p > 6 else '')),
                S(f'{p} × {q} = {a}.', a)]
    if e.startswith('½ of'):
        n = _nums(e)[-1]
        return [S(f'Half: 2 equal parts of {n}.', f'{n} ÷ 2'), S(f'Half of {n} is {a}.', a)]
    return [S(f'{e} = {a}.', a)]


def steps_item(it):
    sk, a = it['skill'], it['answer']; t = a['type']
    p = it['prompt']; pic = it.get('picture', '')
    val = a.get('value', '')
    if t == 'digits':
        v = int(val.replace(',', '')) if val.replace(',', '').isdigit() else None
    if sk == 'howmany':
        if v <= 10:
            return [S('Touch each one and count.', f'1, 2, … {v}'), S(f'There are {v}.', val)]
        if v <= 20:
            return [S('A full ten frame is 10.', '10'), S('Count on the rest.', f'11 … {v}'), S(f'There are {v}.', val)]
        if v < 1000:
            h, tt, o = v // 100, v // 10 % 10, v % 10
            out = []
            if h: out.append(S('Count the hundreds (flats).', f'{h} hundreds = {h * 100}'))
            out += [S('Count the tens (rods).', f'{tt} tens = {tt * 10}'), S('Count the ones (cubes).', f'{o} ones = {o}'),
                    S('Put them together.', f'{" + ".join(str(x) for x in [h * 100, tt * 10, o] if x)} = {val}')]
            return out
        return [S('Read the chart from the left.', ' '.join(val.replace(',', ''))), S('Put commas after the millions and the thousands.' if v >= 10 ** 6 else 'Put the comma after the thousands.', val)]
    if sk == 'compose':
        x, y = _nums(p)[:2]
        return [S('Count the red counters.', f'{x}'), S('Count on the yellow.', f'{x + 1} … {x + y}'), S(f'{x} + {y} = {val}.', val)]
    if sk == 'moreless':
        d, n = _nums(p)[:2]
        more = 'more' in p
        return [S(more_less(d, n, v, more), f'{"+" if more else "−"}{d:,}'),
                S(f'{n:,} {"+" if more else "−"} {d:,}.', f'{n:,} → {val}'), S(f'{d:,} {"more" if more else "less"} than {n:,} is {val}.', val)]
    if sk in ('compare', 'order') and t == 'circle':
        opts = [_nums(_plain(o)) for o in a['options']]
        nums = [o[-1] for o in opts if o]
        if len(nums) == len(a['options']):
            pick = nums[a['right']]
            word = 'smallest' if sk == 'order' else 'greater'
            s1 = S('Count the digits. More digits means greater.' if len({len(str(abs(x))) for x in nums}) > 1 else 'Same number of digits.', ' , '.join(f'{x:,}' for x in nums))
            return [s1, S('Compare the first digits, then the next.', ' vs '.join(str(abs(x))[0] for x in nums)), S(f'{pick:,} is the {word}. Circle it.', f'{pick:,}')]
        return [S('Count each group.', ''), S('The group with more counters is bigger.', ''), S('Circle that group.', '')]
    if sk == 'seq':
        n = [int(x) for x in _svg_texts(pic)]
        if len(n) >= 2:
            d = n[1] - n[0]
            return [S(f'Find the jump: {n[0]:,} to {n[1]:,}.', f'{"+" if d > 0 else "−"}{abs(d)}'),
                    S(f'Jump again from {n[-1]:,}.', f'{n[-1]:,} {"+" if d > 0 else "−"} {abs(d)} = {val}')]
    if sk == 'numline':
        n = [int(x) for x in _svg_texts(pic)]
        if len(n) >= 3:
            lo, hi = n[0], n[-1]; step = (hi - lo) // 10; k = (v - lo) // step if step else 0
            return [S(f'The line goes from {lo:,} to {hi:,} in 10 jumps.', ''), S('Each jump is the same size.', f'{step:,}'),
                    S('Count the jumps to the arrow.', f'{k} jumps'), S(f'{lo:,} + {k} × {step:,} = {val}.', val)]
    if sk == 'partition':
        n = _nums(p)
        return [S('Split the number into its parts.', p.split('=')[0].strip()), S('Find the missing part.', f'? = {val}')]
    if sk == 'round':
        v0, to = _nums(p)[:2]
        lo = v0 // to * to; mid = lo + to // 2
        return [S(f'{v0:,} is between {lo:,} and {lo + to:,}.', ''), S(f'Halfway is {mid:,}.', f'{mid:,}'),
                S(f'{v0:,} is {"less" if v0 < mid else "more"} than {mid:,}.', f'{"<" if v0 < mid else "≥"} {mid:,}'),
                S(f'So {v0:,} rounds to {val}.', val)]
    if sk == 'times10':
        x, m = _nums(p)[:2]; k = len(str(m)) - 1
        return [S(f'× {m:,}: each digit moves {k} place{"s" if k > 1 else ""} left.', f'{x:,} → {val}'), S(f'{x:,} × {m:,} = {val}.', val)]
    if sk == 'oddone':
        return [S('Name each shape.', ''), S('Three shapes match. One does not.', ''), S('Circle the one that is different.', '')]
    if sk == 'time':
        if t == 'choice':
            ans = a['options'][a['right']]; h, mm = ans.split(':')
            return [S('The short hand shows the hour.', f'{h}'), S('The long hand shows the minutes.', f'{mm} minutes'), S(f'The time is {ans}.', ans)]
        return [S("O'clock: the long hand points to 12.", '12'), S('The short hand shows the hour.', ''), S('Circle the clock that shows it.', '')]
    if sk == 'shape':
        return [S('Touch each side and count.', f'1 … {val}'), S(f'It has {val} sides.', val)]
    if sk == 'length':
        if t == 'circle':
            return [S('Look where each pencil starts.', ''), S('Look where each pencil ends.', ''), S('Circle the longer pencil.', '')]
        return [S('Count the cubes under the pencil.', f'1 … {val}'), S(f'The pencil is {val} cubes long.', val)]
    if sk == 'half':
        return [S('Half means 2 equal parts.', ''), S('Find 2 equal parts with 1 part shaded.', ''), S('Circle that shape.', '')]
    if sk == 'addsub':
        x, y = _nums(p)[:2]
        if x < 100 and y < 100 and x % 10 + y % 10 < 10:
            return [S('Add the tens.', f'{x // 10 * 10} + {y // 10 * 10} = {x // 10 * 10 + y // 10 * 10}'),
                    S('Add the ones.', f'{x % 10} + {y % 10} = {x % 10 + y % 10}'), S('Put them together.', f'{x + y}')]
        return [S('Line up the places.', f'{x} + {y}'), S('Add the ones; exchange 10 ones for 1 ten if you need to.', f'{x % 10} + {y % 10}'),
                S('Add the tens, then the hundreds.', ''), S(f'{x} + {y} = {val}.', val)]
    if sk == 'array':
        cy = sorted(set(re.findall(r'cy="([\d.]+)"', pic))); r = len(cy); c = int(val) // r if r else 0
        return [S('Count the rows.', f'{r} rows'), S('Count the dots in one row.', f'{c} in a row'), S(f'{r} rows of {c}.', f'{r} × {c} = {val}')]
    return [S('Answer.', val or '')]


def as_strings(steps):
    return [s['text'] + (f'  ({s["change"]})' if s['change'] else '') for s in steps]
