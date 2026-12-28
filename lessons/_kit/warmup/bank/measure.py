"""Measurement bank (length, mass, capacity, money, time) behind the bank contract (bank/__init__.py).

Question types are adapted (never copied) from White Rose Flashback 4 and Corbett 5-a-day styles and from our own G2
lessons (lessons/_kit/defs/g2_*.py): "Find the length of the crayon", "Read the volume", "How much change?", "Write the
time on the digital clock", amounts written "QR 3 and 20 dh" (100 dh = QR 1), mL and L, a.m. and p.m.
Every drawing is our own (bank/measure_draw.py); clocks are ONLY lessons/_kit/clock.py clock_svg.
solve() works each answer out again: from the picture where it can (clock hands, ruler and object, scale pointer, water
level, coin labels, grid outline, number-line jumps), else from the numbers in item['calc'].
"""
import math
import re

from .. import items as I
from . import measure_draw as D

NAMES = ['Mariam', 'Ahmed', 'Fatima', 'Khalid', 'Noor', 'Hamad', 'Aisha', 'Omar', 'Salma', 'Yousef']

SKILLS = {
    'ruler_cm': 'how long is the object? (a cm ruler from 0)', 'ruler_cm_mm': 'length in cm and mm on a ruler',
    'ruler_mm': 'length in mm on a ruler', 'ruler_in': 'length in inches on a ruler',
    'nearest': 'length to the nearest cm', 'tape_m_cm': 'read a long length in cm (meter tape)',
    'cmp_len': 'circle the longer / shorter (pictures or mixed units)', 'choose_unit': 'mm, cm or m: best unit, longest length',
    'units_us': 'inches, feet, yards: facts and best unit', 'conv_m_cm': 'm and cm', 'conv_cm_mm': 'cm and mm',
    'conv_mass': 'kg and g', 'conv_cap': 'L and mL', 'conv_money': 'riyals and dirhams',
    'add_len': 'add lengths', 'sub_len': 'subtract lengths', 'longer_by': 'how much longer (comparison bar model)',
    'shorter_by': 'how much shorter (comparison bar model)', 'nl_jumps': 'jumps of tens and ones on a number line',
    'mult_len': 'equal lengths: 2, 4 and 8 times-tables', 'perim_grid': 'perimeter on a cm grid',
    'perim_measure': 'perimeter: add the labeled sides', 'perim_calc': 'perimeter of a rectangle from 2 sides',
    'table': 'read a table of lengths', 'scale': 'read a scale (what is 1 interval worth?)',
    'scale_g': 'read a weighing scale in g', 'scale_kg': 'read a weighing scale in kg and g',
    'cmp_mass': 'heavier / lighter', 'addsub_mass': 'add and subtract mass', 'jug_ml': 'read a pitcher in mL',
    'jug_l': 'read a pitcher in L and mL', 'cmp_cap': 'more / less (pitchers or mixed units)', 'addsub_cap': 'add and subtract volume',
    'count_money': 'how much money? (notes and coins)', 'add_money': 'add money', 'sub_money': 'subtract money',
    'change': 'find change', 'time': 'read an analog clock (5 minutes, the minute)', 'digital': 'circle the clock that shows a digital time',
    'ampm': 'a.m. and p.m.', 'duration': 'end time after a duration', 'start_end': 'minutes from start to end',
    'time_problem': 'time problems (end, start, how long)', 'time_unit': 'seconds, minutes, hours: best unit, longer time',
    'ymd': 'days, weeks, months, years', 'days_hours': 'days and hours', 'min_sec': 'minutes and seconds',
    # long-term review (earlier grades)
    'rv_longer': 'PK: longer or shorter (lined up)', 'rv_taller': 'PK: taller or shorter tower', 'rv_cubes': 'K: how many cubes long?',
    'rv_heavier': 'PK: heavier on a balance', 'rv_balance': 'K: how many cubes balance it?', 'rv_kg': 'G1: read a scale in kg',
    'rv_full': 'PK: full, half full, empty', 'rv_holds': 'K: which holds more?', 'rv_litres': 'G1: read a pitcher in L',
    'rv_oclock': "K: o'clock and half past", 'rv_time': 'G1: half past, quarter past and to', 'rv_coins': 'G1: count coins',
}

RULES = [('add and subtract capacity', 'addsub_cap'), ('add and subtract mass', 'addsub_mass'), ('number line', 'nl_jumps'),
         ('add lengths', 'add_len'), ('add money', 'add_money'), ('calculate perimeter', 'perim_calc'),
         ('compare capacity', 'cmp_cap'), ('compare lengths', 'cmp_len'), ('compare mass', 'cmp_mass'),
         ('inches, feet, yards', 'units_us'), ('convert riyals', 'conv_money'), ('days and hours', 'days_hours'),
         ('equivalent capacities', 'conv_cap'), ('centimetres and millimetres)', 'conv_cm_mm'),
         ('metres and centimetres)', 'conv_m_cm'), ('equivalent masses', 'conv_mass'), ('find change', 'change'),
         ('use durations', 'duration'), ('start and end times', 'start_end'), ('inches and feet', 'ruler_in'),
         ('litres and millilitres', 'jug_l'), ('volume in millilitres', 'jug_ml'), ('in centimeters and millimeters', 'ruler_cm_mm'),
         ('in meters and centimeters', 'tape_m_cm'), ('measure in millimeters', 'ruler_mm'), ('nearest whole unit', 'nearest'),
         ('mass in grams', 'scale_g'), ('kilograms and grams', 'scale_kg'), ('measure perimeter', 'perim_measure'),
         ('meters, centimeters and millimeters', 'choose_unit'), ('minutes and seconds', 'min_sec'),
         ('digital clock', 'digital'), ('in a table', 'table'), ('riyals and dirhams', 'count_money'),
         ("longer by", 'longer_by'), ("shorter by", 'shorter_by'), ('problems with time', 'time_problem'),
         ('subtract lengths', 'sub_len'), ('subtract money', 'sub_money'), ('time to 5 minutes', 'time'),
         ('time to the minute', 'time'), ('times-table', 'mult_len'), ('units of time', 'time_unit'),
         ('am and pm', 'ampm'), ('use scales', 'scale'), ('what is perimeter', 'perim_grid'), ('years, months', 'ymd'),
         # earlier grades (used when one of their lessons is the "recent" or "earlier" card)
         ('coin', 'rv_coins'), ('money', 'rv_coins'), ('notes', 'rv_coins'), ('riyal', 'rv_coins'), ('change', 'rv_coins'),
         ("o'clock", 'rv_oclock'), ('half hour', 'rv_oclock'), ('to the hour', 'rv_oclock'), ('half past', 'rv_time'),
         ('past the hour', 'rv_time'), ('5 minutes', 'rv_time'), ('time', 'rv_oclock'), ('hour', 'days_hours'),
         ('day', 'ymd'), ('month', 'ymd'), ('before and after', 'rv_oclock'), ('sequence', 'rv_oclock'),
         ('capacity', 'rv_holds'), ('volume', 'rv_holds'), ('full', 'rv_full'), ('litre', 'rv_litres'), ('millilitre', 'rv_litres'),
         ('balance', 'rv_balance'), ('heavier', 'rv_heavier'), ('mass', 'rv_heavier'), ('gram', 'rv_kg'), ('kilogram', 'rv_kg'),
         ('height', 'rv_taller'), ('size', 'rv_longer'), ('cubes', 'rv_cubes'), ('using objects', 'rv_cubes'),
         ('centimetre', 'ruler_cm'), ('meters', 'ruler_cm'), ('length', 'rv_longer'), ('temperature', 'scale'),
         ('pictogram', 'mult_len'), ('table', 'mult_len'), ('categories', 'rv_coins')]

REVIEW = {'length': 'PK', 'mass': 'PK', 'capacity': 'PK', 'time': 'K', 'money': 'G1'}
DOMAIN_NAME = {'length': 'Length', 'mass': 'Mass', 'capacity': 'Capacity', 'time': 'Time', 'money': 'Money'}
G = I.G_ORDER


def skill_of(title, grade):
    t = title.lower()
    for k, v in RULES:
        if k in t: return v
    return 'ruler_cm'


# ---------------------------------------------------------------- item helpers
def dig(v, unit=None, prefix=None):
    a = {'type': 'digits', 'value': f'{v:,}' if isinstance(v, int) else str(v)}
    if unit: a['unit'] = unit
    if prefix: a['prefix'] = prefix
    return a


def mk(skill, g, lv, prompt, answer, pic='', calc=None, mistakes='', say='', stuck='', ell='', tier2='', steps=(),
       read=None, min_h=None, focus=None):
    it = I.item(skill, g, lv, prompt, answer, pic, focus=bool(pic) if focus is None else focus, read=read,
                mistakes=mistakes, say=say, stuck=stuck, calc=calc or {})
    it['teacher'].update(ell=ell, tier2=tier2)
    it['steps'] = [{'text': t, 'change': c} for t, c in steps]
    if pic or answer['type'] == 'circle' and any(str(o).startswith('<svg') for o in answer.get('options', [])):
        it['min_h_mm'] = min_h or 25
    return it


def shuffle_opts(rng, opts, right_text):
    o = list(opts); rng.shuffle(o)
    return o, o.index(right_text)


def circle(opts, right, stack=False):
    """circle in place; words that would not fit side by side on a homework card become an A, B, C list."""
    if not any(str(o).startswith('<svg') for o in opts) and sum(len(plain(o)) for o in opts) > 12:
        return {'type': 'choice', 'options': [plain(o) for o in opts], 'right': right}
    a = {'type': 'circle', 'options': opts, 'right': right}
    if stack: a['stack'] = True
    return a


def big(t): return I.big(t, 30)


def plain(h): return re.sub(r'<[^>]+>', '', str(h)).strip()


def money_txt(dh):
    q, r = divmod(dh, 100)
    if q and r: return f'QR {q} and {r} dh'
    return f'QR {q}' if q else f'{r} dh'


def tstr(h, m): return f'{h}:{m:02d}'


def add_min(h, m, d):
    t = (h % 12) * 60 + m + d
    hh, mm = divmod(t % 720, 60)
    return (hh or 12), mm


def sup(lv): return lv == 'Support'


def key_clock(g, lv):
    return sup(lv) and G.index(g) <= G.index('G2')      # the key only on PK4 to G2 Support papers (handoff rules)


# ---------------------------------------------------------------- LENGTH
KINDS = ['pencil', 'crayon', 'ribbon', 'straw', 'marker', 'key']


def ruler_cm(g, lv, rng, title='', n_max=None):
    s = sup(lv) or G.index(g) <= G.index('G1')
    kind = rng.choice(KINDS)
    L = rng.randint(3, 7) if s else rng.randint(4, 9)
    n = 8 if s else 10
    pic = D.ruler_pic(n, L, kind, guides=sup(lv))
    return mk('ruler_cm', g, lv, f'How long is the {kind}?', dig(L, 'cm'), pic, calc=dict(mult=1),
              mistakes=f'{L + 1}: counted the marks, not the spaces. {L - 1}: started at 1, not 0.',
              say=f'The {kind} starts at 0. Where does it end?', stuck='Put a finger on 0 and count the spaces (the cm) to the end.',
              ell=f'Point to 0, then to the end. Say: "It is {L} cm long."', tier2=f'Lay cubes along a real {kind}, then put it on a ruler.',
              steps=[(f'The {kind} starts at 0.', '0'), ('Read the number at the end.', str(L)), (f'The {kind} is {L} cm long.', f'{L} cm')], min_h=22)


def ruler_cm_mm(g, lv, rng, title=''):
    kind = rng.choice(KINDS)
    if sup(lv):
        L = rng.randint(3, 8)
        pic = D.ruler_pic(10, L, kind, minor=10, guides=True)
        return mk('ruler_cm_mm', g, lv, f'How long is the {kind}?', dig(L, 'cm'), pic, calc=dict(mult=1, form='cm'),
                  mistakes=f'{L * 10}: counted the small mm marks. {L + 1}: counted the big marks.',
                  say='Read the big number at the end. The small marks are mm.', stuck='Find 0. Follow the end of the object down to the ruler.',
                  ell=f'Say: "It is {L} centimeters."', tier2='Use a big classroom ruler; put the object on it at 0.',
                  steps=[(f'The {kind} starts at 0.', '0'), ('The end is on a big mark.', str(L)), (f'It is {L} cm long.', f'{L} cm')], min_h=22)
    cm, mm = rng.randint(3, 8), rng.choice([2, 3, 4, 6, 7, 8])
    pic = D.ruler_pic(10, cm + mm / 10, kind, minor=10)
    right = f'{cm} cm and {mm} mm'
    opts, r = shuffle_opts(rng, [right, f'{cm + 1} cm and {mm} mm', f'{cm} cm and {10 - mm} mm'], right)
    return mk('ruler_cm_mm', g, lv, f'How long is the {kind}?', {'type': 'choice', 'options': opts, 'right': r}, pic,
              calc=dict(mult=1, form='cm mm'),
              mistakes=f'{cm + 1} cm and {mm} mm: read the next cm. {cm} cm and {10 - mm} mm: counted the mm back from {cm + 1}.',
              say=f'How many whole cm? Then count the mm after {cm}.', stuck='Count whole cm first, then the small marks after the last cm.',
              ell=f'Say: "{cm} centimeters and {mm} millimeters."', tier2='Use a ruler with the mm marks enlarged; count the mm with a pencil tip.',
              steps=[('Find the last whole cm before the end.', f'{cm} cm'), (f'Count the small marks after {cm}.', f'{mm} mm'),
                     ('Put them together.', right)], min_h=22)


def ruler_mm(g, lv, rng, title=''):
    kind = rng.choice(KINDS)
    if sup(lv):
        L = rng.randint(3, 8) * 10
        pic = D.ruler_pic(10, L / 10, kind, minor=10, guides=True, mult=10, unit_txt='mm')
        return mk('ruler_mm', g, lv, f'How long is the {kind} in mm?', dig(L, 'mm'), pic, calc=dict(mult=10),
                  mistakes=f'{L // 10}: read the mark, not the mm. {L + 10}: counted the marks.',
                  say='This ruler counts in mm: 10, 20, 30.', stuck='Count in 10s along the big marks from 0.',
                  ell=f'Say: "It is {L} millimeters."', tier2='Count the 10s together, pointing to each big mark.',
                  steps=[(f'The {kind} starts at 0.', '0'), ('The ruler counts in 10s of mm.', '10, 20, 30 …'), (f'It ends at {L}.', f'{L} mm')], min_h=22)
    L = rng.randint(25, 95)
    if L % 10 == 0: L += 3
    pic = D.ruler_pic(10, L / 10, kind, minor=10)
    return mk('ruler_mm', g, lv, f'How long is the {kind} in mm?', dig(L, 'mm'), pic, calc=dict(mult=10),
              mistakes=f'{L // 10}: wrote the cm. {L // 10 * 10 + 10 - L % 10}: counted the mm back from the next cm.',
              say='1 cm is 10 mm. Count the whole cm in 10s, then the small marks.', stuck=f'Count 10, 20, … to {L // 10 * 10}, then count on the mm.',
              ell=f'Say: "{L // 10} cm is {L // 10 * 10} mm. Then {L % 10} more."', tier2='Use a 10 cm strip with mm marks drawn big.',
              steps=[('Count the whole cm in 10s.', f'{L // 10} cm = {L // 10 * 10} mm'), ('Count the small marks after it.', f'{L % 10} mm'),
                     ('Add them.', f'{L // 10 * 10} + {L % 10} = {L} mm')], min_h=22)


