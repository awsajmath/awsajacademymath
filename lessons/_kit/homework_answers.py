#!/usr/bin/env python3
"""Is every answer on the homework, the Daily Warm-up and the Quick Facts right? (27 Dec 2026: a wrong homework answer must stop a publish.)

Each question in lessons/papers/*/*.json and lessons/papers/fluency/*.json is looked at in four ways:
  1. worked out: the answer is worked out from the question's own words and picture, and held against the key (work_out below);
  2. in itself:  the key, the printed key and the boxes say the same, and the steps end on it;
  3. its twins:  the same question on another paper has the same answer;
  4. the lesson: a question that is a copy of one of the lesson's own problems has the answer that the lesson's slide has.

  python3 lessons/_kit/homework_answers.py              lists each wrong one in plain words; ends with 1 when there is one
  python3 lessons/_kit/homework_answers.py --count      also says how many answers each way reached
  python3 lessons/_kit/homework_answers.py LESSON ...   only these lessons
After a fix run publish.py --write: the papers go live in lessons/bundles/."""
import collections, glob, html as H, json, os, re, sys
from fractions import Fraction as F
from multiprocessing import Pool

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
import copy_rules as CR
import true_sums as TS

SITE = os.path.dirname(B)
N = r'(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)'
FR = r'((?:\d+ )?\d+/\d+)'
AMT = r'((?:\d+ )?\d+/\d+|\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)'
ORD = {'1st': 0, '2nd': 1, '3rd': 2, '4th': 3, '5th': 4, '6th': 5}
FACES = {'cube': (6, 12, 8), 'rectangular prism': (6, 12, 8), 'cuboid': (6, 12, 8), 'triangular prism': (5, 9, 6), 'square pyramid': (5, 8, 5), 'pyramid': (5, 8, 5), 'square-based pyramid': (5, 8, 5), 'triangular pyramid': (4, 6, 4)}
SIDES = {'triangle': 3, 'square': 4, 'rectangle': 4, 'quadrilateral': 4, 'pentagon': 5, 'hexagon': 6, 'heptagon': 7, 'octagon': 8}
PER = {('second', 'minute'): 60, ('minute', 'hour'): 60, ('hour', 'day'): 24, ('day', 'week'): 7, ('month', 'year'): 12, ('day', 'year'): 365, ('second', 'hour'): 3600}
NAME = r'(?:[A-Z][a-z]+)'


def num(s): return TS._num(s)


def read(s):
    """the words of a prompt or choice: pictures out, one line."""
    s = str(s or ''); f = re.match(r'<[^>]*data-(?:fr|v)="([^"]+)"', s)
    if f and '<svg' not in s: return f[1]
    s = re.sub(r'(?s)<svg.*?</svg>', ' ', s)
    return re.sub(r'\s+', ' ', TS.plain(s) if '<' in s else H.unescape(s)).strip()


def amount(s):
    """an answer as a number: "1,250", "3 6/8", "7 cm", "QR 8 and 60 dh" (8.60), "−3"; None when it is not one."""
    s = re.sub(r'^(?:QR|\$|[a-h]\)|=|[a-z] =) ?', '', TS.tidy(read(s))).strip().rstrip('.')
    m = re.fullmatch(rf'([−-]?){AMT}(?: ?(?:[a-zA-Z²³°%]+|°C|square [a-z]+|cubic [a-z]+))?', s)
    if m and not re.search(r' (?:%s)s?$' % '|'.join(TS.PLACE), s):
        v = num(m[2]); return -v if v is not None and m[1] else v
    m = re.fullmatch(r'(\d+) and (\d+) dh', s)
    if m: return F(m[1]) + F(m[2]) / 100
    m = re.fullmatch(r'(\d+) tens? (?:and )?(\d+) ones?', s)
    if m: return F(m[1]) * 10 + F(m[2])
    m = re.fullmatch(r'\d+ [a-z]+', s); k = TS.side(TS.tokens(s)) if m else None
    if k and not k[2] and s.split()[1].rstrip('s') in TS.PLACE: return k[0]


def clock(s):
    """minutes after midnight of 7:35, 7:35 p.m., 22:25."""
    m = re.search(r'\b(\d{1,2}):(\d\d)(?: ?([ap])\.?m)?', s)
    if not m: return None
    h = int(m[1]) % 12 + (12 if m[3] == 'p' else 0) if m[3] else int(m[1])
    return h * 60 + int(m[2]), bool(m[3])


