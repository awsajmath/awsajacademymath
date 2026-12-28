"""Is every number sentence in a text true? (27 Dec 2026: "the publish must stop when an answer is wrong".)

  false_sums("8 + 2 = 13. Double 3 is 9.")   ->  [("8 + 2 = 13", "8 + 2 is 10"), ("Double 3 is 9", "Double 3 is 6")]
  work("3/4 of 20")                          ->  Fraction(15)       (None when it is not a sum)

It reads whole numbers, decimals, fractions, mixed numbers, %, tens and ones, fourths, money, lengths, masses, liters and times
("2 hours = 120 minutes"), remainders, "half of", "double", "more than", = < and >. A sentence with a box or a word it does not know is
left alone: it never guesses. A sentence that is said to be wrong ("3 + 4 = 8 is false") is not a fault.
Used by homework_answers.py, check_copies.py and before_publish.py."""
import functools, html, re
from fractions import Fraction as F

UF = dict(zip('½⅓⅔¼¾⅕⅖⅗⅘⅙⅚⅛⅜⅝⅞', '1/2 1/3 2/3 1/4 3/4 1/5 2/5 3/5 4/5 1/6 5/6 1/8 3/8 5/8 7/8'.split()))
PLACE = {'one': F(1), 'ten': F(10), 'hundred': F(100), 'thousand': F(1000), 'million': F(10**6), 'half': F(1, 2), 'third': F(1, 3), 'fourth': F(1, 4), 'quarter': F(1, 4),
         'fifth': F(1, 5), 'sixth': F(1, 6), 'seventh': F(1, 7), 'eighth': F(1, 8), 'ninth': F(1, 9), 'tenth': F(1, 10), 'twelfth': F(1, 12), 'hundredth': F(1, 100), 'thousandth': F(1, 1000)}
UNITS = {}
for fam, table in (('length', 'mm 1 millimeter 1 cm 10 centimeter 10 m 1000 meter 1000 km 1000000 kilometer 1000000'), ('us', 'inch 1 inche 1 foot 12 feet 12 yard 36 mile 63360'),
                   ('mass', 'g 1 gram 1 kg 1000 kilogram 1000 mg 1/1000'), ('usmass', 'ounce 1 oz 1 pound 16 lb 16 ton 32000'), ('cap', 'ml 1 milliliter 1 l 1000 liter 1000'), ('uscap', 'cup 1 pint 2 quart 4 gallon 16'),
                   ('time', 'second 1 sec 1 minute 60 min 60 hour 3600 h 3600 day 86400 week 604800'), ('year', 'month 1 year 12'), ('money', '¢ 1/100 dh 1/100 cent 1/100 dollar 1 $ 1')):
    t = table.split()
    for u, v in zip(t[::2], t[1::2]): UNITS[u] = (fam, F(v))
WRONG = re.compile(r"\b(?:false|wrong|not|never|incorrect|mistakes?|error|isn't|disagree|instead|thinks?|says|said|say|wrote|writ(?:es|ing)|saying|adding|subtracting|counting|reading|misread|using|response|note it|should|if|forgot|true|check)\b|≠|✗|✘|n't\b|\?", re.I)
NUM = r'\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?|\.\d+'
TOK = re.compile(rf'(?P<time>\d{{1,2}}:\d\d|\d+[a-z]\b)|(?P<frac>(?:(?:{NUM}) )?\d+/(?:\d{{1,3}}(?:,\d{{3}})+|\d+)(?![\d/]))|(?P<num>{NUM})|(?P<pow>[²³])|(?P<op>[+−×÷()=<>*-])|(?P<word>[A-Za-z]+²?|[%$¢°_?☐□…])|(?P<sep>[^\sA-Za-z0-9])')
RATE = re.compile(r'\d+/\d+')


def _num(s):
    s = s.replace(',', ''); a = s.split()
    if len(a) == 2: return F(a[0]) + F(a[1]) if F(a[1].split('/')[1]) else None
    if '/' in s and s.endswith('/0'): return None
    return F(s)


