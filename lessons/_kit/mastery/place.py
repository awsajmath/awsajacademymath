"""Mastery Practice: rounding, place value, money as a decimal and decimal sequences, Grades 3 to 5 (11 lessons).
A number is kept as (n, p) = n parts of size 1/10^p, like in decimals.py; a place is its power of ten (4 = ten thousands,
-1 = tenths). LIST says each lesson's kinds and numbers; the numbers are picked by the lesson's own name."""
import random
from draw import *
from content import Pn as P
from column import WHO, two, index
from decimals import dec, val, summed, vs, chartR, grid
from percent import card1

PL = {6: 'millions', 5: 'hundred thousands', 4: 'ten thousands', 3: 'thousands', 2: 'hundreds', 1: 'tens', 0: 'ones', -1: 'tenths', -2: 'hundredths', -3: 'thousandths'}
SH = {6: 'M', 5: 'HTh', 4: 'TTh', 3: 'Th', 2: 'H', 1: 'T', 0: 'O', -1: 't', -2: 'h', -3: 'th'}
pl = lambda e, n=2: PL[e] if n != 1 else PL[e][:-1]
def num(x):
    s = dec(x); w, _, f = s.partition('.'); return f'{int(w):,}' + ('.' + f if f else '')
def unit(e, d=1): return num((d * 10 ** e, 0)) if e >= 0 else num((d, -e))      # d tenths = 0.d
def digits(x):
    """[(place, digit)] from the left"""
    n, p = x; s = dec(x).replace('.', ''); return [(len(s) - p - 1 - i, int(c)) for i, c in enumerate(s)]
def fig(p, a, b): p['fig'] = [svg(130, a), svg(130, b)]; return p
def pv(x, lo=0): t = max(lo, digits(x)[0][0]); return dict(k='pvchart', cols=[SH[e] for e in range(t, -x[1] - 1, -1)], digits=num(x).replace(',', ''))


# ------------------------------------------------------------------ pictures
def line(y, x, z=34, mark={}, under=None, mid=110, W=206):
    """a number, digit by digit; mark = {place: (color, 'o' a ring / 'y' a yellow box / '')}; under = a place with a line under it"""
    s = num(x); w = lambda k: sum(k * (.62 if c.isdigit() else .3) for c in s)
    while w(z) > W: z -= 1
    X = mid - w(z) / 2; e = digits(x)[0][0]; o = ''
    for c in s:
        k = z * (.62 if c.isdigit() else .3)
        if c.isdigit():
            col, m = mark.get(e, ('#111', ''))
            if m == 'y': o += hl(X, y - z * .84, k, z * 1.04)
            if m == 'o': o = f'<ellipse cx="{X + k / 2:.1f}" cy="{y - z * .36:.1f}" rx="{z * .37:.1f}" ry="{z * .58:.1f}" fill="{LB}" stroke="{col}" stroke-width="2.4"/>' + o
            if e == under: o += f'<path d="M{X + 1:.1f} {y + z * .2:.1f} h{k - 2:.1f}" stroke="{OR}" stroke-width="3.4"/>'
            o += tx(round(X + k / 2, 1), y, c, z, col); e -= 1
        else: o += tx(round(X + k / 2, 1), y, c, z)
        X += k
    return o


def places(L, y=20, hi=(), C=None, h=34, names=True, blank=()):
    """the digits in their places; hi = places in yellow; blank = places left empty"""
    t = max(digits(x)[0][0] for x in L); b = -max(x[1] for x in L); N = t - b + 1; w = min(44, 206 / N); x0 = 110 - (w * N + (8 if b < 0 else 0)) / 2; at = lambda e: x0 + (t - e) * w + (8 if e < 0 else 0); o = ''
    full = w > 37
    for e in range(t, b - 1, -1):
        if e in hi: o += hl(at(e) + 1, y + 6, w - 2, len(L) * h + 2)
        if names: o += tx(at(e) + w / 2, y, {-1: 'tenths', -2: 'hundr.', -3: 'thous.', 0: 'ones', 1: 'tens', 2: 'hundr.'}.get(e, SH[e]) if full and b < 0 else SH[e], 11 if full and b < 0 else 13, '#333')
    for j, x in enumerate(L):
        D = dict(digits(x)); Y = y + 7 + j * h
        for e in range(t, b - 1, -1):
            o += f'<rect x="{at(e):.1f}" y="{Y}" width="{w:.1f}" height="{h}" fill="none" stroke="#444" stroke-width="1.6"/>'
            if e in D and e not in blank and e >= -x[1]: c = (C or {}).get(e, '#111') if isinstance(C, dict) or C is None else C[j]; o += tx(round(at(e) + w / 2, 1), Y + h * .76, D[e], min(h * .72, w * .8), c)
        if b < 0: o += f'<circle cx="{at(0) + w + 4:.1f}" cy="{Y + h * .72:.1f}" r="3" fill="#111"/>'
    return o


