"""Counting and Place Value bank, Grade 4 lessons (warmups-all, phase 2 audit). The contract is in bank/__init__.py.

The base module (cpv.py) picks a skill from words in the title, so most Grade 4 lessons got a question from another
lesson: "Compare and order negative numbers" and "Count through zero" asked "9 less than 7", the basic-facts lesson
(90 x 50, 300 / 30) asked 56 x 1,000, "Place value: 10 times and one tenth" asked 9 x 10, "Break apart numbers to
1,000,000" used 4-digit numbers, and "Round to the nearest 10, 100 or 1,000" asked for the nearest 10,000. Every
lesson here has its own skill, at the lesson's own size of numbers (its exit ticket):

  moreless4  10 / 100 / 1,000 / 10,000 / 100,000 more or less (crossing a column in Core)
  cmp4       compare (write <, > or =) and order (circle the smallest / greatest) numbers to the lesson's bound
  negcmp     compare and order negative numbers
  thru0      count through zero in 1s (the missing number in a count)
  negread    read a negative temperature; which is colder; count back past 0
  mul10fact  multiples of 10 from a basic fact: 70 x 60, 3 x 400, 2,400 / 60
  tentimes   10 times and one tenth of a value; how many tens or hundreds are in a number
  numbers4   the value of a digit; break apart; write the number from a place value chart
  readwrite  the number for the words (circle it); expanded form to standard form
  partition4 a missing part of a way to break apart; parts to standard form
  numline4   the number at the arrow, or what each interval is worth
  round4     round to the lesson's places (10, 100, 1,000 ... 100,000)
  roman4     Roman numerals to 1,000 (Support: to 100 with a key)

Support: smaller numbers, a picture that shows the numbers (a place value chart, a number line, a thermometer, rods
of ten), fewer words. Pictures are drawn here (SVG) or by items.py / svg.py. bank/cpv_grade_g5.py reuses this module.
"""
import re

from .. import items as I
from ..cpv_words import words as _w
from . import cpv as base

svg = I.svg
_F = 'font-family="Andika, sans-serif"'
MINUS = '−'

SKILLS = {
    'moreless4': '10 / 100 / 1,000 / 10,000 / 100,000 more or less',
    'cmp4': 'compare (<, >, =) or order large numbers',
    'negcmp': 'compare and order negative numbers',
    'thru0': 'count through zero in 1s: the missing number',
    'negread': 'read a negative temperature; which is colder; count back past 0',
    'mul10fact': 'multiply and divide multiples of 10 from a basic fact',
    'tentimes': '10 times, 100 times and one tenth of a number; how many tens in a number',
    'numbers4': 'the value of a digit; break apart; write the number from a place value chart',
    'readwrite': 'the number for the words; expanded form to standard form',
    'partition4': 'a missing part of a way to break apart; parts to standard form',
    'numline4': 'the number at the arrow, or what each interval is worth',
    'round4': 'round to the nearest 10, 100, 1,000, 10,000 or 100,000',
    'roman4': 'Roman numerals to 1,000',
}

COLS = ['M', 'HTh', 'TTh', 'Th', 'H', 'T', 'O']
COL_FILL = {'M': '#e8dcf4', 'HTh': '#dbe8f7', 'TTh': '#dbe8f7', 'Th': '#dbe8f7', 'H': '#d6ecd0', 'T': '#fdeebd', 'O': '#f8cfca'}


# ---------------------------------------------------------------- small helpers
def fmt(v):
    """a whole number as printed in an answer box: commas from 1,000; a minus sign (ASCII, as the boxes take it)."""
    return f'{v:,}' if v >= 1000 else str(v)


def sn(v):
    """a whole number for a prompt or a picture: commas, and the true minus sign."""
    return f'{v:,}'.replace('-', MINUS)


def dig(v): return {'type': 'digits', 'value': fmt(v)}


def S(text, change=''): return {'text': text, 'change': str(change)}


def min_h(svg_s):
    m = re.search(r'viewBox="[-0-9.]+ [-0-9.]+ [0-9.]+ ([0-9.]+)"', svg_s)
    h = float(m.group(1)) if m else 100
    return int(max(15, min(45, round(h * 3.5 / 20))))


def mk(skill, grade, level, prompt, answer, picture='', read=None, mistakes='', say='', stuck='', steps=(), calc=None,
       focus=None, ell='', tier2=''):
    it = I.item(skill, grade, level, prompt, answer, picture, bool(picture) if focus is None else focus, read, mistakes,
                say, stuck, calc)
    it['teacher']['ell'] = ell or 'Point to each place on the chart and say its name. Accept pointing or a number card.'
    it['teacher']['tier2'] = tier2 or 'Build the number with place value counters first. Use the Support paper.'
    it['steps'] = [s if isinstance(s, dict) else S(*s) for s in steps]
    if picture: it['min_h_mm'] = min_h(picture)
    return it


def circle_text(opts, right):
    tot = sum(len(o) for o in opts)
    if tot > 12: return {'type': 'circle', 'options': [I.big(o, 30) for o in opts], 'right': right, 'stack': True}
    return {'type': 'circle', 'options': [I.big(o) for o in opts], 'right': right}


def place(rng, right, wrong):
    opts = [right] + list(wrong)
    rng.shuffle(opts)
    return opts, opts.index(right)


def nwords(n):
    """number words in the lessons' style: a comma after "million" and after "thousand" (three hundred six thousand,
    fifteen)."""
    m, th, o = n // 10 ** 6, n // 1000 % 1000, n % 1000
    parts = ([_w(m) + ' million'] if m else []) + ([_w(th) + ' thousand'] if th else []) + ([_w(o)] if o else [])
    return ', '.join(parts) if parts else 'zero'


def rand_digits(rng, k, zero=0.0, lead_lo=1):
    """a k-digit number; each later digit is 0 with probability `zero`."""
    d = [rng.randint(lead_lo, 9)] + [0 if rng.random() < zero else rng.randint(1, 9) for _ in range(k - 1)]
    return int(''.join(map(str, d)))