def tidy(s):
    s = s.replace('\u00a0', ' ').replace('\u2009', ' ').replace('\u202f', ' ').replace('–', '−').replace('⁄', '/')
    if re.search('[½-⅞¼-¾⅓⅔]', s):
      for a, b in UF.items(): s = re.sub(rf'(\d) ?{a}', rf'\1 {b}', s).replace(a, b)
    s = re.sub(r'(?i)\b(?:a |one |1 )?half of(?= \d+(?!\d| [×÷]))', '1/2 of', s); s = re.sub(r'(?i)\b(?:a |one |1 )(?:quarter|fourth) of\b', '1/4 of', s); s = re.sub(r'(?i)\b(?:a |one |1 )third of\b', '1/3 of', s)
    s = re.sub(rf'(?i)\bdouble ({NUM})(?= (?:is|=))', r'2 × \1', s)
    s = re.sub(rf'(?i)\b({NUM}) (?:divided by) (?=\d)', r'\1 ÷ ', s); s = re.sub(rf'(?i)\b({NUM}) times (?=\d)', r'\1 × ', s)
    s = re.sub(rf'(?i)\b({NUM}) plus (?=\d)', r'\1 + ', s); s = re.sub(rf'(?i)\b({NUM}) minus (?=\d)', r'\1 − ', s)
    s = re.sub(rf'(?i)\b({NUM}) more than ({NUM})\b(?! [×÷])', r'\2 + \1', s); s = re.sub(rf'(?i)\b({NUM}) (?:less|fewer) than ({NUM})\b(?! [×÷])', r'\2 − \1', s)
    return re.sub(r'\b(\d+) (?:groups?|rows?|columns?|lots) of (\d+)(?= ?(?:=|is\b))', r'\1 × \2', s)


def tokens(s):
    """[(kind, value, start, end)]: n (value, unit), o (+ - x : ( )), r (= < >), x (anything else)."""
    out = []
    for m in TOK.finditer(s):
        k, t, a, b = m.lastgroup, m[0], m.start(), m.end()
        if t == 'QR': t = '$'
        if k in ('frac', 'num'):
            v = _num(t)
            out.append(['n', (v, None, v), a, b] if v is not None else ['x', t, a, b])
            if out and len(out) > 1 and out[-2][1] == '$' and a - out[-2][3] < 2: out.pop(-2); out[-1][1] = (v, '$', v)
        elif k == 'pow':
            if out: out[-1][0] = 'x'
        elif k == 'op':
            t = {'-': '−'}.get(t, t)
            if t == '*': continue
            if t == '−' and re.match(r'\d', s[b:b + 1]) and (a == 0 or s[a - 1] in ' (=\n') and (not out or out[-1][0] in 'rox' and out[-1][1] != ')' or out[-1][0] == 'x'): t = 'neg'
            elif m[0] == '-' and not (s[a - 1:a] == ' ' and s[b:b + 1] == ' '): out.append(['x', t, a, b]); continue
            out.append(['r' if t in '=<>' else 'o', t, a, b])
        elif k == 'word':
            w = t.lower(); one = w if w in UNITS or w in PLACE else w[:-1] if w.endswith('s') and len(w) > 2 else w
            if w == 'halves': one = 'half'
            last = out[-1] if out else None
            if last and last[0] == 'n' and last[1][1] is None and (t == '%' or one in UNITS or one in PLACE) and not (one in PLACE and w == 'one'and last[1][0] != 1):
                v = last[1][0]; last[1] = (v / 100, '%', v) if t == '%' else (v * PLACE[one], '#', v) if one in PLACE else (v, one, v); last[3] = b
            elif w == 'of' and last and last[0] == 'n' and re.search(r'/\d+\s*$|%\s*$', s[max(0, a - 12):a]): out.append(['o', '×of', a, b])
            elif w == 'and' and last and last[0] == 'n': out.append(['o', 'and', a, b])
            elif w in ('r', 'remainder') and last and last[0] == 'n': out.append(['o', 'R', a, b])
            elif w == 'is' and last and last[0] == 'n': out.append(['r', 'is', a, b])
            else: out.append(['x', t, a, b])
        elif t == ',' and out and out[-1][0] == 'n' and out[-1][1][1] == '#': out.append(['o', 'and', a, b, ','])
        else: out.append(['x', t, a, b])
    return out