def blank(t):
    """the value that belongs in the one empty place of a number sentence, worked out; None when it is no such sentence."""
    t = re.sub(r'_[_ ]*_|☐|□', ' ? ', t); t = re.sub(r' +', ' ', t).strip()
    t = re.sub(r'^(?:[A-Z][a-z ]+[.:] )?', lambda m: '' if re.fullmatch(r'(?:Add|Subtract|Multiply|Divide|Complete|Find|Work it out|Take away|Find the missing number|Write the answer|Write the missing number|Add the parts|Use the grid|Use the counters|Double it|Find the answer|Complete the number sentence|Estimate)[.:] ', m[0]) else m[0], t)
    t = re.sub(r' (?:Circle(?: the answer)?|Use .*|Count.*)\.?$', '', t)
    if re.search(r'=\s*$', t): t += ' ?'
    if t.count('?') != 1 or t.count('=') != 1 or re.search(r'[A-Za-z]\w* \? ?[a-z]*\?|≈', t): return None
    t = TS.tidy(t); x = t.index('?')
    def gap(v):                                                    # left side minus right side when the empty place holds v
        s = t[:x] + str(v) + t[x + 1:]; T = TS.tokens(s)
        r = [i for i, k in enumerate(T) if k[0] == 'r']
        if len(r) != 1 or any(k[0] == 'x' for k in T): raise ValueError
        a, b = TS.side(T[:r[0]]), TS.side(T[r[0] + 1:])
        if not a or not b: raise ValueError
        if a[2] and b[2]:
            if len({TS.UNITS[u][0] for u in a[2] | b[2]}) > 1: raise ValueError
            return a[1] - b[1]
        if bool(a[2]) != bool(b[2]) and not a[3] and not b[3]: raise ValueError
        if len(a[2] | b[2]) > 1: raise ValueError
        return a[0] - b[0]
    try:
        g1, g2, g3 = gap(1), gap(2), gap(4)
        if g2 - g1 and (g3 - g2) == 2 * (g2 - g1): return 1 - g1 / (g2 - g1)          # + − × : a straight line
        if re.search(r'÷ \?', t):                                  # 12 ÷ ? = 3 : gap(v) = p/v + q
            p = 2 * (g1 - g2); q = g1 - p
            return -p / q if q and p / 4 + q == g3 else None
    except (ValueError, ZeroDivisionError): pass
    return None


def pick(good, C):
    """the place of the one choice for which good() is true."""
    try: k = [i for i, c in enumerate(C) if good(c)]
    except (TypeError, ValueError, AttributeError): return None
    return k[0] if len(k) == 1 else None


def size(c):
    """a choice as a number to compare: 3 L and 300 mL in one unit."""
    T = TS.tokens(TS.tidy(read(c))); s = TS.side(T) if T else None
    return None if not s else (s[1] if s[2] else s[0], next(iter({TS.UNITS[u][0] for u in s[2]}), None))


def number_word(s):
    """"five hundred sixty-four" is 564."""
    t = v = 0; W = re.findall(r'[a-z]+', s.lower().replace(' and ', ' ')); small = {**CR.SMALL, **CR.TENS}
    for w in W:
        if w in ('hundred',): v = (v or 1) * 100
        elif w in ('thousand', 'million'): t += (v or 1) * (1000 if w == 'thousand' else 10**6); v = 0
        elif w in small and w not in ('once', 'twice', 'first', 'second', 'third', 'fourth', 'fifth', 'sixth'): v += small[w]
        else: return None
    return t + v if W else None


def prime(n): return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))


def shape(c):
    """triangle, square, rectangle or circle, when a picture is that one shape."""
    m = re.findall(r'<polygon class="shp" points="([^"]+)"', c)
    if not m: return 'circle' if len(re.findall('<circle', c)) == 1 and 'class="shp-c"' in c else None
    P = [tuple(map(float, x.split(','))) for x in m[0].split()] if len(m) == 1 else []
    if len(P) == 3: return 'triangle'
    if len(P) != 4: return SHAPES.get(len(P))
    d = [((P[k][0] - P[k - 1][0]) ** 2 + (P[k][1] - P[k - 1][1]) ** 2) ** .5 for k in range(4)]
    u = [(P[k][0] - P[k - 1][0], P[k][1] - P[k - 1][1]) for k in range(4)]
    if any(abs(u[k][0] * u[k - 1][0] + u[k][1] * u[k - 1][1]) > .02 * d[k] * d[k - 1] for k in range(4)): return 'quadrilateral'
    return 'square' if max(d) - min(d) < 2 else 'rectangle'


SHAPES = {5: 'pentagon', 6: 'hexagon', 8: 'octagon'}