def ruler_in(g, lv, rng, title=''):
    kind = rng.choice(['key', 'spoon', 'crayon', 'pencil', 'marker'])
    L = rng.randint(2, 5) if sup(lv) else rng.randint(4, 9)
    n = 6 if sup(lv) else 10
    pic = D.ruler_pic(n, L, kind, guides=sup(lv), unit_txt='in')
    return mk('ruler_in', g, lv, f'How long is the {kind} in inches?', dig(L, 'inches'), pic, calc=dict(mult=1),
              mistakes=f'{L + 1}: counted the marks, not the spaces.', say='Start at 0. Count the inches to the end.',
              stuck='Point to 0 and count each inch space.', ell=f'Say: "It is {L} inches long."', tier2='Use an inch ruler and real objects.',
              steps=[(f'The {kind} starts at 0.', '0'), ('Read the number at the end.', str(L)), (f'It is {L} inches long.', f'{L} inches')], min_h=22)


def nearest(g, lv, rng, title=''):
    kind = rng.choice(KINDS)
    w = rng.randint(3, 7) if sup(lv) else rng.randint(4, 8)
    fr = rng.choice([.1, .2, .8, .9] if sup(lv) else [.2, .3, .7, .8])
    L = round(w + fr, 1)
    n = 10
    pic = D.ruler_pic(n, L, kind, minor=2)
    r = round(L + 1e-9) if fr != .5 else w + 1
    other = w if r == w + 1 else w + 1
    return mk('nearest', g, lv, 'Length to the nearest cm?', dig(int(r), 'cm'), pic, calc=dict(mult=1), read=f'How long is the {kind}, to the nearest centimeter?',
              mistakes=f'{other}: chose the farther whole cm.', say='Which whole cm is the end closest to?',
              stuck='Look at the half-cm mark: is the end before it or after it?', ell=f'Say: "It is about {r} cm."',
              tier2='Show the two whole cm on each side; ask "nearer this one or that one?"',
              steps=[(f'The end is between {w} and {w + 1}.', f'{w} … {w + 1}'), ('Check the half mark.', f'{"before" if fr < .5 else "after"} {w}.5'),
                     (f'It is nearest {r} cm.', f'{r} cm')], min_h=22)


def tape_m_cm(g, lv, rng, title=''):
    if sup(lv):
        L = rng.randint(3, 9) * 10
        pic = D.ruler_pic(10, L / 10, 'rope', mult=10, unit_txt='cm', guides=True)
    else:
        L = rng.choice([x for x in range(11, 20) if x != 15]) * 10
        pic = D.ruler_pic(20, L / 10, 'rope', W=400, mult=10, unit_txt='cm', label_every=5, minor=1)
    m_, c_ = divmod(L, 100)
    return mk('tape_m_cm', g, lv, 'How long is the rope in cm?', dig(L, 'cm'), pic, calc=dict(mult=1),
              mistakes=f'{L // 10}: counted the marks as 1 cm each; each mark is 10 cm.',
              say='Each small space is 10 cm. 100 cm is 1 meter.', stuck='Count in 10s along the tape, touching each mark.',
              ell=f'Say: "The rope is {L} centimeters."' + (f' "That is 1 meter and {c_} centimeters."' if m_ else ''),
              tier2='Measure a real rope with a meter stick; count in 10s.',
              steps=[('Each space on the tape is 10 cm.', '10 cm'), ('Count in 10s to the end of the rope.', f'10, 20 … {L}'),
                     (f'The rope is {L} cm' + (f' (1 m and {c_} cm).' if m_ else '.'), f'{L} cm')], min_h=22)


def _len_cm(t):
    v, u = re.match(r'([\d,]+) (\w+)', plain(t)).groups()
    return int(v.replace(',', '')) * {'mm': 1, 'cm': 10, 'm': 1000}[u]


def cmp_len(g, lv, rng, title=''):
    want = rng.choice(['longer', 'shorter'])
    if sup(lv):
        kind = rng.choice(['ribbon', 'pencil', 'straw'])
        a, b = rng.sample(range(4, 13), 2)
        while abs(a - b) < 2: a, b = rng.sample(range(4, 13), 2)
        opts = [D.strip_opt(a, 14, 0, kind, W=360), D.strip_opt(b, 14, 0, kind, W=360)]
        r = [a, b].index(max(a, b) if want == 'longer' else min(a, b))
        return mk('cmp_len', g, lv, f'Circle the {want} {kind}.', circle(opts, r, stack=True), calc=dict(want=want, pic=True),
                  mistakes='Picked the top one, or the thicker one.', say='They start at the same line. Look at the ends.',
                  stuck='Line up two real strips at one end and compare.', ell=f'Point and say: "This one is {want}."',
                  tier2='Compare two real ribbons laid side by side.',
                  steps=[('Both start at the dashed line.', ''), ('Look at where each one ends.', ''), (f'Circle the {want} one.', '')], min_h=30)
    if rng.random() < .5:
        kind = 'ribbon'
        lo = rng.randint(5, 7); sh = lo - rng.randint(1, 2)
        s0 = lo - sh + rng.randint(1, 3)
        pairs = [(lo, 0), (sh, s0)]
        rng.shuffle(pairs)
        opts = [D.ruler_pic(10, L_, kind, start=st) for L_, st in pairs]
        lens = [L_ for L_, st in pairs]
        r = lens.index(max(lens) if want == 'longer' else min(lens))
        return mk('cmp_len', g, lv, f'Circle the {want} ribbon.', circle(opts, r, stack=True), calc=dict(want=want, pic=True),
                  mistakes='Picked the ribbon that ends further right; it starts later.',
                  say='The ribbons do not start at 0. Find where each starts and ends.',
                  stuck='Count the cm under each ribbon, from its start to its end.', ell=f'Say: "This ribbon is {want}."',
                  tier2='Slide one real ribbon so both start at one line.',
                  steps=[('Read where each ribbon starts and ends.', ''), ('Count the cm under each one.', f'{lo} cm and {sh} cm'),
                         (f'Circle the {want} one.', f'{max(lo, sh) if want == "longer" else min(lo, sh)} cm')], min_h=40)
    kind = rng.choice(['m-cm', 'cm-mm'])
    if kind == 'm-cm':
        a = rng.randint(1, 3); b = a * 100 + rng.choice([-1, 1]) * rng.randint(1, 8) * 10
        if b >= 1000 or b <= 0: b = a * 100 + 40
        texts = [f'{a} m', f'{b} cm']
    else:
        a = rng.randint(3, 9); b = a * 10 + rng.choice([-1, 1]) * rng.randint(1, 6)
        texts = [f'{a} cm', f'{b} mm']
    rng.shuffle(texts)
    vals = [_len_cm(t) for t in texts]
    r = vals.index(max(vals) if want == 'longer' else min(vals))
    small, bigu = ('cm', 'm') if kind == 'm-cm' else ('mm', 'cm')
    k = 100 if kind == 'm-cm' else 10
    return mk('cmp_len', g, lv, f'Circle the {want} length.', circle([big(t) for t in texts], r), calc=dict(want=want, texts=texts),
              mistakes=f'Compared the numbers only: the bigger number is not always longer (1 {bigu} = {k} {small}).',
              say=f'Change both to {small} first: 1 {bigu} = {k} {small}.', stuck=f'Use a meter stick or ruler: show 1 {bigu} next to {k} {small}.',
              ell=f'Say: "1 {bigu} is {k} {small}."', tier2=f'Write both lengths in {small} on a whiteboard, then compare.',
              steps=[(f'1 {bigu} = {k} {small}.', f'{k} {small}'), (f'Write both in {small}.', ' and '.join(f'{v // (10 if small == "cm" else 1)} {small}' for v in vals)),
                     (f'Circle the {want} one.', plain(texts[r]))])


SIZE_MM = {'ant': 4, 'ladybug': 8, 'grain of rice': 6, 'button': 12, 'pencil': 170, 'book': 280, 'shoe': 220, 'spoon': 150,
           'classroom': 9000, 'football field': 100000, 'swimming pool': 25000, 'bus': 12000}


def choose_unit(g, lv, rng, title=''):
    if sup(lv) or rng.random() < .5:
        unit = rng.choice(['mm', 'cm', 'm'])
        thing = rng.choice({'mm': ['ant', 'ladybug', 'grain of rice'], 'cm': ['pencil', 'book', 'shoe', 'spoon'],
                            'm': ['classroom', 'football field', 'swimming pool', 'bus']}[unit])
        opts = ['mm', 'cm', 'm']
        return mk('choose_unit', g, lv, f'Circle the best unit to measure a {thing}.', circle([big(o) for o in opts], opts.index(unit)),
                  calc=dict(thing=thing), mistakes='mm for a long thing, or m for a tiny thing.',
                  say='mm for tiny things, cm for things in your hand, m for big things.', stuck='Show 1 mm, 1 cm and 1 m with real objects.',
                  ell='Show the size with your hands: tiny, small, big.', tier2='Sort picture cards into mm, cm and m.',
                  steps=[(f'Think how big a {thing} is.', ''), ('mm: tiny. cm: hand size. m: very big.', ''), (f'Circle {unit}.', unit)])
    want = rng.choice(['longest', 'shortest'])
    n = rng.randint(2, 9)
    texts = [f'{n * 10} mm', f'{n} m', f'{n * 10} cm']
    rng.shuffle(texts)
    vals = [_len_cm(t) for t in texts]
    r = vals.index(max(vals) if want == 'longest' else min(vals))
    return mk('choose_unit', g, lv, f'Circle the {want} length.', circle([big(t) for t in texts], r), calc=dict(want=want, texts=texts),
              mistakes='Looked at the numbers, not the units.', say='m is the biggest unit, then cm, then mm.',
              stuck='Show 1 mm, 1 cm and 1 m. Which is longest?', ell='Say the units: millimeter, centimeter, meter.',
              tier2='Order three real strips: 1 cm, 10 cm and 1 m.',
              steps=[('Look at the units.', 'mm, cm, m'), ('1 m = 100 cm = 1,000 mm.', ''), (f'Circle the {want}.', plain(texts[r]))])


def units_us(g, lv, rng, title=''):
    if sup(lv):
        unit, thing = rng.choice([('inches', 'pencil'), ('inches', 'crayon'), ('feet', 'door'), ('yards', 'football field'), ('feet', 'table')])
        opts = ['inches', 'feet', 'yards']
        return mk('units_us', g, lv, f'Circle the best unit to measure a {thing}.', circle([big(o) for o in opts], opts.index(unit)),
                  calc=dict(thing=thing), mistakes='Yards for a small thing or inches for a big thing.',
                  say='Inches for small things, feet for bigger things, yards for very big things.',
                  stuck='Show 1 inch, 1 foot (a ruler) and 1 yard (a yard stick).', ell='Show the size with your hands.',
                  tier2='Sort objects into inch, foot and yard piles.',
                  steps=[(f'How big is a {thing}?', ''), ('Choose the unit that fits.', ''), (f'Circle {unit}.', unit)])
    k, (a, b, f) = rng.randint(1, 3), rng.choice([('foot', 'inches', 12), ('yard', 'feet', 3)])
    if k == 1:
        p, ans = f'1 {a} = ? {b}', f
    else:
        p, ans = f'{k} {"feet" if a == "foot" else "yards"} = ? {b}', k * f
    return mk('units_us', g, lv, p, dig(ans, b), calc=dict(k=k, a=a), read=p.replace('?', 'how many').replace('=', 'equals'),
              mistakes=f'{k * 10}: thought 1 {a} is 10 {b}.', say=f'1 {a} is {f} {b}.', stuck=f'Lay {k} rulers end to end and count the {b}.',
              ell=f'Say: "1 {a} equals {f} {b}."', tier2='Use rulers and a yard stick to show it.',
              steps=[(f'1 {a} = {f} {b}.', str(f)), (f'{k} groups of {f}.', f'{k} × {f} = {ans}'), (f'{p.split("=")[0].strip()} = {ans} {b}.', f'{ans} {b}')], focus=False)


