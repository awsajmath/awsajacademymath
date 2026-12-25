"""Mastery Practice: percent, Grades 4 and 5 (12 lessons): what percent means, percents as fractions and decimals, ordering the
three kinds, a percent of an amount, and the whole from a percent of it. A percent is a whole number p of hundredths. LIST says each
lesson's kind and numbers; the numbers are picked by the lesson's own name (always the same ones) and worked out here."""
import random, re
from math import gcd
from draw import *
from content import Pn as P
from column import WHO, two, index
from fraccmp import change
from decimals import dec, table, grid, summed, chartR, ctools, ccv, SG

def cm(n): return f'{n:,}'
def dc(p): return dec((p // 10, 1)) if p % 10 == 0 else dec((p, 2))      # 40% is 0.4, 45% is 0.45
def low(p): g = gcd(p, 100); return f'{p // g}/{100 // g}'
def nd(f): return tuple(map(int, f.split('/')))
def card1(ch): return re.search(r'<svg.*?</svg>', ch, re.S)[0]      # step 1 done = the picture of the chart's first card, with these numbers
def color(x, done): return re.sub(r'<([bo]):([^>]*)>', r'{\1:\2}' if done else r'\2', x)


# ------------------------------------------------------------------ pictures
def pct(y, x, z=30, c=BL, X=110): return tx(X, y, f'{x}%', z, c)
def bar(y, d, k, h=34, top=None, low_=None, c=B5):
    """the whole in d equal parts, k shaded; top / low_: {part edge: words} over and under the bar"""
    w = 200 / d; o = ''.join(f'<rect x="{10 + i * w:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="{c if i < k else "#fff"}" stroke="#222" stroke-width="1.6"/>' for i in range(d))
    if d > 5 and 1 in (top or {}): top = {i: t for i, t in top.items() if i}
    if d > 5 and 1 in (low_ or {}): low_ = {i: t for i, t in low_.items() if i}
    an = lambda i: 'start' if i == 0 else 'end' if i == d else 'middle'; ax = lambda i: 6 if i == 0 else 216 if i == d else 10 + i * w
    return o + ''.join(tx(ax(i), y - 7, *((t, 15) if isinstance(t, (str, int)) else t), a=an(i)) for i, t in (top or {}).items()) + ''.join(tx(ax(i), y + h + 18, *((t, 15) if isinstance(t, (str, int)) else t), a=an(i)) for i, t in (low_ or {}).items())
def square(p):
    """the hundred square in a few shapes (the lesson's page stays small)"""
    x, y, s = 62, 8, 9.6; c, o = divmod(p, 10)
    return (f'<rect x="{x}" y="{y}" width="{c * s:.1f}" height="96" fill="{B5}"/>' if c else '') + (f'<rect x="{x + c * s:.1f}" y="{y}" width="{s}" height="{o * s:.1f}" fill="{B5}"/>' if o else '') + f'<path d="{"".join(f"M{x + i * s:.1f} {y}v96M{x} {y + i * s:.1f}h96" for i in range(11))}" fill="none" stroke="#333" stroke-width="1"/>'
def fig(p, a, b): p['fig'] = [svg(130, a), svg(130, b)]; return p
def fsq(p): return square(p), square(p) + tx(110, 124, f'{p} out of 100 = {p}%', 16, BL)
def g100(p, x=62, y=24, z=96): return grid(x, y, z, p)


# ------------------------------------------------------------------ the same amount as a fraction, a decimal, a percent
class C:
    """p hundredths; a, b = the kind the problem gives and the kind(s) it asks for ('f' 'd' 'p' 'dp' 'df'); src = the fraction it gives"""
    W = dict(f='fraction', d='decimal', p='percent')
    def __init__(s, p, a, b, src=None): s.p, s.a, s.b, s.src = p, a, b, src or f'{p}/100'; s.q = {'f': s.src, 'd': dc(p), 'p': f'{p}%'}[a]; s.ans = ' and '.join(s.out(k) for k in b)
    def out(s, k): return {'f': f'{s.p}/100', 'd': dc(s.p), 'p': f'{s.p}%'}[k]
    def ask(s): return f'Write {s.q} as a ' + ' and a '.join(s.W[k] for k in s.b) + '.'
    def how(s):
        p, h = s.p, f'{s.p}/100'; o100 = f'Out of 100: {p}% is [[{p}]] part' + 's' * (p > 1); mk = 'Make hundredths: ' + ('ready? [[Yes]]' if (p % 10 if s.a == 'd' else s.src == h) else f'{s.q} = [[{dec((p, 2)) if s.a == "d" else h}]]')
        if s.b == 'dp': return [mk, f'Write the decimal: [[{dc(p)}]]', f'Write the percent: [[{p}%]]']
        if s.b == 'df': return [o100, f'Write the decimal: [[{dc(p)}]]', f'Write the fraction: [[{h}]]']
        if s.a == 'p': return [o100] + ([f'Put the digits in: [[{p % 10}]] in the hundredths', f'Write the decimal: {p}% = [[{s.ans}]]'] if s.b == 'd' else [f'Write the fraction: [[{p}]] goes on top', f'Check: {p}% = [[{s.ans}]]'])
        if s.a == 'd': return [mk, f'Count hundredths: [[{p}]]', f'Write the percent: {s.q} = [[{p}%]]']
        return [mk, f'Count the parts: [[{p}]] out of 100', f'Write the percent: {s.q} = [[{p}%]]']
    def key(s): return s.b[-1] if s.a == 'f' else s.b[0]
    def sum(s): return f'Write {s.q} as a {s.W[s.key()]}.'
    def fin(s): return f'{s.q} = ' + (f'{s.p}/100 = ' if s.a == 'f' and s.src != f'{s.p}/100' else '') + ' = '.join(s.out(k) for k in s.b) + '.'
    def tools(s):
        p = s.p; a, d = nd(s.src); g = dict(k='decimalgrid', shaded=p); t = [g]
        if s.a == 'f': t += [dict(k='fractionbar', den=d if d <= 20 else 10, shaded=a if d <= 20 else p // 10)] if d <= 20 else []
        elif p % 10 == 0: t.append(dict(k='fractionbar', den=10, shaded=p // 10))
        if s.a != 'f' or s.key() == 'd': t.append(dict(k='pvchart', cols=['O', 't', 'h'], digits=dec((p, 2))))
        if s.a == 'f' and d <= 12: t.append(dict(k='fractionstrips', dens=[1, d], shade={str(d): a}))
        if s.a == 'f' and 1 < a <= 12 and d < 100: e = 100 // d; t.append(dict(k='barmodel', mode='equal', groups=a, each=e, total='?', answer=p, unit='%', fits=f'1 part is 100 ÷ {d} = {e}, so 1 part is {e}%. {a} parts: {a} × {e} ='))
        if len(t) < 2: t += hundredths(p)
        return t[:3]
    def say(s): return 'Percent means out of 100. / I write the number of hundredths.'
    def cv(s): p = s.p; c, o = divmod(p, 10); return ([f'Use a hundred square. Cover {p} squares.', 'Say the number of hundredths.', 'Say the percent.'], ['Draw a square with 10 columns. Each column is 10%.', 'Shade ' + ' and '.join(x for x in (f'{c} column' + 's' * (c > 1) if c else '', f'{o} small square' + 's' * (o > 1) if o else '') if x) + '.', 'Write the fraction, the decimal and the percent.'])
    # the usual mistakes: 7% = 0.7, 0.6 = 6%, 3/5 = 3%
    def bad(s):
        p = s.p
        if s.a == 'p' and p < 10: return dec((p, 1)) if s.key() == 'd' else f'{p}/10'
        if s.a == 'd' and p % 10 == 0: return f'{p // 10}%'
        if s.a == 'f' and s.src != f'{p}/100': return f'{nd(s.src)[0]}%'
        return None
    def why(s): return 'used tenths, not hundredths' if s.a != 'f' else 'did not make the bottom 100'


# hundredths with no smaller parts to show them: 2 more tools beside the hundred square
def hundredths(p): return [dict(k='fractionstrips', dens=[1, 100], shade={'100': p}), dict(k='fractionlines', dens=[100], marks=[f'{p}/100'])]
def cards(s):
    p = s.p; h = f'{p}/100'; a, d = nd(s.src); one = 'hundredth' + 's' * (p > 1); ck = ' {g:✓}'
    c100 = ('Out of 100', f'{{y:%}} means {{y:out of 100}}. {p}% is {{b:{p}}} out of 100.', svg(150, g100(p) + tx(110, 140, f'{p} out of 100', 17, BL)))
    cmake = ('Make hundredths', f'Change the bottom to {{y:100}}. Multiply top <b>and</b> bottom by {{r:{100 // d}}}.' + (' Is it 100? Then it is ready.' if s.b == 'p' else ''), svg(150, change(74, (0, a, d), (0, p, 100), BL, LB)))
    cdec = ('Write the decimal', f'{{b:{p} {one}}}. The last digit goes in the {{y:hundredths}} place.', svg(150, table([(p, 2)], 40, hi=2, C=(BL,), h=48)))
    eqn = lambda L, y=74, z=30: svg(150, ''.join(L))
    if s.b == 'dp': c = [cmake, cdec, ('Write the percent', f'{{b:{p}}} hundredths is {{b:{p}}}{{y:%}}.{ck}', svg(150, eq(40, [(0, p, 100, BL, None, YE), '=', (f'{p}%', 0, 1, BL)], 26) + tx(110, 116, f'{dc(p)} = {p}%', 30)))]; w = f'{s.src} is <b>not</b> {a}%. Make hundredths first.'
    elif s.b == 'df': c = [c100, cdec, ('Write the fraction', f'{{b:{p}}} goes on top. {{y:100}} goes on the bottom.{ck}', svg(150, tx(66, 84, f'{p}% =', 30) + fr(160, 74, p, 100, 30, BL, LB, YE)))]; w = f'{p}% is <b>not</b> {p}/10. Percent means out of 100.' if p < 10 else f'{p}% is <b>not</b> {p}. It is less than 1 whole.'
    elif s.a == 'p' and s.b == 'd': c = [c100, ('Put the digits in', f'{{b:{p} {one}}}. The last digit goes in the {{y:hundredths}} place.', cdec[2]), ('Write the decimal', f'{{y:2 digits}} after the point: {dec((p, 2))}.{ck}', svg(150, tx(110, 84, f'{p}% = {dec((p, 2))}', 32)))]; w = f'{p}% is <b>not</b> {dec((p, 1))}. Use the hundredths place.' if p < 10 else f'{p}% is <b>not</b> {p}. It is less than 1 whole.'
    elif s.a == 'p': c = [c100, ('Write the fraction', f'{{b:{p}}} goes on top. {{y:100}} goes on the bottom.', svg(150, fr(110, 74, p, 100, 38, BL, LB, YE))), ('Check', f'{p}% and {h} are the same amount.{ck}', svg(150, tx(66, 84, f'{p}% =', 30) + fr(160, 74, p, 100, 30)))]; w = f'{p}% is <b>not</b> {p}/10. Percent means out of 100.' if p < 10 else 'The bottom is always 100, <b>not</b> 10.'
    elif s.a == 'd':
        c = [('Make hundredths', f'1 place: add a {{r:zero}}. {dc(p)} is the same as {dec((p, 2))}. 2 places: it is ready.' if p % 10 == 0 else 'The last digit is in the {y:hundredths} place. It is ready.') + (svg(150, table([(p, 2)], 40, hi=None if p % 10 == 0 else 2, C=(BL,), h=48, zeros=[0] if p % 10 == 0 else ())),),
             ('Count hundredths', f'{dc(p)} is {{b:{p} {one}}}. That is {{b:{p}}} out of 100.', c100[2]), ('Write the percent', f'{{b:{p}}} hundredths is {{b:{p}}}{{y:%}}.{ck}', svg(150, tx(110, 84, f'{dc(p)} = {p}%', 32)))]; w = f'{dc(p)} is <b>not</b> {p // 10}%. Make hundredths first.' if p % 10 == 0 else f'{dc(p)} is <b>not</b> 0.{p}%. Count the hundredths.'
    else: c = [cmake if s.src != h else ('Make hundredths', '{y:100} means hundredths. The bottom is ready.', svg(150, fr(110, 74, p, 100, 38, BL, None, YE))), ('Count the parts', f'{{b:{p}}} parts out of {{y:100}}.', c100[2]), ('Write the percent', f'{{b:{p}}} out of 100 is {{b:{p}}}{{y:%}}.{ck}', svg(150, fr(56, 74, a, d, 32) + tx(142, 86, f'= {p}%', 32)))]; w = f'{s.src} is <b>not</b> {a}%. Make the bottom 100 first.' if s.src != h else f'Percent means out of 100. Write the {{y:%}} sign.'
    return c, w, f'“{p} out of 100 is {p} percent.”' if s.b != 'dp' else f'“{p} hundredths is {dc(p)}. It is {p} percent.”'


def conv0(s, done=0, pic=False):
    pc = cards(s)[0][0][2] if done else ''
    return summed(P(s.ask(), s.how(), s.ans, s.tools(), (s.say(), f'{s.q} = [{s.out(s.b[0])}].' if len(s.b) < 2 else f'{s.q} = [{s.out(s.b[0])}] = [{s.out(s.b[1])}].'), s.cv(), q=True, done=done, pic=pc), s.sum(), s.out(s.key()), s.fin())
def cfig(s): a, d = nd(s.src); return (bar(36, d, a, 38), bar(36, d, a, 38, {0: '0%', d: '100%'}, {a: (f'{s.p}%', 18, BL)})) if s.a == 'f' and d <= 20 else fsq(s.p)
def conv(s, *a): return fig(conv0(s, *a), *cfig(s))


def right0(s, who, ok, done=0):
    y = 'My answer is the same.' if ok else f'{who} {s.why()}.'
    return summed(P(f'{who} says {s.q} = {s.ans if ok else s.bad()}. Is {who} right?', [f'Solve it yourself: {s.q} = [[{s.ans}]]', 'Compare: [[' + ('match' if ok else 'do not match') + ']]', f'Say why: [[w|{y}]]'], f'Yes. {s.q} = {s.ans}.' if ok else f'No. {s.q} = {s.ans}. {y}', s.tools(),
                    ('I solve it myself. / Then I compare.', f'{s.q} = [{s.ans}]. / {who} is [{"right" if ok else "not right"}].'), s.cv(), q=True, done=done, pic=svg(150, mine(s)) if done else ''), s.sum(), s.ans, s.fin() + f' {who} is {"right" if ok else "not right"}.')
def right(s, *a): return fig(right0(s, *a), *cfig(s))


def line(y, s, v, z, c): return eq(y, [(*((0, *nd(s.src)) if s.a == 'f' else (s.q, 0, 1)), c), '=', (*((0, *nd(v)) if '/' in v else (v, 0, 1)), c)], z)
def mine(s): return grid(74, 6, 74, s.p) + line(118, s, s.ans, 26, BL)
def convR(s):
    b = s.bad(); vv = lambda v, y, c: hl(66, y, 104, 44 if '/' in v else 36, YE) + (fr(118, y + 22, *nd(v), 19, c) if '/' in v else tx(118, y + 27, v, 25, c))
    his = tx(30, 48, 'Omar', 17) + vv(b, 22, RE) + tx(30, 112, 'Me', 17) + vv(s.ans, 86, BL) + tx(194, 86, '✗', 34, RE)
    return chartR(f'<g transform="translate(18 0)">{line(42, s, s.ans, 18, "#0D47A1")}</g>', f'{s.q} = {b}', s.why(), 'Make hundredths.', mine(s), his)


# ------------------------------------------------------------------ what percent means: words only
SEATS = [('A plane has 100 seats. <b:{a} seats> are full.', 'What percent are full?'), ('A class reads 100 books. <b:{a} books> are about animals.', 'What percent are about animals?'), ('A box has 100 dates. Sara eats <b:{a} dates>.', 'What percent are eaten?'), ('A team plays 100 games. It wins <b:{a} games>.', 'What percent are wins?'),
         ('A shop has 100 shirts. <b:{a} shirts> are white.', 'What percent are white?'), ('Ali shoots 100 balls. <b:{a} balls> go in.', 'What percent go in?'), ('A park has 100 trees. <b:{a} trees> are palm trees.', 'What percent are palm trees?'), ('A quiz has 100 questions. Reem gets <b:{a} questions> right.', 'What percent are right?')]
REST = [('<b:{a}%> of the seats are full.', 'What percent are empty?'), ('<b:{a}%> of the students walk to school. The rest come by bus.', 'What percent come by bus?'), ('Omar reads <b:{a}%> of a book.', 'What percent is left to read?'), ('<b:{a}%> of a wall is painted.', 'What percent is not painted?'),
        ('A phone battery is at <b:{a}%>.', 'What percent is used?'), ('<b:{a}%> of the cars are white. The rest are not.', 'What percent are not white?'), ('A tank is <b:{a}%> full.', 'What percent is empty?'), ('Noor saves <b:{a}%> of QR 100 and spends the rest.', 'What percent is spent?')]
PART = [('A bar has <o:{d} equal parts>. <b:{a} parts> are blue.', 'What percent is blue?'), ('A pizza has <o:{d} equal slices>. Ali eats <b:{a} slices>.', 'What percent is eaten?'), ('A garden has <o:{d} equal beds>. <b:{a} beds> have flowers.', 'What percent has flowers?'), ('A ribbon has <o:{d} equal parts>. Sara cuts off <b:{a} parts>.', 'What percent is cut off?'),
        ('A game has <o:{d} levels>. Omar finishes <b:{a} levels>.', 'What percent is finished?'), ('A shelf has <o:{d} equal boxes>. <b:{a} boxes> are full.', 'What percent is full?'), ('A path has <o:{d} equal parts>. Reem walks <b:{a} parts>.', 'What percent is walked?'), ('A cake has <o:{d} equal pieces>. The class eats <b:{a} pieces>.', 'What percent is eaten?')]
def words(t, done=0, **k): return color(t[0].format(**k), done) + ' ' + ('{y:' + t[1] + '}' if done else t[1])
S100 = svg(136, g100(1, 62, 14) + tx(110, 130, '1 part is 1%', 17, BL))
def seats0(p, t, done=0, pic=False):
    s = C(p, 'f', 'p'); return summed(P(words(t, done, a=p), ['Out of 100: 1 part is [[1%]]', f'Count the parts: [[{p}]] out of 100', f'Write the percent: [[{p}%]]'], f'{p}%', [dict(k='decimalgrid', shaded=p), *hundredths(p)], (s.say(), f'{p} out of 100 is [{p}%].'), s.cv(), q=True, done=done, pic=S100 if done else ''), f'Write {p}/100 as a percent.', f'{p}%', f'{p}/100 = {p}%.')
def seats(p, *a): return fig(seats0(p, *a), *fsq(p))
def restq0(p, t, done=0, pic=False):
    r = 100 - p; w = dict(k='barmodel', mode='partwhole', whole=100, parts=[p, '?'], answer=r)
    return summed(P(words(t, done, a=p), ['Draw the whole: [[100%]]', f'Subtract: 100 − {p} = [[{r}]]', f'Write the percent: [[{r}%]]'], f'{r}%', [w, dict(k='partwhole', whole=100, parts=[p, '?']), dict(k='numberline', **{'from': 0}, to=100, step=10, marks=[p])], ('The whole is 100%. / I subtract the part I know.', f'100 − {p} = [{r}]. / The rest is [{r}%].'),
                    ([f'Use a hundred square. Cover {p} squares.', 'Count the squares that are left.', 'Say the percent.'], ['Draw a bar. Write 100% over it.', f'Shade {p}%. Write ? on the rest.', f'Subtract: 100 − {p}.']), q=True, done=done, pic=svg(130, wbar(p)) if done else ''), f'{p} + ? = 100', str(r), f'The rest is {r}%.')
def restq(p, *a): return fig(restq0(p, *a), wbar(p), wbar(p, 40, f'{100 - p}%', O5))
def wbar(p, y=40, q='?', rc='#fff'): w = 2 * p; return f'<rect x="10" y="{y}" width="{w}" height="40" fill="{B5}" stroke="#222"/><rect x="{10 + w}" y="{y}" width="{200 - w}" height="40" fill="{rc}" stroke="#222"/>' + tx(10 + p, y + 27, f'{p}%', 18) + tx(110 + p, y + 27, q, 20) + f'<path d="M10 {y - 6} v-7 h200 v7" fill="none" stroke="#111" stroke-width="1.8"/>' + tx(110, y - 18, '100%', 17, OR)
def partq0(a, d, t, done=0, pic=False):
    e = 100 // d; s = C(a * e, 'f', 'p', f'{a}/{d}'); return summed(P(words(t, done, a=a, d=d), [f'Draw the bar: [[{d}]] equal parts', f'Find 1 part: 100% ÷ {d} = [[{e}%]]', f'Count the parts: {a} × {e}% = [[{a * e}%]]'], f'{a * e}%', s.tools(), ('The whole is 100%. / I find 1 part first.', f'1 part is [{e}%]. / {a} parts are [{a * e}%].'),
                    ([f'Make a strip with {d} equal parts.', f'Write {e}% on each part.', f'Count {a} parts.'], [f'Draw a bar with {d} equal parts.', f'Write {e}% in each part. Shade {a} parts.', 'Add the shaded parts.']), q=True, done=done, pic=svg(130, bar(46, d, 0, 38, {0: '0%', d: '100%'})) if done else ''), s.sum(), f'{a * e}%', f'{a}/{d} = {a * e}%.')
def partq(a, d, *x): e = {0: '0%', d: '100%'}; return fig(partq0(a, d, *x), bar(42, d, a, 38, e), bar(42, d, a, 38, e, {a: (f'{100 // d * a}%', 18, BL)}))
def chS(p, t): return chart('What percent?', words(t, 1, a=p), [('Out of 100', '{y:Percent} means {y:out of 100}. The whole is 100 parts. {b:1 part} is {b:1%}.', S100), ('Count the parts', f'{{b:{p}}} parts out of 100.', svg(136, g100(p, 62, 14) + tx(110, 130, f'{p} out of 100', 17, BL))), ('Write the percent', f'{{b:{p}}} out of 100 is {{b:{p}}}{{y:%}}. {{g:✓}}', svg(136, eq(70, [(0, p, 100, BL), '=', (f'{p}%', 0, 1)], 30)))], 'Do not write only the number. Write the {y:%} sign.', f'“{p} out of 100 is {p} percent.”')
def chT(p, t): r = 100 - p; return chart('Find the rest', words(t, 1, a=p), [('Draw the whole', 'The whole is always {y:100%}. ' + f'Mark {{b:{p}%}}.', svg(130, wbar(p))), ('Subtract', f'Take the part you know from {{y:100}}.', svg(130, tx(110, 72, f'100 − {p} = {r}', 27))), ('Write the percent', f'The rest is {{o:{r}%}}. {{g:✓}}', svg(130, wbar(p, 40, f'{r}%', O5) + tx(110, 116, f'{p}% + {r}% = 100%', 18)))], 'Read the question. It asks for the {y:rest}, not for the part you know.', f'“{p} and {r} make 100. The rest is {r} percent.”')
def chP(a, d, t): e = 100 // d; return chart('Equal parts', words(t, 1, a=a, d=d), [('Draw the bar', f'{{o:{d}}} equal parts. The whole is {{y:100%}}.', svg(130, bar(46, d, 0, 38, {0: '0%', d: '100%'}))), ('Find 1 part', f'100 ÷ {{o:{d}}} = {{r:{e}}}. Each part is {{r:{e}%}}.', svg(130, bar(46, d, 1, 38, {0: '0%', d: '100%'}, {1: (f'{e}%', 17, RE)}))), ('Count the parts', f'{{b:{a}}} × {{r:{e}%}} = {{y:{a * e}%}}. {{g:✓}}', svg(130, bar(46, d, a, 38, {0: '0%', d: '100%'}, {a: (f'{a * e}%', 17, BL)})))], f'{a} of {d} parts is <b>not</b> {a}%. The whole is 100%.', f'“1 part is {e} percent. {a} parts are {a * e} percent.”')


# ------------------------------------------------------------------ fractions, decimals and percents: compare and order
def X(p, k, r):
    """p hundredths written as a percent, a decimal or a fraction"""
    return f'{p}%' if k == 'p' else dc(p) if k == 'd' else low(p)
def cx(z): return next(p for p in range(1, 100) if z in (f'{p}%', dc(p), low(p)))
def tup(p): return (p // 10, 1) if p % 10 == 0 else (p, 2)
def otools(L): return ctools([tup(p) for p in L])[:2] + [dict(k='decimalgrid', shaded=L[0])]
OS = ('I change all of them to percents. / Then I compare.',)
def ocv(L): return (['Make each amount on a hundred square.', 'Say each amount as a percent.', 'Put them in order.'], ['Draw a line from 0% to 100%.', 'Mark each amount.', 'Read them from left to right.'])
def comp0(a, b, done=0, pic=False):
    (p, s), (q, t) = a, b; g = '<' if p < q else '>'; ch = [(z, u) for z, u in ((s, p), (t, q)) if '%' not in z]
    return summed(P(f'{s} ___ {t}', ['Make percents: ' + (f'{ch[0][0]} = [[{ch[0][1]}%]]' if len(ch) < 2 else f'[[{p}%]] and [[{q}%]]'), f'Compare: {p}% [[{g}]] {q}%', f'Write the sign: {s} [[{g}]] {t}'], f'{s} {g} {t}', otools([p, q]), (OS[0], f'{p}% is [{"less" if g == "<" else "greater"}] than {q}%.'), ocv(a), done=done, pic=both2(a, b) if done else ''), f'Compare {dc(p)} and {dc(q)}.', f'{dc(p)} {g} {dc(q)}', f'So {s} {g} {t}.')
def comp(a, b, *x): return fig(comp0(a, b, *x), pline([]), pline([(a[0], BL), (b[0], OR)]))
def order0(L, up, done=0):
    R = sorted(L, reverse=not up); j = lambda Z: ', '.join(z for _, z in Z); a = j(R); w = 'smallest' if up else 'greatest'; pp = ', '.join(f'{p}%' for p, _ in L)
    return summed(P(f'Put in order, {w} first: {j(L)}', [f'Make percents: [[{pp}]]', f'Order the percents: [[{", ".join(f"{p}%" for p, _ in R)}]]', f'Write them in order: [[{a}]]'], a, otools([p for p, _ in L]), (OS[0], f'In order: [{a}].'), ocv(L), q=True, done=done, pic=all3(L) if done else ''), f'Order from {"smallest to greatest" if up else "greatest to smallest"}: {", ".join(dc(p) for p, _ in L)}.', ', '.join(dc(p) for p, _ in R), f'In order: {a}.')
WQ = [('{A} finishes <b:{a}> of a race. {B} finishes <o:{b}>.', 'Who goes farther?', 1), ('{A} reads <b:{a}> of a book. {B} reads <o:{b}>.', 'Who reads more?', 1), ('{A} eats <b:{a}> of a pizza. {B} eats <o:{b}>.', 'Who eats less?', 0), ('{A} gets <b:{a}> of the points. {B} gets <o:{b}>.', 'Who gets more points?', 1),
      ('{A} spends <b:{a}> of QR 100. {B} spends <o:{b}>.', 'Who spends less?', 0), ('{A} paints <b:{a}> of a wall. {B} paints <o:{b}>.', 'Who paints more?', 1), ('{A} fills <b:{a}> of a pitcher. {B} fills <o:{b}>.', 'Who fills less?', 0), ('{A} walks <b:{a}> of a path. {B} walks <o:{b}>.', 'Who walks farther?', 1)]
def order(L, *x): return fig(order0(L, *x), pline([]), pline([(p, c) for (p, _), c in sorted(zip(L, (BL, OR, GR)))]))
def story0(a, b, t, who, done=0):
    A, B = who; s, q, big = t; (p, u), (r, v) = a, b; w = A if (p > r) == bool(big) else B; g = '<' if p < r else '>'; k = lambda z, n: z if '%' in z else f'{z} = {n}%'
    return summed(P(color(s.format(A=A, B=B, a=u, b=v), done) + ' ' + ('{y:' + q + '}' if done else q), [f'Read and color: [[{p}%]] and [[{r}%]]', f'Compare: {p}% [[{g}]] {r}%', f'Answer the question: [[{w}]]'], f'{w}. {u} {g} {v}', otools([p, r]), (OS[0], f'{p}% is [{"less" if g == "<" else "greater"}] than {r}%. / The answer is [{w}].'), ocv(a), q=True, done=done, pic=both2(a, b) if done else ''), f'Compare {dc(p)} and {dc(r)}.', f'{dc(p)} {g} {dc(r)}', f'So {u} {g} {v}. The answer is {w}.')
def story(a, b, *x): return fig(story0(a, b, *x), pline([]), pline([(a[0], BL), (b[0], OR)]))
def chg(z, p, y, c):      # 3/5 = 60%
    if '%' in z: return tx(110, y + 8, z, 24, c)
    return eq(y, [(*((0, *nd(z)) if '/' in z else (z, 0, 1)), c), '=', (f'{p}%', 0, 1, c)], 23)
def both2(a, b): return svg(120, chg(a[1], a[0], 34, BL) + chg(b[1], b[0], 86, OR))
def all3(L): return svg(160, ''.join(chg(z, p, 30 + 50 * i, c) for i, ((p, z), c) in enumerate(zip(L, (BL, OR, GR)))))
def pline(L): return ''.join(f'<rect x="{10 + 20 * i}" y="70" width="20" height="16" fill="#fff" stroke="#222"/>' for i in range(10)) + ''.join(f'<circle cx="{10 + 2 * p}" cy="78" r="6.5" fill="{c}"/>' + tx(10 + 2 * p, 58 if i % 2 else 108, f'{p}%', 16, c) for i, (p, c) in enumerate(L)) + tx(12, 130, '0%', 14, '#333') + tx(204, 130, '100%', 14, '#333')
def ch2(a, b):
    (p, s), (q, t) = a, b; g = SG['<' if p < q else '>']; big = s if p > q else t
    return chart('Compare 2 numbers', f'{s} and {t}', [('Make percents', 'Write both as {y:percents}, so they are the same kind.', both2(a, b)), ('Compare', f'{{b:{p}%}} is {"less" if p < q else "more"} than {{o:{q}%}}.', svg(150, pline([(p, BL), (q, OR)]))), ('Write the sign', f'The open side goes to the {{y:bigger}} number: {big}. {{g:✓}}', svg(150, eq(74, [(*((0, *nd(s)) if '/' in s else (s, 0, 1)), BL), g, (*((0, *nd(t)) if '/' in t else (t, 0, 1)), OR)], 34)))], 'Do not compare them yet. First make them the same kind.', f'“{p} percent is {"less" if p < q else "more"} than {q} percent.”')
def ch3(L):
    R = sorted(L); cl = dict(zip([z for _, z in L], (BL, OR, GR)))
    return chart('Put 3 numbers in order', ', '.join(z for _, z in L), [('Make percents', 'Write all of them as {y:percents}.', all3(L)), ('Order the percents', f'Smallest first: {R[0][0]}%, {R[1][0]}%, {R[2][0]}%.', svg(150, pline([(p, cl[z]) for p, z in R]))), ('Write them in order', 'Use the numbers in the question. {g:✓}', svg(150, eq(74, [x for i, (_, z) in enumerate(R) for x in ([','] if i else []) + [(*((0, *nd(z)) if '/' in z else (z, 0, 1)), cl[z])]], 28)))], 'Read the question. Is it {y:smallest} first or {y:greatest} first?', '“Make them the same kind. Then put them in order.”')
def chW(a, b, t, who):
    x = story(a, b, t, who, 1); w = x['how'][2].split('[[')[1][:-2]; (p, s), (q, u) = a, b
    return chart('Solve a word problem', x['prompt'], [('Read and color', 'Color the {b:first number} and the {o:second number}. Change both to percents.', both2(a, b)), ('Compare', f'{{b:{p}%}} is {"less" if p < q else "more"} than {{o:{q}%}}.', svg(136, pline([(p, BL), (q, OR)]))), ('Answer the question', f'The question asks for {{y:{"the bigger number" if t[2] else "the smaller number"}}}. {{g:✓}}', svg(120, hl(110 - len(w) * 10 - 10, 40, len(w) * 20 + 20, 44) + tx(110, 72, w, 32)))], 'Do not write only a number. The question asks <b>who</b>.', f'“Same kind first. The answer is {w}.”')


# ------------------------------------------------------------------ a percent of an amount
DIV = {50: 2, 25: 4, 20: 5, 10: 10, 1: 100}
class Of:
    """p% of n; one = divide only (50, 25, 20, 10, 1)"""
    def __init__(s, p, n, one=False): s.p, s.n = p, n; s.a = p * n // 100; s.ok = p * n % 100 == 0; s.one = p in DIV and (one or p != 20); s.t = n / 10; s.k = p // 10
    def q(s): return f'{s.p}% of {cm(s.n)}'
    def steps(s):
        p, n, a, k = s.p, s.n, s.a, s.k; t = n // 10
        if s.one: d = DIV[p]; return [f'Draw the percent bar: 100% is {cm(n)}', f'Find the parts: {p}% is 1 of [[{d}]]', f'Divide: {cm(n)} ÷ {d} = [[{cm(a)}]]']
        if p == 75: return [f'Find 25%: {cm(n)} ÷ 4 = [[{cm(n // 4)}]]', 'Count the parts: 75% is [[3]] × 25%', f'Multiply: 3 × {cm(n // 4)} = [[{cm(a)}]]']
        if p == 5: return [f'Find 10%: {cm(n)} ÷ 10 = [[{cm(t)}]]', f'Find 5%: {cm(t)} ÷ 2 = [[{cm(a)}]]']
        if p % 10: return [f'Find 10%: {cm(n)} ÷ 10 = [[{cm(t)}]]', f'Find 5%: {cm(t)} ÷ 2 = [[{cm(t // 2)}]]', f'Add: {cm(k * t)} + {cm(t // 2)} = [[{cm(a)}]]']
        return [f'Find 10%: {cm(n)} ÷ 10 = [[{cm(t)}]]', f'Count the parts: {p}% is [[{k}]] × 10%', f'Multiply: {k} × {cm(t)} = [[{cm(a)}]]']
    def how(s): h = s.steps(); return h + [f'Write: {s.q()} = [[{cm(s.a)}]]'] if len(h) < 3 else h
    def fine(s): return s.ok and s.a > 0 and s.n % 10 == 0 and (s.p not in (5, 15, 35, 45, 55, 65, 85, 95) or s.n % 20 == 0) and (s.p != 75 or s.n % 4 == 0)
    def tools(s):
        p, n, a = s.p, s.n, s.a; tw = {15: [10, 5], 45: [50, -5], 55: [50, 5]}.get(p); g = 100 if p == 1 else 100 // p if s.one else 4 if p == 75 else 10; nb = lambda x: int(x) if x == int(x) else x; T = 10 if p == 1 else 100
        return [dict(k='doublenumberline', top=dict(**{'from': 0}, to=T, step=T // 10, label='%'), bottom=dict(**{'from': 0}, to=nb(n * T / 100), step=nb(n * T / 1000), label='amount'), pairs=[[T, nb(n * T / 100)], [p, '?']], answers=[a]), dict(k='decimalgrid', shaded=p)] + (
            [dict(k='barmodel', mode='share', total=n, groups=100 // tw[0] if tw else g, each='?', fits=f'Find {p}% of {cm(n)}.', gets=a, **(dict(pct=tw) if tw else {}))] if tw or p % 10 != 5 or s.one or p == 75 else [])
    def bars(s): return 2 if s.p == 50 else 4 if s.p in (25, 75) else 5 if s.p == 20 and s.one else 10
    def say(s): return f'100% is {cm(s.n)}. / I find {"1 part" if s.one else "25%" if s.p == 75 else "10%"} first.'
    def cv(s): d = s.bars(); return ([f'Make a strip with {d} equal parts. It is {cm(s.n)}.', f'Write the amount on 1 part: {cm(s.n)} ÷ {d}.', f'Count the parts for {s.p}%.'], ['Draw a percent bar from 0% to 100%.', f'Write {cm(s.n)} under 100%. Cut it into {d} equal parts.', f'Shade {s.p}%. Find the amount.'])
def percent0(s, done=0, pic=False): return summed(P(f'{s.q()} = ', s.how(), cm(s.a), s.tools(), (s.say(), f'{s.q()} is [{cm(s.a)}].'), s.cv(), done=done, pic=card1(chOf(s, '')) if done else ''), f'Find {s.q()}.', cm(s.a), f'{s.q()} = {cm(s.a)}.')
SALE = [('A bike costs <o:QR {n}>. It is <b:{p}%> off.', 'How many riyals off?', 'QR'), ('A school has <o:{n} students>. <b:{p}%> walk to school.', 'How many students walk?', 'students'), ('A farm has <o:{n} palm trees>. <b:{p}%> are tall.', 'How many trees are tall?', 'trees'), ('A shop has <o:{n} books>. It sells <b:{p}%>.', 'How many books does it sell?', 'books'),
        ('Sara has <o:QR {n}>. Sara saves <b:{p}%>.', 'How much does Sara save?', 'QR'), ('A hall has <o:{n} seats>. <b:{p}%> are full.', 'How many seats are full?', 'seats'), ('A road is <o:{n} km> long. <b:{p}%> is new.', 'How many km are new?', 'km'), ('A tank holds <o:{n} L>. It is <b:{p}%> full.', 'How much water is in it?', 'L')]
LEFT = [('A tablet costs <o:QR {n}>. Ali pays <b:{p}%> now.', 'How much is left to pay?', 'QR'), ('A shop has <o:{n} books>. It sells <b:{p}%>.', 'How many books are left?', 'books'), ('A trip is <o:{n} km>. The bus goes <b:{p}%> of the way.', 'How many km are left?', 'km'), ('A tank holds <o:{n} L>. The farmer uses <b:{p}%>.', 'How much water is left?', 'L'),
        ('A bakery makes <o:{n} cookies>. It sells <b:{p}%>.', 'How many cookies are left?', 'cookies'), ('Noor has <o:QR {n}>. Noor spends <b:{p}%>.', 'How much is left?', 'QR'), ('A hall has <o:{n} seats>. <b:{p}%> are full.', 'How many seats are empty?', 'seats'), ('A book has <o:{n} pages>. Omar reads <b:{p}%>.', 'How many pages are left?', 'pages')]
def offig(s): d = s.bars(); m = s.p * d / 100; e = {0: '0%', d: '100%'}; w = 2 * s.p; return bar(42, d, 0, 38, e, {0: '0', d: cm(s.n)}), bar(42, d, 0, 38, e, {0: '0', d: cm(s.n)} if s.p < 75 else {}) + f'<rect x="10" y="42" width="{w}" height="38" fill="{B5}" fill-opacity=".75" stroke="#222"/>' + tx(max(40, 10 + w), 122 if s.p < 75 else 100, f'{s.p}% is {cm(s.a)}', 17, BL, 'middle' if s.p < 75 else 'end')
def percent(s, *a): return fig(percent0(s, *a), *offig(s))
def un(x, u): return f'QR {cm(x)}' if u == 'QR' else f'{cm(x)} {u}'
def ofbar(s): d = s.bars(); m = max(1, s.p * d // 100); return bar(42, d, m, 36, {0: '0%', m: (f'{s.p}%', 15, BL), **({d: '100%'} if m < d - 1 else {})}, {0: '0', d: (cm(s.n), 16, OR)})
def ofstory0(s, t, left, done=0):
    r = s.n - s.a if left else s.a; u = un(r, t[2])
    return summed(P(words(t, done, n=cm(s.n), p=s.p), ['Read and color: draw a percent bar', f'Find the percent: {s.q()} = [[{cm(s.a)}]]'] + ([f'Subtract: {cm(s.n)} − {cm(s.a)} = [[{cm(r)}]]'] if left else [f'Write the unit: [[{u}]]']), u, s.tools(), (s.say(), f'{s.q()} is [{cm(s.a)}]. / The answer is [{u}].'), s.cv(), q=True, done=done, pic=svg(120, ofbar(s)) if done else ''), f'Find {s.q()}.', cm(s.a), (f'{cm(s.n)} − {cm(s.a)} = {cm(r)}. ' if left else '') + f'The answer is {u}.')
def ofstory(s, t, left, *a): p = fig(ofstory0(s, t, left, *a), *offig(s)); p['fig'] += [1] if left else []; return p
def chOf(s, name):
    p, n, a, k = s.p, s.n, s.a, s.k; d = s.bars(); ends = {0: '0%', d: '100%'}; lo = {0: '0', d: cm(n)}; c1 = ('Draw the percent bar', f'The whole is {{y:100%}}. It is {{o:{cm(n)}}}.', svg(140, bar(50, d, 0, 38, ends, {0: '0', d: (cm(n), 17, OR)})))
    if s.one:
        return chart(name, s.q(), [c1, ('Find the parts', f'{{b:{p}%}} goes into 100% {{r:{d if p > 1 else 100} times}}. So divide by {{r:{DIV[p]}}}.', svg(140, bar(50, d, 1, 38, {0: '0%', 1: (f'{p}%', 16, BL), d: '100%'}, lo))), ('Divide', f'{{o:{cm(n)}}} ÷ {{r:{DIV[p]}}} = {{y:{cm(a)}}}. {{g:✓}}', svg(140, bar(50, d, 1, 38, {0: '0%', 1: (f'{p}%', 16, BL), d: '100%'}, {1: (cm(a), 18, BL), d: cm(n)})))],
                     f'{p}% is <b>not</b> “divide by {p}”. Ask: how many {p}% are in 100%?' if p != 10 else f'10% of {cm(n)} is <b>not</b> 10. Divide {cm(n)} by 10.', f'“{p} percent is 1 of {DIV[p]} equal parts. I divide by {DIV[p]}.”')
    if p % 10 and p != 75:
        t = n // 10; return chart(name, s.q(), [('Find 10%', f'{{o:{cm(n)}}} ÷ {{r:10}} = {{b:{cm(t)}}}.', svg(140, bar(50, 10, 1, 38, {1: ('10%', 15, BL), 10: '100%'}, {1: (cm(t), 17, BL), 10: cm(n)}))), ('Find 5%', f'5% is {{y:half}} of 10%. {{b:{cm(t)}}} ÷ 2 = {{r:{cm(t // 2)}}}.', svg(140, bar(50, 2, 1, 38, {0: '0%', 1: ('5%', 16, RE), 2: '10%'}, {0: '0', 1: (cm(t // 2), 17, RE), 2: (cm(t), 17, BL)}))),
                     ('Add', f'{p}% is {k * 10}% and 5%: {{y:{cm(a)}}}. {{g:✓}}', svg(140, tx(150, 40, cm(k * t), 27, BL, 'end') + tx(200, 40, f'{k * 10}%', 16, BL, 'end') + tx(150, 78, '+ ' + cm(t // 2), 27, RE, 'end') + tx(200, 78, '5%', 16, RE, 'end') + '<path d="M50 90 h104" stroke="#111" stroke-width="2.4"/>' + tx(150, 122, cm(a), 28, '#111', 'end') + tx(200, 122, f'{p}%', 16, '#111', 'end')))], f'Do not stop at 10%. {p}% is {k * 10}% <b>and</b> 5%.', f'“{k * 10} percent and 5 percent make {p} percent.”')
    e, m = (25, 3) if p == 75 else (10, k); t = a // m
    return chart(name, s.q(), [(f'Find {e}%', f'{{o:{cm(n)}}} ÷ {{r:{100 // e}}} = {{b:{cm(t)}}}.', svg(140, bar(50, d, 1, 38, {0: '0%', 1: (f'{e}%', 15, BL), d: '100%'}, {1: (cm(t), 17, BL), d: cm(n)}))), ('Count the parts', f'{p}% is {{y:{m}}} × {e}%.', svg(140, bar(50, d, m, 38, {0: '0%', m: (f'{p}%', 16, BL), **({d: '100%'} if m < d - 1 else {})}, {}))),
                 ('Multiply', f'{{y:{m}}} × {{b:{cm(t)}}} = {{y:{cm(a)}}}. {{g:✓}}', svg(140, bar(50, d, m, 38, {0: '0%', m: (f'{p}%', 16, BL), **({d: '100%'} if m < d - 1 else {})}, {m: (cm(a), 18, BL), **({d: cm(n)} if m < d - 2 else {})})))], f'Do not stop at {e}%. {p}% is {m} of those parts.', f'“{e} percent is {cm(t)}. {m} times {cm(t)} is {cm(a)}.”')
def chOS(s, t, left):
    x = ofstory(s, t, left, 1); r = s.n - s.a if left else s.a; u = un(r, t[2])
    return chart('Solve a word problem', x['prompt'], [('Read and color', 'Color the {b:percent} and the {o:whole}. Draw a percent bar.', svg(120, ofbar(s))), ('Find the percent', f'{{b:{s.p}%}} of {{o:{cm(s.n)}}} = {{y:{cm(s.a)}}}.', svg(120, tx(110, 46, s.q(), 25) + hl(56, 64, 108, 38) + tx(110, 93, f'= {cm(s.a)}', 27))),
                 (('Subtract', f'The question asks what is {{y:left}}. {cm(s.n)} − {cm(s.a)} = {cm(r)}. {{g:✓}}') if left else ('Write the unit', f'Look at the question. The answer is {{y:{u}}}. {{g:✓}}')) + (svg(120, (tx(110, 40, f'{cm(s.n)} − {cm(s.a)}', 25) if left else '') + hl(110 - len(u) * 8, 62 if left else 42, len(u) * 16, 40) + tx(110, 91 if left else 71, u, 27 if len(u) < 11 else 23)),)], 'Read the question again. Do not stop at the percent.' if left else 'Do not stop at the number. Write the unit.', f'“{s.p} percent of {cm(s.n)} is {cm(s.a)}. The answer is {u}.”')


# ------------------------------------------------------------------ the whole from a percent
class Wh:
    """p% of a number is v"""
    def __init__(s, p, n): s.p, s.n = p, n; s.v = p * n // 100; s.ok = p * n % 100 == 0 and n % 10 == 0; s.one = p in DIV; s.k = p // 10
    def how(s):
        p, v, n = s.p, s.v, s.n
        if s.one: return [f'Draw the percent bar: {p}% is {cm(v)}', f'Count the parts: {p}% is 1 of [[{DIV[p]}]]', f'Multiply: {cm(v)} × {DIV[p]} = [[{cm(n)}]]']
        if p == 75: return [f'Draw the percent bar: {p}% is {cm(v)}', f'Find 25%: {cm(v)} ÷ 3 = [[{cm(v // 3)}]]', f'Find 100%: 4 × {cm(v // 3)} = [[{cm(n)}]]']
        return [f'Draw the percent bar: {p}% is {cm(v)}', f'Find 10%: {cm(v)} ÷ {s.k} = [[{cm(n // 10)}]]', f'Find 100%: 10 × {cm(n // 10)} = [[{cm(n)}]]']
    def tools(s):
        d = DIV[s.p] if s.one else 4 if s.p == 75 else 10; e = s.n // d; pre = f'{s.p}% is {cm(s.v)}.' if s.one else f'{cm(s.v)} ÷ {3 if d == 4 else s.k} = {cm(e)}, so {100 // d}% is {cm(e)}.'
        return [dict(k='decimalgrid', shaded=s.p), dict(k='barmodel', mode='equal', groups=d, each=e, total='?', answer=s.n, fits=f'{pre} 100% is {d} equal parts of {cm(e)}. {d} × {cm(e)} =')]
    def say(s): return f'100% is the whole. / I find {"how many parts" if s.one else "25%" if s.p == 75 else "10%"} first.'
    def cv(s): d = DIV[s.p] if s.one else 4 if s.p == 75 else 10; return ([f'Make a strip with {d} equal parts.', f'Put {cm(s.v)} on the parts for {s.p}%.', 'Find 1 part. Then find all the parts.'], ['Draw a percent bar from 0% to 100%.', f'Shade {s.p}%. Write {cm(s.v)} under it.', 'Find 1 part. Then find 100%.'])
    def sum(s): return f'{s.p}% of a number is {s.v}. What is the number?'
def whole0(s, done=0, pic=False): return summed(P(f'{s.p}% of ___ = {cm(s.v)}', s.how(), cm(s.n), s.tools(), (s.say(), f'{s.p}% of [{cm(s.n)}] is {cm(s.v)}.'), s.cv(), done=done, pic=card1(chWh(s, '')) if done else ''), s.sum(), cm(s.n), f'{s.p}% of {cm(s.n)} = {cm(s.v)}.')
WS = [('<b:{p}%> of the students walk to school. That is <o:{v} students>.', 'How many students are there in all?', 'students'), ('Ali has some money. Ali spends <b:{p}%>. That is <o:QR {v}>.', 'How much money did Ali have?', 'QR'), ('<b:{p}%> of the seats are full. That is <o:{v} seats>.', 'How many seats are there in all?', 'seats'), ('A shop sells <b:{p}%> of its books. It sells <o:{v} books>.', 'How many books did it have?', 'books'),
      ('A bus goes <b:{p}%> of the way. It goes <o:{v} km>.', 'How long is the whole way?', 'km'), ('A tank is <b:{p}%> full. It has <o:{v} L> of water.', 'How much is in a full tank?', 'L'), ('Reem reads <b:{p}%> of a book. That is <o:{v} pages>.', 'How many pages are in the book?', 'pages'), ('A bike is <b:{p}%> off. The shop takes off <o:QR {v}>.', 'What was the first price?', 'QR')]
def whfig(s): d = DIV[s.p] if s.one else 4 if s.p == 75 else 10; m = 1 if s.one else 3 if s.p == 75 else s.k; e = {0: '0%', d: '100%'}; f = lambda z, c: bar(42, d, m, 38, e) + tx(10 + 200 * m / d, 98, cm(s.v), 16, OR, 'middle' if m > 1 or d < 9 else 'start') + tx(214, 122, z, 18, c, 'end'); return f('100% = ?', RE), f(f'100% = {cm(s.n)}', BL)
def whole(s, *a): return fig(whole0(s, *a), *whfig(s))
def whstory0(s, t, done=0):
    u = un(s.n, t[2]); return summed(P(words(t, done, p=s.p, v=cm(s.v)), ['Read and color: draw a percent bar', f'Find 100%: {s.p}% of [[{cm(s.n)}]] = {cm(s.v)}', f'Write the unit: [[{u}]]'], u, s.tools(), (s.say(), f'100% is [{cm(s.n)}]. / The answer is [{u}].'), s.cv(), q=True, done=done, pic=svg(120, wb(s, lambda d, m: {m: (cm(s.v), 16, OR), d: ('?', 19, RE)})) if done else ''), s.sum(), cm(s.n), f'The answer is {u}.')
def whstory(s, *a): return fig(whstory0(s, *a), *whfig(s))
def wb(s, lo, k=None): d = DIV[s.p] if s.one else 4 if s.p == 75 else 10; m = 1 if s.one else 3 if s.p == 75 else s.k; k = m if k is None else k; return bar(46, d, k, 36, {0: '0%', m: (f'{s.p}%', 15, BL), **({d: '100%'} if m < d - 1 else {})}, lo(d, m))
def chWh(s, name):
    p, v, n = s.p, s.v, s.n; c1 = ('Draw the percent bar', f'{{b:{p}%}} is {{o:{cm(v)}}}. We need {{y:100%}}.', svg(140, wb(s, lambda d, m: {m: (cm(v), 17, OR), d: ('?', 20, RE)})))
    if s.one: d = DIV[p]; c = [c1, ('Count the parts', f'{{b:{p}%}} goes into 100% {{r:{d} times}}. Every part is {{o:{cm(v)}}}.', svg(140, wb(s, lambda d, m: {m: (cm(v), 17, OR), d: ('?', 20, RE)}, d))), ('Multiply', f'{{o:{cm(v)}}} × {{r:{d}}} = {{y:{cm(n)}}}. {{g:✓}}', svg(140, wb(s, lambda d, m: {m: (cm(v), 17, OR), d: (cm(n), 18, BL)}, d)))]
    else: e, m, g = (25, 3, 4) if p == 75 else (10, s.k, 10); c = [c1, (f'Find {e}%', f'{p}% is {m} parts. {{o:{cm(v)}}} ÷ {{r:{m}}} = {{b:{cm(v // m)}}}.', svg(140, bar(46, g, 1, 36, {0: '0%', 1: (f'{e}%', 15, BL), g: '100%'}, {1: (cm(v // m), 17, BL), g: ('?', 20, RE)}))), ('Find 100%', f'100% is {g} parts. {{r:{g}}} × {{b:{cm(v // m)}}} = {{y:{cm(n)}}}. {{g:✓}}', svg(140, bar(46, g, g, 36, {0: '0%', g: '100%'}, {0: '0', g: (cm(n), 18, BL)})))]
    return chart(name, f'{p}% of ___ = {cm(v)}', c, f'Do not find {p}% of {cm(v)}. The whole is <b>more</b> than {cm(v)}.', f'“{p} percent is {cm(v)}. 100 percent is {cm(n)}.”')
def chWS(s, t):
    x = whstory(s, t, 1); u = un(s.n, t[2]); return chart('Solve a word problem', x['prompt'], [('Read and color', 'Color the {b:percent} and the {o:amount}. The whole is {y:not known}.', svg(120, wb(s, lambda d, m: {m: (cm(s.v), 16, OR), d: ('?', 19, RE)}))), ('Find 100%', f'{s.p}% is {{o:{cm(s.v)}}}, so 100% is {{y:{cm(s.n)}}}.', svg(120, wb(s, lambda d, m: {m: (cm(s.v), 16, OR), **({d: (cm(s.n), 17, BL)} if m < d - 1 else {})}, None))), ('Write the unit', f'Look at the question. The answer is {{y:{u}}}. {{g:✓}}', svg(120, hl(110 - len(u) * 8, 42, len(u) * 16, 40) + tx(110, 71, u, 27 if len(u) < 11 else 23)))],
                 f'The whole is <b>more</b> than {cm(s.v)}. Is your answer more?', f'“{s.p} percent is {cm(s.v)}. The answer is {u}.”')


# ------------------------------------------------------------------ the lessons
SRC = [2, 4, 5, 10, 20, 25, 50]
LIST = {
    'g4-understand-percentages': ('mean', dict(d=[2, 4, 5, 10])),
    'g5-understand-percentages': ('mean', dict(d=[4, 5, 10, 20])),
    'g4-percentages-as-decimals': ('conv', dict(D=[('p', 'd'), ('d', 'p')])),
    'g4-percentages-as-fractions': ('conv', dict(D=[('p', 'f'), ('f', 'p')], src=[10, 100])),
    'g5-fractions-to-percentages': ('conv', dict(D=[('f', 'p'), ('f', 'p')], src=[10, 100], src2=[2, 4, 5, 20, 25, 50])),
    'g4-equivalent-fractions-decimals-and-percentages': ('conv', dict(D=[('f', 'dp'), ('p', 'df')], src=[2, 4, 5, 10])),
    'g5-equivalent-fractions-decimals-and-percentages': ('conv', dict(D=[('f', 'dp'), ('p', 'df')], src=SRC)),
    'g5-order-fractions-decimals-and-percentages': ('ord', {}),
    'g5-find-a-percent-of-a-number-with-a-percent-bar': ('of', dict(T=[('Find 10% first', [20, 30, 40, 60, 70, 80, 90], False), ('25%, 50% and 75%', [25, 50, 75], False)], n=(20, 400), left=False)),
    'g5-percentage-of-an-amount-one-step': ('of', dict(T=[('50% and 25%', [50, 25], True), ('10%, 20% and 1%', [10, 20, 1], True)], n=(100, 3000), left=False)),
    'g5-percentage-of-an-amount-multi-step': ('of', dict(T=[('Find 10% first', [20, 30, 40, 60, 70, 80, 90], False), ('Find 10% and 5%', [15, 35, 45, 65, 5], False)], n=(100, 2000), left=True)),
    'g5-percentages-missing-values': ('wh', dict(T=[('Find the whole: 1 part', [50, 25, 20, 10]), ('Find the whole: more parts', [30, 40, 60, 70, 75, 80])], n=(40, 900))),
}


def lesson(slug, k, L, info):
    r = random.Random(slug); seen = set(); who = [w for w in WHO if w != 'Omar']; r.shuffle(who); oks = [False, True] + r.sample([False, True, True, False], 4)
    def pick(make, key, f=lambda x: True):
        for _ in range(200000):
            x = make()
            if x is None or key(x) in seen or not f(x): continue
            seen.add(key(x)); return x
        raise SystemExit(f'no numbers for {slug}')
    def sh(L): L = L[:]; r.shuffle(L); return L
    if k == 'mean':
        a, b, c = sh(SEATS), sh(REST), sh(PART); ps = lambda f=lambda p: True: pick(lambda: r.randrange(3, 98), lambda p: p, f); rs = lambda f=lambda p: True: pick(lambda: r.randrange(2, 19) * 5 if r.random() < .5 else r.randrange(11, 90), lambda p: ('r', p), lambda p: p != 50 and f(p))
        fr_ = lambda f=lambda x: True: pick(lambda: (lambda d: (r.randrange(1, d), d))(r.choice(L['d'])), lambda x: ('f',) + x, lambda x: f(x) and (gcd(*x) == 1 or x[1] == 10) and x[0] > 1)
        tw = lambda p: 20 < p < 60 and p % 10
        ty = [dict(name='What percent?', chart=chS(ps(tw), a.pop()), finish=[seats(ps(), a.pop(), 1 - i, True) for i in range(2)], own=[seats(ps(), a.pop()) for _ in range(4)]),
              dict(name='Find the rest', chart=chT(rs(lambda p: 20 < p < 75), b.pop()), finish=[restq(rs(), b.pop(), 1 - i, True) for i in range(2)], own=[restq(rs(), b.pop()) for _ in range(4)]),
              dict(name='Equal parts', chart=chP(*fr_(lambda x: x[1] == 5), c.pop()), finish=[partq(*fr_(), c.pop(), 1 - i, True) for i in range(2)], own=[partq(*fr_(), c.pop()) for _ in range(4)])]
        ex = [seats(ps(), a.pop()), partq(*fr_(), c.pop())]
    elif k == 'conv':
        def mk(i):
            a, b = L['D'][i]; S = L.get('src2') if i else L.get('src'); S = S or L.get('src')
            def g():
                if a == 'f':
                    d = r.choice(S); n = r.randrange(1, d)
                    if gcd(n, d) > 1 and d not in (10, 100): return None
                    return C(n * 100 // d, a, b, f'{n}/{d}')
                p = r.randrange(1, 100) if r.random() < .55 else r.randrange(1, 10) if r.random() < .5 else r.randrange(1, 10) * 10; return C(p, a, b)
            return g
        key = lambda s: s.ask(); nx = lambda i, f=lambda s: True: pick(mk(i), key, f); easy = lambda s: (nd(s.src)[1] in (4, 5, 10, 20, 25) and nd(s.src)[0] > 1 if s.a == 'f' else s.p % 10 == 0 and s.p != 50 if s.a == 'd' else 20 < s.p < 60 and s.p % 10 and s.p % 11)
        W = dict(f='fraction', d='decimal', p='percent'); nm = [f'Write a {W[a]} as a {" and a ".join(W[x] for x in b)}' for a, b in L['D']]
        if nm[0] == nm[1]: nm = ['Tenths and hundredths as a percent', 'Make the bottom 100']
        def ch(i): s = nx(i, easy); c, w, y = cards(s); return chart(nm[i], s.q, c, w, y)
        ty = [dict(name=nm[i], chart=ch(i), finish=[conv(nx(i), 1 - j, True) for j in range(2)], own=[conv(nx(i)) for _ in range(4)]) for i in range(2)]
        def mR(j):      # one answer only in a claim
            def g(): s = mk(j)(); return s and C(s.p, s.a, {'dp': 'p', 'df': 'd'}.get(s.b, s.b), s.src)
            return g
        rk = lambda s: 'R' + s.q + s.b; rn = lambda j, ok=False: pick(mR(j), rk, lambda s: s.bad() is not None)
        ty.append(dict(name='Is it right?', chart=convR(rn(0)), finish=[right(rn(i), who[i], oks[i], 1 - i) for i in range(2)], own=[right(rn(i % 2), who[i], oks[i]) for i in range(2, 6)])); ex = [conv(nx(0)), conv(nx(1))]
    elif k == 'ord':
        def grp(m):
            def g():
                ks = r.sample('pdf', m); L_ = []
                for x in ks:
                    p = r.choice([20, 25, 30, 40, 50, 60, 70, 75, 80, 90, 35, 45, 55, 65, 85, 15, 5]) if x == 'f' else r.randrange(3, 98)
                    L_.append((p, X(p, x, r)))
                ps = sorted(p for p, _ in L_)
                return L_ if len(set(ps)) == m and all(2 < b - a < 32 for a, b in zip(ps, ps[1:])) else None
            return g
        key = lambda Z: tuple(sorted(Z)); nx = lambda m=2, f=lambda Z: True: pick(grp(m), key, f); mx_ = lambda Z: Z != sorted(Z) and Z != sorted(Z, reverse=True); st = sh(WQ); wh = sh(WHO); wh = wh + wh; pr = lambda: (wh.pop(), wh.pop()); ex2 = lambda Z: all('%' not in z for _, z in Z) and all(11 < p < 90 for p, _ in Z) and abs(Z[0][0] - Z[1][0]) > 12; w3 = lambda Z: mx_(Z) and all(11 < p < 90 for p, _ in Z) and min(b - a for a, b in zip(sorted(p for p, _ in Z), sorted(p for p, _ in Z)[1:])) > 9
        ty = [dict(name='Compare 2 numbers', chart=ch2(*nx(2, ex2)), finish=[comp(*nx(), 1 - i, True) for i in range(2)], own=[comp(*nx()) for _ in range(4)]), dict(name='Put 3 numbers in order', chart=ch3(nx(3, w3)), finish=[order(nx(3, mx_), not i, 1 - i) for i in range(2)], own=[order(nx(3, mx_), i % 2 == 0) for i in range(4)]),
              dict(name='Solve a word problem', chart=chW(*nx(2, ex2), st.pop(), pr()), finish=[story(*nx(), st.pop(), pr(), 1 - i) for i in range(2)], own=[story(*nx(), st.pop(), pr()) for _ in range(4)])]; ex = [comp(*nx()), story(*nx(), st.pop(), pr())]
    else:
        lo, hi = L['n']; big = hi > 500; M = Of if k == 'of' else Wh
        def mk(ps, one=False):
            def g(): p = r.choice(ps); n = r.randrange(lo // 10, hi // 10 + 1) * 10; n = n if not big or n < 500 else round(n / 100) * 100; return Of(p, n, one) if k == 'of' else Wh(p, n)
            return g
        good = lambda s: s.fine() if k == 'of' else s.ok and s.v > 3; key = lambda s: (s.p, s.n); nx = lambda T, f=lambda s: True: pick(mk(*T), key, lambda s: good(s) and f(s)); used = {}
        def fresh(T, f=lambda s: True):      # each percent about as often as the others
            m = min(used.get(p, 0) for p in T[0]); s = nx(T, lambda s: f(s) and used.get(s.p, 0) == m); used[s.p] = used.get(s.p, 0) + 1; return s
        T = [t[1:] for t in L['T']]; nm = [t[0] for t in L['T']]; q = percent if k == 'of' else whole; ch = chOf if k == 'of' else chWh; al = ([p for p in T[0][0] + T[1][0] if p > 1],) + T[0][1:]; easy = lambda s: s.n <= 400 and s.p > 1 and s.p not in (5, 90, 80); ty = []
        for i in (0, 1): ty.append(dict(name=nm[i], chart=ch(nx(T[i], lambda s: easy(s) and s.p not in ((50, 10) if i == 0 else (50, 10))), nm[i]), finish=[q(fresh(T[i]), 1 - j, True) for j in range(2)], own=[q(fresh(T[i])) for _ in range(4)]))
        st = sh((LEFT if L.get('left') else SALE) if k == 'of' else WS); S = (lambda s, t, d=0: ofstory(s, t, L['left'], d)) if k == 'of' else whstory; sm = lambda s: s.n <= 1000 and s.p > 1
        ty.append(dict(name='Solve a word problem', chart=(chOS(nx(al, easy), st.pop(), L['left']) if k == 'of' else chWS(nx(al, easy), st.pop())), finish=[S(fresh(al, sm), st.pop(), 1 - i) for i in range(2)], own=[S(fresh(al), st.pop()) for _ in range(4)])); ex = [q(nx(al)), S(nx(al, sm), st.pop())]
    return dict(grade=slug[1], cls='g' + slug[1], std=info['ccss'].replace(', ', ' · '), title=info['title'], types=ty, exit=ex)


def lessons():
    I_ = index(); return {s: lesson(s, k, L, I_[s]) for s, (k, L) in LIST.items()}