def place_name(p):
    return {1: 'ones', 10: 'tens', 100: 'hundreds', 1000: 'thousands', 10000: 'ten thousands', 100000: 'hundred thousands',
            10 ** 6: 'millions'}[p]


# ---------------------------------------------------------------- pictures
def pv_chart(nums, ncols=None, hl=None, cw=56):
    """A place value chart with one or two rows of digits, lined up by place (ones on the right). hl: a column name to
    shade (the place that changes)."""
    ncols = ncols or max(len(str(n)) for n in nums)
    cols = COLS[-ncols:]
    hh, bh = 30, 52
    b = ''
    for i, c in enumerate(cols):
        x = 2 + i * cw
        b += (f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{COL_FILL[c]}" stroke="#222" stroke-width="1.5"/>'
              f'<text x="{x + cw / 2}" y="{2 + hh / 2 + 6}" {_F} font-size="17" text-anchor="middle">{c}</text>')
        for r, n in enumerate(nums):
            ds = str(n).rjust(ncols)
            y = 2 + hh + r * bh
            fill = '#fff6d6' if hl == c else '#fff'
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{bh}" fill="{fill}" stroke="#222" stroke-width="1.5"/>'
            if ds[i] != ' ':
                b += f'<text x="{x + cw / 2}" y="{y + bh / 2 + 12}" {_F} font-weight="700" font-size="34" text-anchor="middle">{ds[i]}</text>'
    return svg._svg(4 + len(cols) * cw, 4 + hh + bh * len(nums), b)


def _lw(text, fs):
    """the rough width of a label (digits about 0.6 em, commas and the minus sign narrower)."""
    return sum(.32 if ch in ',.' else .6 for ch in text) * fs