# ------------------------------------------------------------------ rounding
class R:
    def __init__(s, x, e):
        s.x, s.e = x, e; n, p = x; s.u = 10 ** (e + p); s.lo = n // s.u; s.nx = n % s.u * 10 // s.u; s.up = s.nx > 4; s.v = s.lo + s.up; s.d = s.lo % 10
        s.at = lambda k: (k, -e) if e < 0 else (k * 10 ** e, 0); s.L, s.H, s.a = num(s.at(s.lo)), num(s.at(s.lo + 1)), num(s.at(s.v)); s.bad = num(s.at(s.lo + (not s.up)))
        s.to = {0: 'whole number', -1: 'tenth', -2: 'hundredth'}.get(e) or f'{10 ** e:,}'; s.q = num(x); s.f = (n % s.u) / s.u; s.h = num(((2 * s.lo + 1) * 10 ** e // 2, 0)) if e > 0 else num((s.lo * 10 + 5, 1 - e))
    def ask(s): return f'Round {s.q} to the nearest {s.to}.'
    def tools(s):
        lo, hi = (float(num(s.at(k)).replace(',', '')) for k in (s.lo, s.lo + 1)); I = lambda v: int(v) if v == int(v) else v
        return [dict(k='rounding', n=s.q, to=10 ** s.e if s.e >= 0 else {-1: 'tenth', -2: 'hundredth'}[s.e]), dict(k='numberline', **{'from': I(lo), 'to': I(hi), 'step': I(round((hi - lo) / 10, 4))}, labels='ends', marks=[I(float(s.q.replace(',', '')))]) | (dict(decimals=max(s.x[1], 1 - s.e)) if s.x[1] else {}), pv(s.x)]
    def how(s): return [f'Find the place: the {pl(s.e)} digit is [[{s.d}]]', f'Look at the next digit: [[{s.nx}]], so [[{"go up" if s.up else "stay"}]]', f'Write the answer: [[{s.a}]]']
    def say(s): return f'I look at the next digit. / It is {s.nx}. / ' + ('5 or more: go up.' if s.up else '4 or less: stay.')
    def cv(s): return ([f'Make {s.q} with place value cards.', f'Point to the {pl(s.e)} digit.', 'Look at the next digit.'], [f'Draw a number line from {s.L} to {s.H}.', f'Mark the middle: {s.h}.', f'Put a dot at {s.q}. Which end is nearer?'])
    def nl(s, y=66, win=False):
        X = 24 + 172 * s.f; a = f'M24 {y}H196' + ''.join(f'M{24 + 17.2 * i:.1f} {y - (12 if i in (0, 5, 10) else 6)}v{24 if i in (0, 5, 10) else 12}' for i in range(11)); z = 15 if len(s.H) < 8 else 13; w = lambda k: win and s.up == k
        return (hl(2, y + 16, 12 + len(s.L) * z * .62, 22) if w(False) else '') + (hl(206 - len(s.H) * z * .62, y + 16, 12 + len(s.H) * z * .62, 22) if w(True) else '') + f'<path d="{a}" stroke="#222" stroke-width="2" fill="none"/><circle cx="{X:.1f}" cy="{y}" r="6.5" fill="{BL}"/>' + tx(8, y + 33, s.L, z, '#111', 'start') + tx(212, y + 33, s.H, z, '#111', 'end') + tx(110, y - 38, s.h, 13, '#555') + f'<path d="M110 {y - 34}v18" stroke="#777" stroke-dasharray="3 3"/>' + tx(min(max(X, 8 + len(s.q) * 5), 212 - len(s.q) * 5), y - 17, s.q, 16, BL)
    def cards(s):
        e = s.e; z = 'The digits after it go away.' if e < 1 else 'Every digit after it is {y:0}.'; k = [x for x, _ in digits(s.x) if x < e]
        return [('Find the place', f'Circle the {{b:{pl(e)}}} digit. Underline the {{o:next digit}}.', svg(140, line(84, s.x, 44, {e: (BL, 'o'), e - 1: (OR, '')}, e - 1))),
                ('Look at the next digit', f'It is {{o:{s.nx}}}. ' + ('5 or more: {y:go up}.' if s.up else '4 or less: {y:stay}.'), svg(140, s.nl(76, True))),
                ('Write the answer', f'{{b:{s.d}}} ' + (f'goes up to {{r:{(s.d + 1) % 10}}}. ' if s.up and s.d < 9 else f'goes up: 9 + 1 = 10. ' if s.up else 'stays. ') + z + ' {g:✓}', svg(140, line(44, s.x, 32, {e: (BL, '')} | {q: ('#888', 'y') for q in k}) + arr(110, 56, 110, 84) + line(122, s.at(s.v), 32, {e: (RE if s.up else BL, '')} | ({q: ('#111', 'y') for q in range(e)} if e > 0 else {}))))]


def rnd(s, done=0, pic=False): return summed(P(s.ask(), s.how(), s.a, s.tools(), (s.say(), f'{s.q} rounds to [{s.a}].'), s.cv(), q=True, done=done, pic=s.cards()[0][2] if done else ''), s.ask(), s.a, f'{s.q} rounds to {s.a}.')
def rch(s, name): return chart(name, s.ask()[:-1], s.cards(), f'{s.q} is between {s.L} and {s.H}. It is <b>not</b> {s.bad}: {s.a} is nearer.', f'“The next digit is {s.nx}. {"5 or more: go up" if s.up else "4 or less: stay"}.”')
def rwhy(s): return 'stayed, but had to go up' if s.up else 'went up, but had to stay'
def rright(s, who, ok, done=0):
    y = 'My answer is the same.' if ok else f'{who} {rwhy(s)}.'
    return fig(summed(P(f'{who} rounds {s.q} to the nearest {s.to}. {who} says {s.a if ok else s.bad}. Is {who} right?', [f'Solve it yourself: {s.q} rounds to [[{s.a}]]', 'Compare: [[' + ('match' if ok else 'do not match') + ']]', f'Say why: [[w|{y}]]'],
                    f'Yes. {s.q} rounds to {s.a}.' if ok else f'No. {s.q} rounds to {s.a}. {y}', s.tools(), ('I solve it myself. / Then I compare.', f'{s.q} rounds to [{s.a}]. / {who} is [{"right" if ok else "not right"}].'), s.cv(), q=True, done=done, pic=card1(rchR(s)) if done else ''), s.ask(), s.a, f'{who} is {"right" if ok else "not right"}.'), s.nl(70), s.nl(70, True))
def rchR(s): return chartR(tx(118, 48, f'{s.q} → {s.a}', 17 if len(s.q) + len(s.a) < 12 else 14, '#0D47A1'), f'{s.q} rounds to {s.bad} (nearest {s.to})', rwhy(s), f'The next digit is {s.nx}.', line(52, s.x, 34, {s.e: (BL, 'o'), s.e - 1: (OR, '')}, s.e - 1) + arr(110, 66, 110, 92) + line(128, s.at(s.v), 32), vs(s.bad, s.a) if len(s.a) < 7 else tx(24, 48, 'Omar', 15) + hl(50, 24, 126, 34, YE) + tx(113, 50, s.bad, 23, RE) + tx(24, 112, 'Me', 15) + hl(50, 88, 126, 34, YE) + tx(113, 114, s.a, 23, BL) + tx(198, 86, '✗', 30, RE))


# ------------------------------------------------------------------ place value of decimals
def D(x): return [(e, d) for e, d in digits(x) if d]
def pcv(x): return ([f'Make {num(x)} with place value counters.', 'Put the counters in their places.', 'Read each place.'], ['Draw a place value chart.', f'Write the digits of {num(x)}.', 'Read the name of each place.'])
def ptools(x, grid3=False):
    n, p = x; w = n // 10 ** p; o = [pv(x)]
    if w == 0 and p < 3: o.append(dict(k='decimalgrid', shaded=n * 10 ** (2 - p)))
    if w == 0 and p == 3 and grid3: o.append(dict(k='thousandgrid', shaded=n))
    return o
def pw(x, e=None):
    """the number and the value of each digit; e = the place that is asked"""
    return dict(k='partwhole', whole=num(x), parts=['?' if q == e else unit(q, d) for q, d in D(x)], answer=unit(e, dict(digits(x))[e]) if e is not None else num(x))
def nline(x): n, p = x; a = n // 10; return dict(k='numberline', **{'from': float(dec((a, p - 1))) if p > 1 else a, 'to': float(dec((a + 1, p - 1))) if p > 1 else a + 1}, decimals=p, labels='ends', marks=[dict(at=float(dec(x)), show='?', answer=dec(x))])
SAYP = 'I put each digit in its place. / I read the name of the place.'
def value(x, e, done=0, pic=False):
    d = dict(digits(x))[e]; a = unit(e, d); q = f'What is the value of the {d} in {num(x)}?'
    return fig(summed(P(q, ['Put the digits in places', f'Name the place: [[{pl(e)}]]', f'Write the value: [[{a}]]'], a, [pv(x), pw(x, e)], (SAYP, f'The {d} is worth [{a}].'), pcv(x), q=True, done=done, pic=card1(chV(x, e)) if done else ''), q, a, f'The {d} is worth {a}.'), places([x], 34, h=50), places([x], 24, (e,), {e: BL}, 44) + tx(110, 116, f'{d} {pl(e, d)} = {a}', 18, BL))
def chV(x, e):
    d = dict(digits(x))[e]; a = unit(e, d); return chart('Find the value of a digit', f'the {d} in {num(x)}', [('Put the digits in places', 'The {y:point} comes after the ones.', svg(140, places([x], 44, C={e: BL}, h=50))), ('Name the place', f'The {{b:{d}}} is in the {{y:{pl(e)}}} place.', svg(140, places([x], 28, (e,), {e: BL}, 48) + tx(110, 126, f'{d} {pl(e, d)}', 22, BL))),
        ('Write the value', f'Keep the {{b:{d}}}. Every other place is 0: {{y:{a}}}. {{g:✓}}', svg(140, line(50, x, 34, {e: (BL, 'o')}) + arr(110, 66, 110, 92) + tx(110, 128, a, 34, BL)))], f'The value of the {d} is <b>not</b> {d}. Its place is {pl(e)}.', f'“The {d} is {d} {pl(e, d)}. Its value is {a}.”')


def bits(x, fr_=False): return [(f'{d}/{10 ** -e}' if fr_ and e < 0 else unit(e, d)) for e, d in D(x)]
def expand(x, fr_=False, done=0, pic=False):
    B = bits(x, fr_); a = ' + '.join(B); q = f'Write {num(x)} in expanded form' + (' with fractions.' if fr_ else '.')
    return fig(summed(P(q, ['Read each place: use a chart', f'Write each value: [[w|{", ".join(B)}]]', f'Add the values: [[w|{a}]]'], f'{num(x)} = {a}', ptools(x) + [pw(x)], (SAYP, f'{num(x)} = [{a}].'), pcv(x), q=True, done=done, pic=card1(chE(x)) if done else ''), q, a, f'{num(x)} = {a}.'), places([x], 34, h=50), places([x], 24, [e for e, _ in D(x)], h=44) + (tx(110, 116, a, min(19, 340 / len(a)), BL) if not fr_ else eq(108, [y for i, b in enumerate(B) for y in ([('+')] if i else []) + [((0, *map(int, b.split('/'))) if '/' in b else (b, 0, 1)) + (BL,)]], 17)))
def chE(x, fr_=False):
    B = bits(x, fr_); K = [BL, OR, RE, GR, BL]; Z = D(x); zero = [e for e, d in digits(x) if not d and (e or len(digits(x)) > x[1] + 1)]; m = {e: K[i] for i, (e, _) in enumerate(Z)}; h = 27 if len(Z) > 3 else 33
    row = lambda i, y: (lambda b: tx(106, y, f'{Z[i][1]} {pl(Z[i][0], Z[i][1])}', 14, K[i], 'end') + tx(120, y, '=', 16) + (fr(168, y - 5, *b.split('/'), 14, K[i]) if '/' in b else tx(168, y, b, 20, K[i])))(B[i])
    return chart('Write in expanded form' + (' with fractions' if fr_ else ''), num(x), [('Read each place', 'Name the place of every digit.', svg(140, places([x], 44, C=m, h=50))), ('Write each value', 'One value for each digit.' + (' {y:0 has no part.}' if zero else ''), svg(140, ''.join(row(i, 26 + i * h) for i in range(len(Z))))),
        ('Add the values', f'Put {{r:+}} between the values. {{g:✓}}', svg(140, tx(110, 40, num(x), 30) + tx(110, 72, '=', 24) + eq(108, [y for i, b in enumerate(B) for y in (['+'] if i else []) + [((0, *map(int, b.split('/'))) if '/' in b else (b, 0, 1)) + (K[i],)]], 24)))],
        (f'Do not forget the 0 in {num(x)}. It keeps the {pl(zero[0])} place.' if zero else f'The {Z[-1][1]} is <b>not</b> worth {Z[-1][1]}. It is {Z[-1][1]} {pl(Z[-1][0], Z[-1][1])}.'), '“' + ', '.join(f'{d} {pl(e, d)}' for e, d in Z) + '.”')


def parts_(x): L = [f'{d} {pl(e, d)}' for e, d in D(x)]; return ', '.join(L[:-1]) + ' and ' + L[-1]
def compose(x, done=0, pic=False):
    Z = [e for e, d in digits(x) if not d and e]; q = f'Write the number: {parts_(x)}.'; a = num(x); empty = ' and '.join(pl(e) for e in Z)
    return fig(summed(P(q, ['Draw the places: point after the ones', f'Put the digits in: empty place? [[{"Yes, " + empty if Z else "No"}]]', f'Fill the empty places: [[{a}]]' if Z else f'Fill the empty places: none, so [[{a}]]'], a, ptools(x) + [nline(x)], ('I put each digit in its place. / I write 0 in an empty place.', f'The number is [{a}].'), pcv(x), q=True, done=done, pic=svg(140, places([x], 44, h=50, blank=range(-3, 7))) if done else ''), q, a, f'The number is {a}.'), places([x], 34, h=50, blank=range(-3, 7)), places([x], 34, Z, {e: RE for e in Z}, 50))
def chN(x):
    Z = [e for e, d in digits(x) if not d and (e or x[0] < 10 ** x[1])]; z = [e for e in Z if e]; return chart('Write the number', parts_(x), [('Draw the places', 'Write the name of each place. The {y:point} comes after the ones.', svg(140, places([x], 44, h=50, blank=range(-3, 7)))), ('Put the digits in', 'Each digit goes under its name.', svg(140, places([x], 44, C={e: BL for e, _ in D(x)}, h=50, blank=Z))),
        ('Fill the empty places', f'Write {{r:0}} in an empty place. The number is {{y:{num(x)}}}. {{g:✓}}', svg(140, places([x], 24, Z, {e: BL for e, _ in D(x)} | {e: RE for e in Z}, 48) + tx(110, 130, num(x), 32)))], f'Do not leave the {pl(z[0])} out. It is <b>not</b> {num((int(str(x[0]).replace("0", "")), x[1] - 1))}.' if z else 'Put every digit in its own place.', f'“No {pl(z[0])}, so I write 0.”' if z else '“Each digit has its own place.”')


def wform(x): n, p = x; w, r = divmod(n, 10 ** p); return (f'{w} and ' if w else '') + f'{r} {pl(-p, r)}'
def wfrac(x): n, p = x; w, r = divmod(n, 10 ** p); return (f'{w} ' if w else '') + f'{r}/{10 ** p}'
def wordf(x, back=False, done=0, pic=False):
    n, p = x; w, r = divmod(n, 10 ** p); a = num(x) if back else wform(x); q = f'Write the number: {wform(x)}.' if back else f'Write {num(x)} in word form.'
    h = [f'Look at the last word: [[{p}]] digits after the point', f'Fill from the right: the last digit is [[{r % 10}]]', f'Write the rest: [[{a}]]'] if back else [f'Look at the last place: [[{pl(-p)}]]', f'Read after the point: [[{r}]]', f'Write the words: [[w|{a}]]']
    return fig(summed(P(q, h, a, ptools(x, True), (f'{pl(-p).capitalize()} means {p} digit{"s" * (p > 1)} after the point.' if back else f'The last place is {pl(-p)}. / I read the digits, then the place.', f'The answer is [{a}].'), pcv(x), q=True, done=done, pic=card1(chWf(x, back)) if done else ''), *((q, a, f'{num(x)} is {wform(x)}.') if back else (f'Write {num(x)} as a fraction.', wfrac(x), f'So {num(x)} is {wform(x)}.'))), places([x], 34, h=50, blank=range(-3, 7) if back else ()), places([x], 24, (-p,), h=44) + tx(110, 116, a, 17, BL))
def chWf(x, back=False):
    n, p = x; w, r = divmod(n, 10 ** p); N = pl(-p)
    if back: return chart('Write the number from words', wform(x), [('Look at the last word', f'{{y:{N.capitalize()}}} means {{y:{p} digits}} after the point.', svg(140, places([x], 44, range(-p, 0), h=50, blank=range(-3, 7)))), ('Fill from the right', f'Put the {{b:last digit}} of {r} in the {N} place.', svg(140, places([x], 44, C={e: BL for e in range(-3, 0)}, h=50, blank=[e for e, d in digits(x) if e >= 0 or 10 ** (p + e) > r])))
        , ('Write the rest', (f'Write {{r:0}} in the empty place. ' if r < 10 ** (p - 1) else '') + f'The number is {{y:{num(x)}}}. {{g:✓}}', svg(140, places([x], 24, [e for e in range(-p, 0) if 10 ** (p + e) > r], {e: BL if 10 ** (p + e) <= r else RE for e in range(-p, 0)}, 48) + tx(110, 130, num(x), 32)))], f'{wform(x).capitalize()} is <b>not</b> {num((w * 10 ** (p - 1) + r, p - 1))}. Use {p} digits after the point.' if r < 10 ** (p - 1) else f'{N.capitalize()} needs {p} digits after the point.', f'“{N.capitalize()}: {p} digits after the point.”')
    return chart('Write the word form', num(x), [('Look at the last place', f'The last digit is in the {{y:{N}}} place.', svg(140, places([x], 44, (-p,), h=50))), ('Read after the point', f'Read {{b:{r}}} like a whole number. Then say the place.', svg(140, line(58, x, 40, {e: (BL, '') for e in range(-p, 0)}) + tx(110, 112, f'{r} {pl(-p, r)}', 21, BL))),
        ('Write the words', (f'The point is {{r:and}}: ' if w else 'There are 0 ones: ') + f'{{y:{wform(x)}}}. {{g:✓}}', svg(140, line(44, x, 32) + arr(110, 56, 110, 84) + tx(110, 120, wform(x), min(20, 370 / len(wform(x))), BL)))], f'{num(x)} is <b>not</b> {r} {pl(1 - p)}. Look at the <b>last</b> place.', f'“{wform(x)}.”')


# ------------------------------------------------------------------ money
def qr(x): return f'QR {num(x)}'
def rd(x): return f'QR {x[0] // 100} and {x[0] % 100} dh'
def mtools(x):
    n = x[0]; w, r = divmod(n, 100); bills, coins = [], []
    for b in (100, 50, 10, 5, 1):
        while w >= b: bills.append(b); w -= b
    for c in (50, 25, 10, 5, 1):
        while r >= c: coins.append(c); r -= c
    return ([dict(k='coins', bills=bills, coins=coins)] if len(bills) + len(coins) < 12 else []) + ptools(x)
def mcv(x): return ([f'Make QR {x[0] // 100} with notes.', f'Make {x[0] % 100} dh with coins.', 'Say the riyals first, then the dirhams.'], ['Draw a chart: riyals, tenths, hundredths.', f'Write the digits of {num(x)}.', 'The point comes after the riyals.'])
def mpic(x, y, z=30, two_=False):
    """riyals | point | dirhams in 2 boxes"""
    w, r = divmod(x[0], 100); W = 28 + 18 * len(str(w)); a = 110 - (W + 98) / 2; k = lambda X, Y, w_, s, c, f='#fff': f'<rect x="{X}" y="{Y}" width="{w_}" height="44" rx="5" fill="{f}" stroke="#222" stroke-width="1.6"/>' + tx(X + w_ / 2, Y + 33, s, z, c)
    return tx(a + W / 2, y - 6, 'riyals', 14, BL) + tx(a + W + 60, y - 6, 'dirhams', 14, OR) + k(a, y, W, w, BL, LB) + f'<circle cx="{a + W + 10}" cy="{y + 38}" r="4" fill="#111"/>' + k(a + W + 20, y, 38, r // 10 if two_ else '', RE if r < 10 else OR, YE if r < 10 and two_ else LO) + k(a + W + 58, y, 38, r % 10 if two_ else '', OR, LO)
def money(x, back=False, done=0, pic=False):
    w, r = divmod(x[0], 100); a = rd(x) if back else qr(x); q = f'Write {qr(x)} as riyals and dirhams.' if back else f'Write {rd(x)} as a decimal.'
    h = [f'Look before the point: QR [[{w}]]', f'Look after the point: [[{r}]] dh', f'Write both: [[{a}]]'] if back else [f'Write the riyals: [[{w}]] before the point', f'Write the dirhams: [[{r:02d}]] after the point', f'Write the amount: [[{a}]]']
    return fig(summed(P(q, h, a, mtools(x) + ([] if back else [nline(x)]), ('Riyals go before the point. / Dirhams need 2 digits.', f'The answer is [{a}].'), mcv(x), q=True, done=done, pic=card1(chM(x, back)) if done else ''), *((f'Write {num(x)} as a fraction.', wfrac(x), f'So {qr(x)} = {a}.') if back else (q, a, f'{rd(x)} = {qr(x)}.'))), mpic(x, 44), mpic(x, 24, 30, True) + tx(110, 112, a, 21, BL))
def chM(x, back=False):
    w, r = divmod(x[0], 100)
    if back: return chart('A decimal as riyals and dirhams', qr(x), [('Look before the point', f'{{b:{w}}} is the number of riyals.', svg(140, line(84, x, 44, {e: (BL, 'y') for e, _ in digits(x) if e >= 0}))), ('Look after the point', f'2 digits: {{o:{r:02d}}} is {{o:{r} dirhams}}.', svg(140, line(84, x, 44, {-1: (OR, 'y'), -2: (OR, 'y')}))), ('Write both', f'{{y:{rd(x)}}}. {{g:✓}}', svg(140, mpic(x, 34, 30, True) + tx(110, 122, rd(x), 21)))], f'{qr(x)} is <b>not</b> {r // 10 if r % 10 == 0 else str(r) + "0"} dh. There are 100 dirhams in QR 1.', f'“{w} riyals and {r} dirhams.”')
    return chart('Riyals and dirhams as a decimal', rd(x), [('Write the riyals', f'{{b:{w}}} riyals go {{y:before}} the point.', svg(140, mpic(x, 50))), ('Write the dirhams', f'Dirhams need {{y:2 digits}}: {{o:{r} dh}} is {{o:{r:02d}}}.', svg(140, mpic(x, 50, 30, True))), ('Write the amount', f'{rd(x)} = {{y:{qr(x)}}}. {{g:✓}}', svg(140, line(84, x, 44, {-1: (RE if r < 10 else OR, 'y'), -2: (OR, 'y')} | {e: (BL, '') for e, _ in digits(x) if e >= 0})))], f'{r} dh is <b>not</b> 0.{r}. It is {r} hundredths: 0.{r:02d}.' if r < 10 else 'Do not mix the riyals and the dirhams.', f'“{w} riyals, point, {r}.”' if r > 9 else '“Dirhams need 2 digits.”')
def mbad(x): w, r = divmod(x[0], 100); return f'QR {w}.{r}' if r < 10 else f'QR {w}.0{r // 10}' if r % 10 == 0 else None
def mwhy(x): return 'did not use 2 digits for the dirhams' if x[0] % 100 < 10 else 'put the dirhams in the wrong place'
def mright(x, who, ok, done=0):
    y = 'My answer is the same.' if ok else f'{who} {mwhy(x)}.'
    return fig(summed(P(f'{who} says {rd(x)} = {qr(x) if ok else mbad(x)}. Is {who} right?', [f'Solve it yourself: {rd(x)} = [[{qr(x)}]]', 'Compare: [[' + ('match' if ok else 'do not match') + ']]', f'Say why: [[w|{y}]]'], f'Yes. {rd(x)} = {qr(x)}.' if ok else f'No. {rd(x)} = {qr(x)}. {y}', [t for t in mtools(x) if t['k'] != 'coins'] + [pw(x)], ('I solve it myself. / Then I compare.', f'{rd(x)} = [{qr(x)}]. / {who} is [{"right" if ok else "not right"}].'), mcv(x), q=True, done=done, pic=card1(chMR(x)) if done else ''), f'{x[0] // 100} + {num((x[0] % 100, 2))} = ?', num(x), f'So {rd(x)} = {qr(x)}. {who} is {"right" if ok else "not right"}.'), mpic(x, 44), mpic(x, 24, 30, True) + tx(110, 112, qr(x), 21, BL))
def chMR(x): return chartR(tx(118, 48, qr(x), 18, '#0D47A1'), f'{rd(x)} = {mbad(x)}', mwhy(x), 'Dirhams need 2 digits.', mpic(x, 24, 30, True) + tx(110, 116, qr(x), 26), vs(mbad(x) or qr(x), qr(x)))


# ------------------------------------------------------------------ 10 times and one tenth
def two_rows(a, b, up, z=22):
    """a over b in one chart, an arrow for the move"""
    m = max(a, b); t = len(str(m)) - 1; w = min(44, 200 / (t + 1)); x0 = 110 - w * (t + 1) / 2; o = ''
    for i in range(t + 1): o += tx(x0 + w * (i + .5), 18, SH[t - i], 14, '#333')
    for j, (v, c) in enumerate(((a, BL), (b, RE))):
        s = str(v).rjust(t + 1); Y = 24 + j * 58
        for i, ch in enumerate(s): o += f'<rect x="{x0 + w * i:.1f}" y="{Y}" width="{w:.1f}" height="36" fill="#fff" stroke="#444" stroke-width="1.6"/>' + (tx(x0 + w * (i + .5), Y + 27, ch, 25, c if ch != '0' else '#111') if ch != ' ' else '')
        if j == 0: k = t + 1 - len(str(a))
    q = x0 + w * (k + .5); return o + arr(q, 60, q + (-w if up else w), 81, OR)
def ten(n, up, done=0, pic=False):
    b = n * 10 if up else n // 10; d = int(str(n)[0]); e = len(str(n)) - 1; q = f'What is 10 times {n:,}?' if up else f'What is one tenth of {n:,}?'; f = e + (1 if up else -1); W = 'left' if up else 'right'; eqn = f'10 × {n:,}' if up else f'{n:,} ÷ 10'
    return fig(summed(P(q, [f'Put it on a chart: {n:,}', f'Move 1 place {W}: now {d} [[{pl(f, d)}]]', f'Write the number: {eqn} = [[{b:,}]]'], f'{b:,}', [dict(k='pvchart', cols=[SH[i] for i in range(max(e, f), -1, -1)], digits=n), dict(k='numberline', **{'from': 0, 'to': 10 * min(n, b), 'step': min(n, b)}, labels='all', marks=[max(n, b)]) if min(n, b) % 10 == 0 or min(n, b) < 10 else dict(k='numberline', **{'from': 0, 'to': 10 * min(n, b), 'step': min(n, b)}, marks=[max(n, b)])], (f'{"10 times" if up else "One tenth"}: the digit moves 1 place {W}.', f'{eqn} = [{b:,}].'), ([f'Make {n:,} with place value cards.', f'Move each digit 1 place {W}.', 'Read the new number.'], ['Draw a place value chart.', f'Write {n:,}.', f'Move each digit 1 place {W}.']), q=True, done=done, pic=card1(ch10(n, up)) if done else ''), f'{eqn} = ?', f'{b:,}', f'{eqn} = {b:,}.'), places([(n, 0)], 34, h=50), two_rows(n, b, up))
def ch10(n, up):
    b = n * 10 if up else n // 10; d = int(str(n)[0]); e = len(str(n)) - 1; f = e + (1 if up else -1); W = 'left' if up else 'right'; eqn = f'10 × {n:,}' if up else f'{n:,} ÷ 10'
    return chart('10 times a number' if up else 'One tenth of a number', f'10 times {n:,}' if up else f'one tenth of {n:,}', [('Put it on a chart', f'The {{b:{d}}} is in the {{y:{pl(e)}}} place.', svg(140, places([(n, 0)], 44, (e,), {e: BL}, 50))), (f'Move 1 place {W}', f'{"10 times: bigger" if up else "One tenth: smaller"}. {{b:{d} {pl(e, d)}}} becomes {{r:{d} {pl(f, d)}}}.', svg(140, two_rows(n, b, up))),
        ('Write the number', f'{eqn} = {{y:{b:,}}}. {{g:✓}}', svg(140, tx(110, 56, f'{n:,}', 34, BL) + arr(110, 66, 110, 92, OR) + tx(150, 86, '× 10' if up else '÷ 10', 17, OR) + tx(110, 128, f'{b:,}', 34, RE)))], f'One tenth of {n:,} is <b>not</b> {n * 10:,}. One tenth is smaller.' if not up else f'10 times {n:,} is <b>not</b> {n + 10:,}. We multiply. We do not add 10.', f'“{"10 times" if up else "One tenth"}: 1 place {W}.”')
def same_(n, i, done=0, pic=False):
    """the digits at places i + 1 and i are the same"""
    d = n // 10 ** i % 10; a, b = d * 10 ** (i + 1), d * 10 ** i; q = f'Write the value of each {d} in {n:,}.'
    return fig(summed(P(q, [f'Name the 2 places: [[{pl(i + 1)}]] and [[{pl(i)}]]', f'Write each value: [[{a:,}]] and [[{b:,}]]', f'Compare: {a:,} is [[10]] times {b:,}'], f'{a:,} and {b:,}', [dict(k='pvchart', cols=[SH[k] for k in range(len(str(n)) - 1, -1, -1)], digits=n)], (f'I read the place of each {d}. / One place left is 10 times as much.', f'The values are [{a:,}] and [{b:,}].'), ([f'Make {n:,} with place value cards.', f'Point to each {d}.', 'Read the name of its place.'], ['Draw a place value chart.', f'Write the digits of {n:,}.', f'Circle each {d}.']), q=True, done=done, pic=card1(chS(n, i)) if done else ''), q, f'{a:,} and {b:,}', f'{a:,} is 10 times {b:,}.'), places([(n, 0)], 34, h=50), places([(n, 0)], 24, (i, i + 1), {i + 1: BL, i: OR}, 44) + tx(110, 116, f'{a:,} and {b:,}', 20, BL))
def chS(n, i):
    d = n // 10 ** i % 10; a, b = d * 10 ** (i + 1), d * 10 ** i; return chart('The same digit in 2 places', f'the value of each {d} in {n:,}', [('Name the 2 places', f'{{b:{pl(i + 1).capitalize()}}} and {{o:{pl(i)}}}.', svg(140, places([(n, 0)], 44, (i, i + 1), {i + 1: BL, i: OR}, 50))), ('Write each value', f'{{b:{d} {pl(i + 1)}}} is {{b:{a:,}}}. {{o:{d} {pl(i)}}} is {{o:{b:,}}}.', svg(140, tx(110, 56, f'{a:,}', 34, BL) + tx(110, 112, f'{b:,}', 34, OR))),
        ('Compare', f'{{b:{a:,}}} is {{y:10 times}} {{o:{b:,}}}. {{g:✓}}', svg(140, tx(110, 36, f'{b:,}', 30, OR) + arr(110, 48, 110, 86, RE) + tx(150, 74, '× 10', 20, RE) + tx(110, 122, f'{a:,}', 30, BL)))], f'The two {d}s look the same. They do <b>not</b> have the same value.', '“1 place left is 10 times as much.”')


# ------------------------------------------------------------------ sequences
class Sq:
    def __init__(s, a, st, p, m=4): s.p, s.st = p, st; s.t = [a + st * i for i in range(m + 2)]; s.s = [num((v, p)) for v in s.t]; s.r = num((abs(st) // 10, 1) if p == 2 and st % 10 == 0 else (abs(st), p)); s.op = '+' if st > 0 else '−'; s.rule = f'{"add" if st > 0 else "subtract"} {s.r}'
    def jump(s, known, y=84, last=()):
        k = [i for i in known]; n = max(list(k) + list(last)) + 1; w = 176 / (n - 1); X = lambda i: 22 + w * i; o = f'<path d="M12 {y}H208" stroke="#222" stroke-width="2"/>'; z = min(15, w / 2.2 if s.p < 2 else w / 2.6)
        for i in range(n):
            o += f'<path d="M{X(i):.1f} {y - 6}v12" stroke="#222" stroke-width="2"/>' + (tx(round(X(i), 1), y + 24, s.s[i], z, RE if i in last else '#111') if i in k or i in last else hl(X(i) - 11, y + 10, 22, 18) + tx(round(X(i), 1), y + 24, '?', 15))
            if i: o += f'<path d="M{X(i - 1):.1f} {y - 9} Q{X(i) - w / 2:.1f} {y - 38} {X(i):.1f} {y - 9}" fill="none" stroke="{OR}" stroke-width="2.2"/>' + tx(round(X(i) - w / 2, 1), y - 29, f'{s.op} {s.r}', min(13, w / 3), OR)
        return o
    def tools(s, i, j):
        lo, hi = sorted((s.t[i], s.t[j])); u = 10 ** s.p; a, b = lo / u, hi / u; f = lambda v: round(v, 2); st = abs(s.st) / u
        return [dict(k='numberline', **{'from': f(a), 'to': f(b), 'step': f(st)}, decimals=s.p, jumps=[[f(s.t[q] / u), f(s.t[q + 1] / u), f'{s.op} {s.r}'] for q in range(i, j)]), pv((s.t[i], s.p))]
    def cv(s): return ([f'Make {s.s[0]} with place value counters.', f'{"Add" if s.st > 0 else "Take away"} {s.r} each time.', 'Read the new number.'], ['Draw a number line.', f'Jump {s.r} each time.', 'Write the number where you land.'])
def nxt(s, done=0, pic=False):
    q = f'Write the next 2 numbers: {", ".join(s.s[:4])}'; a = f'{s.s[4]}, {s.s[5]}'
    return fig(summed(P(q, [f'Find the rule: [[{s.rule}]]', f'Use the rule: {s.s[3]} {s.op} {s.r} = [[{s.s[4]}]]', f'Use it again: {s.s[4]} {s.op} {s.r} = [[{s.s[5]}]]'], a, s.tools(3, 5), (f'I find the rule: {s.rule}. / I use it again and again.', f'The next numbers are [{s.s[4]}] and [{s.s[5]}].'), s.cv(), q=True, done=done, pic=card1(chQ(s)) if done else ''), f'{s.s[3]} {s.op} {s.r} = ?', s.s[4], f'{s.s[4]} {s.op} {s.r} = {s.s[5]}. The next numbers are {a}.'), s.jump(range(4), 74), s.jump(range(4), 74, (4, 5)))
def miss(s, i, done=0, pic=False):
    L = s.s[:4]; q = 'Find the missing number: ' + ', '.join('___' if j == i else v for j, v in enumerate(L)); K = [j for j in range(4) if j != i]
    return fig(summed(P(q, [f'Find the rule: [[{s.rule}]]', f'Use the rule: {L[i - 1]} {s.op} {s.r} = [[{L[i]}]]', f'Check: {L[i]} {s.op} {s.r} = [[{L[i + 1]}]]'], L[i], s.tools(i - 1, i + 1), (f'I find the rule: {s.rule}. / I use it on {L[i - 1]}.', f'The missing number is [{L[i]}].'), s.cv(), q=True, done=done, pic=card1(chQ(s, i)) if done else ''), f'{L[i - 1]} {s.op} {s.r} = ?', L[i], f'The missing number is {L[i]}.'), s.jump(K, 74), s.jump(K, 74, (i,)))
def chQ(s, i=None):
    up = s.st > 0; K = [j for j in range(4) if j != i]; a, b = (0, 1) if i is None or i > 1 else (2, 3); L = s.s; w = 'Add' if up else 'Subtract'; sub = f'{L[b]} − {L[a]}' if up else f'{L[a]} − {L[b]}'
    c1 = ('Find the rule', f'Look at 2 numbers side by side. {{b:{sub}}} = {{r:{s.r}}}.', svg(140, eq(76, [(L[a], 0, 1, BL), '→', (L[b], 0, 1, BL)], 34) + tx(110, 38, f'{s.op} {s.r}', 20, OR)))
    if i is None: return chart('Count on: the next numbers' if up else 'Count back: the next numbers', ', '.join(L[:4]) + ', ?, ?', [c1, ('Use the rule', f'{w} {{r:{s.r}}} {"to" if up else "from"} the {{y:last number}}: {L[3]} {s.op} {s.r} = {{b:{L[4]}}}.', svg(140, s.jump(range(4), 84, (4,)))), ('Use it again', f'{L[4]} {s.op} {s.r} = {{y:{L[5]}}}. {{g:✓}}', svg(140, s.jump(range(4), 84, (4, 5))))], f'{s.wrong()}', f'“The rule is {s.rule}.”')
    return chart('Find the missing number', ', '.join('?' if j == i else v for j, v in enumerate(L[:4])), [c1, ('Use the rule', f'{L[i - 1]} {s.op} {{r:{s.r}}} = {{b:{L[i]}}}.', svg(140, s.jump(K, 84, (i,)))), ('Check', f'{L[i]} {s.op} {s.r} must be the {{y:next number}}: {{b:{L[i + 1]}}}. {{g:✓}}', svg(140, eq(76, [(L[i], 0, 1, RE), '→', (L[i + 1], 0, 1, BL)], 34) + tx(110, 38, f'{s.op} {s.r}', 20, OR)))], 'The jump must be the same every time. Check both sides.', f'“The rule is {s.rule}. The missing number is {L[i]}.”')
def _wrong(s):
    u = 10 ** s.p
    for i in range(3, 5):      # the step that passes a whole number
        if s.st > 0 and s.t[i] // u != s.t[i + 1] // u: k = f'{s.t[i] // u}.{s.t[i] % u + s.st}'; return f'{s.s[i]} + {s.r} is <b>not</b> {k}. 10 tenths make 1 whole.' if s.p == 1 else f'{s.s[i]} + {s.r} passes a whole number. Take care.'
    return 'Keep the points in line. ' + ('Tenths go with tenths.' if s.p == 1 else 'Hundredths go with hundredths.')
Sq.wrong = _wrong


# ------------------------------------------------------------------ the lessons
LIST = {
    'g4-round-within-100000': ('round', dict(T=[('Round to the nearest 10,000', [4]), ('Round to the nearest 1,000 or 100', [3, 2])], n=(1001, 99999), p=[0])),
    'g4-round-within-1000000': ('round', dict(T=[('Round to the nearest 100,000', [5]), ('Round to the nearest 10,000 or 1,000', [4, 3])], n=(100001, 949999), p=[0])),
    'g4-round-to-1-decimal-place': ('round', dict(T=[('Round to the nearest tenth', [-1]), ('Round a longer number', [-1])], n=(1, 9), n2=(11, 400), p=[2], p2=[3])),
    'g5-round-decimals': ('round', dict(T=[('Round to the nearest whole number', [0]), ('Round to the nearest tenth or hundredth', [-1, -2])], n=(1, 40), p=[1, 2], p2=[3])),
    'g4-decimals-up-to-2-decimal-places': ('pv', dict(p=2, w=(0, 9), T='VEN')),
    'g5-place-value-within-1': ('pv', dict(p=3, w=(0, 0), T='VEN')),
    'g5-place-value-integers-and-decimals': ('pv', dict(p=3, w=(2, 49), T='VEN')),
    'g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form': ('pv', dict(p=3, w=(0, 9), T='WFB')),
    'g3-write-money-using-decimals': ('money', {}),
    'g4-place-value-10-times-and-one-tenth-of-a-digit-s-value': ('ten', {}),
    'g4-decimal-sequences': ('seq', {}),
}


def lesson(slug, k, L, info):
    r = random.Random(slug); seen = set(); who = [w for w in WHO if w != 'Omar']; r.shuffle(who); oks = [False, True] + r.sample([False, True, True, False], 4)
    def pick(make, key, f=lambda x: True):
        for _ in range(200000):
            x = make()
            if x is None or key(x) in seen or not f(x): continue
            seen.add(key(x)); return x
        raise SystemExit(f'no numbers for {slug}')
    T3 = lambda name, ch, fin, own: dict(name=name, chart=ch, finish=[fin(0), fin(1)], own=[own(i) for i in range(4)])
    if k == 'round':
        def mk(i, es=None):
            lo, hi = L.get('n2') if i and L.get('n2') else L['n']; ps = L.get('p2') if i and L.get('p2') else L['p']
            def g():
                p = r.choice(ps); e = r.choice(es or L['T'][i][1]); m = r.randrange(lo * 10 ** p, hi * 10 ** p)
                if p == 0 and r.random() < .5: m = m // 10 * 10 if m < 10 ** 5 else m // 100 * 100
                if m % 10 == 0 and p or e < 0 and p <= -e or m < 10 ** (e + p) or p == 0 and m % 10 ** e == 0: return None
                return R((m, p), e)
            return g
        key = lambda s: s.q; ups = []
        def nx(i, f=lambda s: True, es=None):      # up and stay about as often
            w = len(ups) % 2 == 0; s = pick(mk(i, es), key, lambda s: s.up == w and f(s)); ups.append(1); return s
        E = [t[1] for t in L['T']]; nm = [t[0] for t in L['T']]; c = lambda s: s.d < 9 and .15 < s.f < .85 and abs(s.f - .5) > .08 and len(set(str(s.x[0]))) > 2; two_e = lambda i, j: [E[i][j % len(E[i])]]; ok = lambda s: s.d < 9
        ty = [dict(name=nm[i], chart=rch(nx(i, c, two_e(i, 0)), nm[i]), finish=[rnd(nx(i, ok, two_e(i, j)), 1 - j, True) for j in range(2)], own=[rnd(nx(i, (lambda s: True) if j == 3 else ok, two_e(i, j))) for j in range(4)]) for i in range(2)]
        ty.append(dict(name='Is it right?', chart=rchR(nx(1, lambda s: c(s) and len(s.q) < 9)), finish=[rright(nx(i, ok), who[i], oks[i], 1 - i) for i in range(2)], own=[rright(nx(i % 2, ok), who[i], oks[i]) for i in range(2, 6)]))
        ex = [rnd(nx(0, ok)), rnd(nx(1, ok))]
    elif k == 'pv':
        p, (a, b) = L['p'], L['w']
        def g(): n = r.randrange(a, b + 1) * 10 ** p + r.randrange(1, 10 ** p); return (n, p) if n % 10 else None
        key = lambda x: x; nx = lambda f=lambda x: True: pick(g, key, f); uniq = lambda x: len({d for _, d in D(x)}) == len(D(x)); few = lambda x: 1 < len(D(x)) < 5 and D(x)[-1][0] < 0; z = lambda x: any(not d and e for e, d in digits(x)) and few(x); full = lambda x: len(D(x)) >= (3 if a or p == 3 else 2)
        turn = []
        def V(done=0, pic=False):
            x = nx(lambda x: uniq(x) and full(x)); q = [e for e, d in D(x) if e] if not a and not b else [e for e, d in D(x)]; e = q[len(turn) % len(q)]; turn.append(1); return value(x, e, done, pic)
        cv = nx(lambda x: uniq(x) and full(x) and dict(digits(x))[-2]) if 'V' in L['T'] else None
        MK = dict(V=lambda: T3('Find the value of a digit', chV(cv, -2), lambda i: V(1 - i, True), lambda i: V()),
                  E=lambda: T3('Write in expanded form', chE(nx(lambda x: few(x) and full(x) and uniq(x) and len(D(x)) < 5)), lambda i: expand(nx(few), False, 1 - i, True), lambda i: expand(nx(z if i % 2 else few))),
                  N=lambda: T3('Write the number', chN(nx(lambda x: z(x) and len(D(x)) > 1)), lambda i: compose(nx([few, z][i]), 1 - i, True), lambda i: compose(nx(z if i % 2 else few))),
                  W=lambda: T3('Write the word form', chWf(nx(lambda x: x[0] > 1000 and x[0] % 1000 > 100)), lambda i: wordf(nx(), False, 1 - i, True), lambda i: wordf(nx())),
                  F=lambda: T3('Write in expanded form with fractions', chE(nx(lambda x: len(D(x)) == 3 and uniq(x) and x[0] > 1000), True), lambda i: expand(nx(few), True, 1 - i, True), lambda i: expand(nx(z if i % 2 else few), True)),
                  B=lambda: T3('Write the number from words', chWf(nx(lambda x: x[0] > 1000 and 10 < x[0] % 1000 < 100), True), lambda i: wordf(nx([lambda x: True, lambda x: x[0] % 1000 < 100][i]), True, 1 - i, True), lambda i: wordf(nx(lambda x: (x[0] % 1000 < 100) == (i % 2 == 1)), True)))
        ty = [MK[c]() for c in L['T']]; ex = [V(), compose(nx(z))] if 'V' in L['T'] else [wordf(nx()), expand(nx(few), True)]
    elif k == 'money':
        def g(): r_ = r.randrange(1, 10) if r.random() < .34 else r.choice([10, 20, 30, 40, 50, 60, 70, 80, 90]) if r.random() < .3 else r.randrange(11, 100); return (r.randrange(1, 30) * 100 + r_, 2)
        key = lambda x: x; nx = lambda f=lambda x: True: pick(g, key, f); sm = lambda x: x[0] % 100 < 10; big = lambda x: x[0] % 100 > 10 and x[0] % 10; bd = lambda x: mbad(x) is not None
        ty = [T3('Riyals and dirhams as a decimal', chM(nx(lambda x: sm(x) and x[0] < 1000)), lambda i: money(nx([big, sm][i]), False, 1 - i, True), lambda i: money(nx([big, sm, lambda x: not x[0] % 10, big][i]))),
              T3('A decimal as riyals and dirhams', chM(nx(lambda x: big(x) and x[0] < 1000), True), lambda i: money(nx([big, sm][i]), True, 1 - i, True), lambda i: money(nx([big, sm, lambda x: not x[0] % 10, big][i]), True)),
              T3('Is it right?', chMR(nx(lambda x: sm(x) and x[0] < 1000)), lambda i: mright(nx(bd), who[i], oks[i], 1 - i), lambda i: mright(nx(bd), who[i + 2], oks[i + 2]))]; ex = [money(nx(sm)), money(nx(big), True)]
    elif k == 'ten':
        def g(up):
            def f(): m = r.randrange(2, 10) if r.random() < .6 else r.randrange(12, 100); n = m * 10 ** r.randrange(0 if up else 1, 4 if m < 10 else 3); return n if m % 10 and n < (50000 if up else 100000) else None
            return f
        nx = lambda up, f=lambda n: True: pick(g(up), lambda n: (up, n), f); one = lambda n: 1 < len(str(n)) < 5 and set(str(n)[1:]) == {'0'}
        def s2(): t = r.choice([3, 4, 4, 5]); i = r.randrange(0, t - 1); d = r.randrange(2, 10); s = [r.randrange(1, 10) for _ in range(t)]; s[t - 1 - i] = s[t - 2 - i] = d; n = int(''.join(map(str, s))); return (n, i) if str(n).count(str(d)) == 2 else None
        n2 = lambda f=lambda x: True: pick(s2, lambda x: x[0], f)
        ty = [T3('10 times a number', ch10(nx(True, lambda n: one(n) and n < 1000), True), lambda i: ten(nx(True, one if not i else lambda n: n > 9), True, 1 - i, True), lambda i: ten(nx(True), True)), T3('One tenth of a number', ch10(nx(False, lambda n: one(n) and n > 99), False), lambda i: ten(nx(False, one if not i else lambda n: n > 99), False, 1 - i, True), lambda i: ten(nx(False), False)),
              T3('The same digit in 2 places', chS(*n2(lambda x: 999 < x[0] < 10000 and x[1])), lambda i: same_(*n2(), 1 - i, True), lambda i: same_(*n2()))]; ex = [ten(nx(True), True), ten(nx(False), False)]
    else:
        def g(up):
            def f():
                p = 1 if r.random() < .62 else 2; st = r.randrange(1, 10) if p == 1 else r.choice([2, 3, 4, 5, 6, 10, 20, 25, 50]); a = r.randrange(1, 60) if p == 1 else r.randrange(5, 400)
                if not up: a += st * 6; st = -st
                s = Sq(a, st, p); return s if s.t[-1] > 0 and abs(s.st) > (1 if p == 1 else 0) and not any(v % 10 == 0 and p == 2 for v in s.t[:4]) else None
            return f
        nx = lambda up, f=lambda s: True: pick(g(up), lambda s: (s.t[0], s.st), f); cr = lambda s: s.p == 1 and s.t[3] // 10 != s.t[4] // 10 and s.t[3] % 10 + s.st > 10 and s.t[4] % 10
        ty = [T3('Count on: the next numbers', chQ(nx(True, cr)), lambda i: nxt(nx(True), 1 - i, True), lambda i: nxt(nx(True))), T3('Count back: the next numbers', chQ(nx(False, lambda s: s.p == 1)), lambda i: nxt(nx(False), 1 - i, True), lambda i: nxt(nx(False))),
              T3('Find the missing number', chQ(nx(True, lambda s: s.p == 1), 2), lambda i: miss(nx(not i), 1 + i, 1 - i, True), lambda i: miss(nx(i % 2 == 0), 1 + i // 2))]; ex = [nxt(nx(True)), miss(nx(False), 2)]
    return dict(grade=slug[1], cls='g' + slug[1], std=info['ccss'].replace(', ', ' · '), title=info['title'], types=ty, exit=ex)


def lessons():
    I_ = index(); return {s: lesson(s, k, L, I_[s]) for s, (k, L) in LIST.items()}
