"""Mastery Practice: multiply and divide fractions, a fraction of an amount, find the whole, and changing between improper
fractions and mixed numbers, Grades 3 to 5 (16 lessons). A lesson = one line in LIST: its kind (a class below) and its numbers,
picked by the lesson's own name (always the same ones), worked out here and checked with Fraction.
A kind knows its sum (e, items), its answer (R, r), its steps (how), its chart (cards), a mistake students really make (wrong),
its stories (WP) and a picture of itself (bar)."""
import random, re
from math import gcd
from draw import *
from content import Pn as P, M, bl, og, F
from column import WHO, two, index
from fracadd import PN, S, top, mixed

NM = {2: 'half', 3: 'third', 4: 'fourth', 5: 'fifth', 6: 'sixth', 7: 'seventh', 8: 'eighth', 9: 'ninth', 10: 'tenth', 12: 'twelfth'}
W0 = (0, 0, 1)
def I(n, *c): return (n, 0, 1, *c)          # a whole number in eq()
def val(x): return x[0] + F(x[1], x[2])
def simple(n, d): g = gcd(n, d); return n // g, d // g
def box(x, y, w, h): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="5" fill="none" stroke="{RE}" stroke-width="3"/>'
def lab(cells, x, y, w, h, n, z=20, c='#111'):
    """numbers written in the n parts of a bar"""
    return ''.join(tx(x + (i + .5) * w / n, y + h / 2 + z * .36, t, z, c) for i, t in enumerate(cells) if t != '')
def numbar(y, h, n, cols, cells, z=20): return parts(10, y, 200, h, n, cols) + lab(cells, 10, y, 200, h, n, min(z, 200 / n * .52))
def over(x1, x2, y, t, z=20, c='#111'): return f'<path d="M{x1:.1f} {y} v-7 h{x2 - x1:.1f} v7" fill="none" stroke="#111" stroke-width="1.8"/>' + tx((x1 + x2) / 2, y - 12, t, z, c)
def ww(W): return (200 - 8 * (W - 1)) / W


class K:
    unit_first = False; verb = 'Multiply'; title = ''; num = False; cnt = None      # cnt: a story asks for this count, not for the number itself
    def __init__(s, *v): s.set(*v); assert s.R[2] and (not s.R[1] or gcd(s.R[1], s.R[2]) == 1), s.e; s.r = S(s.R)
    def okw(s): v = s.wrong()[0]; return val(v) != val(s.R) and val(v) > 0 and (not v[1] or gcd(v[1], v[2]) == 1 or s.anyform)
    anyform = True
    def ask(s): return s.e + ' ='