class _P:
    """a small calculator: × and ÷ before + and −, brackets, Fractions, units."""
    def __init__(s, T): s.T, s.i, s.units, s.ops, s.n = T, 0, [], 0, 1
    def peek(s): return s.T[s.i][1] if s.i < len(s.T) and s.T[s.i][0] == 'o' else None
    def all(s):
        v = s.add()
        if s.i != len(s.T): raise ValueError
        return v
    def add(s):
        v = s.mul()
        while s.peek() in ('+', '−'):
            o = s.peek(); s.i += 1; s.ops += 1; w = s.mul(); v = tuple(x + y if o == '+' else x - y for x, y in zip(v, w))
        return v
    def mul(s):
        v = s.one()
        while s.peek() in ('×', '÷', '×of'):
            o = s.peek(); s.i += 1; s.ops += 1; w = s.one()
            if o == '÷' and not all(w): raise ValueError
            v = tuple(x / y if o == '÷' else x * y for x, y in zip(v, w))
        return v
    def one(s):
        o = s.peek()
        if o == '(':
            s.i += 1; v = s.add()
            if s.peek() != ')': raise ValueError
            s.i += 1; return v
        if o == 'neg': s.i += 1; return tuple(-x for x in s.one())
        if s.i >= len(s.T) or s.T[s.i][0] != 'n': raise ValueError
        tot = [F(0)] * 3; n = 0; last = None
        while s.i < len(s.T) and s.T[s.i][0] == 'n':              # "2 m 30 cm", "3 tens and 4 ones", "1 and 4 fifths"
            v, u, raw = s.T[s.i][1]
            if n:
                fam = lambda x: UNITS[x][0] if x in UNITS else x
                if not (fam(last) == fam(u) and u and u != '%' or last is None and u == '#' and v < 1): raise ValueError
            s.units.append(u); last = u; tot = [tot[0] + v, tot[1] + v * (UNITS[u][1] if u in UNITS else 1), tot[2] + raw]; s.i += 1; n += 1
            if s.peek() == 'and':
                if s.i + 1 < len(s.T) and s.T[s.i + 1][0] == 'n': s.i += 1
                else: raise ValueError
        s.n = max(s.n, n)
        return tuple(tot)


def side(T):
    """(value, value in the smallest unit, units, how many + − × ÷, how many numbers, the numbers without "tens", "fifths" or %) or None."""
    try:
        p = _P(T); v = p.all()
        real = {u for u in p.units if u in UNITS}
        return v[0], v[2] * UNITS[min(real)][1] if len(real) == 1 else v[1], {u for u in p.units if u in UNITS}, p.ops, len(p.units), v[2]
    except (ValueError, ZeroDivisionError, IndexError): return None


def work(s):
    """the result of a sum written as text, else None."""
    T = tokens(tidy(s)); r = side(T) if T else None
    return r[0] if r and not r[2] else None


def show(v, like=''):
    """a value as the site writes it: 1,250, 3/4, 1 1/2, 0.75."""
    if v.denominator == 1: return f'{v.numerator:,}'.replace('-', '−')
    d = v.denominator
    while d % 2 == 0: d //= 2
    while d % 5 == 0: d //= 5
    if d == 1 and '/' not in like: return f'{float(v):,.6f}'.rstrip('0').replace('-', '−')
    w, r = divmod(abs(v.numerator), v.denominator)
    return ('−' if v < 0 else '') + (f'{w} ' if w else '') + f'{r}/{v.denominator}'


def agree(a, b, rel):
    if rel in ('=', 'is'):
        if a[2] and b[2] and (a[2] != b[2]):
            if len({UNITS[u][0] for u in a[2] | b[2]}) > 1 or (a[3] or b[3]) and a[5] == b[5]: return True
            return a[1] == b[1]
        if len(a[2] | b[2]) > 1 and not (a[2] and b[2]): return True                                  # "2 m + 30 cm = 230"
        return a[0] == b[0] or a[5] == b[5] or a[5] == b[0] or a[0] == b[5] or a[1] == b[1] and bool(a[2] and b[2])
    if len({UNITS[u][0] for u in a[2] | b[2]}) > 1: return True
    x, y = (a[1], b[1]) if a[2] and b[2] else (a[0], b[0])
    if bool(a[2]) != bool(b[2]): return True
    return x < y if rel == '<' else x > y


