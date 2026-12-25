"""Counting and Place Value bank, Kindergarten lessons (warmups-all, per-grade module). Contract: bank/__init__.py.

The 45 K lessons (lessons/_kit/defs/k_*.py). The base (cpv.py, the pilot's items.cpv) reads the range from the title and
falls back to a "count to 20" question, so many K lessons asked something else: "1 less" asked "1 more", "Count in 5s"
counted in 1s, "Count from 50 to 100" asked 12, "Understand 10" asked 13, "Compare numbers with the same number of tens"
compared 27 and 72, the number lines to 50 and 100 read 0 to 10 on Support. This module gives each lesson its own
question, as its page teaches it (the lesson's I do / We do / You do), with a Support version that is easier and has
the picture that shows the numbers. Kindergarten children barely read: the instructional assistant reads every
question aloud, the words are few, and the picture carries the numbers.

Pictures are our own drawings (svg.py, items.py, addsub_grade_k_pics.py, measure_draw.py and the number lines here).
solve() works each answer out again from the picture (counters, tens, number-line marks, coin values) where it can,
else from item['calc'], never from the generator's own result.
"""
import re

from .. import items as I
from . import cpv as base
from . import addsub_grade_k_pics as KP
from . import measure_draw as MD

INK, BLUE, RED, YEL = '#222', '#1F4E8C', '#d62828', '#f2c300'
FONT = 'font-family="Andika, sans-serif"'
READ = 'The instructional assistant reads the question aloud and points to the picture.'
ONES = base.ONES[:11]

SKILLS = {
    'k_more': '1 more than a number to 10 (counters)', 'k_less': '1 less than a number to 10 (counters)',
    'k_ml20': '1 more or 1 less, to 20', 'k_ml50': '1 more or 1 less, to 50 (a number track)',
    'k_tens': 'how many? full ten frames (20, 30, 40, 50 ...)', 'k_tens100': 'count in tens to 100: what comes next?',
    'k_tensones': 'how many? tens and ones', 'k_part': 'break apart into tens and ones: 47 = 40 + ?',
    'k_sign10': 'write <, > or = (to 10, cube towers on Support)', 'k_sign2d': 'write <, > or = (2-digit numbers)',
    'k_samet': 'write <, > or = (the same tens: compare the ones)', 'k_cmp20': 'circle the greater (or smaller) number to 20',
    'k_match': 'match 1 to 1: can each one have one?', 'k_fms': 'fewer, more or the same',
    'k_lgt': 'less than, greater than, equal to (words and signs)', 'k_order': 'circle the smallest or greatest number',
    'k_ordobj': 'circle the greatest or smallest group (cube towers)', 'k_seq': 'what comes next? (number track)',
    'k_back': 'count back: what comes next?', 'k_skip': 'count in 2s or 5s', 'k_count': 'count objects (to 10)',
    'k_countred': 'count only the red ones', 'k_teen': 'count to 20 (ten frames)', 'k_repr': 'counters on a ten frame: how many?',
    'k_words': 'numbers and number words, zero to ten', 'k_u10': 'a full ten frame is 10', 'k_teens': '1 ten and some ones (11 to 19)',
    'k_u20': '20 is 2 tens', 'k_unit': 'counters worth 2, 5 or 10: the total', 'k_est': 'estimate on a number line',
    'k_nl': 'read a number line (arrow) or find the missing number', 'k_jumps': 'a number line to 10: count the jumps',
    'k_nluse': 'use a number line to 20: where is the arrow?',
}

RULES = [('1 more, 1 less', 'k_ml50'), ('1 more and 1 less', 'k_ml20'), ('1 more', 'k_more'), ('1 less', 'k_less'),
         ('20, 30, 40', 'k_tens'), ('tens to 100', 'k_tens100'), ('groups of ten', 'k_tensones'), ('partition', 'k_part'),
         ('same number of tens', 'k_samet'), ('compare any two', 'k_sign2d'), ('compare numbers to 20', 'k_cmp20'),
         ('compare groups by matching', 'k_match'), ('compare numbers', 'k_sign10'), ('fewer, more', 'k_fms'),
         ('less than, greater than', 'k_lgt'), ('order numbers', 'k_order'), ('order objects', 'k_ordobj'),
         ('count backward', 'k_back'), ('count from 20 to 50', 'k_seq'), ('count from 50 to 100', 'k_seq'),
         ('count on from', 'k_seq'), ('count in 2s', 'k_skip'), ('count in 5s', 'k_skip'),
         ('from a larger group', 'k_countred'), ('count objects', 'k_count'), ('count within 20', 'k_teen'),
         ('represent objects', 'k_repr'), ('numbers as words', 'k_words'), ('understand 10', 'k_u10'),
         ('understand 11', 'k_teens'), ('understand 14', 'k_teens'), ('understand 17', 'k_teens'), ('understand 20', 'k_u20'),
         ('unitising', 'k_unit'), ('unitizing', 'k_unit'), ('estimate on a number line', 'k_est'),
         ('use a number line', 'k_nluse'), ('number line to', 'k_nl'), ('the number line', 'k_jumps')]


def skill_of(title, grade):
    t = title.lower()
    for k, v in RULES:
        if k in t: return v
    return base.skill_of(title, grade)                       # e.g. Sort objects: the base's odd one out


# ---------------------------------------------------------------- item helpers
def S(text, change=''): return {'text': text, 'change': str(change)}


def _h(s):
    m = re.search(r'viewBox="[-0-9.]+ [-0-9.]+ ([0-9.]+) ([0-9.]+)"', s or '')
    return (float(m.group(1)), float(m.group(2))) if m else (100.0, 100.0)


def minh_of(s, small=40, mm=5):
    """print height (mm) that keeps a `small`-unit thing (a counter, a label) about `mm` mm high; at least 16, at most 45."""
    if 'data-minh="' in (s or ''): return KP.minh(s)
    return int(max(16, min(45, round(mm * _h(s)[1] / small))))


def mk(skill, level, prompt, answer, pic='', calc=None, mistakes='', say='', stuck='', ell='', read=None, steps=(), small=40):
    it = I.item(skill, 'K', level, prompt, answer, pic, focus=bool(pic), read=read or prompt, mistakes=mistakes, say=say,
                stuck=stuck, calc=calc or {})
    it['teacher']['ell'] = READ + (' ' + ell if ell else '')
    it['teacher']['tier2'] = 'Use real counters, cubes or a number track first, then the paper.'
    it['steps'] = list(steps)
    svgs = [pic] + [s_ for o in answer.get('options', []) for s_ in re.findall(r'<svg.*?</svg>', str(o), flags=re.S)]
    svgs = [s_ for s_ in svgs if s_]
    if svgs: it['min_h_mm'] = max(minh_of(s_, small) for s_ in svgs)
    return it


def dig(v, unit=None):
    a = {'type': 'digits', 'value': str(v)}
    if unit: a['unit'] = unit
    return a


def circ(opts, right, stack=False):
    a = {'type': 'circle', 'options': opts, 'right': right}
    if stack: a['stack'] = True
    return a