def picture(q, C):
    """the place of the right picture, for the questions whose pictures can be counted or measured."""
    def best(f, most):
        V = [f(c) for c in C]
        if None in V or 0 in V or len(set(V)) != len(V): return None
        return V.index(max(V) if most else min(V))
    m = re.fullmatch(r'circle the group with (more|fewer)', q)
    if m: return best(lambda c: len(re.findall('data-obj="', c)) or len(re.findall('<circle', c)), m[1] == 'more')
    m = re.fullmatch(r'circle the (longer|shorter|longest|shortest) (?:pencil|ribbon|straw|crayon)', q)
    if m: return best(lambda c: (lambda x: float(x[1]) if x else None)(re.search(r'<g class="obj"><rect x="[\d.]+" y="[\d.]+" width="([\d.]+)"', c)), m[1].startswith('long'))
    m = re.fullmatch(r'circle the ten frame with (\d+)', q)
    if m: return pick(lambda c: len(re.findall('data-cell="r"', c)) == int(m[1]), C)
    m = re.fullmatch(r'circle the (cube|cone|cylinder|sphere|rectangular prism|square pyramid|triangular prism)', q)
    if m: return pick(lambda c: re.findall('data-solid="([^"]+)"', c) == [m[1]], C)
    m = re.fullmatch(r'circle the (triangle|square|rectangle|circle|pentagon|hexagon)', q)
    if m and all(shape(c) for c in C): return pick(lambda c: shape(c) == m[1], C)
    m = re.fullmatch(r'circle the one with the (greater|smaller|larger) capacity', q)
    if m: return best(lambda c: len(re.findall('data-cup="', c)), m[1] != 'smaller')
    m = re.fullmatch(r'circle the (?:shape|bar) with (\d+)/(\d+) shaded', q)
    if m:
        def parts(c):
            W = re.findall(r'data-w="([\d.]+)"', c); P = re.findall(r'data-p="([su])"', c)
            return len(set(W)) == 1 and len(W) == len(P) == int(m[2]) and P.count('s') == int(m[1])
        return pick(parts, C)
    m = re.fullmatch(r'circle the shape that fits its hole', q)
    if m: return pick(lambda c: re.findall('data-hole="([^"]+)"', c) == re.findall('data-pc="([^"]+)"', c) != [], C)
    return None