@functools.lru_cache(200000)
def false_sums(text):
    """[(the sentence as it stands, what is right)]"""
    out = []
    if not re.search(r'\d', text) or not re.search(r'[=<>]|\bis\b', text): return out
    S = re.split(r'(?<=[.!?;·|”\n]) +|\n', re.sub(r'(/\d+)\.(?=\d)', r'\1. ', text))
    for i, x in enumerate(S):
        if not re.search(r'\d.*(?:[=<>]|\bis\b).*\d', x): continue
        after = S[i + 1][:16] if i + 1 < len(S) else ''; bad = _sentence(tidy(x), after)
        if bad and ' and ' in x and len(re.findall('[=<>]', x)) > 1 and not _sentence(tidy(x.replace(' and ', ' & ')), after): continue      # "2 × 2 = 4 and 2 thirds × 2 = 4 thirds": two sentences
        out += bad
    return out


START = set('so that because and then therefore as is step check first next now yes correct answer add subtract multiply divide write means like know tens ones total'.split())


def down(a, B):
    """"2 m and 30 cm", "3 tens and 4 ones", "1 and 4 fifths" are one amount; "100 cm and 2 m" are two."""
    if a[0] != 'n' or not B or B[0][0] != 'n': return False
    (v, u, _), (w, x, _) = a[1], B[0][1]
    if u is None: return x == '#' and v.denominator == 1 and w / B[0][1][2] < 1 if B[0][1][2] else False
    if u == x == '#': return a[1][0] / a[1][2] > w / B[0][1][2] if a[1][2] and B[0][1][2] else True
    return u in UNITS and x in UNITS and UNITS[u][0] == UNITS[x][0] and UNITS[u][1] > UNITS[x][1]


def _sentence(s, after):
    T = tokens(s); out = []; run = []; before = False; prev = ['x']
    for t in T + [['x', '', len(s), len(s)]]:
        if t[1] == 'and':
            i = T.index(t); had = any(q[0] == 'r' for q in run)
            if i and (not down(T[i - 1], T[i + 1:][:1])): t = ['x', '&' if had else ',', t[2], t[3]]      # two sentences
        if t[0] != 'x' and not (run and t[0] == 'n' and run[-1][0] == 'n' and not (t[1][1] and run[-1][1][1])): run.append(t); continue
        out += _run(run, s, t, before, after); before = t[0] != 'x' or prev[0] in 'or' or t[1] in (',', '…') or str(t[1]).isalpha() and t[1].lower() not in START; prev = t; run = [t] if t[0] != 'x' else []
    return out


def _bits(T, open_):
    """a side, and in a chain (a = b + c = d) also its first and last parts."""
    out = [side(T)]
    if open_:
        for j, t in enumerate(T):
            if t[1] in ('+', '−'): out += [side(T[:j]), side(T[j + 1:])]
    return out