class Mul(K):
    """a/b x n"""
    title = 'Multiply a fraction by a whole number'; verb = 'Multiply'
    def set(s, a, b, n): s.a, s.b, s.n = a, b, n; s.t = a * n; s.R = mixed(s.t, b); s.e = f'{a}/{b} × {n}'; s.items = [(0, a, b, BL), '×', I(n, OR)]; s.key = (a, b)
    def true(s): return F(s.a, s.b) * s.n
    @staticmethod
    def make(r, L): return r.choice(L['a']), r.choice(L['d']), r.choice(L['n'])
    def ok(s): return s.a < s.b and gcd(s.a, s.b) == 1 and s.R[1] and gcd(s.t, s.b) == 1 and s.t < 5 * s.b
    def neat(s): return s.b < s.t < 3 * s.b and s.n <= (4 if s.a > 1 else 7) and s.b <= 8
    def tools(s): W = -(-s.t // s.b); return [dict(k='fractionbar', den=s.b, shaded=s.t, bars=W), dict(k='mixedfrac', num=s.t, den=s.b) if s.t > s.b else dict(k='fractionstrips', dens=[1, s.b], shade={str(s.b): s.t}), dict(k='numberline', **{'from': 0}, to=W, den=s.b)]
    def how(s): t = f'{s.t}/{s.b}'; return [f'See the groups: draw {s.n} groups of {s.a}/{s.b}', f'Multiply the top: {s.a} × {s.n} = [[{s.t}]] {PN[s.b]}', f'Make the wholes: {t} = [[{s.r}]]' if s.t > s.b else f'Make the wholes: {t} [[<]] 1, so stop']
    def say(s): return f'{s.n} groups of {s.a}/{s.b}. / The parts stay {PN[s.b]}.'
    def cv(s): return ([f'Make {s.n} strips with {s.b} equal parts.', f'Color {s.a}/{s.b} on each strip.', f'Put the colored parts together. Count the {PN[s.b]}.'], [f'Draw {s.n} groups of {s.a}/{s.b}.', f'Count all the {PN[s.b]}: {s.t}.', 'Circle the wholes.'])
    def bar(s, y=70, h=36): W = -(-s.t // s.b); return wholes(y, h, s.b, s.cols(), W)
    def cols(s): return [(B5, O5)[g % 2] for g in range(s.n) for _ in range(s.a)]
    def cards(s):
        a, b, n, t = s.a, s.b, s.n, s.t; W = -(-t // b); h = {2: 30, 3: 22, 4: 17, 5: 12, 6: 10, 7: 8}[n]; gp = 5 if n < 5 else 3
        g = ''.join(parts(10, 70 + i * (h + gp), 200, h, b, [(B5, O5)[i % 2]] * a) for i in range(n))
        c = [('See the groups', f'{{b:{a}/{b}}} × {{o:{n}}} means {{o:{n} groups}} of {{b:{a}/{b}}}.', svg(156, eq(34, s.items, 30) + g)),
             ('Multiply the top', f'{{b:{a}}} × {{o:{n}}} = {t} parts. They are still {PN[b]}: {{y:{b} stays {b}}}.', svg(150, eq(38, [(0, a, b, BL, LB, YE), '×', I(n, OR, None, None, LO), '=', (0, t, b, '#111', None, YE)], 28) + s.bar(94))),
             ('Make the wholes', f'{{r:{b}/{b}}} is 1 whole. {S((t // b, 0, 1))} whole{"s" if t // b > 1 else ""} and {t % b}/{b}. So {t}/{b} = {{y:{s.r}}}. {{g:✓}}', svg(150, eq(38, [(0, t, b), '=', (*s.R, '#111', YE, YE, YE)], 28) + s.bar(90) + ''.join(box(8 + i * (ww(W) + 8), 86, ww(W) + 4, 44) for i in range(t // b))))]
        return c, f'{s.e} is <b>not</b> {t}/{b * n}. Do not multiply the bottom.', f'“{n} groups of {a} {PN[b] if a > 1 else NM[b]} make {t} {PN[b]}.”'
    def wrong(s): return (0, s.t, s.b * s.n), 'multiplied the bottom too', 'Keep the size of the parts.'


class FxF(K):
    """a/b x c/d"""
    title = 'Multiply 2 fractions'; verb = 'Multiply'
    def set(s, a, b, c, d): s.a, s.b, s.c, s.d = a, b, c, d; s.p, s.q = a * c, b * d; s.R = (0, *simple(s.p, s.q)); s.e = f'{a}/{b} × {c}/{d}'; s.items = [(0, a, b, BL), '×', (0, c, d, OR)]; s.key = (a, b)
    def true(s): return F(s.a, s.b) * F(s.c, s.d)
    @staticmethod
    def make(r, L): return r.choice(L['a']), r.choice(L['d']), r.choice(L['a']), r.choice(L['d'])
    def ok(s): return s.a < s.b and s.c < s.d and gcd(s.a, s.b) == gcd(s.c, s.d) == 1 and s.q <= 48 and (s.a, s.b) != (s.c, s.d) and s.p > 1
    def neat(s): return s.b in (3, 4, 5) and s.d in (3, 4, 5) and s.a > 1 and s.c > 1 and gcd(s.p, s.q) > 1 and s.b != s.d
    def tools(s): return [dict(k='areamodel', mode='fraction', a=f'{s.a}/{s.b}', b=f'{s.c}/{s.d}'), dict(k='paperfold', shape='square', cols=s.b, shadeCols=s.a, rows=s.d, shadeRows=s.c), dict(k='fractionbar', den=s.b, shaded=s.a)]
    def how(s): t = f'{s.p}/{s.q}'; return [f'Color the first: {s.a}/{s.b}', f'Color the second: [[{s.p}]] parts have both colors', f'Multiply: [[{t}]] = [[{s.r}]]' if s.r != t else f'Multiply: {s.e} = [[{s.r}]]']
    def say(s): return 'I multiply the tops. / I multiply the bottoms.'
    def cv(s): return ([f'Fold a square into {s.b} columns. Color {s.a}.', f'Fold it into {s.d} rows. Color {s.c} in a new color.', 'Count the parts with both colors.'], [f'Draw a square with {s.b} columns. Shade {s.a}.', f'Cut it into {s.d} rows. Shade {s.c}.', f'Count the parts shaded 2 times: {s.p} of {s.q}.'])
    def sq(s, x, y, z, k=2, w=None):
        w = w or z; cw, ch = w / s.b, z / s.d; o = ''
        for i in range(s.b):
            for j in range(s.d if k > 1 else 1):
                f = '#fff' if i >= s.a and (k < 2 or j >= s.c) else B5 if k < 2 or j >= s.c else O5 if i >= s.a else YE
                if k > 1: f = {B5: LB, O5: LO}.get(f, f)
                o += f'<rect x="{x + i * cw:.1f}" y="{y + j * ch:.1f}" width="{cw:.1f}" height="{ch if k > 1 else z:.1f}" fill="{f}" stroke="#222" stroke-width="1.5"/>'
        return o + tx(x + s.a * cw / 2, y - 7, f'{s.a} of {s.b}', 16, BL) + (tx(x + w + 6, y + s.c * ch / 2 + 6, f'{s.c} of {s.d}', 16, OR, 'start') if k > 1 else '')
    def bar(s, y=30, h=84): return s.sq(50, y, h, 2, 100)
    def cards(s):
        a, b, c, d, p, q = s.a, s.b, s.c, s.d, s.p, s.q; g = gcd(p, q)
        return ([('Color the first', f'Cut a square into {{b:{b} columns}}. Color {{b:{a}}}. This is {{b:{a}/{b}}}.', svg(150, s.sq(48, 26, 116, 1))),
                 ('Color the second', f'Cut it into {{o:{d} rows}}. Color {{o:{c}}}: {{o:{c}/{d}}}. Count the parts with both colors: {{y:{p}}}.', svg(150, s.sq(48, 26, 116, 2))),
                 ('Multiply', f'Top × top = {{y:{p}}}. Bottom × bottom = {{y:{q}}}. Divide both by {{r:{g}}}: {p}/{q} = {{y:{s.r}}}. {{g:✓}}', svg(150, eq(36, [(0, a, b, BL), '×', (0, c, d, OR), '=', (0, p, q)], 25) + eq(108, [(0, p, q), '=', (0, *s.R[1:], '#111', YE, YE)], 25, 110) + tx(110, 82, f'÷ {g}', 15, RE) + tx(110, 146, f'÷ {g}', 15, RE)))],
                f'{s.e} is <b>not</b> {a + c}/{b + d}. Multiply, do not add.', '“Top times top. Bottom times bottom. Then I simplify.”')
    def wrong(s): return (0, s.a + s.c, s.b + s.d), 'added the tops and the bottoms', 'Multiply, do not add.'


class DivA(K):
    """a/b ÷ n, the top can be shared"""
    title = 'Share the parts'; verb = 'Divide'
    def set(s, a, b, n): s.a, s.b, s.n = a, b, n; s.k = a // n; s.R = (0, s.k, b); s.e = f'{a}/{b} ÷ {n}'; s.items = [(0, a, b, BL), '÷', I(n, OR)]; s.key = (a, b)
    def true(s): return F(s.a, s.b) / s.n
    @staticmethod
    def make(r, L): return r.choice(range(2, 12)), r.choice(L['d']), r.choice(L['n'])
    def ok(s): return s.a < s.b and s.a % s.n == 0 and gcd(s.k, s.b) == 1 and gcd(s.a, s.b) == 1
    def neat(s): return s.k > 1 and s.b <= 10
    def tools(s): return [dict(k='barmodel', mode='share', total=f'{s.a}/{s.b}', groups=s.n, each='?', answer=s.r), dict(k='fractionbar', den=s.b, shaded=s.a), dict(k='paperfold', shape='strip', parts=s.b, shade=s.a)]
    def how(s): return [f'Look at the parts: color {s.a}/{s.b}', f'Share the parts: {s.a} ÷ {s.n} = [[{s.k}]]', f'Keep the size: {s.k} {PN[s.b] if s.k > 1 else NM[s.b]} = [[{s.r}]]']
    def say(s): return f'I share {s.a} parts between {s.n}. / The parts stay {PN[s.b]}.'
    def cv(s): return ([f'Make a strip with {s.b} equal parts. Color {s.a}.', f'Share the {s.a} parts between {s.n} groups.', 'Count the parts in 1 group.'], [f'Draw a bar with {s.b} equal parts. Shade {s.a}.', f'Circle {s.n} equal groups.', 'Count the parts in 1 group.'])
    def cols(s): return [(B5, O5)[(i // s.k) % 2] for i in range(s.a)]
    def bar(s, y=70, h=36): return parts(10, y, 200, h, s.b, bl(s.a))
    def cards(s):
        a, b, n, k = s.a, s.b, s.n, s.k; w = 200 / b
        return ([('Look at the parts', f'{{b:{a}/{b}}} is {{b:{a} parts}}. Share them between {{o:{n}}}.', svg(150, eq(38, s.items, 30) + parts(10, 92, 200, 36, b, bl(a)) + lab(list(range(1, a + 1)), 10, 92, 200, 36, b, min(20, w * .6)))),
                 ('Share the parts', f'{{b:{a} parts}} ÷ {{o:{n}}} = {{y:{k} parts}} in each group.', svg(150, eq(34, [I(a, BL, None, None, LB), '÷', I(n, OR, None, None, LO), '=', I(k, '#111', None, None, YE)], 28) + parts(10, 92, 200, 36, b, s.cols()) + ''.join(over(12 + i * k * w, 8 + (i + 1) * k * w, 86, k, 18) for i in range(n)))),
                 ('Keep the size', f'The parts are still {PN[b]}: {{y:{b} stays {b}}}. The answer is {{y:{s.r}}}. {{g:✓}}', svg(150, eq(38, [(0, a, b, BL, None, YE), '÷', I(n, OR), '=', (0, k, b, '#111', None, YE)], 28) + parts(10, 92, 200, 36, b, [YE] * k + [LB] * (a - k)) + box(8, 88, k * w + 4, 44)))],
                f'{s.e} is <b>not</b> {s.a * s.n}/{b}. Sharing makes it smaller.', f'“{a} {PN[b]} shared between {n} is {k} {PN[b] if k > 1 else NM[b]} each.”')
    def wrong(s): return (0, s.a * s.n, s.b), 'multiplied', 'Sharing makes it smaller.'


class DivB(K):
    """a/b ÷ n, the parts must be cut smaller"""
    title = 'Cut the parts smaller'; verb = 'Divide'
    def set(s, a, b, n): s.a, s.b, s.n = a, b, n; s.q = b * n; s.R = (0, a, s.q); s.e = f'{a}/{b} ÷ {n}'; s.items = [(0, a, b, BL), '÷', I(n, OR)]; s.key = (a, b)
    def true(s): return F(s.a, s.b) / s.n
    @staticmethod
    def make(r, L): return r.choice(L['a']), r.choice(L['d']), r.choice(L['n'])
    def ok(s): return s.a < s.b and gcd(s.a, s.b) == 1 and gcd(s.a, s.n) == 1 and s.q <= 48
    def neat(s): return s.b <= 6 and s.n <= 4 and s.q <= 20 and (s.a > 1 or s.unit)
    unit = False
    def tools(s): return [dict(k='barmodel', mode='share', total=f'{s.a}/{s.b}', groups=s.n, each='?', answer=s.r), dict(k='fractionbar', den=s.b, shaded=s.a), dict(k='paperfold', shape='strip', parts=s.b, shade=s.a)]
    def how(s): return [f'Look at the parts: color {s.a}/{s.b}', f'Cut the parts smaller: {s.b} × {s.n} = [[{s.q}]]', f'Take 1 share: {s.e} = [[{s.r}]]']
    def say(s): return f'I cut each part into {s.n}. / Now the whole has {s.q} parts.'
    def cv(s): return ([f'Make a strip with {s.b} equal parts. Color {s.a}.', f'Fold each part into {s.n}.', f'Count all the small parts: {s.q}. Take 1 share.'], [f'Draw a bar with {s.b} equal parts. Shade {s.a}.', f'Cut each part into {s.n}.', f'Color 1 small part in each: {s.a} of {s.q}.'])
    def bar(s, y=70, h=36): return parts(10, y, 200, h, s.b, bl(s.a))
    def cards(s):
        a, b, n, q = s.a, s.b, s.n, s.q; w = 200 / b; heavy = ''.join(f'<path d="M{10 + i * w:.1f} 84 v52" stroke="#222" stroke-width="3.4"/>' for i in range(b + 1))
        no = f'{{b:{a} part}}' if a == 1 else f'{{b:{a} parts}}'
        return ([('Look at the parts', f'{{b:{a}/{b}}} is {no}. We cannot give {{o:{n}}} equal shares yet.', svg(150, eq(38, s.items, 30) + parts(10, 92, 200, 36, b, bl(a)))),
                 ('Cut the parts smaller', f'Cut each part into {{o:{n}}}. Now the whole has {b} × {{o:{n}}} = {{y:{q} parts}}.', svg(150, eq(34, [I(b, '#111'), '×', I(n, OR, None, None, LO), '=', I(q, '#111', None, None, YE)], 28) + parts(10, 92, 200, 36, q, bl(a * n)) + heavy)),
                 ('Take 1 share', f'Take 1 small part from each {{b:blue}} part. That is {{y:{a}}} of {{y:{q}}}: {{y:{s.r}}}. {{g:✓}}', svg(150, eq(38, [(0, a, b, BL), '÷', I(n, OR), '=', (0, a, q, '#111', YE, YE)], 28) + parts(10, 92, 200, 36, q, [YE if i % n == 0 else LB for i in range(a * n)]) + heavy))],
                f'{s.e} is <b>not</b> {a * n}/{b}. Sharing makes it smaller.', f'“I cut each part into {n}. Then I take 1 share.”')
    def wrong(s): return (0, s.a * s.n, s.b), 'multiplied the top', 'Cut the parts smaller.'


class DivU(DivB):
    unit = True; title = 'Divide a unit fraction'


class WdU(K):
    """n ÷ 1/b"""
    title = 'Divide by a unit fraction'; verb = 'Divide'
    def set(s, n, b): s.n, s.b = n, b; s.R = (n * b, 0, 1); s.e = f'{n} ÷ 1/{b}'; s.items = [I(n, BL), '÷', (0, 1, b, OR)]; s.key = n
    def true(s): return s.n / F(1, s.b)
    @staticmethod
    def make(r, L): return r.choice(range(2, 7)), r.choice(L['d'])
    def ok(s): return s.n != s.b or s.n < 4
    def okw(s): return s.n % s.b == 0 or gcd(s.n, s.b) == 1
    def neat(s): return s.n in (2, 3, 4) and s.b in (2, 3, 4, 5, 6) and s.n != s.b
    def tools(s): return [dict(k='barmodel', mode='group', total=s.n, each=f'1/{s.b}', groups='?', unit='', answer=s.n * s.b), dict(k='fractionbar', den=s.b, shaded=s.b), dict(k='numberline', **{'from': 0}, to=s.n, den=s.b) if s.n * s.b <= 12 else dict(k='paperfold', shape='strip', parts=s.b)]
    def how(s): return [f'Ask the question: how many {PN[s.b]} are in {s.n}?', f'Cut 1 whole: [[{s.b}]] {PN[s.b]}', f'Count all the parts: {s.n} × {s.b} = [[{s.r}]]']
    def say(s): return f'How many {PN[s.b]} are in {s.n}? / 1 whole has {s.b} {PN[s.b]}.'
    def cv(s): return ([f'Make {s.n} strips. Each strip is 1 whole.', f'Fold each strip into {s.b} equal parts.', f'Count all the {PN[s.b]}.'], [f'Draw {s.n} bars.', f'Cut each bar into {s.b} equal parts.', f'Count all the {PN[s.b]}: {s.r}.'])
    def bar(s, y=70, h=36): return wholes(y, h, 1, bl(s.n), s.n)
    def cards(s):
        n, b = s.n, s.b; w = ww(n)
        return ([('Ask the question', f'{{b:{n}}} ÷ {{o:1/{b}}} asks: {{y:how many {PN[b]}}} are in {{b:{n}}}?', svg(150, eq(38, s.items, 32) + wholes(92, 36, 1, bl(n), n) + ''.join(tx(10 + i * (w + 8) + w / 2, 117, 1, 20) for i in range(n)))),
                 ('Cut 1 whole', f'Cut 1 whole into {PN[b]}. There are {{o:{b} {PN[b]}}} in 1 whole.', svg(150, eq(38, [I(1, BL), '=', (0, b, b, OR, LO)], 30) + parts(10, 92, 200, 36, b, og(b)) + lab(list(range(1, b + 1)), 10, 92, 200, 36, b, 20))),
                 ('Count all the parts', f'{{b:{n} wholes}} × {{o:{b}}} = {{y:{s.r}}}. So {s.e} = {{y:{s.r}}}. {{g:✓}}', svg(150, eq(38, [I(n, BL, None, None, LB), '×', I(b, OR, None, None, LO), '=', I(n * b, '#111', None, None, YE)], 30) + wholes(92, 36, b, og(n * b), n) + ''.join(tx(10 + i * (w + 8) + w / 2, 147, (i + 1) * b, 17, RE) for i in range(n))))],
                f'{s.e} is <b>not</b> {S(s.wrong()[0])}. The parts are small, so we get many.', f'“1 whole has {b} {PN[b]}. {n} wholes have {s.r}.”')
    def wrong(s): x, y = simple(s.n % s.b, s.b); return (s.n // s.b, x, y), f'divided by {s.b}', f'Ask: how many {PN[s.b]} are in {s.n}?'


class Of(K):
    """a/b of n"""
    title = 'Find a fraction of an amount'; verb = 'Find'; x = False
    def set(s, a, b, n): s.a, s.b, s.n = a, b, n; s.k = n // b; s.R = (s.k * a, 0, 1); s.e = f'{a}/{b} {"×" if s.x else "of"} {n}'; s.items = [(0, a, b, OR), '×' if s.x else 'of', I(n, BL)]; s.key = (a, b)
    def true(s): return F(s.a, s.b) * s.n
    @staticmethod
    def make(r, L): b = r.choice(L['d']); return r.choice(range(1, b)), b, b * r.choice(L['n'])
    def ok(s): return gcd(s.a, s.b) == 1 and s.n <= 400 and s.k != s.b
    def neat(s): return s.b in (3, 4, 5) and s.a > 1 and s.k <= 20
    def tools(s): return [dict(k='barmodel', mode='share', total=s.n, groups=s.b, each='?'), dict(k='fractionofset', total=s.n, num=s.a, den=s.b), dict(k='fractionbar', den=s.b, shaded=s.a)]
    def how(s): rest = s.n - s.k * s.a; return [f'Share the whole: {s.n} ÷ {s.b} = [[{s.k}]]', f'Take the part{"s" if s.a > 1 else ""}: {s.k} × {s.a} = [[{s.r}]]', f'Check: {s.r} + {rest} = [[{s.n}]]']
    def say(s): return ('Times means of. / ' if s.x else '') + f'I divide by {s.b} to find 1 part. / I multiply by {s.a}.'
    def cv(s): return ([f'Take {s.n} counters, or 10s and 1s blocks.', f'Share them into {s.b} equal groups.', f'Take {s.a} group{"s" if s.a > 1 else ""}. Count.'], [f'Draw a bar with {s.b} equal parts.', f'Write {s.k} in each part.', f'Shade {s.a}. Count the shaded parts.'])
    def bar(s, y=70, h=36, done=1): return numbar(y, h, s.b, og(s.a), [s.k] * s.b if done else [''])
    def cards(s):
        a, b, n, k = s.a, s.b, s.n, s.k; w = 200 / b; pre = f'{{o:{a}/{b}}} × {{b:{n}}} means {{o:{a}/{b}}} {{y:of}} {{b:{n}}}. ' if s.x else ''
        return ([('Share the whole', pre + f'The bottom number says {{y:{b} equal parts}}. {{b:{n}}} ÷ {{y:{b}}} = {k}.', svg(150, eq(24, [I(n, BL, None, None, LB), '÷', I(b, '#111', None, None, YE), '=', I(k)], 26) + over(10, 210, 82, n, 20, BL) + numbar(92, 38, b, [LB] * b, [k] * b))),
                 ('Take the parts', f'The top number says take {{o:{a} parts}}. {k} × {{o:{a}}} = {{y:{s.r}}}.', svg(150, eq(24, [I(k), '×', I(a, OR, None, None, LO), '=', I(s.R[0], '#111', None, None, YE)], 26) + numbar(92, 38, b, og(a) + [LB] * (b - a), [k] * b) + over(12, 8 + a * w, 82, s.r, 20, OR))),
                 ('Check', f'{{o:{a} part{"s" if a > 1 else ""}}} and the other {b - a} make the whole. {{o:{s.r}}} + {n - s.R[0]} = {{b:{n}}}. {{g:✓}}', svg(150, eq(24, [I(s.R[0], OR), '+', I(n - s.R[0]), '=', I(n, BL)], 26) + numbar(92, 38, b, og(a) + [LB] * (b - a), [k] * b) + over(12, 8 + a * w, 82, s.r, 18, OR) + over(12 + a * w, 208, 82, n - s.R[0], 18)))],
                f'Do not stop at {k}. That is only 1/{b} of {n}.', f'“Divide by {b} to find 1 part. Multiply by {a}.”')
    def okw(s): return s.a > 1
    def wrong(s): return (s.k, 0, 1), 'found only 1 part', f'Take {s.a} parts.'


class OfX(Of):
    x = True; title = 'Use a fraction as an operator'


class Whole(K):
    """a/b of a number is p"""
    title = 'Find the whole'; verb = 'Find the whole'; num = True
    def set(s, a, b, p): s.a, s.b, s.p = a, b, p; s.k = p // a; s.R = (s.k * b, 0, 1); s.e = f'{a}/{b} of a number is {p}'; s.items = [(0, a, b, OR), 'of', '?', '=', I(p, OR)]; s.key = (a, b)
    def true(s): return s.p / F(s.a, s.b)
    @staticmethod
    def make(r, L): b = r.choice(L['d']); a = r.choice(range(1, b)); return a, b, a * r.choice(L['n'])
    def ok(s): return gcd(s.a, s.b) == 1 and s.k != s.b and s.R[0] <= 400 and s.k != s.a
    def neat(s): return s.b in (3, 4, 5) and s.a > 1 and s.k <= 20
    def ask(s): return s.e + '. What is the number?'
    def tools(s): return [dict(k='fractionofset', total='?', num=s.a, den=s.b, unknown='whole', answer=s.R[0]), dict(k='barmodel', mode='equal', groups=s.b, each=s.k, total='?', answer=s.R[0]), dict(k='fractionbar', den=s.b, shaded=s.a)]
    def how(s): return [f'Draw what we know: {s.a} part{"s are" if s.a > 1 else " is"} {s.p}', f'Find 1 part: {s.p} ÷ {s.a} = [[{s.k}]]', f'Find the whole: {s.k} × {s.b} = [[{s.r}]]']
    def say(s): return (f'{s.a} parts are {s.p}. / ' if s.a > 1 else f'1 part is {s.p}. / ') + f'The whole is {s.b} parts.'
    def cv(s): return ([f'Put {s.p} counters into {s.a} equal group{"s" if s.a > 1 else ""}.', f'Make {s.b} groups of the same size.', 'Count all the counters.'], [f'Draw a bar with {s.b} equal parts. Shade {s.a}.', f'The shaded part is {s.p}. Write {s.k} in each part.', 'Add all the parts.'])
    def bar(s, y=70, h=36): return parts(10, y, 200, h, s.b, og(s.a)) + over(12, 8 + s.a * 200 / s.b, y - 6, s.p, 18, OR)
    def cards(s):
        a, b, p, k = s.a, s.b, s.p, s.k; w = 200 / b
        return ([('Draw what we know', f'The whole has {{y:{b} parts}}. {{o:{a} parts}} are {{o:{p}}}.', svg(150, eq(26, s.items, 24) + parts(10, 92, 200, 38, b, og(a)) + over(12, 8 + a * w, 86, p, 20, OR))),
                 ('Find 1 part', f'{{o:{a} parts}} are {{o:{p}}}. So 1 part is {{o:{p}}} ÷ {{o:{a}}} = {{y:{k}}}.', svg(150, eq(26, [I(p, OR, None, None, LO), '÷', I(a, OR), '=', I(k, '#111', None, None, YE)], 26) + numbar(92, 38, b, og(a), [k] * a) + over(12, 8 + a * w, 86, p, 20, OR))),
                 ('Find the whole', f'All {{y:{b} parts}} are the same. {k} × {{y:{b}}} = {{y:{s.r}}}. {{g:✓}}', svg(150, eq(26, [I(k), '×', I(b, '#111', None, None, YE), '=', I(s.R[0], '#111', None, None, YE)], 26) + numbar(92, 38, b, og(a) + [LO] * (b - a), [k] * b) + over(10, 210, 86, s.r, 20)))],
                f'Do not find {a}/{b} of {p}. {p} is a {{o:part}}, not the whole.', f'“{a} parts are {p}. 1 part is {k}. {b} parts are {s.r}.”')
    def okw(s): return s.a > 1
    def wrong(s): return (s.k, 0, 1), 'found only 1 part', f'The whole is {s.b} parts.'


class Imp(K):
    """t/d as a mixed number"""
    title = 'Change to a mixed number'; verb = 'Change'
    def set(s, t, d): s.t, s.d = t, d; s.R = mixed(t, d); s.w, s.n = s.R[:2]; s.e = f'{t}/{d}'; s.items = [(0, t, d, BL)]; s.key = d
    def true(s): return F(s.t, s.d)
    @staticmethod
    def make(r, L): d = r.choice(L['d']); return r.choice(range(d + 1, d * L['w'])), d
    def ok(s): return s.n and gcd(s.t, s.d) == 1
    def ask(s): return f'Change {s.e} to a mixed number.'
    def neat(s): return s.w in (2, 3) and s.d <= 6 and s.n not in (s.w,) and s.w < s.d
    def tools(s): W = s.w + 1; return [dict(k='mixedfrac', num=s.t, den=s.d), dict(k='numberline', **{'from': 0}, to=W, den=s.d, marks=[s.e]), dict(k='fractionbar', den=s.d, shaded=s.t, bars=W)]
    def how(s): return [f'Look at the bottom: [[{s.d}]] {PN[s.d]} make 1 whole', f'Make the wholes: {s.t} ÷ {s.d} = [[{s.w}]] r [[{s.n}]]', f'Write the number: {s.e} = [[{s.r}]]']
    def say(s): return f'{s.d} {PN[s.d]} make 1 whole. / I count the wholes, / then the parts left.'
    def cv(s): return ([f'Take {s.t} parts. Each part is 1/{s.d}.', f'Put {s.d} parts together to make 1 whole.', 'Count the wholes. Count the parts left.'], [f'Draw bars with {s.d} equal parts.', f'Shade {s.t} parts.', 'Count the full bars and the parts left.'])
    def bar(s, y=70, h=36): return wholes(y, h, s.d, bl(s.t), s.w + 1)
    def cards(s):
        t, d, w, n = s.t, s.d, s.w, s.n; W = w + 1; k = ww(W)
        return ([('Look at the bottom', f'The bottom number is {{y:{d}}}. So {{y:{d} {PN[d]}}} make {{r:1 whole}}.', svg(150, eq(38, [(0, t, d, BL, None, YE)], 32, 60) + eq(38, [I(1, RE), '=', (0, d, d, '#111', YE, YE)], 26, 158) + wholes(96, 34, d, bl(t), W) + box(8, 92, k + 4, 42))),
                 ('Make the wholes', f'{{b:{t}}} ÷ {{y:{d}}} = {{r:{w} wholes}}, and {{o:{n} part{"s" if n > 1 else ""}}} left.', svg(150, eq(30, [I(t, BL, None, None, LB), '÷', I(d, '#111', None, None, YE), '=', I(w, RE), 'r', I(n, OR)], 25) + wholes(82, 34, d, bl(w * d) + og(n), W) + ''.join(box(8 + i * (k + 8), 78, k + 4, 42) + tx(10 + i * (k + 8) + k / 2, 142, i + 1, 19, RE) for i in range(w)))),
                 ('Write the number', f'Write the {{r:wholes}} first. The parts are still {PN[d]}. {t}/{d} = {{y:{s.r}}}. {{g:✓}}', svg(150, eq(38, [(0, t, d, BL), '=', (w, n, d, '#111', LO, YE, OO)], 32) + wholes(96, 34, d, bl(w * d) + og(n), W)))],
                f'{t}/{d} is <b>not</b> {S(s.wrong()[0])}. The wholes come first.', f'“{t} {PN[d]} make {w} wholes and {n} {PN[d] if n > 1 else NM[d]}.”')
    def okw(s): return s.n != s.w and s.w < s.d and gcd(s.w, s.d) == 1
    def wrong(s): return (s.n, s.w, s.d), 'mixed up the wholes and the parts', 'The wholes come first.'


class Mix(K):
    """w n/d as an improper fraction"""
    title = 'Change to an improper fraction'; verb = 'Change'
    def set(s, w, n, d): s.w, s.n, s.d = w, n, d; s.t = s.cnt = w * d + n; s.R = (0, s.t, d); s.e = S((w, n, d)); s.items = [(w, n, d, BL)]; s.key = d
    def true(s): return s.w + F(s.n, s.d)
    @staticmethod
    def make(r, L): d = r.choice(L['d']); return r.choice(range(1, L['w'])), r.choice(range(1, d)), d
    def ok(s): return gcd(s.n, s.d) == 1
    def ask(s): return f'Change {s.e} to an improper fraction.'
    def neat(s): return s.w in (2, 3) and s.d <= 6 and s.n > 1
    def tools(s): return [dict(k='mixedfrac', whole=s.w, num=s.n, den=s.d, show='improper'), dict(k='fractionbar', den=s.d, shaded=s.t, bars=s.w + 1), dict(k='numberline', **{'from': 0}, to=s.w + 1, den=s.d, marks=[s.e])]
    def how(s): return [f'Cut the wholes: {s.w} × {s.d} = [[{s.w * s.d}]] {PN[s.d]}', f'Add the parts: {s.w * s.d} + {s.n} = [[{s.t}]]', f'Write the fraction: {s.e} = [[{s.r}]]']
    def say(s): return f'1 whole is {s.d} {PN[s.d]}. / I count all the {PN[s.d]}.'
    def cv(s): return ([f'Make {s.w} whole strip{"s" if s.w > 1 else ""} and {s.n}/{s.d} more.', f'Cut each whole into {s.d} equal parts.', f'Count all the {PN[s.d]}.'], [f'Draw {s.w} full bar{"s" if s.w > 1 else ""} and {s.n}/{s.d}.', f'Cut each bar into {s.d} equal parts.', f'Count all the shaded parts: {s.t}.'])
    def bar(s, y=70, h=36): return wholes(y, h, s.d, bl(s.w * s.d) + og(s.n), s.w + 1)
    def cards(s):
        t, d, w, n = s.t, s.d, s.w, s.n; W = w + 1; k = ww(W); at = lambda i: 10 + i * (k + 8)
        solid = wholes(96, 34, d, bl(w * d) + og(n), W)
        return ([('Cut the wholes', f'1 whole is {{y:{d} {PN[d]}}}. {{b:{w} wholes}} × {{y:{d}}} = {{b:{w * d} {PN[d]}}}.', svg(150, eq(38, [(w, n, d, BL, None, YE, LB)], 32, 44) + eq(38, [I(w, BL, None, None, LB), '×', I(d, '#111', None, None, YE), '=', I(w * d, BL)], 24, 146, 140) + solid)),
                 ('Add the parts', f'{{b:{w * d}}} and {{o:{n} more}} make {{y:{t} {PN[d]}}}.', svg(150, eq(34, [I(w * d, BL, None, None, LB), '+', I(n, OR, None, None, LO), '=', I(t, '#111', None, None, YE)], 28) + wholes(92, 34, d, bl(w * d) + og(n), W) + ''.join(tx(at(i) + k / 2, 146, (i + 1) * d, 17, RE) for i in range(w)) + tx(at(w) + k / 2, 146, t, 17, RE))),
                 ('Write the fraction', f'All the parts go on top. The bottom {{y:stays {d}}}. {s.e} = {{y:{t}/{d}}}. {{g:✓}}', svg(150, eq(38, [(w, n, d, BL, None, YE), '=', (0, t, d, '#111', YE, YE)], 32) + wholes(96, 34, d, bl(w * d) + og(n), W)))],
                f'{s.e} is <b>not</b> {w + n}/{d}. Do not add {w} and {n}.', f'“Whole times bottom, plus top. {s.e} is {t} {PN[d]}.”')
    def wrong(s): return (0, s.w + s.n, s.d), 'only added the 2 numbers', f'Multiply the wholes by {s.d} first.'


# ------------------------------------------------------------------ the problems
def summed(p, n, fin=''):
    """the bare sum for the tools (build.py)"""
    p['sum'] = [n.ask().replace('Change', 'Write').replace(' to a', ' as a') if isinstance(n, (Imp, Mix)) else n.ask().replace(' × ', ' of ') if isinstance(n, OfX) else n.ask(), n.r, fin]; return p


def calc(n, done=0):
    """done: step 1 is the first card's own picture, with the numbers of this problem"""
    return summed(P(n.ask(), n.how(), n.r, n.tools(), (n.say(), f'{n.e} = [{n.r}].' if not n.num else f'The number is [{n.r}].'), n.cv(), q=n.num or n.ask()[0].isalpha(), done=done, pic=n.cards()[0][0][2] if done else ''), n)


def said(n, v): return f'{n.e} = {v}' if not n.num else f'{n.e}. The number is {v}'


def solved(n):
    """the sum worked out, as on the chart"""
    eqr = ['=', (*n.R, '#111', YE, YE, YE)] if not n.num else ['=', I(n.R[0], '#111', None, None, YE)]
    return eq(40, n.items, 28 - 2 * n.num) + eq(108, (['?'] if n.num else []) + eqr, 28)


def right(n, who, ok, done=0):
    v, why, _ = n.wrong(); C = n.r if ok else S(v); y = 'My answer is the same.' if ok else f'{who} {why}.'
    eqn = f'{n.e} = {n.r}' if not n.num else f'The number is {n.r}'
    return summed(P(f'{who} says {said(n, C)}. Is {who} right?', [f'Solve it: {n.e} = [[{n.r}]]' if not n.num else f'Solve it: the number is [[{n.r}]]', 'Compare: [[' + ('match' if ok else 'do not match') + ']]', f'Say why: [[w|{y}]]'],
             f'Yes. {eqn}.' if ok else f'No. {eqn}. {y}', n.tools(), ('I solve it myself. / Then I compare.', (f'{n.e} = [{n.r}]' if not n.num else f'The number is [{n.r}]') + f'. / {who} is [{"right" if ok else "not right"}].'), n.cv(), q=True, done=done, pic=svg(150, solved(n)) if done else ''), n, f'{who} is {"right" if ok else "not right"}.')


# ------------------------------------------------------------------ word problems: <b:...> the first number, <o:...> the second, then the question and the unit
WP = {
    'Mul': [('Hamad walks <b:{a}/{b} km> each day for <o:{n} days>.', 'How far in all?', 'km'), ('One glass holds <b:{a}/{b} L> of water. Noor fills <o:{n} glasses>.', 'How much water in all?', 'L'),
            ('One cake needs <b:{a}/{b} kg> of flour. A baker makes <o:{n} cakes>.', 'How much flour in all?', 'kg'), ('One plank is <b:{a}/{b} m> long. Ali puts <o:{n} planks> in a line.', 'How long is the line?', 'm'),
            ('A box of dates is <b:{a}/{b} kg>. Reem buys <o:{n} boxes>.', 'How many kilograms in all?', 'kg'), ('A cat eats <b:{a}/{b} kg> of food each week.', 'How much food in <o:{n} weeks>?', 'kg'),
            ('A lap is <b:{a}/{b} km>. Khalid runs <o:{n} laps>.', 'How far does Khalid run?', 'km'), ('One ribbon is <b:{a}/{b} m> long. Sara uses <o:{n} ribbons>.', 'How many meters in all?', 'm')],
    'FxF': [('<b:{a}/{b}> of a garden is vegetables. <o:{c}/{d}> of the vegetables are carrots.', 'What fraction of the garden is carrots?', 'of the garden'), ('<b:{a}/{b}> of a class walk to school. <o:{c}/{d}> of them walk with a friend.', 'What fraction of the class is this?', 'of the class'),
            ('A pitcher has <b:{a}/{b} L> of juice. Mariam drinks <o:{c}/{d}> of it.', 'How much does Mariam drink?', 'L'), ('A path is <b:{a}/{b} km> long. Yusuf walks <o:{c}/{d}> of it.', 'How far does Yusuf walk?', 'km'),
            ('A bag has <b:{a}/{b} kg> of rice. A cook uses <o:{c}/{d}> of it.', 'How much rice is used?', 'kg'), ('A rope is <b:{a}/{b} m> long. Omar cuts off <o:{c}/{d}> of it.', 'How long is the piece?', 'm'),
            ('<b:{a}/{b}> of a wall is painted. <o:{c}/{d}> of the paint is blue.', 'What fraction of the wall is blue?', 'of the wall'), ('<b:{a}/{b}> of a book is stories. Huda reads <o:{c}/{d}> of the stories.', 'What fraction of the book is this?', 'of the book')],
    'Div': [('<o:{n} friends> share <b:{a}/{b} L> of juice equally.', 'How much does each friend get?', 'L'), ('A rope is <b:{a}/{b} m> long. Ali cuts it into <o:{n} equal pieces>.', 'How long is each piece?', 'm'),
            ('<b:{a}/{b} kg> of rice goes into <o:{n} bags> equally.', 'How much is in each bag?', 'kg'), ('<o:{n} friends> share <b:{a}/{b}> of a pizza equally.', 'How much pizza does each friend get?', 'of the pizza'),
            ('Noor walks <b:{a}/{b} km> in <o:{n} equal parts>.', 'How long is each part?', 'km'), ('<b:{a}/{b}> of a wall is shared between <o:{n} painters>.', 'How much does each painter paint?', 'of the wall'),
            ('<b:{a}/{b} kg> of dates is shared between <o:{n} plates>.', 'How much is on each plate?', 'kg'), ('A tank has <b:{a}/{b} L> of water. It fills <o:{n} cups> equally.', 'How much is in each cup?', 'L')],
    'WdU': [('A rope is <b:{n} m> long. Ali cuts pieces of <o:1/{b} m>.', 'How many pieces are there?', 'pieces'), ('Noor has <b:{n} L> of juice. One cup holds <o:1/{b} L>.', 'How many cups can Noor fill?', 'cups'),
            ('A baker has <b:{n} kg> of flour. One cake needs <o:1/{b} kg>.', 'How many cakes can the baker make?', 'cakes'), ('There are <b:{n} pizzas>. One slice is <o:1/{b}> of a pizza.', 'How many slices are there?', 'slices'),
            ('A road is <b:{n} km> long. There is a lamp every <o:1/{b} km>.', 'How many parts does the road have?', 'parts'), ('Huda reads for <b:{n} hours>. One story takes <o:1/{b} hour>.', 'How many stories does Huda read?', 'stories'),
            ('A shop has <b:{n} kg> of dates. One bag holds <o:1/{b} kg>.', 'How many bags can it fill?', 'bags'), ('A ribbon is <b:{n} m> long. One bow needs <o:1/{b} m>.', 'How many bows can Sara make?', 'bows')],
    'Of': [('A book has <b:{n} pages>. Huda reads <o:{a}/{b}> of them.', 'How many pages does Huda read?', 'pages'), ('A farm has <b:{n} animals>. <o:{a}/{b}> of them are sheep.', 'How many sheep are there?', 'sheep'),
           ('A box has <b:{n} pencils>. <o:{a}/{b}> of them are red.', 'How many red pencils are there?', 'red pencils'), ('A rope is <b:{n} m> long. Omar uses <o:{a}/{b}> of it.', 'How many meters does Omar use?', 'm'),
           ('A shop has <b:{n} eggs>. It sells <o:{a}/{b}> of them.', 'How many eggs does it sell?', 'eggs'), ('A trip is <b:{n} km> long. <o:{a}/{b}> of it is by bus.', 'How far is it by bus?', 'km'),
           ('Yusuf has <b:{n} stickers>. Yusuf gives away <o:{a}/{b}> of them.', 'How many stickers does Yusuf give away?', 'stickers'), ('A baker makes <b:{n} loaves>. <o:{a}/{b}> of them are sold.', 'How many loaves are sold?', 'loaves')],
    'Whole': [('Huda reads <o:{a}/{b}> of a book. That is <o:{p} pages>.', 'How many pages are in the book?', 'pages'), ('<o:{a}/{b}> of the animals on a farm are sheep. There are <o:{p} sheep>.', 'How many animals are there?', 'animals'),
              ('<o:{a}/{b}> of the pencils in a box are red. <o:{p} pencils> are red.', 'How many pencils are in the box?', 'pencils'), ('Omar uses <o:{a}/{b}> of a rope. That is <o:{p} m>.', 'How long was the rope?', 'm'),
              ('A shop sells <o:{a}/{b}> of its eggs. It sells <o:{p} eggs>.', 'How many eggs did it have?', 'eggs'), ('<o:{a}/{b}> of a trip is by bus. That is <o:{p} km>.', 'How long is the trip?', 'km'),
              ('Yusuf gives away <o:{a}/{b}> of the stickers. That is <o:{p} stickers>.', 'How many stickers did Yusuf have?', 'stickers'), ('<o:{a}/{b}> of the loaves are sold. That is <o:{p} loaves>.', 'How many loaves were there?', 'loaves')],
    'Imp': [('One pizza has <o:{d} slices>. There are <b:{t} slices>.', 'How many pizzas is that?', 'pizzas'), ('One bar has <o:{d} pieces>. Ali has <b:{t} pieces>.', 'How many bars is that?', 'bars'),
            ('One tray holds <o:{d} cakes>. A baker makes <b:{t} cakes>.', 'How many trays do they fill?', 'trays'), ('One box holds <o:{d} pens>. Noor has <b:{t} pens>.', 'How many boxes do they fill?', 'boxes'),
            ('One pitcher fills <o:{d} cups>. Sara fills <b:{t} cups>.', 'How many pitchers is that?', 'pitchers'), ('One page holds <o:{d} photos>. Reem has <b:{t} photos>.', 'How many pages do they fill?', 'pages'),
            ('One pack has <o:{d} rolls>. Hamad eats <b:{t} rolls> in a month.', 'How many packs is that?', 'packs'), ('One lap has <o:{d} equal parts>. Khalid runs <b:{t} parts>.', 'How many laps is that?', 'laps')],
    'Mix': [('There are <b:{e} pizzas>. One pizza has <o:{d} slices>.', 'How many slices are there?', 'slices'), ('Ali has <b:{e} bars>. One bar has <o:{d} pieces>.', 'How many pieces are there?', 'pieces'),
            ('A baker fills <b:{e} trays>. One tray holds <o:{d} cakes>.', 'How many cakes are there?', 'cakes'), ('Noor fills <b:{e} boxes>. One box holds <o:{d} pens>.', 'How many pens are there?', 'pens'),
            ('Sara has <b:{e} pitchers> of juice. One pitcher fills <o:{d} cups>.', 'How many cups can Sara fill?', 'cups'), ('Reem fills <b:{e} pages>. One page holds <o:{d} photos>.', 'How many photos are there?', 'photos'),
            ('Hamad has <b:{e} packs>. One pack has <o:{d} rolls>.', 'How many rolls are there?', 'rolls'), ('Khalid runs <b:{e} laps>. One lap has <o:{d} equal parts>.', 'How many parts is that?', 'parts')]}
WP['DivA'] = WP['DivB'] = WP['DivU'] = WP['Div']; WP['OfX'] = WP['Of']
UN = {'km': 'kilometers (km)', 'm': 'meters (m)', 'kg': 'kilograms (kg)', 'L': 'liters (L)'}
WHY = {'Mul': 'There are equal groups, so we multiply.', 'FxF': 'We find a part <b>of</b> a part, so we multiply.', 'Div': 'We share equally, so we divide.', 'WdU': 'We ask how many small parts fit, so we divide.',
       'Of': 'We find a part <b>of</b> the whole.', 'Whole': 'We know a part. We find the {y:whole}.', 'Imp': 'We put the parts into wholes.', 'Mix': 'We count all the parts.'}
SAY = {'Mul': 'There are equal groups, / so I multiply.', 'FxF': 'I find a part of a part, / so I multiply.', 'Div': 'I share equally, / so I divide.', 'WdU': 'I ask how many parts fit, / so I divide.',
       'Of': 'I know the whole. / I find a part of it.', 'Whole': 'I know a part. / I find the whole.', 'Imp': 'I put the parts into wholes.', 'Mix': 'I count all the parts.'}
def kind(n): k = type(n).__name__; return 'Div' if k in ('DivA', 'DivB', 'DivU') else 'Of' if k == 'OfX' else 'Eqv' if k.startswith('Eqv') else k


def story(n, s_, done):
    s, q, un = s_; t = (s + ' ' + ('' if '<' in q else '\x01') + q + ('' if '<' in q else '\x02')).format(**{k: v for k, v in vars(n).items()})
    if done: return re.sub(r'<([bo]):([^>]*)>', r'{\1:\2}', t).replace('\x01', '{y:').replace('\x02', '}')
    return re.sub(r'<[bo]:([^>]*)>', r'\1', t).replace('\x01', '').replace('\x02', '')


VERB = {'Whole': 'Find the whole', 'Of': 'Find the part', 'Imp': 'Make the wholes', 'Mix': 'Count the parts'}
def verb(n): return VERB.get(kind(n), n.verb)
def shape(n): return 'square' if kind(n) == 'FxF' else 'line' if getattr(n, 'ln', False) else 'bar'
def story_bar(n):
    """the picture of a story, before anything is worked out"""
    k = kind(n)
    if k == 'FxF': return n.bar(26, 88)
    return (eq(26, n.items, 24) if k not in ('Whole', 'Imp', 'Mix', 'Eqv', 'Simp') else '') + (n.bar(66, 40, 0) if k == 'Of' else n.bar(66 if k != 'Whole' else 60, 40))


def word(n, s_, done=0):
    k = kind(n); r = str(n.cnt) if n.cnt is not None else n.r; ans = f'{r} {s_[2][:-1] if r == "1" and s_[2].endswith("s") else s_[2]}'; v = verb(n)
    if k == 'Of': e = f'{n.a}/{n.b} of {n.n}'
    line = f'{v}: ' + (f'{e} = [[{n.r}]]' if k == 'Of' else f'{n.w} × {n.d} + {n.n} = [[{n.t}]]' if k == 'Mix' else f'{n.p}' + (f' ÷ {n.a}' if n.a > 1 else '') + f' × {n.b} = [[{n.r}]]' if k == 'Whole' else f'{n.t} ÷ {n.d} = [[{n.r}]]' if k == 'Imp' else f'{n.e} = [[{n.r}]]')
    say2 = f'The whole is [{n.r}]' if k == 'Whole' else f'{n.w} × {n.d} + {n.n} = [{n.t}]' if k == 'Mix' else f'{e if k == "Of" else n.e} = [{n.r}]'
    return summed(P(story(n, s_, done), ['Read and color a square' if k == 'FxF' else f'Read and color: draw a {shape(n)}', line, f'Write the unit: [[{ans}]]'], ans, n.tools(), (SAY[k], f'{say2}. / The answer is [{ans}].'), n.cv(), q=True, done=done, pic=svg(120, story_bar(n)) if done else ''), n, f'The answer is {ans}.')


# ------------------------------------------------------------------ the charts
def chartA(n): c, bad, sy = n.cards(); return chart(n.title, n.e if isinstance(n, (Imp, Mix)) else n.ask() if not n.ask().endswith('=') and not n.num else n.ask() if not n.num else f'{n.a}/{n.b} of a number is {n.p}.', c, bad, sy)


def chartB(n):
    v, why, fix = n.wrong(); p1 = solved(n)
    p2 = tx(30, 48, 'Omar', 17) + mx(94, 42, *v, 24, RE, TT, TT, TT) + tx(30, 112, 'Me', 17) + mx(94, 106, *n.R, 24, BL, TT, TT, TT) + tx(176, 86, '✗', 34, RE)
    it = [(*i[:3], '#0D47A1') if not isinstance(i, str) else i for i in n.items]; it = it + ['=', (*n.R, '#0D47A1')] if not n.num else [it[0], 'of', I(n.R[0], '#0D47A1'), '=', it[-1]]
    c = [('Solve it', 'Use the steps. Do not look at Omar’s answer first.', svg(150, p1)),
         ('Compare', 'Look at each number. The {y:answers} do not match.', svg(150, p2)),
         ('Say why', f'Find the step that went wrong. {{r:Omar {why}.}} {fix}', svg(150 if len(why + fix) < 46 else 122, '<rect x="4" y="16" width="212" height="96" rx="8" fill="#FFF8DC" stroke="#999"/>' + tx(28, 50, 'No.', 18, '#0D47A1') + eq(44, it, 19, 128, 168) + ''.join(tx(110, 84 + 20 * i, t, 15, '#0D47A1') for i, t in enumerate(two('', f'Omar {why}.')[1:]))))]
    return chart('Is it right?', f'Omar says {said(n, S(v))}.' + (' Is Omar right?' if n.num else ''), c, 'Do not only write “no”. Show the right answer and say why.', f'“Omar is not right. Omar {why}.”')


def chartC(n, s_):
    x = word(n, s_, 1); k = kind(n); un = s_[2]; R = n.R
    bar = story_bar(n)
    what = {'Mul': 'Color the {b:size of 1 group} and {o:how many groups}.', 'FxF': 'Color the {b:first fraction} and the {o:part of it}.', 'Div': 'Color the {b:amount} and {o:how many shares}.', 'WdU': 'Color the {b:whole amount} and the {o:size of 1 part}.',
            'Of': 'Color the {b:whole} and the {o:fraction}.', 'Whole': 'Color the {o:fraction} and {o:how many} that is.', 'Imp': 'Color {b:how many parts} and {o:how many make 1 whole}.', 'Mix': 'Color the {b:wholes and parts} and {o:how many make 1 whole}.', 'Eqv': 'Color the {b:fraction} and {o:how many parts} in all.', 'Simp': 'Color the {b:part} and the {o:whole}.'}[k] + f' Draw a {shape(n)}.'
    if k == 'Whole': lines = [[I(n.p, OR), '÷', I(n.a), '=', I(n.k)], [I(n.k), '×', I(n.b), '=', I(R[0], '#111', None, None, YE)]]
    elif k == 'Of': lines = [[I(n.n, BL), '÷', I(n.b), '=', I(n.k)], [I(n.k), '×', I(n.a, OR), '=', I(R[0], '#111', None, None, YE)]]
    elif k == 'Imp': lines = [[I(n.t, BL), '÷', I(n.d, OR), '=', I(n.w), 'r', I(n.n)], ['=', (*R, '#111', YE, YE, YE)]]
    elif k == 'Mix': lines = [[I(n.w, BL), '×', I(n.d, OR), '=', I(n.w * n.d)], [I(n.w * n.d), '+', I(n.n, BL), '=', I(n.t, '#111', None, None, YE)]]; R = I(n.t)
    elif k == 'Eqv': lines = [[(0, n.a, n.b, BL), '=', (0, n.N, n.D, '#111', YE, YE)], [I(n.N, '#111', None, None, YE), 'of', I(n.D, OR)]]; R = I(n.N)
    else: lines = [n.items, ['=', (*R, '#111', YE, YE, YE)]]
    H = 130; st = (H - 8) / 2; pic = ''.join(eq(4 + st * (i + .5), l, 25) for i, l in enumerate(lines))
    r = S(R); z = 27 if len(un) < 9 else 21; kw = mxw(*R, 32); uw = len(un) * z * .56 + 12; x0 = 110 - (kw + uw + 6) / 2
    unit = svg(120, mx(x0 + kw / 2, 60, *R, 32) + hl(x0 + kw + 6, 42, uw, 36) + tx(x0 + kw + 6 + uw / 2, 60 + z * .36, un, z))
    v = verb(n)
    return chart('Solve a word problem', x['prompt'], [('Read and color', what, svg(120, bar)), (v, WHY[k], svg(H, pic)), ('Write the unit', f'The question asks for {{y:{UN.get(un, un)}}}. {{g:✓}}' if not un.startswith('of') else f'The answer is a fraction {{y:{un}}}. {{g:✓}}', unit)],
                 f'Do not stop at the number. Write {r} <b>{un}</b>.', f'“The answer is {r} {un}.”')


# ------------------------------------------------------------------ the lessons
SM = [2, 3, 4, 5, 6, 7, 8, 9, 10]
LIST = {
    'g3-convert-improper-fractions-to-mixed-numbers': (Imp, dict(d=[2, 3, 4, 5, 6, 8, 10], w=4)),
    'g3-convert-mixed-numbers-to-improper-fractions': (Mix, dict(d=[2, 3, 4, 5, 6, 8, 10], w=4)),
    'g4-convert-improper-fractions-to-mixed-numbers': (Imp, dict(d=SM + [12], w=5)),
    'g4-convert-mixed-numbers-to-improper-fractions': (Mix, dict(d=SM + [12], w=5)),
    'g4-multiply-a-unit-fraction-by-an-integer': (Mul, dict(a=[1], d=SM[1:], n=range(2, 13))),
    'g4-multiply-a-non-unit-fraction-by-an-integer': (Mul, dict(a=range(2, 8), d=SM[1:], n=range(2, 8))),
    'g4-calculate-a-fraction-of-a-quantity': (Of, dict(d=SM, n=range(2, 13))),
    'g4-fraction-of-an-amount': (Of, dict(d=SM, n=range(3, 21))),
    'g4-use-fractions-as-operators': (OfX, dict(d=SM, n=range(2, 13))),
    'g5-multiply-fractions-by-integers': (Mul, dict(a=range(1, 12), d=SM[1:] + [12], n=range(2, 10))),
    'g5-multiply-fractions-by-fractions': (FxF, dict(a=range(1, 7), d=[2, 3, 4, 5, 6, 7, 8])),
    'g5-divide-a-fraction-by-an-integer': ((DivA, DivU), dict(a=[1], d=[3, 4, 5, 6, 7, 8, 9, 10, 12], n=range(2, 6))),
    'g5-divide-any-fraction-by-an-integer': (DivB, dict(a=range(1, 8), d=SM[1:], n=range(2, 6))),
    'g5-divide-a-whole-number-by-a-unit-fraction': (WdU, dict(d=[2, 3, 4, 5, 6, 8, 10])),
    'g5-fraction-of-an-amount': (Of, dict(d=SM + [12], n=range(6, 31))),
    'g5-fraction-of-an-amount-find-the-whole': (Whole, dict(d=SM + [12], n=range(3, 26))),
}


def good(C, v):
    if C is Mul: return v[0] < v[1] and (v[0] * v[2]) % v[1] and gcd(v[0] * v[2], v[1]) == 1
    if C in (DivB, DivU): return v[0] < v[1] and gcd(v[0], v[1]) == 1 and gcd(v[0], v[2]) == 1
    if C is DivA: return v[0] < v[1] and v[0] % v[2] == 0 and gcd(v[0], v[1]) == 1
    if C is Imp: return v[0] % v[1] and gcd(*v) == 1
    if C is Mix: return gcd(v[1], v[2]) == 1
    return True


def lesson(slug, C, L, info):
    rng = random.Random(slug); seen = set(); Cs = C if isinstance(C, tuple) else (C,); used = {}
    def nx(f=lambda n: True, c=None):
        c = c or rng.choice(Cs)
        for _ in range(100000):
            v = c.make(rng, L)
            if not good(c, v): continue
            n = c(*v)
            if n.ask() in seen or not n.ok() or not f(n): continue
            if used.get(n.key, 0) >= 2 + (_ > 3000) + (_ > 20000) * 9: continue
            assert n.true() == val(n.R), n.e
            seen.add(n.ask()); used[n.key] = used.get(n.key, 0) + 1; return n
        raise SystemExit(f'no numbers for {slug} {c.__name__}')
    neat = lambda n: n.neat()
    who = [w for w in WHO if w != 'Omar']; rng.shuffle(who); st = list(WP[Cs[0].__name__]); rng.shuffle(st)
    first = [chartA(nx(lambda n: n.neat() and (not isinstance(n, Mul) or n.n <= 5), c)) for c in Cs]; B = nx(lambda n: n.neat() and n.okw(), Cs[0]); X = nx(lambda n: n.neat() and n.cnt != 1, Cs[0]); sc = st.pop()
    q = sorted(st, key=lambda x: len(x[0] + x[1]))[:2]; st = [x for x in st if x not in q] + q[::-1]      # the shortest stories go with the steps
    w = lambda d=0, c=None: word(nx(neat if d else lambda n: True, c), st.pop(), d)
    ty = []
    for c, ch in zip(Cs, first):
        f0, f1 = nx(neat, c), nx(neat, c); ty.append(dict(name=c.title, chart=ch, finish=[calc(f0, 1), calc(f1)], own=[calc(nx(c=c)) for _ in range(4)]))
    if len(Cs) == 1:
        oks = [False, True, False, True, True, False]; tail = oks[2:]; rng.shuffle(tail); oks = oks[:2] + tail; rs = [nx(lambda n: n.okw()) for _ in range(6)]
        ty.append(dict(name='Is it right?', chart=chartB(B), finish=[right(rs[i], who[i], oks[i], 1 - i) for i in range(2)], own=[right(rs[i], who[i], oks[i]) for i in range(2, 6)]))
    cs = [Cs[i % len(Cs)] for i in range(7)]
    ty.append(dict(name='Solve a word problem', chart=chartC(X, sc), finish=[w(1, cs[0]), w(0, cs[1])], own=[w(0, c) for c in cs[2:6]]))
    return dict(grade=slug[1], cls='g' + slug[1], std=info['ccss'].replace(', ', ' · '), title=info['title'], types=ty, exit=[calc(nx(c=Cs[-1])), w(0, Cs[0])])


def lessons():
    I_ = index(); return {s: lesson(s, C, L, I_[s]) for s, (C, L) in LIST.items()}