def _conv(skill, g, lv, rng, big_u, small_u, k_, pic_fn, money=False):
    """big = k_ small (1 m = 100 cm, 1 kg = 1,000 g ...). Support: k big = ? small with a picture; Core: mixed."""
    def q(x): return f'QR {x}' if money else f'{x:,} {big_u}'
    def s(x): return f'{x:,} {small_u}'
    if sup(lv):
        k = rng.randint(2, 3)
        p = f'{q(k)} = ? {small_u}'
        return mk(skill, g, lv, p, dig(k * k_, small_u), pic_fn(k), calc=dict(k=k, kind='big', u=[big_u, small_u]),
                  read=p.replace('?', 'how many').replace('=', 'equals'),
                  mistakes=f'{k}: did not change the unit. {k * 10}: used 10 {small_u}, not {k_:,}.',
                  say=f'1 {big_u} is {k_:,} {small_u}. Count in {k_:,}s.', stuck=f'Count the bars: {k_:,}, {2 * k_:,} …',
                  ell=f'Say: "1 {big_u} equals {k_:,} {small_u}."', tier2=f'Show 1 {big_u} with real objects; count {k_:,}s.',
                  steps=[(f'1 {big_u} = {k_:,} {small_u}.', s(k_)), (f'Count {k} groups of {k_:,}.', ', '.join(f'{k_ * i:,}' for i in range(1, k + 1))),
                         (f'{q(k)} = {k * k_:,} {small_u}.', s(k * k_))], min_h=22)
    form = rng.choice(['mixed', 'back'])
    k = rng.randint(1, 4)
    step = {10: 1, 100: 5, 1000: 50}[k_]
    r = rng.randint(1, k_ // step - 1) * step
    if form == 'mixed':
        p = f'{q(k)} and {s(r)} = ? {small_u}'
        ans = k * k_ + r
        return mk(skill, g, lv, p, dig(ans, small_u), calc=dict(k=k, r=r, kind='mixed', u=[big_u, small_u]),
                  read=p.replace('?', 'how many').replace('=', 'equals'),
                  mistakes=f'{k + r}: added without changing the {big_u}. {k}{r}: wrote the digits side by side.',
                  say=f'Change the {big_u} to {small_u} first, then add.', stuck=f'1 {big_u} = {k_:,} {small_u}. Draw a bar for each {big_u}.',
                  ell=f'Say: "{k} {big_u} is {k * k_:,} {small_u}."', tier2='Use a part-whole model: the two parts, then the whole.',
                  steps=[(f'Change {q(k)} to {small_u}.', s(k * k_)), (f'Add {s(r)}.', f'{k * k_:,} + {r:,} = {ans:,}'), ('Write the total.', s(ans))], focus=False)
    tot = k * k_ + r
    p = f'{s(tot)} = {q(k)} and ? {small_u}'
    return mk(skill, g, lv, p, dig(r, small_u), calc=dict(tot=tot, kind='back', u=[big_u, small_u]),
              read=p.replace('?', 'how many').replace('=', 'equals'),
              mistakes=f'{tot:,}: did not take away the {big_u}. ', say=f'{q(k)} is {k * k_:,} {small_u}. What is left?',
              stuck=f'Take {k * k_:,} away from {tot:,}.', ell=f'Say: "{q(k)} is {k * k_:,} {small_u}."', tier2='Use a bar model: the whole and one part.',
              steps=[(f'{q(k)} = {s(k * k_)}.', s(k * k_)), ('Take it away from the whole.', f'{tot:,} − {k * k_:,} = {r:,}'), ('Write what is left.', s(r))], focus=False)


def conv_m_cm(g, lv, rng, title=''): return _conv('conv_m_cm', g, lv, rng, 'm', 'cm', 100, lambda k: D.unit_bars(k, '1 m', '100 cm'))
def conv_cm_mm(g, lv, rng, title=''): return _conv('conv_cm_mm', g, lv, rng, 'cm', 'mm', 10, lambda k: D.mm_zoom(k))
def conv_mass(g, lv, rng, title=''): return _conv('conv_mass', g, lv, rng, 'kg', 'g', 1000, lambda k: D.unit_bars(k, '1 kg', '1,000 g'))
def conv_cap(g, lv, rng, title=''): return _conv('conv_cap', g, lv, rng, 'L', 'mL', 1000, lambda k: D.unit_bars(k, '1 L', '1,000 mL'))
def conv_money(g, lv, rng, title=''): return _conv('conv_money', g, lv, rng, 'QR', 'dh', 100, lambda k: D.unit_bars(k, 'QR 1', '100 dh'), money=True)


def _word_ops(skill, g, lv, rng, unit, nouns, op, lo, hi, step=1):
    """add or subtract lengths, masses or volumes. Support: a bar model that shows the numbers; Core: one sentence."""
    if sup(lv):
        a = rng.randint(lo // step, hi // step // 2) * step
        b = rng.randint(lo // step, hi // step // 2) * step
        if step == 1:
            a, b = rng.randint(2, 4) * 10 + rng.randint(1, 4), rng.randint(1, 3) * 10 + rng.randint(1, 4)
    else:
        if step == 1:
            a, b = rng.randint(25, 58), rng.randint(17, 39)
            if a % 10 + b % 10 < 10: b += 10 - (a % 10 + b % 10) if b % 10 + 10 - (a % 10 + b % 10) < 10 else 0
        else:
            a = rng.randint(hi // step // 3, hi // step // 2) * step + rng.choice([0, step // 2 if step >= 10 else 0])
            b = rng.randint(lo // step + 1, hi // step // 3) * step + rng.choice([0, step // 2 if step >= 10 else 0])
    if op == '+':
        tot = a + b
        pic = D.bars([(a, f'{a:,} {unit}'), (b, f'{b:,} {unit}')], '?') if sup(lv) else ''
        n1, n2 = nouns
        p = 'What is the total?' if sup(lv) else f'{a:,} {unit} + {b:,} {unit} = ?'
        return mk(skill, g, lv, p, dig(tot, unit), pic, calc=dict(a=a, b=b, op='+'),
                  read=p if sup(lv) else f'There are {a:,} {unit} of {n1} and {b:,} {unit} of {n2}. What is the total?',
                  mistakes=f'{abs(a - b):,}: subtracted. {tot - 10 if (a % 10 + b % 10) >= 10 else tot + 10}: an exchange slip.',
                  say='Part plus part makes the whole.', stuck='Add the ones, then the tens (or hundreds).',
                  ell=f'Say: "{a:,} plus {b:,} equals {tot:,} {unit}."', tier2='Use base 10 to build both parts, then count all.',
                  steps=[('Part + part = whole.', f'{a:,} + {b:,}'), ('Add.', f'{a:,} + {b:,} = {tot:,}'), (f'The total is {tot:,} {unit}.', f'{tot:,} {unit}')], min_h=22)
    whole = a + b
    pic = D.bars([(a, '?'), (b, f'{b:,} {unit}')], f'{whole:,} {unit}') if sup(lv) else ''
    p = 'What is the missing part?' if sup(lv) else f'{whole:,} {unit} − {b:,} {unit} = ?'
    return mk(skill, g, lv, p, dig(a, unit), pic, calc=dict(a=whole, b=b, op='-'),
              read=p if sup(lv) else nouns[2].format(n=rng.choice(NAMES), a=f'{whole:,}', b=f'{b:,}', u=unit),
              mistakes=f'{whole + b:,}: added. {a + 10 if a % 10 < b % 10 else a - 10}: an exchange slip.',
              say='Whole minus part is the other part.', stuck=f'Count on from {b:,} to {whole:,}.',
              ell=f'Say: "{whole:,} minus {b:,} equals {a:,} {unit}."', tier2='Use a bar model: cover the part you know.',
              steps=[('Whole − part = the other part.', f'{whole:,} − {b:,}'), ('Subtract.', f'{whole:,} − {b:,} = {a:,}'), (f'It is {a:,} {unit}.', f'{a:,} {unit}')], min_h=22)


def add_len(g, lv, rng, title=''):
    return _word_ops('add_len', g, lv, rng, 'cm', ('red ribbon', 'blue ribbon'), '+', 10, 60)


def sub_len(g, lv, rng, title=''):
    return _word_ops('sub_len', g, lv, rng, 'cm', ('', '', 'How much rope is left when {n} cuts {b} {u} off a {a} {u} rope?'), '-', 10, 60)


def addsub_mass(g, lv, rng, title=''):
    if rng.random() < .5:
        return _word_ops('addsub_mass', g, lv, rng, 'g', ('rice', 'dates'), '+', 100, 900, 100 if sup(lv) else 10)
    return _word_ops('addsub_mass', g, lv, rng, 'g', ('', '', 'How many grams are left when {n} eats {b} {u} of {a} {u} of dates?'), '-', 100, 900, 100 if sup(lv) else 10)


def addsub_cap(g, lv, rng, title=''):
    if rng.random() < .5:
        return _word_ops('addsub_cap', g, lv, rng, 'mL', ('juice', 'water'), '+', 100, 900, 100 if sup(lv) else 10)
    return _word_ops('addsub_cap', g, lv, rng, 'mL', ('', '', 'How much water is left when {n} pours {b} {u} out of a pitcher with {a} {u}?'), '-', 100, 900, 100 if sup(lv) else 10)


def _cmpbar(skill, g, lv, rng, longer):
    na, nb = rng.sample(NAMES, 2)
    if sup(lv):
        b = rng.randint(2, 5) * 5; d = rng.randint(1, 4) * 5
    else:
        b = rng.randint(18, 45); d = rng.randint(12, 29)
    a = b + d
    unknown = 'diff' if sup(lv) or rng.random() < .5 else ('a' if longer else 'b')
    ta = '?' if unknown == 'a' else f'{a} cm'
    tb = '?' if unknown == 'b' else f'{b} cm'
    pic = D.compare_bars(a, b, na, nb, ta, tb, '?' if unknown == 'diff' else f'{d} cm')
    if unknown == 'diff':
        p = 'How much longer?' if longer else 'How much shorter?'
        ans, steps = d, [('Find the difference: the bigger − the smaller.', f'{a} − {b}'), ('Subtract.', f'{a} − {b} = {d}'), (f'It is {d} cm {"longer" if longer else "shorter"}.', f'{d} cm')]
        mis = f'{a + b}: added the two lengths. {a}: wrote the longer length.'
    elif unknown == 'a':
        p = 'Find the ? length.'
        ans, steps = a, [(f"{na}'s bar is {nb}'s bar and {d} cm more.", f'{b} + {d}'), ('Add.', f'{b} + {d} = {a}'), (f"{na}'s ribbon is {a} cm.", f'{a} cm')]
        mis = f'{b - d}: subtracted; "longer" means more.'
    else:
        p = 'Find the ? length.'
        ans, steps = b, [(f"{nb}'s bar is {na}'s bar minus {d} cm.", f'{a} − {d}'), ('Subtract.', f'{a} − {d} = {b}'), (f"{nb}'s ribbon is {b} cm.", f'{b} cm')]
        mis = f'{a + d}: added; "shorter" means less.'
    rd = {'diff': f"How much {'longer' if longer else 'shorter'} is {(na if longer else nb)}'s ribbon than {(nb if longer else na)}'s?",
          'a': f"{na}'s ribbon is {d} cm longer than {nb}'s. How long is {na}'s ribbon?",
          'b': f"{nb}'s ribbon is {d} cm shorter than {na}'s. How long is {nb}'s ribbon?"}[unknown]
    return mk(skill, g, lv, p, dig(ans, 'cm'), pic, calc=dict(a=a, b=b, d=d, unknown=unknown), mistakes=mis, read=rd,
              say='Look at the bar model: which part is the question mark?', stuck='Point to each bar and say its length; find the ? part.',
              ell='Say: "longer, shorter, difference". Point to each word on the bars.', tier2='Build both bars with cubes; compare.',
              steps=steps, min_h=30)


def longer_by(g, lv, rng, title=''): return _cmpbar('longer_by', g, lv, rng, True)
def shorter_by(g, lv, rng, title=''): return _cmpbar('shorter_by', g, lv, rng, False)


def nl_jumps(g, lv, rng, title=''):
    if sup(lv):
        start, t, o = rng.randint(12, 45), rng.randint(1, 2), rng.randint(1, 4)
        jumps = [10] * t + [1] * o
    else:
        back = rng.random() < .5
        t, o = rng.randint(2, 3), rng.randint(3, 8)
        start = rng.randint(55, 94) if back else rng.randint(14, 50)
        jumps = [-10 if back else 10] * t + [-o if back else o]
    end = start + sum(jumps)
    pic = D.jumps_line(start, jumps)
    tens, ones = sum(j for j in jumps if abs(j) == 10), sum(j for j in jumps if abs(j) != 10)
    return mk('nl_jumps', g, lv, 'Where do the jumps end?', dig(end), pic, calc=dict(start=start),
              mistakes=f'{start + (sum(jumps) // 10 if abs(tens) else 0)}: counted the jumps of 10 as 1.', say='Jump the tens first, then the ones.',
              stuck=f'Count from {start} in 10s, then in 1s, on a number line.', ell='Point to each jump and say it: "plus 10, plus 10 …"',
              tier2='Use a hundred square: move down a row for each 10.',
              steps=[(f'Start at {start}.', str(start)), ('Jump the tens.', f'{start} {"+" if tens > 0 else "−"} {abs(tens)} = {start + tens}'),
                     ('Jump the ones.', f'{start + tens} {"+" if ones > 0 else "−"} {abs(ones)} = {end}'), (f'The jumps end on {end}.', str(end))], min_h=24)


def mult_len(g, lv, rng, title=''):
    tabs = [8] if '8 times' in title.lower() and '2, 4' not in title else [2, 4, 8]
    e = rng.choice(tabs if not sup(lv) else ([8] if tabs == [8] else [2, 4]))
    n = rng.randint(2, 4) if sup(lv) else rng.randint(3, 9)
    pic = D.strips(n, e) if sup(lv) else ''
    p = f'{n} ribbons of {e} cm: how long in all?'
    return mk('mult_len', g, lv, p, dig(n * e, 'cm'), pic, calc=dict(n=n, e=e), read=f'Each ribbon is {e} cm long. How long are {n} ribbons?',
              mistakes=f'{n + e}: added {n} and {e}. {(n - 1) * e}: counted one ribbon too few.', say=f'{n} groups of {e} cm: {n} × {e}.',
              stuck=f'Count in {e}s, one ribbon at a time.', ell=f'Say: "{n} times {e} equals {n * e}."', tier2=f'Lay {n} real strips of {e} cubes; count in {e}s.',
              steps=[(f'{n} ribbons, {e} cm each.', f'{n} × {e}'), (f'Count in {e}s.', ', '.join(str(e * i) for i in range(1, n + 1))), (f'They are {n * e} cm long.', f'{n * e} cm')], min_h=24)


def perim_grid(g, lv, rng, title=''):
    if sup(lv):
        w, h = rng.randint(2, 4), rng.randint(2, 3)
        cells = {(c, r) for c in range(w) for r in range(h)}
    else:
        w, h = rng.randint(3, 5), rng.randint(3, 4)
        cw, ch = rng.randint(1, w - 2), rng.randint(1, h - 2)
        cells = {(c, r) for c in range(w) for r in range(h) if not (c >= w - cw and r < ch)}
    P = sum(1 for c, r in cells for dc, dr in ((0, 1), (1, 0), (0, -1), (-1, 0)) if (c + dc, r + dr) not in cells)
    return mk('perim_grid', g, lv, 'What is the perimeter?', dig(P, 'cm'), D.grid_shape(cells), calc=dict(),
              mistakes=f'{len(cells)}: counted the squares inside (that is the area).', say='Perimeter is the distance all the way around. Count each side of a square on the edge.',
              stuck='Put a finger on a corner and trace around, counting each 1 cm side.', ell='Say: "around, the edge, perimeter".',
              tier2='Walk a finger around the edge; make a mark on each side as you count.',
              steps=[('Start at a corner.', ''), ('Count every 1 cm side around the edge.', f'1, 2, … {P}'), (f'The perimeter is {P} cm.', f'{P} cm')], min_h=35)


def perim_measure(g, lv, rng, title=''):
    if sup(lv):
        w, h = rng.randint(3, 8), rng.randint(2, 5)
        sides = [w, h, w, h]
        pts = [(0, 0), (w * 30, 0), (w * 30, h * 30), (0, h * 30)]
        nm = 'rectangle'
    else:
        if rng.random() < .5:
            a = rng.randint(6, 12); b = rng.randint(5, 11); c = rng.randint(max(abs(a - b) + 2, 4), a + b - 3)
            cosA = (a * a + b * b - c * c) / (2 * a * b)
            sc = 230 / a
            pts = [(0, 0), (a * sc, 0), (b * sc * cosA, -b * sc * math.sqrt(max(0, 1 - cosA * cosA)))]
            sides = [a, c, b]
            nm = 'triangle'
        else:
            bot, top, hgt = rng.randint(9, 14), rng.randint(4, 7), rng.randint(4, 6)
            off = (bot - top) / 2
            sl = round(math.hypot(off, hgt))
            sc = 20
            pts = [(0, hgt * sc), (off * sc, 0), ((off + top) * sc, 0), (bot * sc, hgt * sc)]
            sides = [sl, top, sl, bot]
            nm = 'shape'
    P = sum(sides)
    pic = D.poly_labeled(pts, sides)
    return mk('perim_measure', g, lv, 'What is the perimeter?', dig(P, 'cm'), pic, calc=dict(sides=sides),
              mistakes=f'{P - sides[-1]}: missed one side.', say='Add all the sides.', stuck='Check off each side as you add it.',
              ell='Point to each side and say its length.', tier2='Trace each side with a finger; add on a number line.',
              steps=[('Find every side.', ' + '.join(map(str, sides))), ('Add them all.', f'{" + ".join(map(str, sides))} = {P}'), (f'The perimeter is {P} cm.', f'{P} cm')], min_h=30)


def perim_calc(g, lv, rng, title=''):
    w, h = (rng.randint(3, 7), rng.randint(2, 5)) if sup(lv) else (rng.randint(6, 15), rng.randint(3, 9))
    if w == h: w += 1
    u = 'cm' if sup(lv) or rng.random() < .6 else 'm'
    sc = 240 / max(w, h * 1.6)
    pts = [(0, 0), (w * sc, 0), (w * sc, h * sc), (0, h * sc)]
    labs = [w, h, w, h] if sup(lv) else [w, h, None, None]
    pic = D.poly_labeled(pts, labs, unit=u)
    P = 2 * (w + h)
    return mk('perim_calc', g, lv, 'What is the perimeter?', dig(P, u), pic, calc=dict(w=w, h=h),
              mistakes=f'{w + h}: added only the 2 labeled sides. {w * h}: multiplied (that is the area).',
              say='A rectangle has 2 long sides the same and 2 short sides the same.', stuck=f'Write the length on every side: {w}, {h}, {w}, {h}.',
              ell='Point to the opposite sides: "the same".', tier2='Use a rectangle of straws; label each straw.',
              steps=[('Opposite sides are equal.', f'{w}, {h}, {w}, {h}'), ('Add all 4 sides.', f'{w} + {h} + {w} + {h} = {P}'), (f'The perimeter is {P} {u}.', f'{P} {u}')], min_h=30)


def table_q(g, lv, rng, title=''):
    things = rng.sample(['pencil', 'crayon', 'eraser', 'ruler', 'book', 'straw', 'spoon'], 4)
    lens = rng.sample(range(5, 31), 4)
    rows = [[t, f'{v} cm'] for t, v in zip(things, lens)]
    pic = D.table(['Object', 'Length'], rows)
    if sup(lv):
        i = rng.randrange(4)
        return mk('table', g, lv, f'How long is the {things[i]}?', dig(lens[i], 'cm'), pic, calc=dict(rows=rows, q=[things[i]]),
                  mistakes='Read the row above or below.', say='Find the object in the first column. Read across.',
                  stuck='Put a ruler under the row and read across.', ell='Point to the word, then the number.', tier2='Cover the other rows with paper.',
                  steps=[(f'Find "{things[i]}" in the table.', ''), ('Read across to its length.', f'{lens[i]} cm'), (f'The {things[i]} is {lens[i]} cm.', f'{lens[i]} cm')], min_h=40)
    i, j = rng.sample(range(4), 2)
    if lens[i] < lens[j]: i, j = j, i
    d = lens[i] - lens[j]
    return mk('table', g, lv, f'How much longer is the {things[i]} than the {things[j]}?', dig(d, 'cm'), pic, calc=dict(rows=rows, q=[things[i], things[j]]),
              mistakes=f'{lens[i] + lens[j]}: added the lengths.', say='Find both lengths. Then find the difference.',
              stuck=f'Count on from {lens[j]} to {lens[i]}.', ell='Say: "longer by".', tier2='Build both lengths with cubes; compare.',
              steps=[('Read the two lengths.', f'{lens[i]} cm and {lens[j]} cm'), ('Subtract.', f'{lens[i]} − {lens[j]} = {d}'), (f'It is {d} cm longer.', f'{d} cm')], min_h=40)


# ---------------------------------------------------------------- SCALES, MASS, CAPACITY
def _scale_steps(lo, hi, n, k, unit, to='the arrow'):
    step = (hi - lo) / n
    v = lo + k * step
    return [(f'The scale goes from {D.fmt(lo)} to {D.fmt(hi)} in {n} equal intervals.', f'{n} intervals'),
            ('Find 1 interval.', f'{D.fmt(hi - lo)} ÷ {n} = {D.fmt(step)}'),
            (f'Count {k} interval{"s" if k > 1 else ""} to {to}.', ', '.join(D.fmt(lo + step * i) for i in range(1, k + 1)) if k <= 6 else f'{k} × {D.fmt(step)}'),
            (f'It shows {D.fmt(v)}{" " + unit if unit else ""}.', D.fmt(v) + (f' {unit}' if unit else ''))]


def scale(g, lv, rng, title=''):
    hi, n = (100, 10) if sup(lv) else rng.choice([(100, 5), (100, 4), (200, 10), (200, 5), (200, 4), (100, 2)])
    k = rng.randint(1, n - 1)
    if sup(lv) and k == 5: k = rng.choice([3, 7])
    labels = [0, n // 2, n] if sup(lv) else 'ends'
    pic = D.scale_pic(0, hi, n, k, labels=labels)
    v = hi * k // n
    return mk('scale', g, lv, 'Read the scale.', dig(v), pic, calc=dict(), read='What number is the arrow pointing to?',
              mistakes=f'{k}: counted the intervals but not their value. {hi * k // (n + 1) if n > 2 else v + 10}: counted the marks, not the gaps.',
              say='Count the gaps, not the marks. The end ÷ the gaps = 1 interval.', stuck=f'{hi} ÷ {n} = {hi // n}. Count in {hi // n}s to the arrow.',
              ell=f'Say: "Each interval is {hi // n}."', tier2='Use a floor number line; jump each interval.', steps=_scale_steps(0, hi, n, k, ''), min_h=20)


def scale_g(g, lv, rng, title=''):
    hi, n, lab = (500, 5, 'all') if sup(lv) else rng.choice([(1000, 10, [0, 5, 10]), (500, 10, 'ends'), (1000, 5, 'ends'), (200, 10, 'ends'), (1000, 4, 'ends')])
    k = rng.randint(1, n - 1)
    thing = rng.choice(['box', 'melon', 'apples', 'bag'])
    pic = D.weigh_pic(0, hi, n, k, lab, 'g', thing)
    v = hi * k // n
    nm = {'box': 'box', 'melon': 'melon', 'apples': 'apples', 'bag': 'bag'}[thing]
    return mk('scale_g', g, lv, f'What is the mass of the {nm}?', dig(v, 'g'), pic, calc=dict(unit='g'),
              mistakes=f'{k}: counted the intervals only. {v + hi // n}: counted the marks, not the gaps.',
              say='Find what 1 interval is worth, then count to the arrow.', stuck=f'{hi:,} ÷ {n} = {hi // n}. Count in {hi // n}s.',
              ell=f'Say: "The {nm} is {v:,} grams."', tier2='Weigh real objects on a kitchen scale and read it together.',
              steps=_scale_steps(0, hi, n, k, 'g'), min_h=30)


def scale_kg(g, lv, rng, title=''):
    if sup(lv):
        n = 5; k = rng.randint(1, 4)
        pic = D.weigh_pic(0, 5, n, k, 'all', 'kg', rng.choice(['box', 'bag']), lab=lambda v: f'{D.fmt(v)} kg')
        return mk('scale_kg', g, lv, 'What is the mass in kg?', dig(k, 'kg'), pic, calc=dict(unit='kg'),
                  mistakes=f'{k + 1}: read the next number.', say='Read the number the arrow points to.', stuck='Count 1 kg, 2 kg … to the arrow.',
                  ell=f'Say: "It is {k} kilograms."', tier2='Lift a 1 kg bag; count kg on the scale.', steps=_scale_steps(0, 5, 5, k, 'kg'), min_h=30)
    hi, per = rng.choice([(2, 2), (2, 4), (2, 5), (2, 10), (3, 2), (3, 4), (3, 5)])
    n = hi * per
    k = rng.choice([x for x in range(1, n) if x % per])
    pic = D.weigh_pic(0, hi, n, k, list(range(0, n + 1, per)), 'kg', rng.choice(['box', 'bag', 'melon']), lab=lambda v: f'{D.fmt(v)} kg')
    gv = 1000 * k // per
    return mk('scale_kg', g, lv, 'What is the mass in g?', dig(gv, 'g'), pic, calc=dict(unit='kg', to='g'),
              mistakes=f'{gv // 1000} kg {(gv % 1000) // 10} g: thought each interval is 10 g. {k}: counted the intervals.',
              say=f'1 kg = 1,000 g. Each kg is split into {per} intervals of {1000 // per} g.', stuck=f'Count in {1000 // per}s from the last whole kg.',
              ell=f'Say: "{gv // 1000} kilogram and {gv % 1000} grams."', tier2='Use a bar of 1,000 g split into equal parts.',
              steps=[(f'Each kg has {per} intervals.', f'1,000 ÷ {per} = {1000 // per} g'), (f'The arrow is past {gv // 1000} kg.', f'{gv // 1000 * 1000:,} g'),
                     (f'Count on {(gv % 1000) // (1000 // per)} intervals.', f'+ {gv % 1000} g'), (f'The mass is {gv:,} g.', f'{gv:,} g')], min_h=30)


def jug_ml(g, lv, rng, title=''):
    maxv, n, labs = (500, 5, [1, 2, 3, 4, 5]) if sup(lv) else rng.choice([(1000, 10, [5, 10]), (500, 10, [2, 4, 6, 8, 10]), (1000, 4, [2, 4]), (200, 10, [5, 10]), (1000, 5, [1, 5])])
    k = rng.randint(1, n - 1)
    if k in labs and not sup(lv): k = k - 1 if k > 1 else k + 1
    v = maxv * k // n
    pic = D.jug(v, maxv, n, labs)
    return mk('jug_ml', g, lv, 'How much water?', dig(v, 'mL'), pic, calc=dict(unit='mL'),
              mistakes=f'{k * 10 if maxv // n != 10 else k * 100}: thought each mark is {10 if maxv // n != 10 else 100} mL.',
              say='Find what 1 interval is worth. Count up to the top of the water.', stuck=f'{maxv:,} ÷ {n} = {maxv // n}. Count in {maxv // n}s.',
              ell=f'Say: "There are {v} milliliters."', tier2='Pour water into a real measuring pitcher and read it at eye level.',
              steps=_scale_steps(0, maxv, n, k, 'mL', 'the top of the water'), min_h=40)


def jug_l(g, lv, rng, title=''):
    if sup(lv):
        k = rng.randint(1, 4)
        pic = D.jug(k, 5, 5, [1, 2, 3, 4, 5], unit='L')
        return mk('jug_l', g, lv, 'How much water?', dig(k, 'L'), pic, calc=dict(unit='L'),
                  mistakes=f'{k + 1}: read the next mark.', say='Read the mark at the top of the water.', stuck='Count 1 L, 2 L … up the pitcher.',
                  ell=f'Say: "{k} liters."', tier2='Fill a pitcher 1 liter at a time.', steps=_scale_steps(0, 5, 5, k, 'L', 'the top of the water'), min_h=40)
    per = rng.choice([2, 4, 5, 10])
    n = 2 * per
    k = rng.choice([x for x in range(1, n) if x % per])
    v = 1000 * k // per
    pic = D.jug(v, 2000, n, [per, n], lab=lambda x: f'{D.fmt(x / 1000)} L')
    return mk('jug_l', g, lv, 'How many mL of water?', dig(v, 'mL'), pic, calc=dict(unit='mL'),
              mistakes=f'{k * 100}: thought each interval is 100 mL.', say=f'1 L = 1,000 mL. Each L has {per} intervals.',
              stuck=f'1,000 ÷ {per} = {1000 // per}. Count in {1000 // per}s.', ell=f'Say: "{v:,} milliliters."', tier2='Use a 1 L bottle and a pitcher marked in mL.',
              steps=[(f'Each liter has {per} intervals.', f'1,000 ÷ {per} = {1000 // per} mL'), (f'Count {k} intervals.', f'{k} × {1000 // per}'), (f'There are {v:,} mL.', f'{v:,} mL')], min_h=40)


def _mass_g(t):
    v, u = re.match(r'([\d,]+) (\w+)', plain(t)).groups()
    return int(v.replace(',', '')) * {'g': 1, 'kg': 1000, 'mL': 1, 'L': 1000}[u]


def _cmp_units(skill, g, lv, rng, big_u, small_u, more, less, noun):
    want = rng.choice([more, less])
    a = rng.randint(1, 3)
    b = a * 1000 + rng.choice([-1, 1]) * rng.randint(1, 9) * 100
    if b <= 0: b = 900
    texts = [f'{a} {big_u}', f'{b:,} {small_u}']; rng.shuffle(texts)
    vals = [_mass_g(t) for t in texts]
    r = vals.index(max(vals) if want == more else min(vals))
    return mk(skill, g, lv, f'Circle the {want} {noun}.', circle([big(t) for t in texts], r), calc=dict(want=want, more=more, texts=texts),
              mistakes='Compared the numbers only; the units are different.', say=f'1 {big_u} = 1,000 {small_u}. Change both to {small_u}.',
              stuck=f'Write both in {small_u}, then compare.', ell=f'Say: "1 {big_u} equals 1,000 {small_u}."', tier2=f'Show 1 {big_u} as 10 bars of 100 {small_u}.',
              steps=[(f'1 {big_u} = 1,000 {small_u}.', ''), (f'Write both in {small_u}.', ' and '.join(f'{v:,} {small_u}' for v in vals)), (f'Circle the {want}.', plain(texts[r]))])


def cmp_mass(g, lv, rng, title=''):
    if sup(lv):
        want = rng.choice(['heavier', 'lighter'])
        a, b = rng.sample(range(1, 10), 2)
        opts = [D.parcel(f'{a * 100} g'), D.parcel(f'{b * 100} g')]
        r = [a, b].index(max(a, b) if want == 'heavier' else min(a, b))
        return mk('cmp_mass', g, lv, f'Circle the {want} package.', circle(opts, r), calc=dict(want=want, more='heavier'),
                  mistakes='Picked the other one: more grams is heavier.', say='More grams means heavier.', stuck='Compare the hundreds digits.',
                  ell=f'Say: "heavier, lighter". Point to the {want} one.', tier2='Hold two real packages; which pulls down more?',
                  steps=[('Read both masses.', f'{a * 100} g and {b * 100} g'), ('More grams is heavier.', ''), (f'Circle the {want} one.', f'{(max(a, b) if want == "heavier" else min(a, b)) * 100} g')], min_h=25)
    return _cmp_units('cmp_mass', g, lv, rng, 'kg', 'g', 'heavier', 'lighter', 'mass')


def cmp_cap(g, lv, rng, title=''):
    if sup(lv):
        want = rng.choice(['more', 'less'])
        a, b = rng.sample(range(2, 10), 2)
        while abs(a - b) < 2: a, b = rng.sample(range(2, 10), 2)
        opts = [D.jug(a * 100, 1000, 10, [5, 10]), D.jug(b * 100, 1000, 10, [5, 10])]
        r = [a, b].index(max(a, b) if want == 'more' else min(a, b))
        return mk('cmp_cap', g, lv, f'Circle the pitcher with {want} water.', circle(opts, r), calc=dict(want=want, more='more'),
                  mistakes='Picked the other pitcher.', say='The pitchers are the same. Look at how high the water is.',
                  stuck='Put a finger on the top of the water in each pitcher.', ell=f'Say: "more water, less water".',
                  tier2='Pour water into two same pitchers and compare.',
                  steps=[('Read each pitcher.', f'{a * 100} mL and {b * 100} mL'), (f'Find the one with {want}.', ''), ('Circle it.', '')], min_h=40)
    return _cmp_units('cmp_cap', g, lv, rng, 'L', 'mL', 'more', 'less', 'amount')


# ---------------------------------------------------------------- MONEY
def count_money(g, lv, rng, title=''):
    if sup(lv) or G.index(g) <= G.index('G1'):
        cs = []
        k = rng.randint(2, 4) if sup(lv) else rng.randint(3, 5)
        while True:
            cs = sorted((rng.choice([50, 25, 10, 5, 1]) for _ in range(k)), reverse=True)
            if sum(cs) <= 100: break
        tot = sum(cs)
        return mk('count_money' if g == 'G2' else 'rv_coins', g, lv, 'How much money?', dig(tot, 'dh'), D.money(coins=cs), calc=dict(),
                  mistakes=f'{len(cs)}: counted the coins, not their value.', say='Start with the biggest coin. Count on.',
                  stuck=f'Count on: {", ".join(str(sum(cs[:i + 1])) for i in range(len(cs)))}.', ell=f'Say: "{tot} dirhams."',
                  tier2='Use real or plastic dirham coins; count on from the biggest.',
                  steps=[('Start with the biggest coin.', f'{cs[0]} dh'), ('Count on each coin.', ', '.join(str(sum(cs[:i + 1])) for i in range(len(cs)))), (f'There are {tot} dh.', f'{tot} dh')], min_h=25)
    ns = sorted(rng.sample([10, 5, 1, 1, 5], rng.randint(1, 3)), reverse=True)
    while True:
        cs = sorted((rng.choice([50, 25, 10, 5]) for _ in range(rng.randint(2, 3))), reverse=True)
        if sum(cs) < 100: break
    q, d = sum(ns), sum(cs)
    right = money_txt(q * 100 + d)
    wrong = [f'QR {len(ns)} and {d} dh', f'QR {q} and {d - cs[-1]} dh' if len(cs) > 1 else f'QR {q + 1} and {d} dh']
    if wrong[0] == right: wrong[0] = f'QR {q + d // 10} and {d} dh'
    opts, r = shuffle_opts(rng, [right] + wrong, right)
    return mk('count_money', g, lv, 'How much money?', {'type': 'choice', 'options': opts, 'right': r}, D.money(ns, cs), calc=dict(),
              mistakes=f'{wrong[0]}: counted the notes, not their value. {wrong[1]}: missed a coin.',
              say='Count the riyal notes, then count the dirham coins.', stuck='Sort the notes and the coins first.',
              ell=f'Say: "{q} riyals and {d} dirhams."', tier2='Use play notes and coins; count the notes, then the coins.',
              steps=[('Count the notes.', f'QR {q}'), ('Count the coins.', f'{d} dh'), ('Put them together.', right)], min_h=25)


def add_money(g, lv, rng, title=''):
    if sup(lv):
        def coins_for(v):
            out = []
            for c in (50, 25, 10, 5, 1):
                while v >= c: out.append(c); v -= c
            return out
        a, b = rng.randint(2, 6) * 5, rng.randint(2, 6) * 5
        p = f'{a} dh + {b} dh ='
        return mk('add_money', g, lv, p, dig(a + b, 'dh'), D.money_groups(coins_for(a), coins_for(b)), calc=dict(a=a, b=b, op='+'),
                  read=f'{a} dirhams plus {b} dirhams equals?', mistakes=f'{a + b - 10 if (a % 10 + b % 10) >= 10 else a + b + 10}: a counting slip.',
                  say=f'Start at {max(a, b)}. Count on {min(a, b)}.', stuck='Count the coins in the first group, then count on.',
                  ell=f'Say: "{a} plus {b} equals {a + b} dirhams."', tier2='Use play coins in two groups.',
                  steps=[(f'Start at {max(a, b)} dh.', f'{max(a, b)}'), (f'Add {min(a, b)} dh.', f'{max(a, b)} + {min(a, b)} = {a + b}'), (f'It is {a + b} dh.', f'{a + b} dh')], min_h=25)
    qa, qb = rng.randint(1, 5), rng.randint(1, 3)
    da = rng.randint(5, 9) * 10 + rng.choice([0, 5]); db = rng.randint(2, 9) * 5
    if da + db < 100: db = 100 - da + rng.randint(1, 6) * 5
    if db >= 100: db = 95
    tot = (qa + qb) * 100 + da + db
    right = money_txt(tot)
    wrong = [f'QR {qa + qb} and {da + db} dh', f'QR {qa + qb} and {da + db - 100} dh']
    opts, r = shuffle_opts(rng, [right] + wrong, right)
    A, B = f'QR {qa} and {da} dh', f'QR {qb} and {db} dh'
    return mk('add_money', g, lv, 'Add the money.', {'type': 'choice', 'options': opts, 'right': r}, D.tags([A, B], '+'),
              calc=dict(a=[qa, da], b=[qb, db], op='+'), read=f'Add the money: {A} plus {B}.',
              mistakes=f'{wrong[0]}: did not exchange 100 dh for QR 1. {wrong[1]}: exchanged but forgot to add the QR 1.',
              say='Add the dirhams. Add the riyals. 100 dh make QR 1.', stuck='Use play notes and coins; swap 100 dh for QR 1.',
              ell='Say: "riyals, dirhams, exchange".', tier2='Use a riyals and dirhams place value chart.',
              steps=[('Add the dirhams.', f'{da} + {db} = {da + db} dh'), ('100 dh = QR 1.', f'{da + db} dh = QR 1 and {da + db - 100} dh'),
                     ('Add the riyals.', f'QR {qa} + QR {qb} + QR 1 = QR {qa + qb + 1}'), ('The total.', right)], min_h=30)


def sub_money(g, lv, rng, title=''):
    if sup(lv):
        a = rng.randint(6, 10) * 10; b = rng.randint(1, 5) * 5
        cs = [50] * (a // 50) + [10] * (a % 50 // 10)
        p = f'{a} dh − {b} dh ='
        return mk('sub_money', g, lv, p, dig(a - b, 'dh'), D.money(coins=cs), calc=dict(a=a, b=b, op='-'),
                  read=f'{a} dirhams minus {b} dirhams equals?', mistakes=f'{a + b}: added.', say=f'Start at {a}. Count back {b}.',
                  stuck=f'Count on from {b} to {a}.', ell=f'Say: "{a} minus {b} equals {a - b} dirhams."', tier2='Use play coins; take some away.',
                  steps=[(f'Start at {a} dh.', str(a)), (f'Take away {b} dh.', f'{a} − {b} = {a - b}'), (f'{a - b} dh are left.', f'{a - b} dh')], min_h=25)
    qa, qb = rng.randint(4, 9), rng.randint(1, 3)
    da = rng.randint(1, 5) * 10; db = da + rng.randint(1, 5) * 5 + 5
    tot = qa * 100 + da - qb * 100 - db
    right = money_txt(tot)
    wrong = [f'QR {qa - qb} and {db - da} dh', f'QR {qa - qb} and {100 + da - db} dh']
    opts, r = shuffle_opts(rng, [right] + wrong, right)
    A, B = f'QR {qa} and {da} dh', f'QR {qb} and {db} dh'
    return mk('sub_money', g, lv, 'Subtract the money.', {'type': 'choice', 'options': opts, 'right': r}, D.tags([A, B], '−'),
              calc=dict(a=[qa, da], b=[qb, db], op='-'), read=f'Subtract the money: {A} minus {B}.',
              mistakes=f'{wrong[0]}: took the smaller dirhams from the bigger. {wrong[1]}: exchanged QR 1 but did not take it from the riyals.',
              say='Not enough dirhams? Exchange QR 1 for 100 dh.', stuck='Use play money: break QR 1 into 100 dh.',
              ell='Say: "exchange, riyals, dirhams".', tier2='Use a place value chart for riyals and dirhams.',
              steps=[('Not enough dh: exchange QR 1 for 100 dh.', f'QR {qa - 1} and {100 + da} dh'), ('Take away the dirhams.', f'{100 + da} − {db} = {100 + da - db} dh'),
                     ('Take away the riyals.', f'{qa - 1} − {qb} = {qa - 1 - qb}'), ('The answer.', right)], min_h=30)


def change(g, lv, rng, title=''):
    item = rng.choice(['pen', 'book', 'juice', 'toy car', 'ball'])
    if sup(lv):
        p_ = rng.randint(2, 9) * 10 + rng.choice([0, 5])
        pic = D.shop(item, f'{p_} dh', paid_notes=[1])
        return mk('change', g, lv, 'How much change?', dig(100 - p_, 'dh'), pic, calc=dict(price=p_, paid=100),
                  read=f'The {item} costs {p_} dirhams. You pay QR 1. How much change?',
                  mistakes=f'{p_}: wrote the price. {100 + p_}: added.', say=f'QR 1 is 100 dh. Count on from {p_} to 100.',
                  stuck=f'Count on from {p_}: in 5s or 10s to 100.', ell=f'Say: "The change is {100 - p_} dirhams."', tier2='Role-play a shop with play money.',
                  steps=[('QR 1 = 100 dh.', '100 dh'), (f'Count on from {p_} to 100.', f'100 − {p_} = {100 - p_}'), (f'The change is {100 - p_} dh.', f'{100 - p_} dh')], min_h=30)
    paid = rng.choice([5, 10])
    q = rng.randint(1, paid - 2); d = rng.choice([10, 20, 25, 30, 40, 60, 70, 75, 80, 90])
    price = q * 100 + d
    right = money_txt(paid * 100 - price)
    wrong = [f'QR {paid - q} and {d} dh', f'QR {paid - q} and {100 - d} dh']
    opts, r = shuffle_opts(rng, [right] + wrong, right)
    return mk('change', g, lv, f'Change from QR {paid} for QR {q} and {d} dh?', {'type': 'choice', 'options': opts, 'right': r},
              calc=dict(price=price, paid=paid * 100), read=f'A {item} costs QR {q} and {d} dirhams. You pay QR {paid}. How much change?',
              mistakes=f'{wrong[0]}: took away the riyals and kept the dirhams. {wrong[1]}: forgot to take QR 1 for the dirhams.',
              say=f'Count on from QR {q} and {d} dh to QR {paid}.', stuck=f'Count on to the next riyal: {100 - d} dh. Then to QR {paid}.',
              ell='Say: "price, pay, change".', tier2='Role-play a shop; count on with play money.',
              steps=[(f'Count on to the next riyal.', f'QR {q} and {d} dh + {100 - d} dh = QR {q + 1}'), (f'Count on to QR {paid}.', f'+ QR {paid - q - 1}'),
                     ('Add the two jumps.', right)], focus=False)


# ---------------------------------------------------------------- TIME
def time(g, lv, rng, title=''):
    minute = 'minute' in title.lower()
    s = sup(lv)
    h = rng.randint(1, 12)
    if s:
        m = rng.choice([5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55])
    elif minute:
        m = rng.choice([x for x in range(1, 60) if x % 5])
    else:
        m = rng.choice([5, 10, 20, 25, 35, 40, 50, 55])
    pic = D.clock(h, m, key=key_clock(g, lv))
    ans = tstr(h, m)
    nh = h % 12 + 1
    return mk('time', g, lv, 'What time is it?', dig(ans), pic, calc=dict(),
              mistakes=(f'{tstr(nh, m)}: read the hour the hour hand is moving toward. ' if m > 30 else '') + f'{h}:{m // 5:02d}: read the number under the minute hand as minutes.',
              say='The short blue hand shows the hour. The long red hand shows the minutes: count in 5s.',
              stuck='Count round in 5s from 12 to the minute hand' + (', then count on in 1s.' if minute and not s else '.'),
              ell=f'Say: "It is {ans}."', tier2='Use a geared clock: move the minute hand and watch the hour hand.',
              steps=[('The hour hand is past ' + str(h) + '.', str(h)), ('Count the minutes in 5s' + (' and 1s' if m % 5 else '') + '.', f'{m} minutes'), (f'It is {ans}.', ans)], min_h=45)


def _clock_opts(h, m, g, lv, rng, k=3):
    """the right clock and common-mistake clocks (all different times, the same size)."""
    cands = [(h % 12 + 1, m), (m // 5 or 12, (h % 12) * 5), (h, (m + 30) % 60 if m not in (0, 30) else (m + 15) % 60)]
    seen, wrong = {(h, m)}, []
    for c in cands:
        if c not in seen: seen.add(c); wrong.append(c)
    times = [(h, m)] + wrong[:k - 1]
    rng.shuffle(times)
    return [D.clock(a, b, key=key_clock(g, lv)) for a, b in times], times.index((h, m)), times


def digital(g, lv, rng, title=''):
    s = sup(lv)
    h = rng.randint(1, 11)
    m = rng.choice([0, 30]) if s else rng.choice([5, 10, 20, 25, 35, 40, 50, 55])
    opts, r, times = _clock_opts(h, m, g, lv, rng, 2 if s else 3)
    t = tstr(h, m)
    return mk('digital', g, lv, f'Circle the clock that shows {t}.', circle(opts, r), calc=dict(want=t),
              mistakes='Another clock: the hour one too many, or the hands swapped.', say='Check the hour hand first, then the minute hand.',
              stuck=f'Read {t}: "{h} o\'clock and {m} minutes". Where is the long hand for {m}?', ell=f'Say: "{t}".',
              tier2='Make the time on a geared clock, then find the match.',
              steps=[(f'{t}: the hour is {h}.', f'hour hand at or past {h}'), (f'{m} minutes: the minute hand on {m // 5 or 12}.', f'{m} minutes'), ('Circle that clock.', t)], min_h=45)


EVENTS = [('wakes up', 6, 0), ('eats breakfast', 7, 0), ('starts school', 7, 15), ('eats lunch', 12, 30), ('goes home', 14, 30),
          ('plays football', 16, 0), ('eats dinner', 19, 0), ('goes to bed', 20, 30)]


def _ampm(h24, m):
    return f'{(h24 % 12) or 12}:{m:02d} {"a.m." if h24 < 12 else "p.m."}'


def ampm(g, lv, rng, title=''):
    if sup(lv):
        ev, h24, m = rng.choice([e for e in EVENTS if e[1] != 12])
        n = rng.choice(NAMES)
        opts = ['a.m.', 'p.m.']
        t = f'{(h24 % 12) or 12}:{m:02d}'
        return mk('ampm', g, lv, f'{n} {ev} at {t}. Circle.', circle([big(o) for o in opts], 0 if h24 < 12 else 1),
                  calc=dict(ev=ev), read=f'{n} {ev} at {t}. Is it a.m. or p.m.? Circle.', mistakes='Mixed up a.m. (morning) and p.m. (afternoon and evening).', say='a.m. is before 12 noon. p.m. is after 12 noon.',
                  stuck='Morning or afternoon? Morning is a.m.', ell='Show a sun rising (a.m.) and a sun setting (p.m.).', tier2='Order picture cards of a school day.',
                  steps=[(f'When does {n} {ev.split()[0][:-1] if False else ev}?', 'morning' if h24 < 12 else 'afternoon or evening'),
                         ('Before noon is a.m.; after noon is p.m.', ''), ('Circle it.', opts[0 if h24 < 12 else 1])])
    want = rng.choice(['earliest', 'latest'])
    a = (rng.randint(9, 11), rng.choice([0, 15, 30, 45]))
    b = (rng.randint(13, 15), rng.choice([5, 20, 40]))
    c = (rng.choice([7, 8, 16, 17]), rng.choice([10, 35, 50]))
    ts = [a, b, c]; rng.shuffle(ts)
    texts = [_ampm(*x) for x in ts]
    mins = [x[0] * 60 + x[1] for x in ts]
    r = mins.index(min(mins) if want == 'earliest' else max(mins))
    return mk('ampm', g, lv, f'Circle the {want} time.', circle([big(t) for t in texts], r), calc=dict(want=want, texts=texts),
              mistakes='Looked at the numbers only and not at a.m. or p.m.', say='a.m. times come before p.m. times.',
              stuck='Sort the times into a.m. and p.m. first.', ell='Say: "morning, afternoon, evening".', tier2='Put the times on a day time line.',
              steps=[('Sort: a.m. first, then p.m.', ''), ('Order the times in each group.', ''), (f'Circle the {want}.', texts[r])])


def duration(g, lv, rng, title=''):
    act = rng.choice(['Art', 'Math', 'Football', 'A cartoon', 'Swimming', 'Reading'])
    if sup(lv):
        h = rng.randint(1, 11); m0 = rng.choice([0, 5, 10, 15]); d = rng.choice([10, 15, 20, 25, 30, 35, 40])
        if m0 + d >= 60: d = 30
        pic = D.time_line(h, m0)
    else:
        h = rng.randint(1, 11); m0 = rng.choice([30, 35, 40, 45, 50]); d = rng.choice([20, 25, 30, 35, 40, 45])
        pic = ''
    eh, em = add_min(h, m0, d)
    ans = tstr(eh, em)
    p = f'{tstr(h, m0)} + {d} minutes = ?'
    return mk('duration', g, lv, p, dig(ans), pic, calc=dict(start=[h, m0], d=d),
              read=f'{act} starts at {tstr(h, m0)}. It lasts {d} minutes. What time does it end?',
              mistakes=f'{tstr(h, m0 + d)}: wrote {m0 + d} minutes; 60 minutes make 1 hour.' if m0 + d >= 60 else f'{tstr(h, m0 + d - 5)}: a counting slip.',
              say='Count on from the start time.', stuck='Count on to the next o\'clock first, then the rest.' if m0 + d >= 60 else 'Count on in 5s on the time line.',
              ell=f'Say: "It ends at {ans}."', tier2='Count on with a geared clock.',
              steps=([(f'Start at {tstr(h, m0)}.', tstr(h, m0)), (f'Count on to {tstr(eh, 0)}.', f'+{60 - m0} minutes'), (f'Count on {d - (60 - m0)} more.', f'+{d - (60 - m0)}'), (f'It ends at {ans}.', ans)]
                     if m0 + d >= 60 else [(f'Start at {tstr(h, m0)}.', tstr(h, m0)), (f'Count on {d} minutes.', f'{m0} + {d} = {m0 + d}'), (f'It ends at {ans}.', ans)]), min_h=22)


def start_end(g, lv, rng, title=''):
    if sup(lv):
        h = rng.randint(1, 11); m1 = rng.choice([0, 5, 10, 15]); m2 = m1 + rng.choice([15, 20, 25, 30, 35, 40])
        pic = D.clocks_pair((h, m1), (h, m2), key=key_clock(g, lv))
        d = m2 - m1
        return mk('start_end', g, lv, 'How many minutes long?', dig(d, 'minutes'), pic, calc=dict(t1=[h, m1], t2=[h, m2]),
                  mistakes=f'{m2}: read the end time only.', say='Count on in 5s from the start minute hand to the end minute hand.',
                  stuck='Count the 5s between the two minute hands.', ell=f'Say: "{d} minutes."', tier2='Move the minute hand on a clock from start to end.',
                  steps=[('Start: ' + tstr(h, m1) + '. End: ' + tstr(h, m2) + '.', ''), ('Count on in 5s.', f'{m2} − {m1}'), (f'It lasts {d} minutes.', f'{d} minutes')], min_h=50)
    h = rng.randint(1, 10); m1 = rng.choice([35, 40, 45, 50]); d = rng.choice([25, 30, 35, 40, 45])
    eh, em = add_min(h, m1, d)
    p = f'From {tstr(h, m1)} to {tstr(eh, em)} is ? minutes.'
    return mk('start_end', g, lv, p, dig(d, 'minutes'), calc=dict(t1=[h, m1], t2=[eh, em]), read=f'How many minutes is it from {tstr(h, m1)} to {tstr(eh, em)}?',
              mistakes=f'{em - m1 if em > m1 else m1 - em}: subtracted the minutes only.', say='Count on to the next o\'clock, then on to the end.',
              stuck='Draw a time line: start, the o\'clock, the end.', ell=f'Say: "It is {d} minutes."', tier2='Count on with a geared clock.',
              steps=[(f'From {tstr(h, m1)} to {tstr(eh, 0)}.', f'{60 - m1} minutes'), (f'From {tstr(eh, 0)} to {tstr(eh, em)}.', f'{em} minutes'), ('Add them.', f'{60 - m1} + {em} = {d}')], focus=False)


def time_problem(g, lv, rng, title=''):
    if sup(lv) or rng.random() < .35: return duration(g, lv, rng, title) | {'skill': 'time_problem'}
    if rng.random() < .5: return start_end(g, lv, rng, title) | {'skill': 'time_problem'}
    act = rng.choice(['A movie', 'A party', 'A football game', 'A trip'])
    eh, em = rng.randint(3, 9), rng.choice([10, 20, 25, 40, 50])
    dh_, dm = rng.choice([0, 1]), rng.choice([20, 30, 40])
    sh_, sm = add_min(eh, em, -(dh_ * 60 + dm))
    dur = (f'1 hour and {dm} minutes' if dh_ else f'{dm} minutes')
    ans = tstr(sh_, sm)
    return mk('time_problem', g, lv, f'? + {dur} = {tstr(eh, em)}', dig(ans),
              calc=dict(end=[eh, em], d=dh_ * 60 + dm), read=f'{act} lasts {dur}. It ends at {tstr(eh, em)}. What time does it start?',
              mistakes=f'{tstr(*add_min(eh, em, dh_ * 60 + dm))}: counted on, not back.', say='Count back from the end time.',
              stuck='Count back the hours first, then the minutes.', ell=f'Say: "It starts at {ans}."', tier2='Count back with a geared clock.',
              steps=([('Count back 1 hour.', tstr(*add_min(eh, em, -60)))] if dh_ else []) + [(f'Count back {dm} minutes.', ans), (f'It starts at {ans}.', ans)], focus=False)


TASKS = [('Write your name: 30 ___', 'seconds'), ('5 star jumps: 10 ___', 'seconds'),
         ('Sleep at night: 9 ___', 'hours'), ('Brush your teeth: 2 ___', 'minutes'),
         ('A school day: 6 ___', 'hours'), ('Eat lunch: 20 ___', 'minutes'), ('A football game: 90 ___', 'minutes')]
SEC = {'seconds': 1, 'second': 1, 'minutes': 60, 'minute': 60, 'hours': 3600, 'hour': 3600, 'days': 86400, 'day': 86400, 'week': 604800, 'weeks': 604800}


def time_unit(g, lv, rng, title=''):
    if sup(lv):
        s, u = rng.choice(TASKS)
        opts = ['seconds', 'minutes', 'hours']
        return mk('time_unit', g, lv, s, circle([big(o) for o in opts], opts.index(u)), calc=dict(task=s),
                  mistakes='Chose a unit that is far too long or too short.', say='Seconds are very short, hours are long.',
                  stuck='Act it out and count: is it seconds, minutes or hours?', ell='Clap 1 second. Show a 1 minute timer.',
                  tier2='Sort activity cards into seconds, minutes and hours.', steps=[('How long does it take?', ''), ('Pick the unit that makes sense.', ''), ('Circle it.', u)])
    pairs = [(f'{rng.randint(61, 99)} seconds', '1 minute'), (f'{rng.randint(61, 119)} minutes', '1 hour'), ('2 hours', f'{rng.choice([100, 110, 130])} minutes'),
             ('3 days', f'{rng.choice([70, 80])} hours'), ('1 week', f'{rng.choice([6, 8, 10])} days'), ('1 day', f'{rng.choice([20, 30])} hours')]
    a, b = rng.choice(pairs)
    texts = [a, b]; rng.shuffle(texts)
    vals = [_secs(t) for t in texts]
    want = rng.choice(['longer', 'shorter'])
    r = vals.index(max(vals) if want == 'longer' else min(vals))
    return mk('time_unit', g, lv, f'Circle the {want} time.', circle([big(t) for t in texts], r), calc=dict(want=want, texts=texts),
              mistakes='Compared the numbers only; the units are different.', say='Change to the same unit: 1 minute = 60 seconds, 1 hour = 60 minutes, 1 day = 24 hours.',
              stuck='Write both in the smaller unit.', ell='Say the facts: "60 seconds in a minute".', tier2='Use a time-units ladder (seconds, minutes, hours, days, weeks).',
              steps=[('Write both in the same unit.', ''), ('Compare.', ''), (f'Circle the {want}.', texts[r])])


def _secs(t):
    v, u = re.match(r'(\d+) (\w+)', plain(t)).groups()
    return int(v) * SEC[u]


def _fact(skill, g, lv, rng, p, ans, unit, f_say, steps, mis, pic='', calc=None, min_h=None):
    return mk(skill, g, lv, p, dig(ans, unit), pic, calc=calc or {}, read=p.replace('?', 'how many').replace(' = ', ' equals '),
              mistakes=mis, say=f_say, stuck='Use the time facts ladder: ' + f_say, ell=f'Say: "{f_say}"', tier2='Use a calendar or a clock to count.',
              steps=steps, min_h=min_h)


def ymd(g, lv, rng, title=''):
    if sup(lv):
        k = rng.randint(1, 2)
        pic = D.cells_strip(7 * k, 7, labels=['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'] * k)
        return _fact('ymd', g, lv, rng, f'How many days are in {k} week{"s" if k > 1 else ""}?', 7 * k, 'days', '1 week = 7 days.',
                     [('1 week = 7 days.', '7'), (f'Count the days.', f'{" + ".join(["7"] * k)} = {7 * k}'), (f'{7 * k} days.', f'{7 * k} days')],
                     f'{k}: wrote the weeks.', pic, dict(q='days', weeks=k), 22)
    f = rng.choice(['weeks', 'years', 'wd'])
    if f == 'weeks':
        k = rng.randint(2, 5); p, ans, u = f'{k} weeks = ? days', 7 * k, 'days'
        st = [('1 week = 7 days.', '7'), (f'{k} × 7.', f'{k} × 7 = {7 * k}'), (f'{7 * k} days.', f'{7 * k} days')]
        calc = dict(q='days', weeks=k)
    elif f == 'years':
        k = rng.randint(1, 3); p, ans, u = f'{k} year{"s" if k > 1 else ""} = ? months', 12 * k, 'months'
        st = [('1 year = 12 months.', '12'), (f'{k} × 12.', f'{k} × 12 = {12 * k}'), (f'{12 * k} months.', f'{12 * k} months')]
        calc = dict(q='months', years=k)
    else:
        k, dd = rng.randint(1, 3), rng.randint(1, 6); p, ans, u = f'{k} week{"s" if k > 1 else ""} and {dd} days = ? days', 7 * k + dd, 'days'
        st = [(f'{k} week{"s" if k > 1 else ""} = {7 * k} days.', f'{7 * k}'), (f'Add {dd} days.', f'{7 * k} + {dd} = {7 * k + dd}'), (f'{7 * k + dd} days.', f'{7 * k + dd} days')]
        calc = dict(q='days', weeks=k, days=dd)
    return _fact('ymd', g, lv, rng, p, ans, u, '1 week = 7 days. 1 year = 12 months.', st, f'{ans - 1 if f != "years" else 10 * k}: used the wrong fact or miscounted.', calc=calc)


def days_hours(g, lv, rng, title=''):
    if sup(lv):
        pic = D.cells_strip(24, 12, alt=lambda i: i < 6 or i >= 18, ch=40)
        return _fact('days_hours', g, lv, rng, 'How many hours are in 1 day?', 24, 'hours', '1 day = 24 hours.',
                     [('Count the boxes: 1 box is 1 hour.', '12 + 12'), ('1 day = 24 hours.', '24 hours')], '12: counted only the day or the night.', pic, dict(q='hours', days=1), 22)
    f = rng.choice(['d2h', 'h2d', 'span'])
    if f == 'd2h':
        k = rng.randint(2, 3); p, ans, u = f'{k} days = ? hours', 24 * k, 'hours'; calc = dict(q='hours', days=k)
        st = [('1 day = 24 hours.', '24'), (f'{k} × 24.', f'{" + ".join(["24"] * k)} = {24 * k}'), (f'{24 * k} hours.', f'{24 * k} hours')]
    elif f == 'h2d':
        k = rng.randint(2, 4); p, ans, u = f'{24 * k} hours = ? days', k, 'days'; calc = dict(q='days', hours=24 * k)
        st = [('1 day = 24 hours.', '24'), (f'How many 24s make {24 * k}?', ', '.join(str(24 * i) for i in range(1, k + 1))), (f'{k} days.', f'{k} days')]
    else:
        a, b = rng.randint(6, 10), rng.randint(1, 5)
        p, ans, u = f'How many hours from {a} a.m. to {b} p.m.?', 12 - a + b, 'hours'; calc = dict(q='span', a=a, b=b + 12)
        st = [(f'From {a} a.m. to 12 noon.', f'{12 - a} hours'), (f'From 12 noon to {b} p.m.', f'{b} hours'), ('Add.', f'{12 - a} + {b} = {12 - a + b}')]
    return _fact('days_hours', g, lv, rng, p, ans, u, '1 day = 24 hours.', st, 'Used 10 or 12 hours in a day, or miscounted.', calc=calc)


def min_sec(g, lv, rng, title=''):
    if sup(lv):
        return _fact('min_sec', g, lv, rng, 'How many seconds are in 1 minute?', 60, 'seconds', '1 minute = 60 seconds.',
                     [('The second hand goes all the way round once.', ''), ('That is 60 seconds.', '60')], '100: thought 1 minute is 100 seconds.', calc=dict(q='s', minutes=1, seconds=0))
    f = rng.choice(['m2s', 'mix', 'back'])
    if f == 'm2s':
        k = rng.randint(2, 4); p, ans, u = f'{k} minutes = ? seconds', 60 * k, 'seconds'; calc = dict(q='s', minutes=k, seconds=0)
        st = [('1 minute = 60 seconds.', '60'), (f'{k} × 60.', f'{k} × 60 = {60 * k}'), (f'{60 * k} seconds.', f'{60 * k} seconds')]
    elif f == 'mix':
        s = rng.randint(1, 11) * 5; p, ans, u = f'1 minute and {s} seconds = ? seconds', 60 + s, 'seconds'; calc = dict(q='s', minutes=1, seconds=s)
        st = [('1 minute = 60 seconds.', '60'), (f'Add {s}.', f'60 + {s} = {60 + s}'), (f'{60 + s} seconds.', f'{60 + s} seconds')]
    else:
        s = rng.randint(1, 11) * 5; p, ans, u = f'{60 + s} seconds = 1 minute and ? seconds', s, 'seconds'; calc = dict(q='left', total=60 + s)
        st = [('1 minute = 60 seconds.', '60'), ('Take away 60.', f'{60 + s} − 60 = {s}'), (f'{s} seconds left.', f'{s} seconds')]
    return _fact('min_sec', g, lv, rng, p, ans, u, '1 minute = 60 seconds.', st, 'Used 100 seconds in a minute.', calc=calc)


# ---------------------------------------------------------------- earlier grades (review)
def rv_longer(g, lv, rng, title=''):
    kind = rng.choice(['pencil', 'ribbon', 'straw'])
    want = rng.choice(['longer', 'shorter'])
    a, b = rng.sample([5, 7, 9, 11, 13], 2)
    opts = [D.strip_opt(a, 14, 0, kind), D.strip_opt(b, 14, 0, kind)]
    r = [a, b].index(max(a, b) if want == 'longer' else min(a, b))
    return mk('rv_longer', g, lv, f'Circle the {want} {kind}.', circle(opts, r, stack=True), calc=dict(want=want, pic=True),
              mistakes='Picked the other one.', say='They start at the same line. Which one goes further?', stuck='Lay two real objects side by side.',
              ell=f'Say: "{want}".', tier2='Compare real pencils.', steps=[('They start at one line.', ''), ('Look at the ends.', ''), (f'Circle the {want}.', '')], min_h=30)


def rv_taller(g, lv, rng, title=''):
    want = rng.choice(['taller', 'shorter'])
    a, b = rng.sample(range(2, 8), 2)
    opts = [D.tower(a), D.tower(b)]
    r = [a, b].index(max(a, b) if want == 'taller' else min(a, b))
    return mk('rv_taller', g, lv, f'Circle the {want} tower.', circle(opts, r), calc=dict(want=want, towers=[a, b]),
              mistakes='Picked the other tower.', say='Both start on the ground. Look at the tops.', stuck='Build the towers with cubes.',
              ell=f'Say: "{want}".', tier2='Build two towers and stand them side by side.', steps=[('Both start on the ground.', ''), ('Look at the tops.', ''), (f'Circle the {want}.', '')], min_h=35)


def rv_cubes(g, lv, rng, title=''):
    n = rng.randint(3, 6) if sup(lv) else rng.randint(4, 9)
    pic = D.svg(0, 0, '') if False else I.svg.pencil_cubes(n, 34)
    return mk('rv_cubes', g, lv, 'How many cubes long?', dig(n), pic, calc=dict(),
              mistakes=f'{n - 1} or {n + 1}: missed a cube or counted one twice.', say='Count the cubes under the pencil.', stuck='Touch each cube.',
              ell=f'Say: "{n} cubes long."', tier2='Measure a real pencil with cubes.', steps=[('Touch each cube and count.', f'1 … {n}'), (f'It is {n} cubes long.', str(n))], min_h=20)


def rv_heavier(g, lv, rng, title=''):
    heavy, light = rng.choice([('melon', 'apple'), ('brick', 'feather'), ('book', 'leaf'), ('ball', 'feather'), ('brick', 'ball')])
    left_heavy = rng.random() < .5
    L, R = (heavy, light) if left_heavy else (light, heavy)
    pic = D.balance(L, R, 'left' if left_heavy else 'right')
    opts = [f'the {L}', f'the {R}']
    return mk('rv_heavier', g, lv, 'Which is heavier?', {'type': 'choice', 'options': opts, 'right': 0 if left_heavy else 1}, pic,
              calc=dict(sides=[L, R]), mistakes='Picked the side that is up: the heavier side goes down.', say='The heavier side goes down.',
              stuck='Use a real balance with two objects.', ell='Show with your hands: heavy goes down.', tier2='Hold one object in each hand.',
              steps=[('Look at the balance.', ''), ('The heavier side goes down.', ''), (f'The {heavy} is heavier.', f'the {heavy}')], min_h=35)


def rv_balance(g, lv, rng, title=''):
    n = rng.randint(2, 5) if sup(lv) else rng.randint(3, 9)
    th = rng.choice(['apple', 'ball', 'book'])
    pic = D.balance(th, 'cubes', 'level', cubes=n)
    return mk('rv_balance', g, lv, f'How many cubes balance the {th}?', dig(n), pic, calc=dict(),
              mistakes=f'{n - 1} or {n + 1}: a counting slip.', say='The balance is level. Count the cubes.', stuck='Touch each cube.',
              ell=f'Say: "{n} cubes."', tier2='Balance a real object with cubes.', steps=[('The balance is level.', ''), ('Count the cubes.', f'1 … {n}'), (f'{n} cubes.', str(n))], min_h=35)


def rv_kg(g, lv, rng, title=''):
    hi = 5 if sup(lv) else 10
    k = rng.randint(1, hi - 1)
    pic = D.weigh_pic(0, hi, hi, k, 'all', 'kg', rng.choice(['box', 'bag']), lab=lambda v: D.fmt(v))
    return mk('rv_kg', g, lv, 'What is the mass in kg?', dig(k, 'kg'), pic, calc=dict(unit='kg'),
              mistakes=f'{k + 1}: read the next number.', say='Read the number the arrow points to.', stuck='Count 1, 2, 3 … to the arrow.',
              ell=f'Say: "{k} kilograms."', tier2='Read a real scale together.', steps=[('Find the arrow.', ''), ('Read the number under it.', str(k)), (f'It is {k} kg.', f'{k} kg')], min_h=30)


def rv_full(g, lv, rng, title=''):
    want = rng.choice(['full', 'empty', 'half full'])
    lv_ = [1, 0, .5]; rng.shuffle(lv_)
    opts = [D.glass(x) for x in lv_]
    r = lv_.index({'full': 1, 'empty': 0, 'half full': .5}[want])
    return mk('rv_full', g, lv, f'Circle the {want} glass.', circle(opts, r), calc=dict(want=want, levels=lv_),
              mistakes='Mixed up full, half full and empty.', say='Full: to the top. Empty: nothing in it.', stuck='Fill a real cup.',
              ell=f'Say: "{want}".', tier2='Fill and empty real cups with water or sand.', steps=[('Look at the water in each glass.', ''), (f'Find the {want} one.', ''), ('Circle it.', '')], min_h=30)


HOLD = {'spoon': 1, 'cup': 2, 'bottle': 3, 'teapot': 4, 'bucket': 5, 'bath': 6}


def rv_holds(g, lv, rng, title=''):
    want = rng.choice(['more', 'less'])
    a, b = rng.sample(list(HOLD), 2)
    while abs(HOLD[a] - HOLD[b]) < 2: a, b = rng.sample(list(HOLD), 2)
    opts = [D.container(a), D.container(b)]
    r = [HOLD[a], HOLD[b]].index(max(HOLD[a], HOLD[b]) if want == 'more' else min(HOLD[a], HOLD[b]))
    return mk('rv_holds', g, lv, f'Circle the one that holds {want}.', circle(opts, r), calc=dict(want=want, things=[a, b]),
              mistakes='Picked the other one.', say='Which one can you pour more water into?', stuck='Pour water from one into the other.',
              ell=f'Say: "holds {want}".', tier2='Pour real water between containers.', steps=[('Think: which is bigger inside?', ''), (f'It holds {want}.', ''), ('Circle it.', '')], min_h=30)


def rv_litres(g, lv, rng, title=''):
    maxv = 5 if sup(lv) else 10
    n = maxv
    k = rng.randint(1, maxv - 1)
    labs = list(range(1, n + 1)) if sup(lv) else list(range(2, n + 1, 2))
    pic = D.jug(k, maxv, n, labs, unit='L')
    return mk('rv_litres', g, lv, 'How many liters?', dig(k, 'L'), pic, calc=dict(unit='L'),
              mistakes=f'{k + 1}: read the next mark.', say='Read the mark at the top of the water.', stuck='Count the marks up from the bottom.',
              ell=f'Say: "{k} liters."', tier2='Fill a pitcher 1 liter at a time.', steps=_scale_steps(0, maxv, n, k, 'L', 'the top of the water'), min_h=40)


def rv_oclock(g, lv, rng, title=''):
    h = rng.randint(1, 11)
    m = 0 if sup(lv) or g in ('PK', 'K') and rng.random() < .6 else 30
    if sup(lv):
        opts, r, times = _clock_opts(h, m, g, lv, rng, 2)
        return mk('rv_oclock', g, lv, f'Circle {tstr(h, m)}.', circle(opts, r), calc=dict(want=tstr(h, m)),
                  mistakes='The other clock: the hands are the wrong way round or the hour is wrong.', say="O'clock: the long hand points to 12.",
                  stuck="Show o'clock on a clock.", ell=f'Say: "{h} o\'clock."', tier2='Make the time on a geared clock.',
                  steps=[("O'clock: the minute hand points to 12.", '12'), (f'The hour hand points to {h}.', str(h)), ('Circle that clock.', tstr(h, m))], min_h=45)
    ans = tstr(h, m)
    return mk('rv_oclock', g, lv, 'What time is it?', dig(ans), D.clock(h, m, key=key_clock(g, lv)), calc=dict(),
              mistakes=f'{tstr(h % 12 + 1, m)}: read the next number for the hour.' if m else f'12:{h * 5:02d}: read the hands the wrong way round.',
              say="The short blue hand shows the hour. The long red hand: o'clock at 12, half past at 6.", stuck='Show the time on a geared clock.',
              ell=f'Say: "It is {ans}."', tier2='Make o\'clock and half past times on a clock.',
              steps=[('Read the hour hand.', str(h)), ('Read the minute hand.', f'{m} minutes'), (f'It is {ans}.', ans)], min_h=45)


def rv_time(g, lv, rng, title=''):
    h = rng.randint(1, 11)
    m = rng.choice([0, 30]) if sup(lv) else rng.choice([15, 30, 45, 15, 45, 10, 20])
    ans = tstr(h, m)
    return mk('rv_time', g, lv, 'What time is it?', dig(ans), D.clock(h, m, key=key_clock(g, lv)), calc=dict(),
              mistakes=(f'{tstr(h % 12 + 1, m)}: read the next hour. ' if m > 30 else '') + f'{h}:{m // 5:02d}: read the number under the minute hand.',
              say='Quarter past: 15 minutes. Half past: 30. Quarter to: 45.', stuck='Count in 5s round to the minute hand.',
              ell=f'Say: "It is {ans}."', tier2='Fold a paper circle into quarters to show past and to.',
              steps=[('Read the hour hand.', str(h)), ('Count the minutes in 5s.', f'{m} minutes'), (f'It is {ans}.', ans)], min_h=45)


def rv_coins(g, lv, rng, title=''):
    return count_money(g, lv, rng, title)


GEN = {k: globals()[k] for k in SKILLS if k in globals()}
GEN['table'] = table_q


def make(skill, grade, level, rng, title=''):
    if skill not in GEN: raise NotImplementedError(skill)
    it = GEN[skill](grade, level, rng, title)
    it['skill'] = skill if skill not in ('time_problem',) else it['skill']
    return it


# what an earlier grade's content looks like, per domain (review)
REV = {'length': {'PK': ['rv_longer', 'rv_taller'], 'K': ['rv_cubes', 'rv_longer'], 'G1': ['ruler_cm', 'ruler_cm', 'rv_cubes'], 'G2': ['ruler_cm_mm', 'tape_m_cm']},
       'mass': {'PK': ['rv_heavier'], 'K': ['rv_balance', 'rv_heavier'], 'G1': ['rv_kg', 'rv_balance'], 'G2': ['scale_g', 'cmp_mass']},
       'capacity': {'PK': ['rv_full'], 'K': ['rv_holds', 'rv_full'], 'G1': ['rv_litres', 'rv_holds'], 'G2': ['jug_ml', 'cmp_cap']},
       'time': {'K': ['rv_oclock'], 'G1': ['rv_time', 'rv_time', 'rv_oclock'], 'G2': ['time', 'duration']},
       'money': {'G1': ['rv_coins'], 'G2': ['count_money', 'change']}}


def review(domain, grade, level, rng):
    opts = REV.get(domain, {}).get(grade)
    if not opts: raise NotImplementedError(f'{domain} {grade}')
    sk = rng.choice(opts)
    it = GEN[sk](grade, level, rng, '')
    if sk == 'rv_coins' or (sk == 'count_money' and grade != 'G2'): it['skill'] = 'rv_coins'
    return it


# ---------------------------------------------------------------- solve: work the answer out again
def _f(s): return float(s)


def _texts(svg, cls):
    return [(float(x), float(y), re.sub(r'<[^>]+>', '', t)) for x, y, t in
            re.findall(rf'<text class="{cls}"[^>]*?x="([-\d.]+)" y="([-\d.]+)"[^>]*>(.*?)</text>', svg)]


def _num(t):
    m = re.search(r'([\d,]+(?:\.\d+)?)', t)
    return float(m.group(1).replace(',', ''))


def _xextent(g):
    xs = []
    for m in re.finditer(r'<rect[^>]*?x="([-\d.]+)"[^>]*?width="([\d.]+)"', g): xs += [float(m.group(1)), float(m.group(1)) + float(m.group(2))]
    for m in re.finditer(r'points="([^"]+)"', g): xs += [float(p.split(',')[0]) for p in m.group(1).split()]
    for m in re.finditer(r'<circle[^>]*?cx="([-\d.]+)"[^>]*?r="([\d.]+)"', g): xs += [float(m.group(1)) - float(m.group(2)), float(m.group(1)) + float(m.group(2))]
    for m in re.finditer(r'<ellipse[^>]*?cx="([-\d.]+)"[^>]*?rx="([\d.]+)"', g): xs += [float(m.group(1)) - float(m.group(2)), float(m.group(1)) + float(m.group(2))]
    return min(xs), max(xs)


def _ruler_read(svg):
    """(length, start) of the object in the ruler's label units, read from the drawing."""
    labs = _texts(svg, 'rl')
    (x0, _, t0), (x1, _, t1) = labs[0], labs[-1]
    ppu = (x1 - x0) / (_num(t1) - _num(t0))
    g = re.search(r'<g class="obj">(.*?)</g>', svg, re.S).group(1)
    a, b = _xextent(g)
    return round((b - a) / ppu, 3), round((a - x0) / ppu + _num(t0), 3)


def _hands(svg):
    """(h, m) read from the shared clock's hands (minute hand red, hour hand blue, center 100, 100)."""
    from clock import HOUR_COL, MIN_COL
    def ang(col):
        x, y = re.search(rf'<line x1="100" y1="100" x2="([-\d.]+)" y2="([-\d.]+)" stroke="{col}"', svg).groups()
        return math.degrees(math.atan2(float(x) - 100, 100 - float(y))) % 360
    m = round(ang(MIN_COL) / 6) % 60
    h = round((ang(HOUR_COL) - m * .5) / 30) % 12
    return (h or 12), m


def _scale_read(svg):
    labs = [t for t in _texts(svg, 'sl') if re.search(r'\d', t[2])]      # not the unit written once at the end
    (x0, _, t0), (x1, _, t1) = labs[0], labs[-1]
    px = float(re.search(r'class="ptr" points="([-\d.]+),', svg).group(1))
    off = re.search(r'<svg x="([-\d.]+)" y="[-\d.]+" width="[\d.]+" height="[\d.]+" viewBox="0 0 [\d.]+ [\d.]+">[^<]*<line x1="50"', svg)
    return _num(t0) + (px - x0) / (x1 - x0) * (_num(t1) - _num(t0))


def _jug_read(svg):
    labs = [(float(y), t) for y, t in re.findall(r'class="jl" data-y="([-\d.]+)"[^>]*>(.*?)</text>', svg)]
    (ya, ta), (yb, tb) = labs[0], labs[-1]
    bot = ya + (yb - ya) * _num(ta) / (_num(ta) - _num(tb)) if False else None
    wy = float(re.search(r'class="water" x="[\d.]+" y="([-\d.]+)"', svg).group(1)) if 'class="water"' in svg else None
    va, vb = _num(ta), _num(tb)
    if wy is None: return 0
    return va + (wy - ya) / (yb - ya) * (vb - va)


def _coins(svg):
    tot = 0
    for t in re.findall(r'class="cn"[^>]*>(.*?)</text>', svg):
        tot += int(t[3:]) * 100 if t.startswith('QR') else int(t.split()[0])
    return tot


def _grid_perim(svg):
    tot = 0
    for x1, y1, x2, y2, c in re.findall(r'class="gp" x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"[^>]*data-cell="(\d+)"', svg):
        tot += math.hypot(float(x2) - float(x1), float(y2) - float(y1)) / float(c)
    return round(tot)


def _fmtn(v):
    v = round(v, 6)
    return f'{int(v):,}' if v == int(v) else f'{v:g}'


def solve(it):
    sk, c, a, pic = it['skill'], it['calc'], it['answer'], it.get('picture', '')
    opts = a.get('options', [])
    if sk in ('ruler_cm', 'ruler_in', 'ruler_mm', 'tape_m_cm'):
        L, _ = _ruler_read(pic)
        if sk == 'ruler_mm' and c['mult'] == 10 and not _texts(pic, 'rl')[1][2] == '10': L *= 10
        return _fmtn(round(L))
    if sk == 'ruler_cm_mm':
        L, _ = _ruler_read(pic)
        if c['form'] == 'cm': return _fmtn(round(L))
        cm, mm = int(L + 1e-6), round((L - int(L + 1e-6)) * 10)
        return opts.index(f'{cm} cm and {mm} mm')
    if sk == 'nearest':
        L, _ = _ruler_read(pic); return _fmtn(math.floor(L + .5))
    if sk in ('cmp_len', 'rv_longer') and c.get('pic'):
        lens = []
        for o in opts:
            if 'class="rl"' in o: lens.append(_ruler_read(o)[0])
            else:
                g = re.search(r'<g class="obj">(.*?)</g>', o, re.S).group(1); x0, x1 = _xextent(g); lens.append(x1 - x0)
        return lens.index(max(lens) if c['want'] == 'longer' else min(lens))
    if sk in ('cmp_len', 'choose_unit') and 'texts' in c:
        v = [_len_cm(t) for t in c['texts']]
        return v.index(max(v) if c['want'] in ('longer', 'longest') else min(v))
    if sk == 'choose_unit':
        s = SIZE_MM[c['thing']]; u = 'mm' if s < 10 else 'cm' if s < 1000 else 'm'
        return [plain(o) for o in opts].index(u)
    if sk == 'units_us':
        if 'thing' in c:
            u = {'pencil': 'inches', 'crayon': 'inches', 'door': 'feet', 'table': 'feet', 'football field': 'yards'}[c['thing']]
            return [plain(o) for o in opts].index(u)
        return _fmtn(c['k'] * (12 if c['a'] == 'foot' else 3))
    if sk.startswith('conv_'):
        k_ = {'conv_m_cm': 100, 'conv_cm_mm': 10, 'conv_mass': 1000, 'conv_cap': 1000, 'conv_money': 100}[sk]
        if c['kind'] == 'big':
            if pic and sk != 'conv_cm_mm': return _fmtn(sum(_num(t) for t in re.findall(r'fill="#1F4E8C" text-anchor="middle">([^<]+)<', pic)))
            return _fmtn(c['k'] * k_)
        if c['kind'] == 'mixed': return _fmtn(c['k'] * k_ + c['r'])
        return _fmtn(c['tot'] % k_)
    if sk in ('add_len', 'sub_len', 'addsub_mass', 'addsub_cap'):
        return _fmtn(c['a'] + c['b'] if c['op'] == '+' else c['a'] - c['b'])
    if sk in ('longer_by', 'shorter_by'):
        return _fmtn({'diff': c['a'] - c['b'], 'a': c['b'] + c['d'], 'b': c['a'] - c['d']}[c['unknown']])
    if sk == 'nl_jumps':
        st = int(_texts(pic, 'js')[0][2])
        return _fmtn(st + sum(int(t.replace('−', '-').replace('+', '')) for _, _, t in _texts(pic, 'jj')))
    if sk == 'mult_len': return _fmtn(c['n'] * c['e'])
    if sk == 'perim_grid': return _fmtn(_grid_perim(pic))
    if sk == 'perim_measure':
        return _fmtn(sum(int(t.split()[0]) for t in re.findall(r'font-weight="700" fill="#222" text-anchor="middle">(\d+ cm)</text>', pic)))
    if sk == 'perim_calc': return _fmtn(c['w'] * 2 + c['h'] * 2)
    if sk == 'table':
        d = {r[0]: int(r[1].split()[0]) for r in c['rows']}
        return _fmtn(d[c['q'][0]] if len(c['q']) == 1 else d[c['q'][0]] - d[c['q'][1]])
    if sk in ('scale', 'scale_g', 'rv_kg') or (sk == 'scale_kg'):
        v = _scale_read(pic)
        if c.get('to') == 'g': v *= 1000
        return _fmtn(round(v))
    if sk in ('jug_ml', 'jug_l', 'rv_litres'):
        v = _jug_read(pic)
        labs = re.findall(r'class="jl"[^>]*>(.*?)</text>', pic)
        if c['unit'] == 'mL' and labs[-1].endswith(' L'): v *= 1000
        return _fmtn(round(v))
    if sk in ('cmp_mass', 'cmp_cap'):
        if 'texts' in c:
            v = [_mass_g(t) for t in c['texts']]
        elif sk == 'cmp_mass':
            v = [_num(re.search(r'<text[^>]*>(\d+ g)</text>', o).group(1)) for o in opts]
        else:
            v = [_jug_read(o) for o in opts]
        return v.index(max(v) if c['want'] == c['more'] else min(v))
    if sk in ('count_money', 'rv_coins'):
        tot = _coins(pic)
        return opts.index(money_txt(tot)) if a['type'] == 'choice' else _fmtn(tot)
    if sk in ('add_money', 'sub_money'):
        if 'a' in c and isinstance(c['a'], list):
            x, y = c['a'][0] * 100 + c['a'][1], c['b'][0] * 100 + c['b'][1]
            return opts.index(money_txt(x + y if c['op'] == '+' else x - y))
        return _fmtn(c['a'] + c['b'] if c['op'] == '+' else c['a'] - c['b'])
    if sk == 'change':
        v = c['paid'] - c['price']
        return opts.index(money_txt(v)) if a['type'] == 'choice' else _fmtn(v)
    if sk in ('time', 'rv_time') or (sk == 'rv_oclock' and a['type'] == 'digits'):
        return tstr(*_hands(pic))
    if sk in ('digital', 'rv_oclock'):
        h, m = map(int, c['want'].split(':'))
        return [_hands(o) for o in opts].index((h, m))
    if sk == 'ampm':
        if 'ev' in c:
            h24 = {e: h for e, h, _ in EVENTS}[c['ev']]
            return [plain(o) for o in opts].index('a.m.' if h24 < 12 else 'p.m.')
        def mins(t):
            hh, mm, ap = re.match(r'(\d+):(\d+) (a\.m\.|p\.m\.)', t).groups()
            return (int(hh) % 12 + (12 if ap == 'p.m.' else 0)) * 60 + int(mm)
        v = [mins(t) for t in c['texts']]
        return v.index(min(v) if c['want'] == 'earliest' else max(v))
    if sk in ('duration', 'time_problem', 'start_end'):
        if 'start' in c:
            return tstr(*add_min(c['start'][0], c['start'][1], c['d']))
        if 'end' in c:
            return tstr(*add_min(c['end'][0], c['end'][1], -c['d']))
        if pic and 'clock showing' in pic:
            (h1, m1), (h2, m2) = [_hands(s) for s in re.findall(r'<svg xmlns[^>]*class="aclock">.*?</svg>', pic, re.S)] or [tuple(c['t1']), tuple(c['t2'])]
        else:
            (h1, m1), (h2, m2) = c['t1'], c['t2']
        return _fmtn(((h2 % 12) * 60 + m2 - (h1 % 12) * 60 - m1) % 720)
    if sk == 'time_unit':
        if 'task' in c:
            words = {'name': 'seconds', 'star': 'seconds', 'Sleep': 'hours', 'Brush': 'minutes', 'school day': 'hours', 'lunch': 'minutes', 'football': 'minutes'}
            u = next(v for k, v in words.items() if k in c['task'])
            return [plain(o) for o in opts].index(u)
        v = [_secs(t) for t in c['texts']]
        return v.index(max(v) if c['want'] == 'longer' else min(v))
    if sk == 'ymd':
        return _fmtn(c['weeks'] * 7 + c.get('days', 0) if c['q'] == 'days' else c['years'] * 12)
    if sk == 'days_hours':
        if c['q'] == 'hours': return _fmtn(c['days'] * 24)
        if c['q'] == 'days': return _fmtn(c['hours'] // 24)
        return _fmtn(c['b'] - c['a'])
    if sk == 'min_sec':
        return _fmtn(c['total'] - 60 if c['q'] == 'left' else c['minutes'] * 60 + c['seconds'])
    if sk == 'rv_taller':
        t = c['towers']; return t.index(max(t) if c['want'] == 'taller' else min(t))
    if sk == 'rv_cubes': return _fmtn(pic.count('fill="#9ecbe8"'))
    if sk == 'rv_heavier':
        dy = re.search(r'<line x1="[\d.]+" y1="([\d.]+)" x2="[\d.]+" y2="([\d.]+)" stroke="#222" stroke-width="7"', pic).groups()
        return 0 if float(dy[0]) > float(dy[1]) else 1
    if sk == 'rv_balance': return _fmtn(pic.count('fill="#d62828"'))
    if sk == 'rv_full':
        return c['levels'].index({'full': 1, 'empty': 0, 'half full': .5}[c['want']])
    if sk == 'rv_holds':
        v = [HOLD[t] for t in c['things']]; return v.index(max(v) if c['want'] == 'more' else min(v))
    raise KeyError(sk)