def _run(run, s, nxt, before, later):
    if not any(t[0] == 'r' for t in run): return []
    parts, rels = [[]], []
    for t in run:
        if t[0] == 'r': rels.append(t[1]); parts.append([])
        else: parts[-1].append(t)
    out = []
    for i, rel in enumerate(rels):
        A, B = parts[i], parts[i + 1]
        if not A or not B: continue
        # a remainder: 17 ÷ 5 = 3 R 2
        k = next((j for j, t in enumerate(B) if t[1] == 'R'), None)
        if k is not None:
            q, r = side(B[:k]), side(B[k + 1:]); a = [t for t in A]
            if q and r and len(a) == 3 and a[1][1] == '÷' and a[2][1][0]:
                x, y = a[0][1][2], a[2][1][2]
                if (q[5] * y + r[5] != x or r[5] >= y) and not WRONG.search(s + ' ' + later): out.append((_cut(s, A, B), f'{show(x)} ÷ {show(y)} is {show(F(x // y))} remainder {show(x % y)}'))
            continue
        a, b = side(A), side(B)
        if not a or not b or agree(a, b, rel): continue
        if rel in ('=', 'is') and len(rels) > 1 and any(q and agree(q, w, rel) for q in _bits(A, i > 0) for w in _bits(B, i + 1 < len(rels)) if w): continue      # "42 × 10 = 420 + 42 × 7 = 294"
        if i == 0 and before: continue                                                                # "... of 2 × 2 = 8", "2 and 7 tenths = 2.7" cut in two
        if a[3] == 0 and ('%' in s[A[0][2]:A[-1][3]] or '/' in s[A[0][2]:A[-1][3]]) and b[5].denominator == 1 and b[0] >= 1 and '/' not in s[B[0][2]:B[-1][3]] and '%' not in s[B[0][2]:B[-1][3]]: continue      # "10% = 5"
        if len(A) == 3 and A[1][1] == '÷' and b[5] == a[5] // 1: continue              # "22 ÷ 4 is 5" and some left
        if rel == 'is' and (not a[3] or b[3] or re.match(r'\s*(?:more|less|fewer|times|times|groups?|of|digits?|[a-z]+ (?:more|less|fewer|than))\b', s[B[-1][3]:]) ): continue
        if i + 1 == len(rels) and B[-1][3] < len(s) and (nxt[1] in ('²', '³') or s[B[-1][3]:].startswith((' and ', '²', '³'))): continue
        if not a[3] and not b[3] and re.match(r' [a-z]', s[B[-1][3]:]): continue                       # "0.6 = 6 columns"
        if rel in ('=', 'is') and not a[3] and not b[3] and not (a[2] and b[2]) and a[4] == b[4] == 1 and '/' not in s[A[0][2]:B[-1][3]] and '.' not in s[A[0][2]:B[-1][3]]: continue      # "Q = 5 = 3": two answers in a row
        # a decimal written with fewer places than there are: 10 ÷ 3 = 3.33
        if rel == '=' and '.' in s[B[0][2]:B[-1][3]] and abs(a[0] - b[0]) < F(1, 200): continue
        if a[2] and not b[2] and not a[3] and b[3] or b[2] and not a[2] and not b[3] and rel == 'is': continue                 # "8,000 m = 8,000 ÷ 1,000 = 8 km", "3 × 8 is 22 m"
        after = s[B[-1][3]:]; ta, tb = s[A[0][2]:A[-1][3]], s[B[0][2]:B[-1][3]]
        if re.search(r'of [\d.]+%', ta + tb): continue
        if any(len(t) > 4 for t in run): continue                                                      # tens and ones with a comma between them
        if ('%' in ta) != ('%' in tb) and ' of ' not in ta + tb and (a[3] or b[3] or not re.search('[/.]', ta + tb)): continue      # "10% + 5% = 8 + 4"
        if not a[3] and not b[3] and ('.' in ta) != ('.' in tb) and a[0] * b[0] and max(a[0] / b[0], b[0] / a[0]) in (10, 100, 1000): continue      # "0.97 = 97"
        if not a[3] and not b[3] and a[2] and b[2] and 0 < a[1] / b[1] - 1 < 1 and b[5] == a[5] * UNITS[min(a[2])][1] // UNITS[min(b[2])][1]: continue      # "175 dh = QR 1" and more
        if ('$' in b[2]) != ('$' in a[2]) and a[5] == 100 * b[5]: continue                           # "50 + 50 = QR 1"
        if re.match(r' (?:over|[\w-]+(?:ths?|st|sts|rds?))\b|-', after): continue
        if not a[3] and a[0] < 1 and b[3] and b[0] >= 1 and b[5].denominator == 1: continue
        if i + 1 == len(rels) and re.match(r'\.?\s*[_?\[☐□/…]|\.\.', after) or i == 0 and re.search(r'[/_\]☐□]\s*$', s[:A[0][2]]): continue      # a part of a number: "0.___", "1 __/5"
        if rel == 'is' and not re.match(r'\s*(?:$|[.;)”"·|\]]|,(?= so\b)|so\b|and \D)', after): continue
        whole = _cut(s, A, B); at = A[0][2]; end = B[-1][3]
        near = s[:at] + ' ' + s[end:] + ' ' + later
        if WRONG.search(near): continue
        out.append((whole, f'{s[A[0][2]:A[-1][3]].strip()} is {show(a[0], whole)}' if rel in ('=', 'is') else 'that is not true'))
    return out


def _cut(s, A, B): return re.sub(r'\s+', ' ', s[A[0][2]:B[-1][3]]).strip()


INLINE = re.compile(r'</?(?:span|b|i|em|strong|a|u|small|mark|label)\b[^>]*>', re.I)


