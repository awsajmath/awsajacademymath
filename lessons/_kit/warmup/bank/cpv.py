"""Counting and Place Value bank: the pilot's generators (items.cpv) behind the bank contract (bank/__init__.py)."""
from .. import items as I

SKILLS = {'howmany': 'How many? / write the number', 'compose': 'parts of a number in a ten frame',
          'moreless': '1, 10, 100 ... more or less', 'compare': 'circle the greater', 'order': 'circle the smallest',
          'seq': 'what comes next in a count', 'numline': 'the number at the arrow', 'partition': 'a missing part',
          'round': 'round to the nearest 10, 100 ...', 'times10': '× 10, 100, 1,000', 'oddone': 'the one that is different'}
REVIEW = {'placevalue': 'PK'}
DOMAIN_NAME = {'placevalue': 'Place value'}
GRADE_REVIEW = {'PK': 'howmany', 'K': 'howmany', 'G1': 'partition', 'G2': 'compare', 'G3': 'moreless', 'G4': 'round', 'G5': 'round'}


ROMAN = [(1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'), (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'), (10, 'X'),
         (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')]
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'zero ten twenty thirty forty fifty sixty seventy eighty ninety'.split()
SKILLS.update(roman='Roman numerals to a number', negative='negative numbers on a number line or thermometer',
              words='the number for the words')


def roman(n):
    out = ''
    for v, r in ROMAN:
        while n >= v: out += r; n -= v
    return out


def words(n):
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ('-' + ONES[n % 10] if n % 10 else '')
    if n < 1000: return ONES[n // 100] + ' hundred' + (' ' + words(n % 100) if n % 100 else '')
    if n < 10 ** 6: return words(n // 1000) + ' thousand' + (' ' + words(n % 1000) if n % 1000 else '')
    return words(n // 10 ** 6) + ' million' + (' ' + words(n % 10 ** 6) if n % 10 ** 6 else '')


def skill_of(title, grade):
    t = title.lower()
    if 'roman' in t: return 'roman'
    if 'negative' in t or 'through zero' in t or 'integers' in t: return 'negative'
    if 'words' in t: return 'words'
    return I.skill_of(title)


def _roman_card(r, size=34):
    w = 40 + 26 * len(r)
    return I.svg._svg(w, 76, f'<rect x="3" y="3" width="{w - 6}" height="70" rx="10" fill="#fff8e6" stroke="#222" stroke-width="2.5"/>'
                             f'<text x="{w / 2}" y="51" font-family="Georgia, serif" font-size="{size}" font-weight="700" text-anchor="middle" letter-spacing="3">{r}</text>')


def _thermo(lo, hi, at):
    """A vertical thermometer scale from lo to hi in 1s, labels every 5, the level at `at`."""
    H, y0, x = 300, 20, 70
    Y = lambda v: y0 + H * (hi - v) / (hi - lo)
    b = f'<rect x="{x - 9}" y="{y0 - 8}" width="18" height="{H + 16}" rx="9" fill="#fff" stroke="#222" stroke-width="2.5"/>'
    b += f'<circle cx="{x}" cy="{y0 + H + 26}" r="20" fill="#d62828" stroke="#222" stroke-width="2.5"/>'
    b += f'<rect x="{x - 5}" y="{Y(at):.1f}" width="10" height="{y0 + H + 10 - Y(at):.1f}" fill="#d62828"/>'
    for v in range(lo, hi + 1):
        big_ = v % 5 == 0
        b += f'<line x1="{x + 9}" y1="{Y(v):.1f}" x2="{x + (26 if big_ else 18)}" y2="{Y(v):.1f}" stroke="#222" stroke-width="{2.4 if big_ else 1.4}"/>'
        if big_: b += f'<text x="{x + 32}" y="{Y(v) + 8:.1f}" font-family="Andika, sans-serif" font-size="24">{v}</text>'
    return I.svg._svg(150, y0 + H + 52, b)


def make(skill, grade, level, rng, title=''):
    sup = level == 'Support'
    if skill == 'roman':
        hi = 12 if grade == 'G2' or sup else 100 if grade == 'G3' else 1000
        n = rng.randint(2, hi) if hi <= 12 else rng.choice([rng.randint(13, 99), rng.randint(100, hi)] if hi > 100 else [rng.randint(13, hi)])
        r = roman(n)
        return I.item('roman', grade, level, 'What number is this?', I._digits(n), _roman_card(r), read=f'What number is {" ".join(r)}?',
                      mistakes='Added a smaller numeral before a bigger one (IV is 4, not 6).',
                      say='Read the numerals from the left. A smaller one before a bigger one is taken away.',
                      stuck='Write I = 1, V = 5, X = 10, L = 50, C = 100 on the board and match each letter.', calc=dict(roman=r))
    if skill == 'negative':
        if sup or grade in ('G3', 'G4') and rng.random() < .5:
            at = rng.randint(-9, -1)
            it = I.item('negative', grade, level, 'What is the temperature?', dict(I._digits(at), unit='°C'), _thermo(-10, 10, at),
                        read='What temperature does the thermometer show?', mistakes=f'{-at}: read up from 0 instead of down.',
                        say='Find 0. Below 0 the numbers are negative.', stuck='Count the marks down from 0: −1, −2, −3 …',
                        calc=dict(level=at))
            return it
        a = rng.randint(-12, -2); d = rng.randint(3, 9)
        return I.item('negative', grade, level, f'What is {d} less than {a + d}?', I._digits(a),
                      '', focus=False,
                      mistakes=f'{abs(a)}: forgot the minus sign.', say='Count back past zero.', stuck='Use a number line from −15 to 15.',
                      calc=dict(start=a + d, back=d))
    if skill == 'words':
        hi = {'K': 20, 'G1': 100, 'G2': 1000, 'G3': 10000}.get(grade, 1000000)
        if sup: hi = min(hi, 100)
        n = rng.randint(11 if hi <= 20 else 21, hi - 1)
        swap = int(str(n)[::-1]) if int(str(n)[::-1]) != n and str(n)[-1] != '0' else n + (10 if n + 10 < hi else -10)
        opts = sorted({n, swap, n + (1 if n % 10 != 9 else -1)}, key=lambda x: rng.random())
        return I.item('words', grade, level, f'Circle {words(n)}.', {'type': 'circle', 'options': [I.big(f'{x:,}') for x in opts], 'right': opts.index(n)},
                      read=f'Circle {words(n)}.', mistakes=f'{swap:,}: the digits swapped.', say='Read the words. Which part is the tens?',
                      stuck='Build the number with base 10 as you read each word.', calc=dict(nums=opts, n=n))
    if skill == 'oddone': return _oddone(grade, level, rng)
    return _distinct(I.cpv(skill, grade, level, I.bound_of(title, grade), rng, title), rng)


def review(domain, grade, level, rng):
    sk = GRADE_REVIEW[grade] if rng.random() < .6 else rng.choice(['howmany', 'compare', 'numline'] if grade not in ('PK', 'K') else ['howmany', 'compare'])
    if sk == 'oddone': return _oddone(grade, level, rng)
    return _distinct(I.cpv(sk, grade, level, I.bound_of('', grade), rng, ''), rng)


ODD_SIZES = (48, 58, 68)


def _oddone(grade, level, rng):
    """Three shapes: two of one kind and one of another. Each is drawn at its own size (three sizes), so no two options
    are the same picture and no shape stands out by size: only the kind is different."""
    kinds = rng.sample(['circ', 'tri', 'sq'] if level == 'Support' else ['circ', 'tri', 'sq', 'hex'], 2)
    opts_k = [kinds[0], kinds[0], kinds[1]]; rng.shuffle(opts_k)
    sizes = list(ODD_SIZES); rng.shuffle(sizes)
    return I.item('oddone', grade, level, 'Circle the one that is different.',
                  {'type': 'circle', 'options': [I.shape(k, s) for k, s in zip(opts_k, sizes)], 'right': opts_k.index(kinds[1])},
                  mistakes='Looked at the size only.', say='Big or small, a shape keeps its name. Which shape does not match?',
                  stuck='Point to each shape and say its name.', calc=dict(kinds=opts_k, sizes=sizes))


def _distinct(it, rng):
    """'Circle the smallest' draws its third number near the other two, so it can land on one of them. Draw that
    number again. Only an item with a repeat changes (and only then is the rng used)."""
    c = it.get('calc') or {}
    if it.get('skill') != 'order' or len(set(c.get('nums', []))) == len(c.get('nums', [])): return it
    nums = list(c['nums']); i = len(nums) - 1 - nums[::-1].index(next(x for x in nums if nums.count(x) > 1))
    lo = min(nums)
    while nums.count(nums[i]) > 1:
        nums[i] = lo + rng.randint(1, 9) if lo >= 1 else rng.randint(1, 10)
    it['calc'] = dict(c, nums=nums)
    it['answer'] = dict(it['answer'], options=[I.big(f'{x:,}') for x in nums], right=nums.index(min(nums)))
    return it


def _num(v): return f'{v:,}' if v >= 1000 else str(v)


def count_picture(svg_s):
    """What a base 10 or counter picture shows, counted from the drawing itself: flats x 100 + rods x 10 + cubes,
    or the counters (red and yellow circles). None when the picture is neither."""
    import re
    rects = re.findall(r'<rect x="[^"]*" y="[^"]*" width="([\d.]+)" height="([\d.]+)" fill="(#[0-9a-f]+)"', svg_s or '')
    flats = sum(1 for w, h, f in rects if f == '#8cc63f')
    rods = sum(1 for w, h, f in rects if f == '#f2c300' and float(h) > 3 * float(w))
    cubes = sum(1 for w, h, f in rects if f == '#d62828' and abs(float(w) - float(h)) < .5)
    if flats or rods or cubes: return 100 * flats + 10 * rods + cubes
    circ = re.findall(r'<circle [^>]*fill="(#d62828|#f2c300)"', svg_s or '')
    return len(circ) or None


def solve(it):
    c, sk = it['calc'], it['skill']
    if sk == 'howmany' and it.get('picture') and count_picture(it['picture']) is not None and 'digits' not in c:
        return _num(count_picture(it['picture']))           # count what the picture shows
    if sk == 'compose' and it.get('picture') and count_picture(it['picture']):
        return _num(count_picture(it['picture']))
    if sk == 'howmany':
        if 'n' in c: return _num(c['n'])
        if 'digits' in c: return _num(int(c['digits']))
        return _num(c['h'] * 100 + c['t'] * 10 + c['o'])
    if sk == 'compose': return _num(c['a'] + c['b'])
    if sk == 'moreless': return _num(c['n'] + (c['d'] if c['more'] else -c['d']))
    if sk in ('compare', 'order'):
        v = max(c['nums']) if c['want'] == 'max' else min(c['nums'])
        return c['nums'].index(v)
    if sk == 'seq':
        a, b, x = c['shown']; return _num(x + (b - a))
    if sk == 'numline': return _num(c['lo'] + c['index'] * (c['hi'] - c['lo']) // c['ticks'])
    if sk == 'partition': return _num(c['n'] - sum(c['shown']))
    if sk == 'round':
        q, r = divmod(c['v'], c['to']); return _num((q + (1 if 2 * r >= c['to'] else 0)) * c['to'])
    if sk == 'times10': return _num(c['a'] * c['m'])
    if sk == 'roman':
        val = {'M': 1000, 'D': 500, 'C': 100, 'L': 50, 'X': 10, 'V': 5, 'I': 1}; r = c['roman']; t = 0
        for i, ch in enumerate(r):
            t += -val[ch] if i + 1 < len(r) and val[r[i + 1]] > val[ch] else val[ch]
        return _num(t)
    if sk == 'negative':
        return str(c['level']) if 'level' in c else str(c['start'] - c['back'])
    if sk == 'words': return c['nums'].index(c['n'])
    if sk == 'oddone':
        k = c['kinds']; return next(i for i, x in enumerate(k) if k.count(x) == 1)
    raise KeyError(sk)