def work_out(i):
    """(the right answer, how it was found) or None. The answer is a Fraction, a string, or ('choice', place)."""
    p = read(i.get('prompt')); say = re.sub(r'^Say: ?"?|"$', '', read(i.get('read_aloud'))); svg = str(i.get('svg') or '')
    extra = ' '.join(read(i.get(k)) for k in ('answer_line', 'work') if i.get(k)); C = i.get('choices') or []
    if TS.doubt(p) and not C: return None
    for t in (extra, (p + ' ' + extra).strip(), '' if extra and '=' in extra else p, p.split('. ')[-1] if '. ' in p else ''):
        if t and not re.search(r'\d r ?\d', str(i.get('answer'))) and not re.search(r'(?i)round|estimat|about|r \?|remainder|simplest', p + say):
            v = blank(t)
            if v is not None: return v, t
    q = re.sub(r'(?i) (?:circle|write|circle the (?:answer|number)|circle it|use [^.]*)\.?$', '', p).strip()
    a = lambda k: num(m[k])
    def is_(rx, s=q):
        nonlocal m
        m = re.fullmatch(rx, s.rstrip('.?= ').strip(), re.I); return m
    m = None; asks = q
    if is_(rf'(?:find |what is |write |the number )?{N} more than {N}(?: is)?'): return a(2) + a(1), asks
    if is_(rf'(?:find |what is |write |the number )?{N} (?:less|fewer) than {N}(?: is)?'): return a(2) - a(1), asks
    if is_(rf'(?:find )?double {N}(?: is)?'): return 2 * a(1), asks
    if is_(rf'(?:find )?(?:a )?half of {N}(?: is)?') or is_(rf'halve {N}'): return a(1) / 2, asks
    if is_(rf'(?:find )?(?:a|1|one) (?:quarter|fourth) of {N}'): return a(1) / 4, asks
    if is_(rf'(?:find )?(?:a|1|one) third of {N}'): return a(1) / 3, asks
    if is_(rf'(?:find )?{FR} of {N}'): return a(1) * a(2), asks
    if is_(rf'(?:find )?{N}% of {N}'): return a(1) * a(2) / 100, asks
    if is_(rf'(?:find|work out) (.+?[+−×÷] .+)') and TS.work(m[1]) is not None and not re.search('[a-z]', m[1]): return TS.work(m[1]), asks
    if is_(rf'{FR} of (?:a number|the whole) is {N}\. (?:find|what is) the (?:number|whole)'): return a(2) / a(1), asks
    if is_(rf'{N}% of (?:a number|the whole) is {N}\. (?:find|what is) the (?:number|whole)'): return a(2) * 100 / a(1), asks
    if is_(rf'round {N} to the nearest (whole number|tenth|hundredth|{N})') or is_(rf'round {N} to the nearest (one)'):
        u = {'whole number': F(1), 'one': F(1), 'tenth': F(1, 10), 'hundredth': F(1, 100)}.get(m[2].lower()) or a(2)
        return ((a(1) / u + F(1, 2)) // 1) * u, asks
    if is_(rf'(?:what is|write) the value of the (\d) in {N}'):
        whole, _, dec = m[2].replace(',', '').partition('.'); d = whole + dec
        if d.count(m[1]) == 1: k = d.index(m[1]); return F(int(m[1])) * F(10) ** (len(whole) - 1 - k), asks
    if is_(rf'(?:find |what is )?the (?:difference between|sum of|product of) {AMT} and {AMT}'):
        return (abs(a(1) - a(2)) if 'difference' in q.lower() else a(1) + a(2) if 'sum' in q.lower() else a(1) * a(2)), asks
    if is_(r'what (?:number )?comes (after|before) (\d[\d,]*)'): return a(2) + (1 if m[1].lower() == 'after' else -1), asks
    if is_(rf'({N}(?:, {N}){{2,}})\. what comes next') or is_(rf'({N}(?:, {N}){{2,}})'):
        n = [num(x) for x in re.findall(N, m[1])]; d = {y - x for x, y in zip(n, n[1:])}
        if len(d) == 1 and re.search(r'next|\?', p): return n[-1] + d.pop(), asks
    if is_(rf'how many (second|minute|hour|day|month)s are (?:in|there in) {N} (minute|hour|day|week|year)s?') and (m[1], m[3]) in PER: return a(2) * PER[m[1], m[3]], asks
    if is_(rf'write {FR} as a decimal') or is_(rf'write {N}% as a decimal'): return (a(1) / (100 if '%' in q else 1)), asks
    if is_(rf'write (\d+ (?:tenth|hundredth|thousandth)s?) as a (?:decimal|fraction)'):
        s = TS.side(TS.tokens(m[1])); return s[0], asks
    if is_(rf'write (\d+) ÷ (\d+) as a (?:decimal|fraction)'): return a(1) / a(2), asks
    if is_(r'how many (halves|thirds|fourths|quarters|fifths|sixths|eighths|tenths) (?:make|are in) 1 whole') : return 1 / TS.PLACE[{'halves': 'half'}.get(m[1].lower(), m[1].lower()[:-1])], asks
    if is_(rf'{N} ÷ {N}\. (?:circle )?how many (?:are )?left over'): return a(1) % a(2), asks
    if is_(rf'{N} (?:rows?|bags?|groups?|plates?|boxes|packs?) of {N}(?: [a-z]+)?\. (?:how many(?: [a-z]+)?(?: in all| altogether)?|area = \? ?[a-z ]*|{N} × {N})'): return a(1) * a(2), asks
    if is_(rf'(?:how many are in )?{N} (?:equal )?groups of {N}'): return a(1) * a(2), asks
    if is_(rf'{N} (?:rows?|bags?|groups?|boxes|packs?) of {N}(?: [a-z]+)?\. {N} are eaten\. (?:circle )?how many (?:[a-z]+ )?are left'): return a(1) * a(2) - a(3), asks
    if is_(rf'{N} (?:red|[a-z]+) and {N} (?:yellow|[a-z]+)\. (?:circle )?how many in all'): return a(1) + a(2), asks
    if is_(rf'(?:first )?{N}(?: [a-z]+)?(?:\. (?:then )?| and ){N} more(?: [a-z]+)?\. (?:circle )?how many(?: [a-z]+)*?(?: now| in all| altogether)?'): return a(1) + a(2), asks
    if is_(rf'(?:first )?{N}(?: [a-z]+)?\. (?:{N} go(?:es)? away|take away {N}|cross out {N})\. (?:circle )?how many(?: [a-z]+)*?(?: now| left)?'): return a(1) - num(m[2] or m[3] or m[4]), asks
    if is_(rf'{NAME} has {N} [a-z ]+\. {NAME} has {N} (?:more )?[a-z ]+\. (?:circle )?how many [a-z ]+ (?:do they have )?(?:in all|altogether)') and ' more' not in q: return a(1) + a(2), asks
    if is_(rf'{NAME} has {N} [a-z ]+\. {NAME} has {N} more(?: [a-z ]+ than {NAME})?\. (?:circle )?how many [a-z ]+ does {NAME} have'): return a(1) + a(2), asks
    if is_(rf'{NAME} has {N} [a-z ]+\. (?:{NAME}|she|he|they) (?:gets?|buys?) {N} more\. (?:circle )?how many(?: [a-z]+)? (?:now|in all|altogether)'): return a(1) + a(2), asks
    if is_(rf'(?:{NAME} has|there are) {N} [a-z ]+\. {NAME} gives away {N}\. (?:circle )?how many are left'): return a(1) - a(2), asks
    if is_(rf'share {N}(?: [a-zA-Z]+)? into {N} equal groups') or is_(rf'share {N}(?: [a-zA-Z]+)? (?:on|into|between|equally between) {N} [a-z]+\.[^.]*'): return a(1) / a(2), asks
    if is_(rf'{N} [a-z]+ in groups of {N}\. (?:circle )?how many groups'): return a(1) / a(2), asks
    if is_(rf'{N} ÷ {N}') and re.fullmatch(r'[\d,]+ r ?\d+', str(i.get('answer'))): return f'{TS.show(F(a(1) // a(2)))} r {TS.show(a(1) % a(2))}', asks
    if is_(r'(?:what|which) is (\d+)([²³])') or is_(r'(\d+)([²³])(?: =)?'): return a(1) ** (2 if m[2] == '²' else 3), asks
    if is_(r'([a-z]+(?:[ -][a-z]+)*)') and number_word(m[1]) is not None: return F(number_word(m[1])), asks
    if is_(rf'how many tens are in {N}'): return a(1) // 10, asks
    if is_(rf'write how many ones are in {N}') or is_(rf'what is the ones digit in {N}'): return a(1) % 10, asks
    if is_(rf'solve ([a-z]) ([+−]) {N} = {N}'): return (a(4) - a(3) if m[2] == '+' else a(4) + a(3)), asks
    if is_(rf'(?:list|write) all the factors of (\d+)'): n = int(m[1]); return ', '.join(str(d) for d in range(1, n + 1) if n % d == 0), asks
    if is_(rf'how many (sides|vertices|corners|angles) does an? ([a-z]+) have') and m[2].lower() in SIDES: return F(SIDES[m[2].lower()]), asks
    if is_(rf'(\d{{1,2}}:\d\d) \+ (\d+) minutes'):
        c = clock(m[1])[0] + int(m[2]); h = c // 60; h = h - 12 if h > 12 and clock(m[1])[0] < 13 * 60 else h % 24
        return f'{h}:{c % 60:02d}', asks
    if is_(r'write (\d{1,2}:\d\d ?[ap]\.?m)\.? on the 24-hour clock') or is_(r'(\d{1,2}:\d\d) = \? ?[ap]\.?m'):
        c = clock(m[1]); h = c[0] // 60
        return (f'{h:02d}:{c[0] % 60:02d}' if c[1] else f'{(h - 1) % 12 + 1}:{c[0] % 60:02d}'), asks
    if is_(r'how many hours from (\d+) ?a\.?m\.? to (\d+) ?p\.?m'): return F((int(m[2]) % 12 + 12) - int(m[1]) % 12), asks
    # a picture that says what it shows
    solid = set(re.findall(r'data-solid="([^"]+)"', svg)); sh = re.fullmatch(r'how many (faces|edges|vertices)', q.rstrip('? '), re.I)
    if sh and len(solid) == 1 and next(iter(solid)) in FACES: return F(FACES[next(iter(solid))][['faces', 'edges', 'vertices'].index(sh[1].lower())]), f'the picture is a {next(iter(solid))}'
    sh = re.fullmatch(r'sort them\. (?:circle )?how many ([a-z]+)', q.rstrip('? '), re.I)
    if sh:
        K = collections.Counter(re.findall(r'data-k="([a-z]+)[^"]*"', svg)); w = sh[1].lower()
        k = next((x for x in (w, w[:-1], w[:-2], {'fish': 'fish'}.get(w)) if x and K.get(x)), None)
        if k: return F(K[k]), f'{K[k]} in the picture'
    if C and all('<svg' in str(c) for c in C):
        k = picture(q.rstrip('. ').lower(), [str(c) for c in C])
        if k is not None: return ('choice', k), 'the pictures'
    # choices
    if C and not any('<svg' in str(c) for c in C):
        V = [size(c) for c in C]
        if all(V) and len({v[1] for v in V}) == 1 and len({v[0] for v in V}) == len(V):
            W = [v[0] for v in V]
            if re.fullmatch(r'circle the (?:greater|greatest|bigger|biggest|largest|larger|heavier|heaviest|longer|longest|more)(?: (?:number|fraction|decimal|mass|length|time|amount|one|capacity|volume))?', q.rstrip('. '), re.I): return ('choice', W.index(max(W))), 'the greatest'
            if re.fullmatch(r'circle the (?:smaller|smallest|least|lighter|lightest|shorter|shortest|less)(?: (?:number|fraction|decimal|mass|length|time|amount|one|capacity|volume))?', q.rstrip('. '), re.I): return ('choice', W.index(min(W))), 'the smallest'
            k = None
            if is_(r'circle (?:the|a) multiple of (\d+)'): k = pick(lambda c: size(c)[0] % int(m[1]) == 0, C)
            elif is_(r'circle (?:the|a) factor of (\d+)'): k = pick(lambda c: size(c)[0] and int(m[1]) % size(c)[0] == 0, C)
            elif is_(r'circle the prime number'): k = pick(lambda c: prime(int(size(c)[0])), C)
            elif is_(r'circle the (even|odd) number'): k = pick(lambda c: size(c)[0] % 2 == (m[1].lower() == 'odd'), C)
            elif is_(r'circle ([a-z -]+)') and number_word(m[1]) is not None: w = number_word(m[1]); k = pick(lambda c: size(c)[0] == w, C)
            elif is_(rf'circle {N}'): k = pick(lambda c: size(c)[0] == a(1), C)
            if k is not None: return ('choice', k), asks
        if is_(r'circle the one equal to (.+)') and TS.work(m[1]) is not None:
            w = TS.work(m[1]); k = pick(lambda c: TS.work(read(c)) == w, C)
            if k is not None: return ('choice', k), asks
    return None


def given(i):
    """the key's answer: a number, or the place of the choice, or its words."""
    a = i.get('answer')
    if isinstance(a, bool): return a
    return a


def like(v, shown):
    """a value as the key writes it: with the key's own bottom number, 3/6 and not 1/2."""
    m = re.search(r'/(\d+)', shown); d = int(m[1]) if m else 0
    if d and (v * d).denominator == 1 and v.denominator != d and v > 0:
        n = int(v * d); return f'{n // d} {n % d}/{d}' if n > d and ' ' in shown and n % d else f'{n}/{d}'
    return TS.show(v, shown)


def said(v):
    if isinstance(v, F): return TS.show(v)
    return str(v)


def chosen(i):
    """the text of the choice that the key rings, or None."""
    C, a = i.get('choices') or [], i.get('answer')
    if isinstance(a, int) and 0 <= a < len(C): return read(C[a])
    return None


def look(i):
    """[what is wrong] with one question, from the question itself."""
    out = []; a = i.get('answer'); C = i.get('choices') or []; key = chosen(i) if C else None
    if isinstance(a, int) and C and not key:                        # pictures to choose from: only the printed key can be compared
        pa = str(i.get('paper_answer')); r = work_out(i)
        if r and isinstance(r[0], tuple) and r[0][1] != a: return [(f'The key rings picture {a + 1}. It should be picture {r[0][1] + 1}', 'worked out')]
        return [(f'The answer is choice {a + 1}, but the printed key says {pa}', 'in itself')] if pa in ORD and ORD[pa] != a else []
    shown = key if key else str(a)
    if isinstance(a, int) and C and not 0 <= a < len(C): return [('the key rings a choice that is not there', '')]
    if isinstance(a, str) and C and not any('<svg' in str(c) for c in C) and len(a) < 12 and re.search(r'\d', a) and not re.search(r'[,;&(]|\band\b', a):
        w = lambda x: re.sub(r'^[a-h]\) ?|[\s,]', '', read(x)).lower()
        if w(a) not in [w(c) for c in C] and amount(a) is not None and amount(a) not in [amount(read(c)) for c in C]: return [(f'The key says {a}, which is not one of the choices ({", ".join(read(c) for c in C)})', 'in itself')]
    r = work_out(i)
    if r:
        want, how = r
        if isinstance(want, int): want = F(want)
        if isinstance(want, tuple):
            k = a if isinstance(a, int) else next((j for j, c in enumerate(C) if read(c) == str(a)), None)
            if k is not None and k != want[1]: out.append((f'The key says {shown}. It should be {read(C[want[1]])}', 'worked out'))
        elif isinstance(want, F):
            v = amount(shown)
            if v is not None and v != want and abs(v) != want * 100 and not (want.denominator == 1 and re.search(rf'(?<!\d){want}/|/{want}(?!\d)|^{want} [a-z]+$', shown)): out.append((f'The key says {shown}. It should be {like(want, shown)}', 'worked out'))
        else:
            norm = lambda s: re.sub(r'\(.*\)$|[\s,]|a\.?m\.?$|p\.?m\.?$', '', s).lstrip('0')
            if re.search(r'\d', shown) and norm(shown) != norm(want): out.append((f'The key says {shown}. It should be {want}', 'worked out'))
    # the printed key, the boxes and the steps say the same
    pa = i.get('paper_answer')
    if not out and pa is not None:
        if isinstance(a, int) and str(pa) in ORD:
            if ORD[str(pa)] != a: out.append((f'The answer is choice {a + 1}, but the printed key says {pa}', 'in itself'))
        else:
            x, y = amount(shown), amount(pa)
            if x is not None and y is not None and x != y: out.append((f'The key says {shown}, but the printed key says {read(pa)}', 'in itself'))
            elif (x is None) and CR.numbers(shown) and CR.numbers(read(pa)) and not (CR.numbers(shown) & CR.numbers(read(pa))): out.append((f'The key says {shown}, but the printed key says {read(pa)}', 'in itself'))
    bx = i.get('box_answers')
    if not out and bx and not isinstance(a, int):
        n = CR.numbers(read(str(a))); b = CR.numbers(' , '.join(read(x) for x in bx))
        if n and b and not (n & b) and ''.join(sorted(n)) != ''.join(sorted(b)) and re.sub(r'\D', '', ''.join(map(str, bx))) != re.sub(r'\D', '', str(a)): out.append((f'The key says {shown}, but the boxes say {", ".join(read(x) for x in bx)}', 'in itself'))
    if not out and [read(x).strip('. ').lower() for x in i.get('steps') or []] in (['answer'], ['the answer'], ['box 1']): out.append((f'The steps only say "{read(i["steps"][0])}"', 'steps'))
    st = ' '.join(read(x) for x in i.get('steps') or [])
    if not out and st and re.search(r'\d', shown) and len(CR.numbers(shown)) <= 3 and not CR.OPEN.search(shown) and not shown.startswith('the '):
        miss = CR.numbers(re.sub(r'\b\d+(?:st|nd|rd|th)\b|\([^()]*[a-z][^()]*\)?|(?<=[a-z)])\. .*|\((?=\d+ and)[^()]*\)|^[a-h]\) ', '', shown)) - CR.numbers(st)
        v = amount(shown)
        if miss and not (v is not None and any(TS._num(x) == v for x in re.findall(AMT, TS.tidy(st)) if TS._num(x) is not None)): out.append((f'The key says {shown}, but the steps never reach it: "{read((i.get("steps") or [""])[-1])}"', 'steps'))
    if not out:
        doubt = TS.doubt(read(i.get('prompt')) + ' ' + read(i.get('read_aloud')))
        if not doubt:
            for s in list(i.get('steps') or []) + [i.get('answer_full')]:
                for bad, right in TS.false_sums(read(s)): out.append((f'A step says "{bad}". That is not true: {right}', 'steps'))
    return out


def questions(f):
    try:
        with open(f, encoding='utf-8') as h: d = json.load(h)
    except ValueError as e: raise ValueError(f'{os.path.relpath(f, os.path.dirname(SITE))} can not be read: {e}') from None
    if 'levels' in d: return [(f'level {l["level"]}', i) for l in d['levels'] for i in l['items']]
    return [('', i) for s in d.get('sections', [{'items': d.get('items', [])}]) for i in s['items']]


KIND = {'homework-core': 'Homework', 'homework-support': 'Homework (Support)', 'warmup-core': 'Warm-up', 'warmup-support': 'Warm-up (Support)', 'exit': 'Exit ticket paper'}


def twin(i):
    """what makes two questions the same: words, picture, choices."""
    return json.dumps([read(i.get('prompt')), read(i.get('read_aloud')), i.get('svg') or '', [str(c) for c in i.get('choices') or []], i.get('work') or '', i.get('answer_line') or ''], ensure_ascii=False)


def paper(f):
    """(file, [(name, number, question words, what is wrong, how)], [(twin, answer, number)], counts)"""
    name = os.path.basename(f)[:-5]; out, tw, n = [], [], collections.Counter()
    for lev, i in questions(f):
        n['all'] += 1; r = work_out(i); n['worked out'] += r is not None
        ans = chosen(i) if isinstance(i.get('answer'), int) else i.get('answer')
        q = (read(i.get('prompt')) + ' ' + read(i.get('answer_line') if i.get('answer_line') and re.search(r'\d', str(i.get('answer_line'))) else '')).strip()
        aloud = re.sub(r'(?i)^say: ?"?|"$', '', read(i.get('read_aloud'))).strip()
        if len(q) < 24 and not re.search(r'\d', q) and aloud.lower().strip('. ') not in q.lower(): q = aloud if q.lower().strip('. ') in aloud.lower() else q + ' ' + aloud
        for what, how in look(i): out.append((lev, i['n'], q[:110], what, how))
        tw.append((hash(twin(i)), str(i.get('answer')), i['n'], q[:110], lev, i.get('part')))
    return f, out, tw, n


def name_of(f):
    b = os.path.basename(f)[:-5]; s = os.path.basename(os.path.dirname(f))
    return f'Quick Facts, {b}' if s == 'fluency' else f'{KIND.get(b, b)} for {s}'


def lesson_copies(slug, D):
    """a question that is a copy of one of the lesson's own problems has the slide's answer."""
    import check_copies as C
    out, n = [], 0; at = None
    for f, i in D:
        if i.get('fluency') or not i.get('source_lesson') or i.get('part') not in ('today', 'prereq'): continue
        if at is None:
            if not os.path.exists(os.path.join(SITE, slug, 'index.html')): return [], 0
            t = C.read(slug, 'index.html'); at, _ = C.slides(t, C.lesson_data(t).get('guideProblems') or {})
        w = read(i['prompt']) + ' ' + read(i.get('answer_line')) + ' ' + read(i.get('work'))
        for k, v in at.items():
            if not v['a'] or CR.OPEN.search(v['a']) or len(CR.numbers(v['w'])) < 2 or CR.numbers(w) != CR.numbers(v['w']) or CR.alike(read(i['prompt']), v['w']) < .9 and CR.alike(w, v['w']) < .9: continue
            n += 1; x, y = amount(chosen(i) or str(i.get('answer'))), amount(v['a'])
            if x is not None and y is not None and x != y and CR.numbers(v['a']) != CR.numbers(str(x)): out.append((f, '', i['n'], read(i['prompt'])[:110], f'The key says {chosen(i) or i.get("answer")}. The lesson\'s slide ({k}) has the same question with the answer {v["a"]}', 'the lesson'))
            break
    return out, n


def _one(job):
    slug, files = job; res = [paper(f) for f in files]
    try: more, n = lesson_copies(slug, [(f, i) for f in files if 'work' in f or 'warmup' in f for _, i in questions(f)]) if slug != 'fluency' else ([], 0)
    except (KeyError, ValueError, json.JSONDecodeError) as e: more, n = [(files[0], '', 0, slug, f'the lesson could not be read: {e}', 'the lesson')], 0
    return res, more, n


def faults(only=()):
    """([(file, place, number, question, what is wrong, how)], counts)"""
    jobs = collections.defaultdict(list)
    for f in sorted(glob.glob(os.path.join(SITE, 'papers', '*', '*.json'))):
        s = os.path.basename(os.path.dirname(f))
        if os.path.basename(f) in ('parts.json', 'arabic.json') or only and s not in only: continue
        jobs[s].append(f)
    F_, n, tw = [], collections.Counter(), collections.defaultdict(lambda: collections.defaultdict(list))
    with Pool() as pool:
        for res, more, c in pool.imap_unordered(_one, sorted(jobs.items()), 8):
            n['the lesson'] += c; F_ += more
            for f, out, t, k in res:
                n.update(k); F_ += [(f, *o) for o in out]
                for h, a, no, q, lev, _ in t: tw[h][a].append((f, lev, no, q))
    bad = {(f[0], f[1], f[2]) for f in F_}
    for h, A in tw.items():
        k = sum(map(len, A.values()))
        if k > 1: n['twins'] += k
        A = {a: L for a, L in A.items() if not all((f, lev, no) in bad for f, lev, no, _ in L)}      # an answer that is wrong by itself says nothing about its twins
        if len(A) < 2: continue
        best = max(A, key=lambda a: len(A[a]))
        for a, L in A.items():
            if a == best or len({re.sub(r'[\s,.]|QR', '', TS.tidy(x)).lower() for x in (a, best)}) == 1 or amount(a) is not None and amount(a) == amount(best): continue
            for f, lev, no, q in L:
                if (f, lev, no) not in bad: F_.append((f, lev, no, q, f'The key says {a}. The same question on {len(A[best])} other paper{"s" if len(A[best]) > 1 else ""} has {best} ({name_of(A[best][0][0])}, question {A[best][0][2]})', 'twins'))
    seen, out = set(), []
    for x in sorted(F_, key=lambda x: (x[0], x[1], x[2], x[5] != 'worked out')):
        if (x[0], x[1], x[2]) not in seen: seen.add((x[0], x[1], x[2])); out.append(x)
    return out, n


def message(f):
    file, lev, no, q, what, how = f
    return f'{name_of(file)}{", " + lev if lev else ""}, question {no}, "{q}": {what[0].lower() + what[1:]}. File: {os.path.relpath(file, os.path.dirname(SITE))}'.replace('..', '.')


if __name__ == '__main__':
    A = sys.argv[1:]; L, n = faults([a for a in A if not a.startswith('--')])
    for f in L: print('  ' + message(f))
    print(f'homework: {len(L)} wrong; {n["all"]} answers looked at' + (f', {n["worked out"]} worked out, {n["twins"]} held against the same question elsewhere, {n["the lesson"]} against the lesson\'s slide' if '--count' in A or not L else ''))
    sys.exit(1 if L else 0)