def plain(h):
    """a piece of a page as sentences for false_sums: one line for each block, fractions as 3/4, no pictures."""
    h = re.sub(r'(?s)<(style|svg|script|small)\b.*?</\1>|<b class="badge[^"]*"[^>]*>.*?</b>', ' ', h)
    h = re.sub(r'<span class="fn">([^<]*)</span>\s*<span class="fd">([^<]*)</span>', r' \1/\2 ', h)
    h = re.sub(r'<span class="(?:j|s)?box\b[^>]*>.*?</span>', ' ___ ', h)
    h = re.sub(r'<(?=[\s\d(−;·,]|$)', '&lt;', h)
    h = html.unescape(re.sub(r'<[^>]+>', '\n', INLINE.sub('', h)))
    return re.sub(r'[ \t\u00a0]+', ' ', h)


def guide_parts(h):
    """the parts of a Guide note that say what is right: not the mistakes to watch for, nor the choices to show."""
    out = []
    for x in re.split(r'<h4>', h)[1:]:
        name, _, rest = x.partition('</h4>'); say, _, look = rest.partition('<details')
        if re.match(r'How to do it|Teaching point|Class echo|ELL access|Students say|Introduce', name): out.append(say)
        if look: out.append(look.partition('>')[2])
    return out


DOUBT = re.compile(r"(?i)\b(?:true|false|correct|mistake|right\?|wrong|agree|error|says|said|thinks|parenthes[ie]s|which (?:one|sum|fact|number sentence)|is it|does not|odd one)\b|≠|Is [A-Z]\w+ right")


def doubt(problem):
    """a problem that shows a wrong sum on purpose ("True or false?", "Omar says ..."): its sums are not looked at."""
    return DOUBT.search(problem) is not None


if __name__ == '__main__':
    for good in ('8 + 2 = 10', 'Double 3 is 6', '17 ÷ 5 = 3 R 2', '2 hours = 120 minutes', '1/2 + 1/4 = 3/4', '3 tens and 4 ones = 34', '25% of 40 = 10', '2 + 3 × 4 = 14', '1 1/2 = 3/2', '? + 3 = 9', '3 + 4 = 8 is false',
                 '5 − 8 = −3', '2 m 30 cm = 230 cm', '$3 + $4 = $7', '3 + 4 is 1 more than 6', '1/2 > 1/3', '0.5 = 1/2', '12 = 3 × 4 = 6 × 2', '10 more than 34 is 44', 'Half of 8 is 4', '1, 2 + 3 = 5', '12 ÷ 5 = 2 2/5', '4 ones = 4', '1 m = 100 cm and 2 m = 200 cm', '12:00 + 10 minutes = 12:10', '1/8 = 125/1,000 = 0.125', 'QR 3 ÷ QR 0.30 = 10', '6m − 20 = 10', '1,800 mm ÷ 10 = 180 cm', 'A 12 kg + B 8 kg = 20 kg', '4 tens ÷ 4 = 1 ten, 4 ones ÷ 4 = 1 one', '7 ÷ 5 = 1 ___/5', '228 cm = 2 m and 28 cm = 2.28 m', '4 km = 4,000 m and 900 cm = 9 m', '5 × 6 = 30: half of 10 × 6 = 60', '35 ÷ 5 = 7 groups of 5 miles', '5% = half of 10% = QR 25', '1 ninth ÷ 3 = 1 twenty-seventh'):
        assert not false_sums(good), (good, false_sums(good))
    for bad in ('8 + 2 = 13', 'Double 3 is 9', '17 ÷ 5 = 3 R 4', '2 hours = 100 minutes', '1/2 + 1/4 = 2/4', '3 tens and 4 ones = 43', '25% of 40 = 12', 'So 312 × 36 = 7,176.', '1 1/2 = 4/2', '2 m 30 cm = 203 cm', '1/2 < 1/3',
                '10 more than 34 is 54', '1/2 of 8 = 5', '0.5 = 1/4', '7 − 2 = 4.', '4 groups of 3 is 13'):
        assert len(false_sums(bad)) == 1, (bad, false_sums(bad))
    assert work('3/4 of 20') == 15 and work('2 + ?') is None
    print('true_sums: all examples are right')