def sign(a, b): return {'type': 'sign', 'value': '<' if a < b else '>' if a > b else '=', 'left': a, 'right_n': b}


def svg(w, h, body, extra=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}"{extra}>{body}</svg>'


def T(x, y, t, fs=26, fill=INK, extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" {FONT} font-size="{fs}" font-weight="700" fill="{fill}" text-anchor="middle"{extra}>{t}</text>'


def numcard(n, pic=None):
    """a big numeral, with its picture (counters) under it on Support."""
    if pic is None: return I.big(str(n))
    return f'<div style="display:flex;flex-direction:column;align-items:center;gap:4px">{I.big(str(n))}{pic}</div>'


def frames(n, cell=22):
    """n red counters in ten frames (full frames first), side by side."""
    return I.frames_row(n, cell) if n > 0 else I.svg.ten_frame(0, cell)


def reds(s):
    """red counters drawn in a picture (ten frames, dot cards)."""
    return len(re.findall(r'<circle [^>]*fill="(?:#d62828|#e63946)"', s or ''))


def track(cells, mark=None):
    """number cards in a row; '' is the empty card to fill."""
    return I.seq_track([str(c) if c != '' else '' for c in cells])


def track_nums(s):
    return [int(x) for x in re.findall(r'font-size="30" text-anchor="middle">(\d+)</text>', s or '')]


# ---------------------------------------------------------------- a number line of our own
def nline(lo, hi, step, labels, arrow=None, hide=None, W=420, fs=24):
    """a line from lo to hi with a mark every `step`; the marks in `labels` get their number; `hide` gets an empty box
    (the missing number); `arrow` gets a blue arrow. Marks carry data-v; the arrow data-at; the box data-hide."""
    x0, y = 30, 64
    n = (hi - lo) // step
    X = lambda v: x0 + W * (v - lo) / (hi - lo)
    b = f'<line x1="{x0 - 12}" y1="{y}" x2="{x0 + W + 12}" y2="{y}" stroke="{INK}" stroke-width="3.5"/>'
    for i in range(n + 1):
        v = lo + i * step
        big_ = v in labels or v == hide
        b += (f'<line x1="{X(v):.1f}" y1="{y - (14 if big_ else 10)}" x2="{X(v):.1f}" y2="{y + (14 if big_ else 10)}" '
              f'stroke="{INK}" stroke-width="{3 if big_ else 2}" data-v="{v}"/>')
        if v == hide:
            b += f'<rect x="{X(v) - 21:.1f}" y="{y + 20}" width="42" height="38" rx="6" fill="#f3f6fb" stroke="{INK}" stroke-width="2.4" stroke-dasharray="6 4" data-hide="{v}"/>'
        elif v in labels:
            b += T(X(v), y + 44, v, fs, extra=' class="nl"')
    if arrow is not None:
        xa = X(arrow)
        b += (f'<line x1="{xa:.1f}" y1="{y - 58}" x2="{xa:.1f}" y2="{y - 22}" stroke="{BLUE}" stroke-width="4"/>'
              f'<polygon points="{xa - 9:.1f},{y - 28} {xa + 9:.1f},{y - 28} {xa:.1f},{y - 12}" fill="{BLUE}" data-at="{arrow}"/>')
    return svg(W + 2 * x0, y + 62, b)


def read_line(s):
    """(the value at the arrow, from where it is drawn between the marks), and the hidden number (from its neighbors)."""
    marks = [(float(x), int(v)) for x, v in re.findall(r'<line x1="([\d.]+)" [^>]*data-v="(-?\d+)"', s)]
    marks.sort()
    (xa, va), (xb, vb) = marks[0], marks[-1]
    m = re.search(r'<polygon points="[\d.]+,[\d.]+ [\d.]+,[\d.]+ ([\d.]+),[\d.]+" fill="#1F4E8C"', s)
    at = None
    if m: at = va + (float(m.group(1)) - xa) / (xb - xa) * (vb - va)
    return at, marks


# ---------------------------------------------------------------- 1 more and 1 less
def more_less(level, rng, lo, hi, more=None, skill='k_more', trk=False):
    s = level == 'Support'
    if more is None: more = rng.random() < .5
    n = rng.randint(lo + (0 if more else 1), hi - (1 if more else 0))
    v = n + 1 if more else n - 1
    word = 'more' if more else 'less'
    if trk:                                                   # to 50: Support has a number track round the number
        pic = track([x if x != v else '' for x in range(n - 2, n + 3)]) if s else ''
    else:
        pic = frames(n, 22) if (s or rng.random() < .5) else ''
    return mk(skill, level, f'1 {word} than {n} =', dig(v), pic,
              calc=dict(n=n, more=more), small=30,
              read=f'What is 1 {word} than {n}?', mistakes=f'{n + (2 if more else -2)}: moved 2. {n}: did not move.',
              say=f'1 {word}: {"add 1. Step 1 to the right." if more else "take 1. Step 1 to the left."}',
              stuck=f'Build {n} with counters. {"Add" if more else "Take away"} 1. Count again.',
              ell=f'Say: "1 {word} than {n} is {v}."',
              steps=[S(f'Start at {n}.', n), S(f'1 {word}: {"count on" if more else "count back"} 1.', v), S(f'1 {word} than {n} is {v}.', v)])


# ---------------------------------------------------------------- tens
def tens(level, rng):
    s = level == 'Support'
    t = rng.randint(2, 3) if s else rng.randint(2, 5)
    pic = I.svg.side_by_side(*[I.svg.ten_frame(10, 18) for _ in range(t)], gap=8) if t <= 3 else \
        I.svg.stack(I.svg.side_by_side(*[I.svg.ten_frame(10, 18) for _ in range(3)], gap=8),
                    I.svg.side_by_side(*[I.svg.ten_frame(10, 18) for _ in range(t - 3)], gap=8))
    return mk('k_tens', level, 'How many?', dig(10 * t), pic, calc=dict(tens=t), small=18,
              mistakes=f'{t}: counted the frames, not the counters. Each full frame is 10.',
              say='Each full ten frame is 10. Count in 10s: 10, 20, 30 ...', stuck='Touch each frame and say 10, 20, 30 ...',
              ell=f'Say: "{t} tens is {10 * t}."',
              steps=[S('Each full ten frame is 10.'), S('Count in 10s.', ', '.join(str(10 * i) for i in range(1, t + 1))), S(f'{10 * t}.', 10 * t)])


def tens100(level, rng):
    s = level == 'Support'
    if s:
        t = rng.randint(3, 6)
        pic = I.b10(10 * t, 6)
        return mk('k_tens100', level, 'How many?', dig(10 * t), pic, calc=dict(tens=t), small=16,
                  mistakes=f'{t}: counted the sticks, not in 10s.', say='Each stick is 10. Count in 10s.',
                  stuck='Bundle straws in 10s. Count the bundles: 10, 20, 30 ...', ell=f'Say: "{t} tens is {10 * t}."',
                  steps=[S('Each stick is 10.'), S('Count in 10s.', 10 * t)])
    back = rng.random() < .3
    st = rng.randint(4, 10) if back else rng.randint(1, 7)
    seq = [10 * (st - i if back else st + i) for i in range(4)]
    return mk('k_tens100', level, 'Count back in 10s.' if back else 'Count in 10s.', dig(seq[3]), track(seq[:3] + ['']),
              calc=dict(shown=seq[:3]), small=40,
              mistakes=f'{seq[2] + (-1 if back else 1)}: counted in 1s.', say=f'Count {"back " if back else ""}in 10s.',
              stuck='Use a hundred square: go down (or up) one row each time.', ell='Say the tens with the student.',
              steps=[S('Count in 10s.' if not back else 'Count back in 10s.'), S(f'Next: {seq[3]}.', seq[3])])


def tensones(level, rng):
    s = level == 'Support'
    if s:
        n = rng.randint(11, 25)
        if n % 10 == 0: n += 1
        pic = frames(n, 20)
        small = 20
    else:
        n = rng.randint(21, 49)
        if n % 10 == 0: n += 3
        pic = I.b10(n, 7)
        small = 70
    t, o = n // 10, n % 10
    return mk('k_tensones', level, 'How many?', dig(n), pic, calc=dict(t=t, o=o), small=small,
              mistakes=f'{t + o}: counted each ten as 1. {10 * o + t}: wrote the ones first.',
              say='Count the tens: 10, 20 ... Then count on the ones.', stuck='Cover the ones. Count the tens. Then count on the ones.',
              ell=f'Say: "{t} tens and {o} ones is {n}."',
              steps=[S('Count the tens.', 10 * t), S('Count on the ones.', o), S(f'{t} tens and {o} ones is {n}.', n)])


def part(level, rng):
    s = level == 'Support'
    n = rng.randint(11, 19) if s else rng.randint(21, 49)
    if n % 10 == 0: n += 1
    t = n // 10 * 10
    pic = frames(n, 20) if s else I.b10(n, 7)
    return mk('k_part', level, f'{n} = {t} + ?', dig(n - t), pic, calc=dict(n=n, shown=[t]), small=20 if s else 70,
              read=f'{n} is {t} and what?', mistakes=f'{n // 10}: wrote the tens digit.',
              say=f'{n} is {n // 10} ten{"s" if n >= 20 else ""} and some ones. How many ones?', stuck='Build it. Cover the tens. Count the ones.',
              ell=f'Say: "{n} is {t} and {n - t}."',
              steps=[S(f'The tens: {t}.', t), S('Count the ones.', n - t), S(f'{n} = {t} + {n - t}.', n - t)])


# ---------------------------------------------------------------- compare
def towers_pic(a, b):
    H = 30 * max(a, b, 1) + 16
    return I.svg.side_by_side(MD.tower(a, 90, H, 28), MD.tower(b, 90, H, 28), gap=40)


def sign10(level, rng):
    s = level == 'Support'
    hi = 6 if s else 10
    a, b = rng.randint(1, hi), rng.randint(1, hi)
    if rng.random() < .25: b = a
    pic = towers_pic(a, b) if s else ''
    return mk('k_sign10', level, 'Write <, > or =.', sign(a, b), pic, calc=dict(a=a, b=b), small=28,
              mistakes='The sign turned the wrong way: the open side faces the greater number.',
              say='Which is greater? The open side of the sign faces it.', stuck='Build 2 towers of cubes. Compare them.',
              ell=f'Say: "{a} is {"less than" if a < b else "greater than" if a > b else "equal to"} {b}."',
              steps=[S(f'Compare {a} and {b}.'), S('The open side faces the greater number.', sign(a, b)['value'])])


def sign2d(level, rng):
    s = level == 'Support'
    if s:
        ta, tb = rng.sample(range(1, 5), 2)
        a, b = 10 * ta + rng.randint(0, 5), 10 * tb + rng.randint(0, 5)
        pic = I.svg.side_by_side(I.b10(a, 5), I.b10(b, 5), gap=40)
    else:
        a = rng.randint(12, 98)
        b = rng.randint(12, 98)
        while b // 10 == a // 10: b = rng.randint(12, 98)
        if rng.random() < .4 and a % 10 != a // 10 and a % 10: b = int(str(a)[::-1]) if int(str(a)[::-1]) // 10 != a // 10 else b
        pic = ''
    return mk('k_sign2d', level, 'Write <, > or =.', sign(a, b), pic, calc=dict(a=a, b=b), small=16,
              mistakes='Compared the ones first. Compare the tens first.', say='Look at the tens first. More tens: greater.',
              stuck='Build both numbers with tens and ones. Compare the tens.', ell='Say "less than" or "greater than".',
              steps=[S('Compare the tens.', f'{a // 10} tens, {b // 10} tens'), S('The open side faces the greater number.', sign(a, b)['value'])])


def samet(level, rng):
    s = level == 'Support'
    t = rng.randint(1, 4) if s else rng.randint(2, 9)
    oa, ob = rng.sample(range(0, 10), 2)
    if not s and rng.random() < .15: ob = oa
    a, b = 10 * t + oa, 10 * t + ob
    pic = I.svg.side_by_side(I.b10(a, 5), I.b10(b, 5), gap=40) if s else ''
    return mk('k_samet', level, 'Write <, > or =.', sign(a, b), pic, calc=dict(a=a, b=b), small=16,
              mistakes='The tens are the same: compare the ones.', say=f'Both have {t} tens. Compare the ones.',
              stuck='Build both numbers. The tens match: count the ones.', ell='Say "less than", "greater than" or "equal to".',
              steps=[S(f'Both have {t} tens.'), S('Compare the ones.', f'{oa} and {ob}'), S('The open side faces the greater number.', sign(a, b)['value'])])


def cmp20(level, rng):
    s = level == 'Support'
    a, b = rng.sample(range(1, 11) if s else range(10, 21), 2)
    want = 'greater' if s or rng.random() < .6 else 'smaller'
    opts = [numcard(x, frames(x, 14) if s else None) for x in (a, b)]
    r = [a, b].index(max(a, b) if want == 'greater' else min(a, b))
    return mk('k_cmp20', level, f'Circle the {want} number.', circ(opts, r), calc=dict(nums=[a, b], want=want), small=14,
              mistakes='Picked the other number: find both on a number line.', say='The number further along the line is greater.',
              stuck='Find both numbers on a number track. Which comes later?', ell=f'Say: "{max(a, b)} is greater than {min(a, b)}."',
              steps=[S(f'Find {a} and {b} on the line.'), S(f'Circle the {want}.', [a, b][r])])


def match(level, rng):
    s = level == 'Support'
    pairs = [('apple', 'star'), ('cookie', 'apple'), ('star', 'cookie'), ('banana', 'star')]
    ka, kb = rng.choice(pairs)
    a = rng.randint(2, 4 if s else 6)
    b = a + rng.choice([-1, 0, 1, 2] if not s else [-1, 0, 1])
    b = max(1, b)
    pic = KP.two_rows(a, b, ka, kb, 40 if s else 36, labels=False)
    yes = b >= a
    opts = ['yes', 'no']
    noun_a, noun_b = KP.NOUN[ka][0], KP.NOUN[kb][0]
    art = 'an' if noun_b[0] in 'aeiou' else 'a'
    return mk('k_match', level, f'Can each {noun_a} have {art} {noun_b}?', circ(opts, 0 if yes else 1), pic,
              calc=dict(ka=ka, kb=kb), small=36,
              mistakes='Looked at the length of the rows. Match them 1 to 1.', say=f'Match each {noun_a} to 1 {noun_b}. Is any {noun_a} left over?',
              stuck='Draw a line from each one to 1 in the other row.', ell='Say "yes" or "no". Point to each pair.',
              steps=[S('Match 1 to 1.'), S('Is one left with no match?'), S('yes' if yes else 'no', 'yes' if yes else 'no')])


def fms(level, rng):
    s = level == 'Support'
    a = rng.randint(2, 5 if s else 8)
    kind = rng.choice(['same', 'more', 'fewer'] if not s else ['more', 'fewer'])
    b = a if kind == 'same' else (a - rng.randint(1, min(2, a - 1)) if kind == 'more' else a + rng.randint(1, 2))
    if b < 1: b, kind = a + 1, 'fewer'
    pic = KP.two_rows(a, b, 'red', 'yellow', 40)
    opts = ['fewer', 'more', 'same'] if not s else ['fewer', 'more']
    return mk('k_fms', level, 'Row A has', circ(opts, opts.index(kind)), pic, calc=dict(), small=40,
              read='Look at row A and row B. Does row A have fewer, more or the same?' if not s else 'Does row A have fewer or more than row B?',
              mistakes='Mixed up fewer and more.', say='Match them 1 to 1. The row with extra has more.',
              stuck='Build both rows with cubes. Line them up.', ell='Point: "more", "fewer", "same".',
              steps=[S('Line them up. Match 1 to 1.'), S(f'Row A has {kind}.', kind)])


def lgt(level, rng):
    s = level == 'Support'
    hi = 5 if s else 10
    a, b = rng.randint(1, hi), rng.randint(1, hi)
    if rng.random() < .25: b = a
    word = 'less than' if a < b else 'greater than' if a > b else 'equal to'
    if not s and rng.random() < .5:
        opts = ['less than', 'greater than', 'equal to']
        return mk('k_lgt', level, f'{a} is ___ {b}.', {'type': 'choice', 'options': opts, 'right': opts.index(word)}, '',
                  calc=dict(a=a, b=b, words=True), read=f'{a} is what {b}? Less than, greater than or equal to?',
                  mistakes='Read the numbers the other way round.', say=f'Is {a} less than, greater than or equal to {b}?',
                  stuck='Build 2 towers and compare.', ell='Say the whole sentence.',
                  steps=[S(f'Compare {a} and {b}.'), S(f'{a} is {word} {b}.', word)])
    pic = towers_pic(a, b) if s else ''
    return mk('k_lgt', level, 'Write <, > or =.', sign(a, b), pic, calc=dict(a=a, b=b), small=28,
              mistakes='The sign turned the wrong way: the open side faces the greater number.',
              say=f'Say it first: {a} is {word} {b}. Then write the sign.', stuck='Build 2 towers of cubes. Compare them.',
              ell=f'Say: "{a} is {word} {b}."', steps=[S(f'{a} is {word} {b}.'), S('Write the sign.', sign(a, b)['value'])])


def order(level, rng):
    s = level == 'Support'
    nums = rng.sample(range(1, 11) if s else range(0, 21), 3)
    want = rng.choice(['smallest', 'greatest'])
    opts = [numcard(x, frames(x, 12) if s else None) for x in nums]
    r = nums.index(min(nums) if want == 'smallest' else max(nums))
    return mk('k_order', level, f'Circle the {want} number.', circ(opts, r), calc=dict(nums=nums, want=want), small=12,
              mistakes='Looked at the last digit only.', say='Find each number on the number line. The one furthest along is the greatest.',
              stuck='Find each number on a number track.', ell=f'Say "{want}".',
              steps=[S('Find each number on the line.'), S(f'Circle the {want}.', nums[r])])


def ordobj(level, rng):
    s = level == 'Support'
    nums = rng.sample(range(1, 7) if s else range(1, 11), 3)
    if s:
        while max(nums) - min(nums) < 3: nums = rng.sample(range(1, 7), 3)
    want = rng.choice(['greatest', 'smallest'])
    H = 28 * max(nums) + 16
    opts = [MD.tower(n, 80, H, 26) for n in nums]
    r = nums.index(max(nums) if want == 'greatest' else min(nums))
    return mk('k_ordobj', level, f'Circle the {want} group.', circ(opts, r), calc=dict(want=want), small=26,
              mistakes='Picked the other end.', say='Count each tower. The greatest has the most cubes.',
              stuck='Build the 3 towers. Stand them side by side.', ell=f'Say "{want}".',
              steps=[S('Count each tower.', ', '.join(map(str, nums))), S(f'Circle the {want}.', nums[r])])


# ---------------------------------------------------------------- counting
def seq(level, rng, title):
    s = level == 'Support'
    t = title.lower()
    if '20 to 50' in t: lo, hi = 20, 50
    elif '50 to 100' in t: lo, hi = 50, 100
    else: lo, hi = 0, 10                                       # count on from any number (to 10)
    back = not s and lo >= 20 and rng.random() < .3
    if lo >= 20:
        if s: a = rng.randint(lo, hi - 4)
        elif back: a = 10 * rng.randint(lo // 10 + 1, hi // 10 - 1) + rng.choice([1, 2])
        else: a = 10 * rng.randint(lo // 10, hi // 10 - 1) + rng.choice([6, 7, 8])
    else:
        a = rng.randint(1, 3) if s else rng.randint(3, 6)
    sq = [a + (-i if back else i) for i in range(4)]
    if sq[3] > hi or sq[3] < (lo or 0): sq = [x - (4 if not back else -4) for x in sq]
    return mk('k_seq', level, 'Count back. What comes next?' if back else 'What comes next?', dig(sq[3]), track(sq[:3] + ['']),
              calc=dict(shown=sq[:3]), small=40,
              mistakes=f'{sq[2]}: wrote the last number again.' + (' After 9 comes the next ten.' if sq[3] % 10 == 0 else ''),
              say='Say the numbers. Keep going: 1 more each time.' if not back else 'Count back: 1 less each time.',
              stuck='Point to a number track or a hundred square and count with the student.', ell='Say each number. Student repeats.',
              steps=[S('Say the numbers.', ', '.join(map(str, sq[:3]))), S(f'Next: {sq[3]}.', sq[3])])


def back(level, rng):
    s = level == 'Support'
    a = rng.randint(4, 6) if s else rng.randint(5, 10)
    sq = [a - i for i in range(4)]
    return mk('k_back', level, 'Count back. What comes next?', dig(sq[3]), track(sq[:3] + ['']), calc=dict(shown=sq[:3]), small=40,
              mistakes=f'{sq[2] + 1}: counted on, not back.', say='Count back: take 1 away each time.',
              stuck='Build a tower. Take 1 cube away each time and say the number.', ell='Count back together: 5, 4, 3 ...',
              steps=[S('Count back.', ', '.join(map(str, sq[:3]))), S(f'Next: {sq[3]}.', sq[3])])


def skip(level, rng, title):
    s = level == 'Support'
    st = 5 if '5s' in title else 2
    if s:
        g = rng.randint(2, 4) if st == 5 else rng.randint(2, 5)
        pic = I.svg.dot_array(g, st, 12, 34, color=RED) if st == 5 else I.svg.side_by_side(*[I.svg.dot_array(2, 1, 12, 32, color=RED)] * g, gap=26)
        return mk('k_skip', level, f'Count in {st}s. How many?', dig(g * st), pic, calc=dict(step=st, groups=g), small=34,
                  mistakes=f'{g}: counted the groups, not in {st}s.', say=f'Each group is {st}. Count in {st}s.',
                  stuck=f'Touch each group and say {st}, {2 * st}, {3 * st} ...', ell=f'Count in {st}s together.',
                  steps=[S(f'Each group is {st}.'), S(f'Count in {st}s.', ', '.join(str(st * i) for i in range(1, g + 1))), S(f'{g * st}.', g * st)])
    back_ = rng.random() < .3
    a = st * (rng.randint(4, 8) if back_ else rng.randint(1, 5))
    sq = [a + (-i if back_ else i) * st for i in range(4)]
    return mk('k_skip', level, f'Count {"back " if back_ else ""}in {st}s.', dig(sq[3]), track(sq[:3] + ['']),
              calc=dict(shown=sq[:3]), small=40,
              mistakes=f'{sq[2] + (-1 if back_ else 1)}: counted in 1s.', say=f'{"Take" if back_ else "Add"} {st} each time.',
              stuck=f'Use a hundred square. Color the {st}s.', ell=f'Count in {st}s together.',
              steps=[S(f'Count {"back " if back_ else ""}in {st}s.', ', '.join(map(str, sq[:3]))), S(f'Next: {sq[3]}.', sq[3])])


def count(level, rng):
    s = level == 'Support'
    n = rng.randint(2, 5) if s else rng.randint(6, 10)
    kind = rng.choice(['apple', 'star', 'cookie', 'banana'])
    pic = KP.row(n, kind, s=48 if s else 42)
    return mk('k_count', level, 'How many?', dig(n), pic, calc=dict(kind=kind), small=42,
              mistakes=f'{n - 1} or {n + 1}: missed one or counted one twice.', say='Touch each one once. The last number you say is how many.',
              stuck='Move each object as you count it.', ell=f'Count together, 1 to {n}.',
              steps=[S('Touch and count each one.', f'1 … {n}'), S(f'{n}.', n)])


def countred(level, rng):
    s = level == 'Support'
    r = rng.randint(2, 4) if s else rng.randint(3, 7)
    y = rng.randint(2, 3) if s else rng.randint(3, 5)
    kinds = ['red'] * r + ['yellow'] * y
    rng.shuffle(kinds)
    pic = KP.row_mixed(kinds, 44, 5)
    return mk('k_countred', level, 'Count only the red counters.', dig(r), pic, calc=dict(), small=44,
              read='How many red counters?', mistakes=f'{r + y}: counted all the counters.',
              say='Touch only the red ones. Count them.', stuck='Move the red counters into a group. Count them.',
              ell='Point to red. Say "red". Count the red ones.', steps=[S('Find the red counters.'), S('Count them.', r)])


def teen(level, rng):
    s = level == 'Support'
    n = rng.randint(11, 14) if s else rng.randint(13, 20)
    return mk('k_teen', level, 'How many?', dig(n), frames(n, 22), calc=dict(), small=22,
              mistakes=f'{n - 10}: forgot the full ten frame.', say='A full ten frame is 10. Start at 10. Count on.',
              stuck='Cover the full frame: "10". Then count on.', ell=f'Say: "10 and {n - 10} more is {n}."',
              steps=[S('The full frame is 10.', 10), S('Count on.', n)])


def repr_(level, rng):
    s = level == 'Support'
    n = rng.randint(2, 5) if s else rng.randint(6, 10)
    return mk('k_repr', level, 'How many counters?', dig(n), I.svg.ten_frame(n, 34), calc=dict(), small=34,
              mistakes=f'{n - 1} or {n + 1}: a counting slip.' + ('' if n <= 5 else ' The top row is 5.'),
              say='The top row is 5. Count on.' if n > 5 else 'Touch each counter.', stuck='Put real counters on a ten frame.',
              ell=f'Say: "{n} counters."', steps=[S('Count the counters.', n)])


def words(level, rng):
    s = level == 'Support'
    if s:
        n = rng.randint(1, 6)
        other = rng.choice([x for x in range(1, 7) if x != n])
        opts = sorted([n, other], key=lambda _: rng.random())
        return mk('k_words', level, f'Circle {ONES[n]}.', circ([I.big(str(x)) for x in opts], opts.index(n)), I.dot_card(n),
                  calc=dict(n=n, nums=opts, how='num'), small=26,
                  mistakes='Picked the other number: count the dots.', say=f'{ONES[n]} is {n}. Count the dots.',
                  stuck='Count the dots. Find the number.', ell=f'Say "{ONES[n]}". Student points.',
                  steps=[S('Count the dots.', n), S(f'Circle {n}.', n)])
    n = rng.randint(0, 10)
    near = [x for x in range(0, 11) if x != n and (ONES[x][0] == ONES[n][0] or abs(x - n) == 1)]
    pool = [x for x in range(0, 11) if x != n]
    o1 = rng.choice(near or pool)
    o2 = rng.choice([x for x in pool if x != o1])
    opts = [n, o1, o2]; rng.shuffle(opts)
    if rng.random() < .5:
        return mk('k_words', level, f'Circle {ONES[n]}.', circ([I.big(str(x)) for x in opts], opts.index(n)), '',
                  calc=dict(n=n, nums=opts, how='num'), read=f'Circle the number {ONES[n]}.',
                  mistakes=f'{o1}: a number that starts with the same sound.', say='Read the word. Which number is it?',
                  stuck='Match number cards to word cards.', ell=f'Say "{ONES[n]}".', steps=[S(f'{ONES[n]} is {n}.', n)])
    pic = frames(n, 26) if n else I.svg.ten_frame(0, 26)
    return mk('k_words', level, 'Circle the word.', circ([I.big(ONES[x], 30) for x in opts], opts.index(n)), pic,
              calc=dict(n=n, nums=opts, how='word'), small=26, read='Count the counters. Circle the word.',
              mistakes=f'{ONES[o1]}: a word that starts with the same sound.', say='Count the counters. Read each word.',
              stuck='Count the counters. Say the number. Find its word.', ell='Point to each word and read it aloud.',
              steps=[S('Count the counters.', n), S(f'Circle {ONES[n]}.', ONES[n])])


def u10(level, rng):
    s = level == 'Support'
    if s:
        n = rng.choice([10, 10, 8, 9])
        opts = ['yes', 'no']
        return mk('k_u10', level, 'Is the ten frame full?', circ(opts, 0 if n == 10 else 1), I.svg.ten_frame(n, 34),
                  calc=dict(q='full'), small=34, mistakes='Did not check every box.', say='A full ten frame has a counter in every box: 10.',
                  stuck='Put a counter in each box. Is any box empty?', ell='Say "full" or "not full".',
                  steps=[S('Look at every box.'), S('yes' if n == 10 else 'no', 'yes' if n == 10 else 'no')])
    n = rng.randint(5, 9)
    return mk('k_u10', level, 'How many more make 10?', dig(10 - n), I.svg.ten_frame(n, 34), calc=dict(q='more'), small=34,
              mistakes=f'{n}: counted the counters, not the empty boxes.', say='Count the empty boxes.',
              stuck='Fill the frame with counters. How many did you add?', ell=f'Say: "{n} and {10 - n} make 10."',
              steps=[S('Count the empty boxes.', 10 - n), S(f'{n} and {10 - n} make 10.', 10 - n)])


def teens(level, rng, title):
    s = level == 'Support'
    lo = int(re.search(r'understand (\d+)', title.lower()).group(1))
    n = rng.randint(lo, lo + 2)
    if s:
        return mk('k_teens', level, 'How many?', dig(n), frames(n, 22), calc=dict(), small=22,
                  mistakes=f'{n - 10}: forgot the full ten. {10 * (n - 10) + 1}: wrote the ones first.',
                  say='A full ten frame is 10. Count on the ones.', stuck='Cover the full frame: "10". Count on.',
                  ell=f'Say: "1 ten and {n - 10} ones is {n}."', steps=[S('1 full ten.', 10), S('Count on the ones.', n)])
    if rng.random() < .5:
        return mk('k_teens', level, f'{n} = 1 ten and ? ones', dig(n - 10), '', calc=dict(n=n, q='ones'),
                  read=f'{n} is 1 ten and how many ones?', mistakes=f'{n}: wrote the whole number.',
                  say=f'{n}: the 1 is the ten. The {n - 10} is the ones.', stuck='Build it on 2 ten frames.',
                  ell=f'Say: "{n} is 1 ten and {n - 10} ones."', steps=[S(f'{n} is 10 and {n - 10}.'), S(f'{n - 10} ones.', n - 10)])
    return mk('k_teens', level, f'10 + {n - 10} =', dig(n), '', calc=dict(n=n, q='whole'),
              read=f'10 and {n - 10} more is what?', mistakes=f'{10 * (n - 10) + 1}: wrote the ones first.',
              say='1 ten and some ones. Write the 1, then the ones.', stuck='Build it on 2 ten frames.',
              ell=f'Say: "10 and {n - 10} is {n}."', steps=[S(f'1 ten and {n - 10} ones.'), S(f'{n}.', n)])


def u20(level, rng):
    s = level == 'Support'
    if s:
        n = rng.choice([20, 20, 19, 18])
        return mk('k_u20', level, 'How many?', dig(n), frames(n, 22), calc=dict(), small=22,
                  mistakes='Counted one frame only.', say='Each full frame is 10. Count on.',
                  stuck='Cover a full frame: "10". Count on.', ell=f'Say: "{n}."', steps=[S('The first frame is 10.', 10), S('Count on.', n)])
    q = rng.choice(['19', 'tens', '10+10', '20-1'])
    P = {'19': ('19 and 1 more =', 20, dict(a=19, b=1)), 'tens': ('20 = ? tens', 2, dict(tens=True)),
         '10+10': ('10 + 10 =', 20, dict(a=10, b=10)), '20-1': ('1 less than 20 =', 19, dict(a=20, b=-1))}
    pr, v, c = P[q]
    return mk('k_u20', level, pr, dig(v), '', calc=dict(c, q=q), mistakes='Counted on too far or not far enough.',
              say='20 is 2 full tens.', stuck='Show 2 full ten frames.', ell='Say: "20 is 2 tens."',
              steps=[S('20 is 2 tens.'), S(f'{v}.', v)])


def valued(n, v, r=30):
    """n counters, each showing its value v (a 2, 5 or 10 counter)."""
    g = 2 * r + 14
    b = ''.join(f'<g data-val="{v}"><circle cx="{8 + r + i * g}" cy="{8 + r}" r="{r}" fill="#fde08a" stroke="{INK}" stroke-width="3"/>'
                + T(8 + r + i * g, 8 + r + 10, v, 28) + '</g>' for i in range(n))
    return svg(16 + 2 * r + (n - 1) * g, 16 + 2 * r, b)


def unit(level, rng):
    s = level == 'Support'
    v = rng.choice([2, 10]) if s else rng.choice([2, 5, 10])
    n = rng.randint(2, 3) if s else rng.randint(3, 5)
    return mk('k_unit', level, f'Count in {v}s. What is the total?', dig(n * v), valued(n, v), calc=dict(), small=40,
              mistakes=f'{n}: counted the counters, not their value.', say=f'Each counter is worth {v}. Count in {v}s.',
              stuck=f'Touch each counter and say {v}, {2 * v}, {3 * v} ...', ell=f'Count in {v}s together.',
              steps=[S(f'Each counter is {v}.'), S(f'Count in {v}s.', ', '.join(str(v * i) for i in range(1, n + 1))), S(f'{n * v}.', n * v)])


# ---------------------------------------------------------------- number lines
def est(level, rng, title):
    s = level == 'Support'
    if '50' in title and not s:
        lo = 10 * rng.randint(2, 4)
    elif '50' in title:
        lo = 10 * rng.randint(2, 4)
    else:
        lo = 10 if not s else 0
    hi = lo + 10
    if s:                                                    # every mark drawn, the ends and halfway labeled: read it
        at = lo + rng.choice([1, 2, 3, 4, 6, 7, 8, 9])
        return mk('k_est', level, 'What number is the arrow on?', dig(at), nline(lo, hi, 1, {lo, lo + 5, hi}, arrow=at),
                  calc=dict(lo=lo, at=at), small=34, mistakes=f'{at - 1} or {at + 1}: miscounted the marks.',
                  say=f'Find {lo + 5}, halfway. Count the marks.', stuck='Count along the marks with a finger.',
                  ell=f'Say: "{at}."', steps=[S('Find halfway.', lo + 5), S('Count the marks to the arrow.', at)])
    at = lo + rng.choice([1, 2, 3, 7, 8, 9])
    far = lo + (rng.choice([7, 8, 9]) if at - lo <= 3 else rng.choice([1, 2, 3]))
    mid = lo + 5
    opts = sorted([at, far, mid], key=lambda _: rng.random())
    return mk('k_est', level, 'Which number is the arrow on?', circ([I.big(str(x)) for x in opts], opts.index(at)),
              nline(lo, hi, 5, {lo, mid, hi}, arrow=at), calc=dict(lo=lo, at=at, nums=opts), small=34,
              read=f'The line goes from {lo} to {hi}. Which number is the arrow on?',
              mistakes='Did not use halfway: is the arrow before or after the middle?', say=f'Halfway is {mid}. Is the arrow near {lo}, {mid} or {hi}?',
              stuck='Fold a paper strip in half to find halfway.', ell='Say "before halfway" or "after halfway".',
              steps=[S('Find halfway.', mid), S('Before or after halfway? Near which end?'), S(f'It is {at}.', at)])


def nl(level, rng, title):
    """number line to 20, 50 or 100: Core reads the arrow; Support finds the missing number (all the others labeled)."""
    s = level == 'Support'
    t = title.lower()
    if 'to 100' in t:
        if s:
            hide = 10 * rng.randint(1, 9)
            return mk('k_nl', level, 'What is the missing number?', dig(hide), nline(0, 100, 10, set(range(0, 101, 10)) - {hide}, hide=hide, fs=20),
                      calc=dict(hide=hide), small=26, mistakes='Counted in 1s. This line goes up in 10s.',
                      say='It goes up in 10s. Count in 10s.', stuck='Count in 10s along the line.', ell='Count in 10s together.',
                      steps=[S('It goes up in 10s.'), S(f'The missing number is {hide}.', hide)])
        lo = 10 * rng.randint(5, 9)
    elif 'to 50' in t:
        if s:
            lo = 10 * rng.randint(2, 4); hide = lo + rng.randint(1, 9)
            return mk('k_nl', level, 'What is the missing number?', dig(hide), nline(lo, lo + 10, 1, set(range(lo, lo + 11)) - {hide}, hide=hide, fs=18),
                      calc=dict(hide=hide), small=26, mistakes=f'{hide - 1} or {hide + 1}: wrote the number next to it.',
                      say='It goes up in 1s. What comes after the number before the box?', stuck='Count along the line with a finger.',
                      ell='Count along together.', steps=[S('It goes up in 1s.'), S(f'The missing number is {hide}.', hide)])
        lo = 10 * rng.randint(2, 4)
    else:                                                    # to 20
        if s:
            hide = rng.randint(1, 9)
            return mk('k_nl', level, 'What is the missing number?', dig(hide), nline(0, 10, 1, set(range(0, 11)) - {hide}, hide=hide),
                      calc=dict(hide=hide), small=34, mistakes=f'{hide - 1} or {hide + 1}: wrote the number next to it.',
                      say='Count along the line: 1 more each time.', stuck='Count along the line with a finger.',
                      ell='Count along together.', steps=[S('Count along the line.'), S(f'The missing number is {hide}.', hide)])
        lo = 10
    at = lo + rng.choice([1, 2, 3, 4, 6, 7, 8, 9])
    return mk('k_nl', level, 'What number is the arrow on?', dig(at), nline(lo, lo + 10, 1, {lo, lo + 5, lo + 10}, arrow=at),
              calc=dict(lo=lo, at=at), small=34, mistakes=f'{at - 1} or {at + 1}: miscounted the marks.',
              say=f'Read the first number, {lo}. Count on along the marks.', stuck='Count along the marks with a finger.',
              ell=f'Say: "{at}."', steps=[S(f'Start at {lo}.', lo), S('Count the marks to the arrow.', at)])


def jumps(level, rng):
    s = level == 'Support'
    if s:
        at = rng.choice([1, 2, 3, 4, 6, 7, 8, 9])
        return mk('k_jumps', level, 'What number is the arrow on?', dig(at), nline(0, 10, 1, {0, 5, 10}, arrow=at),
                  calc=dict(lo=0, at=at), small=34, mistakes=f'{at - 1} or {at + 1}: miscounted the marks.',
                  say='Each number sits on a mark. Count the marks from 0.', stuck='Count along with a finger.',
                  ell=f'Say: "{at}."', steps=[S('Start at 0.'), S('Count the marks to the arrow.', at)])
    start = rng.randint(1, 7)
    j = rng.randint(2, 3)
    back_ = rng.random() < .4 and start - j >= 0
    if back_:
        pass
    elif start + j > 10: back_ = True
    pic = KP.numline(0, 10, start=start, jumps=j, back=back_)
    return mk('k_jumps', level, f'Start at {start}. How many jumps?', dig(j), pic, calc=dict(start=start, back=back_), small=30,
              read=f'Start at {start}. Count the jumps.', mistakes=f'{j + 1}: counted the numbers, not the jumps.',
              say='Count the jumps, not the numbers.', stuck='Hop a finger along the line, 1 jump at a time.',
              ell='Say "1 jump, 2 jumps ...".', steps=[S(f'Start at {start}.', start), S('Count the jumps.', j)])


def nluse(level, rng):
    s = level == 'Support'
    if s:
        at = rng.randint(1, 9)
        if at == 5: at = 6
        pic = nline(0, 10, 1, {0, 5, 10}, arrow=at)
    else:
        at = rng.choice([x for x in range(1, 20) if x % 5])
        pic = nline(0, 20, 1, {0, 5, 10, 15, 20}, arrow=at, fs=22)
    if not s and rng.random() < .4:
        more = rng.random() < .5
        v = at + 1 if more else at - 1
        return mk('k_nluse', level, f'1 {"more" if more else "less"} than the arrow =', dig(v), pic,
                  calc=dict(lo=0, at=at, d=1 if more else -1), small=34,
                  read=f'Find the arrow. What is 1 {"more" if more else "less"}?', mistakes=f'{at}: did not jump.',
                  say='1 jump forward is 1 more. 1 jump back is 1 less.', stuck='Put a finger on the arrow. Jump 1.',
                  ell='Say the number at the arrow, then jump.', steps=[S('The arrow is on.', at), S('Jump 1.', v)])
    return mk('k_nluse', level, 'What number is the arrow on?', dig(at), pic, calc=dict(lo=0, at=at), small=34,
              mistakes=f'{at - 1} or {at + 1}: miscounted the marks.', say='Find the nearest number. Count on or back.',
              stuck='Count along the marks with a finger.', ell=f'Say: "{at}."', steps=[S('Find the nearest number.'), S('Count the marks.', at)])


MAKERS = {'k_more': lambda l, r, t: more_less(l, r, 1, 9, True, 'k_more'),
          'k_less': lambda l, r, t: more_less(l, r, 2, 10, False, 'k_less'),
          'k_ml20': lambda l, r, t: more_less(l, r, 2, 9 if l == 'Support' else 19, None, 'k_ml20'),
          'k_ml50': lambda l, r, t: more_less(l, r, 11 if l == 'Support' else 21, 49, None, 'k_ml50', trk=True),
          'k_tens': lambda l, r, t: tens(l, r), 'k_tens100': lambda l, r, t: tens100(l, r),
          'k_tensones': lambda l, r, t: tensones(l, r), 'k_part': lambda l, r, t: part(l, r),
          'k_sign10': lambda l, r, t: sign10(l, r), 'k_sign2d': lambda l, r, t: sign2d(l, r),
          'k_samet': lambda l, r, t: samet(l, r), 'k_cmp20': lambda l, r, t: cmp20(l, r),
          'k_match': lambda l, r, t: match(l, r), 'k_fms': lambda l, r, t: fms(l, r), 'k_lgt': lambda l, r, t: lgt(l, r),
          'k_order': lambda l, r, t: order(l, r), 'k_ordobj': lambda l, r, t: ordobj(l, r),
          'k_seq': seq, 'k_back': lambda l, r, t: back(l, r), 'k_skip': skip, 'k_count': lambda l, r, t: count(l, r),
          'k_countred': lambda l, r, t: countred(l, r), 'k_teen': lambda l, r, t: teen(l, r),
          'k_repr': lambda l, r, t: repr_(l, r), 'k_words': lambda l, r, t: words(l, r), 'k_u10': lambda l, r, t: u10(l, r),
          'k_teens': teens, 'k_u20': lambda l, r, t: u20(l, r), 'k_unit': lambda l, r, t: unit(l, r),
          'k_est': est, 'k_nl': nl, 'k_jumps': lambda l, r, t: jumps(l, r), 'k_nluse': lambda l, r, t: nluse(l, r)}


def make(skill, grade, level, rng, title=''):
    if skill in MAKERS: return MAKERS[skill](level, rng, title)
    it = base.make(skill, grade, level, rng, title)              # Sort objects: the base's odd one out
    svgs = [it.get('picture') or ''] + [str(o) for o in it['answer'].get('options', []) if '<svg' in str(o)]
    if any(svgs) and not it.get('min_h_mm'): it['min_h_mm'] = 20
    return it


# ---------------------------------------------------------------- solve: work it out again
def _sign(a, b): return '<' if a < b else '>' if a > b else '='


def _towers(pic):
    """cubes in each tower of a picture (measure_draw.tower: blue squares; one nested svg per tower)."""
    parts = re.split(r'<svg x="', pic)[1:] or [pic]
    return [len(re.findall(r'fill="#4fa3e0"', p)) for p in parts]


def _b10(pic):
    return base.count_picture(pic)


def solve(it):
    sk, c = it['skill'], it.get('calc') or {}
    if sk not in SKILLS: return base.solve(it)
    a, pic = it['answer'], it.get('picture') or ''
    opts = a.get('options') or []
    if sk in ('k_more', 'k_less', 'k_ml20', 'k_ml50'):
        n = c['n']
        if '<circle' in pic and reds(pic) != n: raise ValueError('the picture is not n')
        if 'font-size="30"' in pic and n not in track_nums(pic): raise ValueError('the track has no n')
        if sk == 'k_more' and not c['more'] or sk == 'k_less' and c['more']: raise ValueError('the wrong way for the lesson')
        return str(n + 1 if c['more'] else n - 1)
    if sk == 'k_tens': return str(reds(pic))
    if sk == 'k_tens100' and 'shown' not in c: return str(_b10(pic))
    if sk == 'k_tensones':
        v = reds(pic) if '<circle' in pic else _b10(pic)
        if v != 10 * c['t'] + c['o']: raise ValueError('picture')
        return str(v)
    if sk == 'k_part':
        v = reds(pic) if '<circle' in pic else _b10(pic)
        if v != c['n']: raise ValueError('picture')
        return str(v - c['shown'][0])
    if sk in ('k_sign10', 'k_sign2d', 'k_samet'):
        x, y = c['a'], c['b']
        if pic and sk == 'k_sign10': x, y = _towers(pic)
        elif pic: x, y = [base.count_picture(p) for p in re.findall(r'<svg x=.*?</svg>', pic, flags=re.S)]
        if sk == 'k_samet' and x // 10 != y // 10: raise ValueError('not the same tens')
        if sk == 'k_sign2d' and x // 10 == y // 10: raise ValueError('the same tens')
        return _sign(x, y)
    if sk == 'k_lgt':
        x, y = c['a'], c['b']
        if pic: x, y = _towers(pic)
        if c.get('words'): return opts.index({'<': 'less than', '>': 'greater than', '=': 'equal to'}[_sign(x, y)])
        return _sign(x, y)
    if sk in ('k_cmp20', 'k_order'):
        vals = [int(re.search(r'>(\d+)</span>', str(o)).group(1)) for o in opts]
        if sorted(vals) != sorted(c['nums']): raise ValueError('options')
        for o, v in zip(opts, vals):
            if '<svg' in str(o) and reds(str(o)) != v: raise ValueError('frames')
        best = max(vals) if c['want'] == 'greater' or c['want'] == 'greatest' else min(vals)
        return vals.index(best)
    if sk == 'k_ordobj':
        t = [len(re.findall(r'fill="#4fa3e0"', o)) for o in opts]
        return t.index(max(t) if c['want'] == 'greatest' else min(t))
    if sk == 'k_match':
        ra, rb = KP.row_counts(pic)
        return opts.index('yes' if rb >= ra else 'no')
    if sk == 'k_fms':
        ra, rb = KP.row_counts(pic)
        return opts.index('more' if ra > rb else 'fewer' if ra < rb else 'same')
    if 'shown' in c:
        x, y, z = c['shown']
        if track_nums(pic) != [x, y, z]: raise ValueError('track')
        return str(z + (y - x))
    if sk == 'k_skip':
        return str(reds(pic))
    if sk in ('k_count', 'k_countred'):
        return str(KP.count(pic, c.get('kind') or ('red' if sk == 'k_countred' else None)))
    if sk in ('k_teen', 'k_repr', 'k_u20') and pic: return str(reds(pic))
    if sk == 'k_u20':
        if c['q'] == 'tens': return str(20 // 10)
        return str(c['a'] + c['b'])
    if sk == 'k_teens':
        if pic: return str(reds(pic))
        return str(c['n'] - 10) if c['q'] == 'ones' else str(10 + (c['n'] - 10))
    if sk == 'k_u10':
        n = reds(pic)
        if c['q'] == 'full': return opts.index('yes' if n == 10 else 'no')
        return str(10 - n)
    if sk == 'k_words':
        n = reds(pic) if pic else c['n']
        if c['how'] == 'num':
            vals = [int(re.search(r'>(\d+)</span>', str(o)).group(1)) for o in opts]
            return vals.index(n)
        return [re.sub(r'<[^>]+>', '', str(o)) for o in opts].index(ONES[n])
    if sk == 'k_unit':
        return str(sum(int(v) for v in re.findall(r'data-val="(\d+)"', pic)))
    if sk in ('k_est', 'k_nl', 'k_jumps', 'k_nluse'):
        if sk == 'k_jumps' and 'start' in c: js = KP.jumps_of(pic); assert js[0][0] == c['start']; return str(len(js))
        if 'hide' in c:
            _, marks = read_line(pic)
            vs = [v for _, v in marks]
            i = [m.group(1) for m in re.finditer(r'data-hide="(-?\d+)"', pic)]
            if len(i) != 1: raise ValueError('one missing number')
            k = vs.index(int(i[0]))
            step = vs[1] - vs[0]
            return str(vs[k - 1] + step if k else vs[k + 1] - step)
        at, _ = read_line(pic)
        v = round(at)
        if abs(at - v) > .05: raise ValueError('arrow off a whole number')
        v += c.get('d', 0)
        if sk == 'k_est' and opts:
            vals = [int(re.sub(r'<[^>]+>', '', str(o))) for o in opts]
            return min(range(len(vals)), key=lambda i: abs(vals[i] - v))
        return str(v)
    raise KeyError(sk)