def nline(lo, hi, ticks, at=None, labels=None, fs=24, W=340):
    """A number line from lo to hi with `ticks` equal intervals. labels: the values written under the line (default the
    two ends). at: an arrow to that value. The ends are padded so the longest label is never cut."""
    labels = [lo, hi] if labels is None else labels
    pad = max(24, max(_lw(sn(v), fs) for v in labels) / 2 + 6)
    x0, y = pad, (64 if at is not None else 18)
    X = lambda v: x0 + W * (v - lo) / (hi - lo)
    b = f'<line x1="{x0 - 12}" y1="{y}" x2="{x0 + W + 12}" y2="{y}" stroke="#222" stroke-width="3.5"/>'
    for i in range(ticks + 1):
        x = x0 + W * i / ticks
        big = i in (0, ticks) or (ticks % 2 == 0 and i == ticks // 2)
        b += f'<line x1="{x:.1f}" y1="{y - (15 if big else 10)}" x2="{x:.1f}" y2="{y + (15 if big else 10)}" stroke="#222" stroke-width="{3 if big else 2}"/>'
    for v in labels:
        b += f'<text x="{X(v):.1f}" y="{y + 22 + fs}" {_F} font-size="{fs}" text-anchor="middle">{sn(v)}</text>'
    if at is not None:
        xv = X(at)
        b += (f'<line x1="{xv:.1f}" y1="{y - 60}" x2="{xv:.1f}" y2="{y - 24}" stroke="{I.BLUE}" stroke-width="4"/>'
              f'<polygon points="{xv - 9:.1f},{y - 30} {xv + 9:.1f},{y - 30} {xv:.1f},{y - 14}" fill="{I.BLUE}"/>')
    return svg._svg(round(W + 2 * x0), round(y + 30 + fs), b)


def round_pic(lo, hi, val, fs=22, W=360):
    """the rounding line (10 steps from lo to hi, the halfway mark long) with an arrow to val; padded for long labels."""
    pad = max(30, max(_lw(sn(v), fs) for v in (lo, hi, val)) / 2 + 6)
    x0, y = pad, fs * 2.4 + 16
    X = lambda v: x0 + W * (v - lo) / (hi - lo)
    b = f'<line x1="{x0 - 10}" y1="{y}" x2="{x0 + W + 10}" y2="{y}" stroke="#222" stroke-width="3"/>'
    for i in range(11):
        x = x0 + W * i / 10
        big = i in (0, 5, 10)
        b += f'<line x1="{x:.1f}" y1="{y - (14 if big else 8)}" x2="{x:.1f}" y2="{y + (14 if big else 8)}" stroke="#222" stroke-width="{3 if i in (0, 10) else 2.2 if i == 5 else 1.6}"/>'
    for v in (lo, hi):
        b += f'<text x="{X(v):.1f}" y="{y + 22 + fs}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{sn(v)}</text>'
    xv = X(val)
    b += (f'<text x="{xv:.1f}" y="{fs + 4}" {_F} font-size="{fs}" font-weight="700" fill="#c4560c" text-anchor="middle">{sn(val)}</text>'
          f'<line x1="{xv:.1f}" y1="{fs + 12}" x2="{xv:.1f}" y2="{y - 14}" stroke="#c4560c" stroke-width="3"/>'
          f'<polygon points="{xv - 7:.1f},{y - 22} {xv + 7:.1f},{y - 22} {xv:.1f},{y - 8}" fill="#c4560c"/>')
    return svg._svg(round(W + 2 * x0), round(y + 30 + fs), b)


def rods(k, t):
    """k rows of t ten-rods (each rod is 10 cubes), laid end to end: k x t tens. A key under it: one rod = 10."""
    c, rh, gap = 6, 14, 10
    rw = 10 * c
    b = ''
    for r in range(k):
        y0 = 4 + r * (rh + gap)
        for j in range(t):
            x = 30 + j * (rw + 6)
            b += f'<rect x="{x}" y="{y0}" width="{rw}" height="{rh}" fill="#f2c300" stroke="#222" stroke-width="1.5"/>'
            for i in range(1, 10):
                b += f'<line x1="{x + i * c}" y1="{y0}" x2="{x + i * c}" y2="{y0 + rh}" stroke="#222" stroke-width=".8"/>'
        b += f'<text x="14" y="{y0 + rh / 2 + 7}" {_F} font-size="20" text-anchor="middle">{r + 1}</text>'
    H = 4 + k * (rh + gap)
    b += (f'<rect x="30" y="{H + 4}" width="{rw}" height="{rh}" fill="#f2c300" stroke="#222" stroke-width="1.5"/>'
          + ''.join(f'<line x1="{30 + i * c}" y1="{H + 4}" x2="{30 + i * c}" y2="{H + 4 + rh}" stroke="#222" stroke-width=".8"/>' for i in range(1, 10))
          + f'<text x="{30 + rw + 10}" y="{H + 4 + rh / 2 + 7}" {_F} font-size="20">= 10</text>')
    return svg._svg(max(30 + t * (rw + 6) + 4, 160), H + rh + 10, b)


def roman_key(vals='IVXLC'):
    V = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    cw = 70
    b = ''
    for i, ch in enumerate(vals):
        x = 2 + i * cw
        b += (f'<rect x="{x}" y="2" width="{cw}" height="36" fill="#fff8e6" stroke="#222" stroke-width="1.5"/>'
              f'<text x="{x + cw / 2}" y="28" font-family="Georgia, serif" font-weight="700" font-size="22" text-anchor="middle">{ch}</text>'
              f'<rect x="{x}" y="38" width="{cw}" height="34" fill="#fff" stroke="#222" stroke-width="1.5"/>'
              f'<text x="{x + cw / 2}" y="63" {_F} font-size="22" text-anchor="middle">{V[ch]}</text>')
    return svg._svg(4 + len(vals) * cw, 74, b)


# ---------------------------------------------------------------- skill from the lesson title
def skill_of(title, grade):
    t = title.lower()
    if 'roman' in t: return 'roman4'
    if 'more or less' in t: return 'moreless4'
    if 'negative' in t and ('compare' in t or 'order' in t): return 'negcmp'
    if 'through zero' in t: return 'thru0'
    if 'negative' in t: return 'negread'
    if 'basic facts' in t or ('multiply and divide' in t and 'multiples of 10' in t): return 'mul10fact'
    if 'tenth' in t or '10 times' in t or 'powers of 10' in t: return 'tentimes'
    if 'number line' in t: return 'numline4'
    if 'round' in t: return 'round4'
    if 'partition' in t: return 'partition4'
    if 'read and write' in t: return 'readwrite'
    if 'compare' in t or 'order' in t: return 'cmp4'
    if 'numbers to' in t: return 'numbers4'
    return base.skill_of(title, grade)


def bound(title, grade):
    nums = [int(x.replace(',', '')) for x in re.findall(r'\d[\d,]*\d|\d', title)]
    big = [x for x in nums if x >= 1000]
    return max(big) if big else (10 ** 6 if grade == 'G4' else 10 ** 7)


def make(skill, grade, level, rng, title=''):
    f = {'moreless4': moreless4, 'cmp4': cmp4, 'negcmp': negcmp, 'thru0': thru0, 'negread': negread,
         'mul10fact': mul10fact, 'tentimes': tentimes, 'numbers4': numbers4, 'readwrite': readwrite,
         'partition4': partition4, 'numline4': numline4, 'round4': round4, 'roman4': roman4}.get(skill)
    if f is None: return base.make(skill, grade, level, rng, title)
    return f(grade, level, rng, title)


# ---------------------------------------------------------------- 10 / 100 / 1,000 ... more or less
def moreless4(grade, level, rng, title=''):
    sup = level == 'Support'
    k = 5 if sup else (6 if grade == 'G4' else 7)
    ds = [10, 100, 1000] if sup else ([10, 100, 1000, 10000, 100000] if grade == 'G4' else [100, 1000, 10000, 100000, 10 ** 6])
    d = rng.choice(ds)
    more = rng.random() < .55
    cross = not sup and rng.random() < .35
    while True:
        n = rand_digits(rng, k if not sup else rng.choice([4, 5]))
        p = len(str(n)) - len(str(d))                    # index of d's column in n
        if p < 0: continue
        if cross and p > 0:                                        # the column that changes is 9 (more) or 0 (less): it crosses
            ds_ = list(str(n)); ds_[p] = '9' if more else '0'; n = int(''.join(ds_))
        v = n + d if more else n - d
        if len(str(v)) == len(str(n)) and v > 0: break
    col = COLS[-len(str(n)):][p]
    word = 'more' if more else 'less'
    pic = pv_chart([n], hl=col) if sup else ''
    wrong = n + (d * 10 if more else -d * 10)
    return mk('moreless4', grade, level, f'Find {d:,} {word} than {n:,}.', dig(v), pic,
              read=f'Find {d:,} {word} than {n:,}.',
              mistakes=f'{sn(wrong)}: changed the {place_name(d * 10)} digit, not the {place_name(d)} digit.'
              + (' Forgot the digit to the left changes too.' if cross else ''),
              say=f'{d:,} lives in the {place_name(d)} column. Change that digit by 1.',
              stuck=f'Point to the {place_name(d)} digit. Add or take away 1 there. Use place value counters.',
              steps=[(f'Find the {place_name(d)} digit in {n:,}.', str(n)[p]),
                     (f'{"Add" if more else "Take away"} 1 there' + (' and exchange.' if n // (d * 10) != v // (d * 10) else '.'), fmt(v))],
              calc=dict(n=n, d=d, more=more))


# ---------------------------------------------------------------- compare and order
def _near(rng, n, k):
    """a number with k digits that matches n in its first few digits and differs in one column after them."""
    s = list(str(n))
    i = rng.randint(1, k - 1)
    old = s[i]
    s[i] = str(rng.choice([x for x in range(10) if str(x) != old]))
    return int(''.join(s))


def cmp4(grade, level, rng, title=''):
    sup = level == 'Support'
    B = bound(title, grade)
    k = len(str(B)) - 1                                  # numbers to 100,000 have up to 5 digits
    if grade == 'G5' and 'integers' in title.lower(): k = 7
    if sup: k = max(4, k - 1)
    if sup:
        a = rand_digits(rng, k, zero=.15); b = _near(rng, a, k)
        right = 0 if a > b else 1
        return mk('cmp4', grade, level, 'Circle the greater number.', circle_text([f'{a:,}', f'{b:,}'], right),
                  pv_chart([a, b]), read=f'Which is greater, {a:,} or {b:,}?',
                  mistakes=f'{min(a, b):,}: looked at the last digits first.',
                  say='Start at the left of the chart. Find the first column that is different.',
                  stuck='Cover the chart with a card. Slide it right one column at a time until the digits differ.',
                  steps=[('Look at each column from the left.', ''), ('The first column that is different decides.', f'{max(a, b):,}')],
                  calc=dict(nums=[a, b], want='max'))
    if rng.random() < .5:                                 # write <, > or =
        a = rand_digits(rng, k, zero=.15)
        b = _near(rng, a, k) if rng.random() < .7 else int(str(a)[:-1] or '1') * (10 if rng.random() < .5 else 1)
        if b == a or len(str(b)) < 3: b = _near(rng, a, k)
        sign = '>' if a > b else '<'
        return mk('cmp4', grade, level, 'Write <, > or =.', {'type': 'sign', 'value': sign, 'left': a, 'right_n': b},
                  read=f'Compare {a:,} and {b:,}. Write less than, greater than or equal.',
                  mistakes='Pointed the sign at the greater number; or compared the last digits.',
                  say='Fewer digits means a smaller number. Same number of digits: compare from the left.',
                  stuck='Write both numbers in a place value chart, one under the other.',
                  steps=[('Count the digits. Then compare from the left.', ''), ('The open side faces the greater number.', sign)],
                  calc=dict(a=a, b=b))
    want = rng.choice(['min', 'max'])
    a = rand_digits(rng, k, zero=.2)
    s = str(a)
    c1 = _near(rng, a, k)
    c2 = int(s[:-1]) if rng.random() < .5 else int(s[0] + s[2:] + '0') if k > 3 else _near(rng, a, k)
    nums = [a, c1, c2]
    while len(set(nums)) < 3: nums[2] = _near(rng, a, k)
    rng.shuffle(nums)
    v = min(nums) if want == 'min' else max(nums)
    w = 'smallest' if want == 'min' else 'greatest'
    return mk('cmp4', grade, level, f'Circle the {w} number.', circle_text([f'{x:,}' for x in nums], nums.index(v)),
              read=f'Circle the {w} number: ' + ', '.join(f'{x:,}' for x in nums) + '.',
              mistakes='Looked at the first digit only, not the number of digits.',
              say='Count the digits first. Then compare the columns from the left.',
              stuck='Write the numbers in a place value chart, ones under ones.',
              steps=[('Count the digits of each number.', ''), ('Compare from the left.', f'{v:,}')],
              calc=dict(nums=nums, want=want))


# ---------------------------------------------------------------- negative numbers
def negcmp(grade, level, rng, title=''):
    sup = level == 'Support'
    if sup:
        a = rng.randint(-5, -1); b = rng.choice([x for x in range(-5, 6) if x != a])
        pair = [a, b]; rng.shuffle(pair)
        v = max(pair)
        return mk('negcmp', grade, level, 'Circle the greater number.', circle_text([sn(x) for x in pair], pair.index(v)),
                  nline(-5, 5, 10, labels=list(range(-5, 6)), fs=22, W=400), read=f'Which is greater, {sn(pair[0])} or {sn(pair[1])}?',
                  mistakes=f'{sn(min(pair))}: thought {abs(min(pair))} is more, so {sn(min(pair))} is more.' if min(pair) < 0 else '',
                  say='Find both numbers on the line. Further right is greater.',
                  stuck='Put a finger on each number on the line. Which finger is further right?',
                  steps=[('Find both numbers on the number line.', ''), ('Further right is greater.', sn(v))],
                  calc=dict(nums=pair, want='max'), ell='Say "left, less" and point left. Say "right, greater" and point right.')
    if rng.random() < .5:
        a = rng.randint(-12, -1); b = rng.choice([x for x in range(-12, 6) if x != a])
        if rng.random() < .5: a, b = b, a
        sign = '>' if a > b else '<'
        return mk('negcmp', grade, level, 'Write <, > or =.', {'type': 'sign', 'value': sign, 'left': sn(a), 'right_n': sn(b)},
                  read=f'Compare {sn(a)} and {sn(b)}.', mistakes=f'{"<" if sign == ">" else ">"}: compared {abs(a)} and {abs(b)} without the minus sign.',
                  say='Further left on the number line is less.', stuck='Draw a number line from −12 to 6 and mark both numbers.',
                  steps=[('Find both numbers on a number line.', ''), ('Further left is less.', sign)], calc=dict(a=a, b=b))
    want = rng.choice(['min', 'max'])
    nums = rng.sample(range(-15, 0), 2) + [rng.randint(-15, 9)]
    while len(set(nums)) < 3: nums[2] = rng.randint(-15, 9)
    rng.shuffle(nums)
    v = min(nums) if want == 'min' else max(nums)
    w = 'smallest' if want == 'min' else 'greatest'
    return mk('negcmp', grade, level, f'Circle the {w} number.', circle_text([sn(x) for x in nums], nums.index(v)),
              read=f'Circle the {w} number: ' + ', '.join(sn(x) for x in nums) + '.',
              mistakes='Picked by the digits and forgot the minus sign: −12 is less than −3.',
              say='Every negative number is less than 0. Further below 0 is smaller.',
              stuck='Put the numbers on a number line. The smallest is furthest left.',
              steps=[('Put the numbers on a number line.', ''), (f'The {w} is furthest {"left" if want == "min" else "right"}.', sn(v))],
              calc=dict(nums=nums, want=want))


def thru0(grade, level, rng, title=''):
    sup = level == 'Support'
    back = rng.random() < .55
    if sup:
        start = rng.randint(1, 3) if back else rng.randint(-4, -2)
        seq = [start + (-i if back else i) for i in range(4)]
        shown = ', '.join(sn(x) for x in seq[:3])
        return mk('thru0', grade, level, f'Count {"back" if back else "on"}: {shown}, ?', dig(seq[3]),
                  nline(-5, 5, 10, labels=list(range(-5, 6)), fs=22, W=400),
                  read=f'Count {"back" if back else "on"}: ' + ', '.join(sn(x) for x in seq[:3]) + ', what comes next?',
                  mistakes=f'{sn(-seq[3]) if seq[3] else "1"}: forgot the minus sign, or skipped 0.',
                  say='Use the line. Move one step each time. Never skip 0.',
                  stuck='Put a finger on the last number. Move one mark.',
                  steps=[('Find the last number on the line.', sn(seq[2])), (f'Move 1 {"left" if back else "right"}.', sn(seq[3]))],
                  calc=dict(cells=seq[:3] + [None]))
    start = rng.randint(1, 4) if back else rng.randint(-6, -3)
    seq = [start + (-i if back else i) for i in range(5)]
    hole = rng.randint(2, 4)
    cells = [x if i != hole else None for i, x in enumerate(seq)]
    while seq[hole] == 0 and rng.random() < .7:          # the blank is usually a negative number
        hole = rng.randint(2, 4); cells = [x if i != hole else None for i, x in enumerate(seq)]
    return mk('thru0', grade, level, 'Write the missing number.', dig(seq[hole]),
              I.seq_track(['' if c is None else sn(c) for c in cells]),
              read='Write the missing number: ' + ', '.join('blank' if c is None else sn(c) for c in cells) + '.',
              mistakes=f'{sn(-seq[hole]) if seq[hole] else "1 or −1"}: counted the wrong way past 0, or lost the minus sign.',
              say=f'The count goes {"down" if back else "up"} by 1. After 0 comes {"−1" if back else "1"}.',
              stuck='Draw a number line from −6 to 6. Point to each number as you say it.',
              steps=[(f'The count goes {"down" if back else "up"} by 1.', ''), ('Find the missing number.', sn(seq[hole]))],
              calc=dict(cells=cells))


def negread(grade, level, rng, title=''):
    sup = level == 'Support'
    v = 'thermo' if sup else rng.choice(['thermo', 'colder', 'less'])
    if v == 'thermo':
        lo, hi = (-10, 10) if sup else (-15, 15)
        at = rng.choice([x for x in range(lo + 1, 0) if sup or x % 5])
        pic = base._thermo(lo, hi, at)
        return mk('negread', grade, level, 'What is the temperature?', dict(dig(at), unit='°C'), pic,
                  read='What temperature does the thermometer show?', mistakes=f'{-at}: read up from 0, not down. Lost the minus sign.',
                  say='Find 0. Count the marks down from 0. Below 0 is negative.',
                  stuck='Put a finger on 0. Count down one mark at a time: −1, −2, −3 ...',
                  steps=[('Find 0 on the thermometer.', '0'), ('Count down to the red line.', f'{sn(at)} °C')],
                  calc=dict(level=at), ell='Say "below zero" and point down. Say "negative" for each mark.')
    if v == 'colder':
        a, b = rng.sample(range(-9, 6), 2)
        if a > 0 and b > 0: b = -b
        opts = [f'{sn(a)} °C', f'{sn(b)} °C']
        return mk('negread', grade, level, 'Which is colder? Circle it.', circle_text(opts, 0 if a < b else 1),
                  read=f'Which is colder, {sn(a)} degrees or {sn(b)} degrees?',
                  mistakes=f'{sn(max(a, b))} °C: looked at the size of the digit, not the minus sign.',
                  say='Colder is lower on a thermometer: further below 0.', stuck='Mark both on a thermometer drawing.',
                  steps=[('Find both on a thermometer.', ''), ('Lower is colder.', f'{sn(min(a, b))} °C')],
                  calc=dict(temps=[a, b]))
    a = rng.randint(1, 6); d = rng.randint(a + 1, a + 7)
    return mk('negread', grade, level, f'What is {d} less than {a}?', dig(a - d),
              read=f'What is {d} less than {a}?', mistakes=f'{d - a}: lost the minus sign. {a - d + 1}: skipped 0.',
              say=f'Count back {a} to 0, then {d - a} more.', stuck='Use a number line from −10 to 10.',
              steps=[(f'Count back {a} to 0.', '0'), (f'Count back {d - a} more.', sn(a - d))],
              calc=dict(start=a, back=d))


# ---------------------------------------------------------------- multiples of 10 from a basic fact
def mul10fact(grade, level, rng, title=''):
    sup = level == 'Support'
    if sup:
        a, b = rng.randint(2, 4), rng.randint(2, 5)
        return mk('mul10fact', grade, level, f'{a} × {b} = {a * b}. So {a} × {b * 10} =', dig(a * b * 10), rods(a, b),
                  read=f'{a} times {b} is {a * b}. So {a} times {b * 10} is what?',
                  mistakes=f'{a * b}: forgot the tens. {a * b * 100:,}: added two zeros.',
                  say=f'{a} rows of {b} tens. {a} × {b} tens = {a * b} tens.', stuck='Count the rods in tens: 10, 20, 30 ...',
                  steps=[(f'{a} × {b} = {a * b}', a * b), (f'{a} × {b} tens = {a * b} tens', fmt(a * b * 10))],
                  calc=dict(op='×', x=a, y=b * 10), ell='Say "tens" for each rod. Students count the rods with you.')
    form = rng.choice(['tt', 'oh', 'div1', 'div10'])
    a, b = rng.randint(2, 9), rng.randint(2, 9)
    if form == 'tt': x, y, op = a * 10, b * 10, '×'
    elif form == 'oh': x, y, op = a, b * 100, '×'
    elif form == 'div1': x, y, op = a * b * 10, b, '÷'
    else: x, y, op = a * b * 100, b * 10, '÷'
    v = x * y if op == '×' else x // y
    fact = f'{a} × {b} = {a * b}' if op == '×' else f'{a * b} ÷ {b} = {a}'
    return mk('mul10fact', grade, level, f'{x:,} {op} {y:,} =', dig(v),
              read=f'{x:,} {"times" if op == "×" else "divided by"} {y:,}',
              mistakes=f'{fmt(v * 10)} or {fmt(v // 10) if v >= 10 else v}: one zero too many or too few.',
              say=f'Find the basic fact: {fact}. Then think about the place.',
              stuck=f'Write it with tens: {"7 tens × 6 tens = 42 hundreds" if op == "×" else "240 is 24 tens; 24 tens ÷ 6 = 4 tens"}.',
              steps=[(f'The basic fact: {fact}.', ''), ('Now the place (tens or hundreds).', fmt(v))],
              calc=dict(op=op, x=x, y=y))


# ---------------------------------------------------------------- 10 times and one tenth
def tentimes(grade, level, rng, title=''):
    sup = level == 'Support'
    t = title.lower()
    size = ' the size of' if 'powers' in t else ''
    forms = ['x10', 'tenth', 'times'] if 'tenth' in t else ['x10', 'tenth', 'tens']
    f = 'x10' if sup and rng.random() < .6 else 'tenth' if sup else rng.choice(forms + (['x100'] if size else []))
    if f in ('x10', 'x100'):
        m = 10 if f == 'x10' else 100
        n = rng.randint(2, 99) if sup else rng.choice([rng.randint(11, 999), rng.randint(1001, 9999)])
        if n % 10 == 0: n += 3
        v = n * m
        pr = f'What is {m} times{size} {n:,}?'
        steps = [(f'× {m}: each digit moves {1 if m == 10 else 2} place{"s" if m > 10 else ""} left.', ''), ('Write the zero' + ('s.' if m > 10 else '.'), fmt(v))]
        mist = f'{fmt(n * m // 10)}: moved the digits one place too few.'
        calc = dict(n=n, mul=m, div=1)
    elif f == 'tenth':
        n = rng.randint(2, 99) * 10 if sup else rng.choice([rng.randint(11, 999) * 10, rng.randint(1, 9) * 1000])
        v = n // 10
        pr = f'What is one tenth{size} of {n:,}?' if not size else f'What is one tenth the size of {n:,}?'
        steps = [('One tenth: ÷ 10. Each digit moves 1 place right.', ''), ('', fmt(v))]
        mist = f'{fmt(n * 10)}: multiplied by 10. {fmt(n // 100) if n >= 100 else n}: moved 2 places.'
        calc = dict(n=n, mul=1, div=10)
    elif f == 'times':
        d = rng.randint(1, 9); p = rng.choice([1, 10, 100, 1000])
        n, v = d * p * 10, 10
        pr = f'{n:,} is ? times {d * p:,}.'
        steps = [(f'{d * p:,} × 10 = {n:,}', ''), ('So it is 10 times.', '10')]
        mist = f'{n - d * p:,}: found the difference, not how many times.'
        calc = dict(big=n, small=d * p)
        return mk('tentimes', grade, level, pr, dig(v), read=pr.replace('?', 'how many'), mistakes=mist,
                  say='One place to the left is 10 times the value.', stuck='Put both numbers in a place value chart.',
                  steps=steps, calc=calc)
    else:                                                  # how many tens / hundreds in
        u = rng.choice([10, 100])
        n = rng.randint(2, 99) * 100 if u == 100 else rng.choice([rng.randint(2, 9) * 1000, rng.randint(11, 99) * 100])
        v = n // u
        pr = f'How many {place_name(u)} are in {n:,}?'
        return mk('tentimes', grade, level, pr, dig(v), read=pr, mistakes=f'{fmt(n // (u * 10)) if n >= u * 10 else n}: counted the wrong place.',
                  say=f'{n:,} ÷ {u} =', stuck=f'There are 10 tens in 100. How many in {n:,}?',
                  steps=[(f'{n:,} ÷ {u}', fmt(v))], calc=dict(n=n, mul=1, div=u))
    pic = pv_chart([n], ncols=max(4, len(str(v)))) if sup else ''
    return mk('tentimes', grade, level, pr, dig(v), pic, read=pr, mistakes=mist,
              say='10 times: every digit moves 1 place left. One tenth: 1 place right.',
              stuck='Write the number in a place value chart. Move each digit.', steps=steps, calc=calc)


# ---------------------------------------------------------------- numbers to 10,000 ... 1,000,000
def _unique_digit_number(rng, k):
    """a k-digit number and a place (not the ones) whose digit is not 0 and is not used anywhere else in the number."""
    while True:
        n = rand_digits(rng, k, zero=.15)
        s = str(n)
        ps = [i for i in range(k - 1) if s[i] != '0' and s.count(s[i]) == 1]
        if ps: return n, rng.choice(ps)


def numbers4(grade, level, rng, title=''):
    sup = level == 'Support'
    B = bound(title, grade)
    k = len(str(B)) - 1
    if sup:
        kk = max(4, k - 1) if k > 4 else 4
        n = rand_digits(rng, kk, zero=.25)
        return mk('numbers4', grade, level, 'Write the number.', dig(n), pv_chart([n]),
                  read='Write the number in the place value chart.', mistakes='A missing 0, or the comma in the wrong place.',
                  say='Read the chart from the left. Put a comma after the thousands.',
                  stuck='Point to each column and say its name. Write one digit for each column.',
                  steps=[('Write one digit for each column.', ''), ('Put the comma after the thousands.', fmt(n))],
                  calc=dict(digits=str(n)))
    if rng.random() < .55:
        n, i = _unique_digit_number(rng, k)
        d = str(n)[i]
        v = int(d) * 10 ** (k - 1 - i)
        return mk('numbers4', grade, level, f'What is the value of the {d} in {n:,}?', dig(v),
                  read=f'What is the value of the {d} in {n:,}?',
                  mistakes=f'{d}: wrote the digit, not its value. {fmt(v * 10)}: counted the places wrong.',
                  say='Find the digit. Name its column. The value is the digit times the column.',
                  stuck='Write the number in a place value chart. Read the column name above the digit.',
                  steps=[(f'The {d} is in the {place_name(10 ** (k - 1 - i))} column.', ''), ('Its value:', fmt(v))],
                  calc=dict(n=n, digit=d))
    return partition4(grade, level, rng, title, skill='numbers4', k=k)


def partition4(grade, level, rng, title='', skill='partition4', k=None):
    sup = level == 'Support'
    if k is None: k = 6 if grade == 'G4' else 7
    if sup: k = rng.choice([4, 5])
    n = rand_digits(rng, k, zero=.25)
    parts = [int(c) * 10 ** (k - 1 - i) for i, c in enumerate(str(n)) if c != '0']
    if not sup and rng.random() < .35:                     # parts to standard form
        pr = ' + '.join(f'{p:,}' for p in parts) + ' ='
        return mk(skill, grade, level, pr, dig(n), read=pr.replace('+', 'plus').replace('=', 'equals what?'),
                  mistakes='Left out a 0 for an empty place.', say='Put each part in its column. Write 0 in an empty column.',
                  stuck='Write the parts in a place value chart, one digit in each column.',
                  steps=[('Put each part in its column.', ''), ('Write 0 in the empty columns.', fmt(n))],
                  calc=dict(parts=parts))
    j = rng.randint(1, len(parts) - 1) if len(parts) > 1 else 0
    miss = parts[j]
    shown = ' + '.join('?' if i == j else f'{p:,}' for i, p in enumerate(parts))
    pr = f'{n:,} = {shown}'
    return mk(skill, grade, level, pr, dig(miss), pv_chart([n]) if sup else '',
              read=pr.replace('?', 'what').replace('+', 'plus').replace('=', 'equals'),
              mistakes=f'{str(miss)[0]}: wrote the digit, not its value.', say='Which column is missing? What is that digit worth?',
              stuck='Write the number in a place value chart. Cross off each part you can see.',
              steps=[('Find the column that is missing.', ''), ('Write the value of its digit.', fmt(miss))],
              calc=dict(n=n, shown=[p for i, p in enumerate(parts) if i != j]))


def _wrong_numerals(n, k, rng):
    """two wrong numerals for the words of n, each k digits: a group written without its placeholder 0s (306,015 as
    306,150), two neighbouring digits swapped, or one digit changed."""
    s = str(n)
    cands = []
    for g in (1, 1000):                                    # the ones group, the thousands group
        grp = n // g % 1000
        if 0 < grp < 100 and n >= g * 1000:
            t = s[:len(s) - (3 if g == 1 else 6)] + str(grp).ljust(3, '0') + (s[-3:] if g == 1000 else '')
            cands.append(int(t))
    sw = [i for i in range(1, k) if s[i] != s[i - 1] and not (i == 1 and s[1] == '0')]
    rng.shuffle(sw)
    for i in sw: cands.append(int(s[:i - 1] + s[i] + s[i - 1] + s[i + 1:]))
    out = []
    for x in cands:
        if x != n and x not in out and len(str(x)) == k: out.append(x)
    while len(out) < 2:
        j = rng.randint(0, k - 2)
        x = n + rng.choice([1, -1]) * 10 ** j
        if x != n and x not in out and len(str(x)) == k: out.append(x)
    return out[:2]


def readwrite(grade, level, rng, title=''):
    sup = level == 'Support'
    B = bound(title, grade)
    k = len(str(B)) - 1
    if sup: return numbers4(grade, level, rng, title)
    if rng.random() < .55:
        n = rand_digits(rng, k, zero=.3)
        opts = [n] + _wrong_numerals(n, k, rng)
        rng.shuffle(opts)
        wd = nwords(n)
        return mk('readwrite', grade, level, f'Circle {wd}.', circle_text([f'{x:,}' for x in opts], opts.index(n)),
                  read=f'Circle {wd}.', mistakes='Left out a 0 for an empty place, or swapped two digits.',
                  say='Read the words up to "thousand". That is the part before the comma.',
                  stuck='Write the words in two parts: before "thousand" and after. Write each part in digits.',
                  steps=[('The part before "thousand".', ''), ('The part after it.', f'{n:,}')],
                  calc=dict(words=wd, nums=opts))
    return partition4(grade, level, rng, title, skill='readwrite', k=k)


# ---------------------------------------------------------------- number line
def numline4(grade, level, rng, title=''):
    sup = level == 'Support'
    B = bound(title, grade)
    if sup: B //= 10
    form = 'arrow' if sup else rng.choice(['arrow', 'arrow', 'part', 'interval'])
    if form == 'interval':
        ticks = rng.choice([4, 5, 10])
        lo, hi = 0, B if rng.random() < .6 else B // 10
        st = (hi - lo) // ticks
        return mk('numline4', grade, level, 'What is each interval worth?', dig(st), nline(lo, hi, ticks),
                  read='The line goes from 0 to ' + f'{hi:,}. What is each interval worth?',
                  mistakes=f'{fmt((hi - lo) // 10)}: thought every line has 10 intervals.',
                  say=f'The difference is {hi - lo:,}. Count the intervals: {ticks}.', stuck='Divide the difference by the number of intervals.',
                  steps=[(f'Difference: {hi:,} − {lo:,}', f'{hi - lo:,}'), (f'÷ {ticks} intervals', fmt(st))],
                  calc=dict(lo=lo, hi=hi, ticks=ticks, kind='interval'))
    if form == 'part':                                     # a piece of the line: lo to lo + B/10
        st0 = B // 10
        lo = rng.randint(1, 8) * st0; hi = lo + st0; ticks = 10
    else:
        lo, hi, ticks = 0, B, 10
    st = (hi - lo) // ticks
    idx = rng.choice([i for i in range(1, ticks) if i != ticks // 2])
    at = lo + idx * st
    return mk('numline4', grade, level, 'What number is the arrow on?', dig(at),
              nline(lo, hi, ticks, at, labels=[lo, (lo + hi) // 2, hi]),
              read='What number is the arrow pointing to?', mistakes=f'{fmt(at - st)} or {fmt(at + st)}: miscounted the jumps.',
              say=f'Each interval is {st:,}. Count the jumps from {lo:,}.', stuck=f'Count along the line in {st:,}s, touching each mark.',
              steps=[(f'Each interval is {st:,}.', ''), (f'{idx} jumps from {lo:,}', fmt(at))],
              calc=dict(lo=lo, hi=hi, ticks=ticks, index=idx))


# ---------------------------------------------------------------- rounding
def round_places(title, grade, sup):
    t = title.lower()
    if 'nearest 10, 100 or 1,000' in t: return ([10, 100], 3) if sup else ([10, 100, 1000], 4)
    if '100,000' in t and 'within' in t and '1,000,000' not in t: return ([10, 100, 1000], 4) if sup else ([100, 1000, 10000], 5)
    if '1,000,000' in t: return ([100, 1000, 10000], 5) if sup else ([1000, 10000, 100000], 6)
    if grade == 'G5': return ([1000, 10000], 5) if sup else ([1000, 10000, 100000, 10 ** 6], None)   # None: 6 or 7 digits
    return ([10, 100, 1000], 4) if sup else ([100, 1000, 10000], 5)


def round4(grade, level, rng, title=''):
    sup = level == 'Support'
    tos, k = round_places(title, grade, sup)
    to = rng.choice(tos)
    if k is None: k = 7 if to == 10 ** 6 else rng.choice([6, 7])
    while True:
        v = rand_digits(rng, k)
        r = v % to
        if r and (not sup or 2 * r != to) and v // to * to > 0: break
    lo = v // to * to
    up = 2 * (v - lo) >= to
    ans = lo + to if up else lo
    nm = f'{to:,}'
    pic = round_pic(lo, lo + to, v) if sup else ''
    return mk('round4', grade, level, f'Round {v:,} to the nearest {nm}.', dig(ans), pic,
              read=f'Round {v:,} to the nearest {nm}.',
              mistakes=f'{fmt(lo if up else lo + to)}: rounded the wrong way. {fmt(v // (to // 10) * (to // 10)) if to >= 100 else fmt(lo)}: looked at the wrong place.',
              say=f'{v:,} is between {lo:,} and {lo + to:,}. Halfway is {lo + to // 2:,}.',
              stuck='Find the two multiples. Find halfway. Which one is it closer to? Halfway rounds up.',
              steps=[(f'Between {lo:,} and {lo + to:,}.', ''), (f'Halfway is {lo + to // 2:,}.', ''),
                     (f'{"Past" if up else "Before"} halfway.', fmt(ans))],
              calc=dict(v=v, to=to))


# ---------------------------------------------------------------- Roman numerals
def roman4(grade, level, rng, title=''):
    sup = level == 'Support'
    n = rng.randint(14, 99) if sup else rng.choice([rng.randint(100, 399), rng.randint(400, 999), rng.randint(400, 999)])
    r = base.roman(n)
    card = base._roman_card(r, 30 if len(r) > 8 else 34)
    pic = svg.stack(card, roman_key('IVXLC'), gap=12) if sup else card
    big = 'CD' in r or 'CM' in r or 'XL' in r or 'XC' in r or 'IV' in r or 'IX' in r
    return mk('roman4', grade, level, 'What number is this?', dig(n), pic, read=f'What number is {" ".join(r)}?',
              mistakes='Added a smaller numeral that comes before a bigger one (CD is 400, not 600).' if big else 'Read a numeral as the wrong value.',
              say='Read from the left. Smaller after larger: add. Smaller before larger: take away.',
              stuck='Write each numeral\'s value under it (use the key: I 1, V 5, X 10, L 50, C 100, D 500, M 1,000). Then add.',
              steps=[('Write the value of each numeral.', ''), ('Add, or take away a smaller one before a larger one.', fmt(n))],
              calc=dict(roman=r), ell='Point to each letter and say its value.')


# ---------------------------------------------------------------- solve: worked from calc, apart from the generators
def _roman_value(r):
    val = {'M': 1000, 'D': 500, 'C': 100, 'L': 50, 'X': 10, 'V': 5, 'I': 1}
    return sum(-val[c] if i + 1 < len(r) and val[r[i + 1]] > val[c] else val[c] for i, c in enumerate(r))


def solve(it):
    c, sk = it['calc'], it['skill']
    if sk == 'moreless4': return fmt(c['n'] + c['d'] if c['more'] else c['n'] - c['d'])
    if sk in ('cmp4', 'negcmp'):
        if 'nums' in c:
            v = (max if c['want'] == 'max' else min)(c['nums'])
            return c['nums'].index(v)
        return '>' if c['a'] > c['b'] else '<' if c['a'] < c['b'] else '='
    if sk == 'thru0':
        cells = c['cells']
        i = cells.index(None)
        known = [(j, x) for j, x in enumerate(cells) if x is not None]
        (j1, a), (j2, b) = known[0], known[1]
        step = (b - a) // (j2 - j1)
        return fmt(a + (i - j1) * step)
    if sk == 'negread':
        if 'level' in c: return fmt(c['level'])
        if 'temps' in c: return c['temps'].index(min(c['temps']))
        return fmt(c['start'] - c['back'])
    if sk == 'mul10fact':
        x, y = c['x'], c['y']
        if c['op'] == '×': return fmt(x * y)
        q, r = divmod(x, y)
        if r: raise ValueError('not exact')
        return fmt(q)
    if sk == 'tentimes':
        if 'big' in c: return fmt(c['big'] // c['small'])
        v = c['n'] * c['mul']
        if v % c['div']: raise ValueError('not whole')
        return fmt(v // c['div'])
    if sk in ('numbers4', 'partition4', 'readwrite'):
        if 'digit' in c:
            s = str(c['n']); i = s.index(c['digit'])
            return fmt(int(c['digit']) * 10 ** (len(s) - 1 - i))
        if 'digits' in c: return fmt(int(c['digits']))
        if 'words' in c:
            hits = [i for i, x in enumerate(c['nums']) if nwords(x) == c['words']]
            if len(hits) != 1: raise ValueError('words match %d options' % len(hits))
            return hits[0]
        if 'parts' in c: return fmt(sum(c['parts']))
        return fmt(c['n'] - sum(c['shown']))
    if sk == 'numline4':
        st = (c['hi'] - c['lo']) // c['ticks']
        if c.get('kind') == 'interval': return fmt(st)
        return fmt(c['lo'] + c['index'] * st)
    if sk == 'round4':
        q, r = divmod(c['v'], c['to'])
        return fmt((q + (1 if 2 * r >= c['to'] else 0)) * c['to'])
    if sk == 'roman4': return fmt(_roman_value(c['roman']))
    return base.solve(it)
