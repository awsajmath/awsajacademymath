"""Mastery Practice: compare fractions with the benchmarks 1/2 and 1 (Tim, 23 Dec: "the closer it is to each other the closer to one", "double is half")."""
from draw import *
from content import P, F
from fraccmp import tools, summed, sg
from fracadd import PN
V = lambda a: F(*a); f = lambda a: f'{a[0]}/{a[1]}'; X = lambda a, *c: (0, a[0], a[1], *c)
def fig(p, a, b): p['fig'] = [svg(130, a), svg(130, b)]; return p
def bar(a, y, col, half=False, gap=False, h=30, x=44, w=166):
    """a fraction as a bar beside its name; half = a line at 1/2, gap = the part that is missing in yellow"""
    n, d = a; return mx(20, y + h / 2, 0, n, d, 17, BL if col == B5 else OR) + parts(x, y, w, h, d, [col] * n + ([YE] * (d - n) if gap else [])) + (f'<path d="M{x + w / 2} {y - 7}v{h + 14}" stroke="{RE}" stroke-width="3" stroke-dasharray="5 3"/>' if half else '')
def half(L): return tx(44 + 83, 14, '1/2', 15, RE) + bar(L[0], 26, B5, True) + bar(L[1], 84, O5, True)
def two(a, y, c, hc):
    n, d = a; w = 'less' if 2 * n < d else 'more'; return mx(24, y, 0, n, d, 21, c) + tx(130, y - 5, f'double {n} is {2 * n}', 18) + tx(130, y + 18, f'{2 * n} is {w} than {d}', 16, RE)
wh = lambda a: 'less' if 2 * a[0] < a[1] else 'more' if 2 * a[0] > a[1] else 'equal'
def ask(a, b): return f'{f(a)} ___ {f(b)}'
def T(L): return tools([X(L[0]), X(L[1])])
def halfq(a, b, done=0, pic=False):
    r = f'{f(a)} {sg(X(a), X(b))} {f(b)}'; m = lambda x: '= 1/2' if wh(x) == 'equal' else '< 1/2' if wh(x) == 'less' else '> 1/2'
    st = lambda x: f'Double {x[0]} = {2 * x[0]}. {f(x)} is [[{m(x)}]]'
    return fig(summed(P(ask(a, b), [st(a), st(b), f'Write: [[{r}]]'], r, T((a, b)), ('I double the top. / If it is the same as the bottom, the fraction is one half.', f'{r}.'), (['Make both fractions with strips.', 'Put a strip for one half beside them.', 'Is each one more or less than one half?'], ['Draw 2 bars of the same length.', 'Draw a line at one half.', 'Look which bar goes past the line.']), done=done), ask(a, b), r), half((a, b)), half((a, b)))
def oneq(a, b, done=0, pic=False):
    r = f'{f(a)} {sg(X(a), X(b))} {f(b)}'; g = lambda x: f'{x[1] - x[0]}/{x[1]}'; s = a if V(a) > V(b) else b
    return fig(summed(P(ask(a, b), [f'{f(a)} is missing [[{g(a)}]]', f'{f(b)} is missing [[{g(b)}]]', f'Write: [[{r}]]'], r, T((a, b)), ('I look at the missing part. / The small missing part is closer to 1.', f'{r}.'), (['Make both fractions with strips.', 'Put a whole strip beside them.', 'Look at the part that is missing.'], ['Draw 2 bars of the same length.', 'Color the missing parts yellow.', 'Find the smaller missing part.']), done=done), ask(a, b), r), bar(a, 20, B5) + bar(b, 78, O5), bar(a, 20, B5, gap=True) + bar(b, 78, O5, gap=True))
def chH(a, b):
    return chart('Compare with 1/2', f'{f(a)} and {f(b)}', [('Double the top', '{y:Double the top.} Is it the same as the bottom? Then it is {r:1/2}.', svg(150, eq(44, [(0, 4, 8, '#111', YE, YE), '=', (0, 1, 2, RE)], 30) + tx(110, 104, 'double 4 is 8', 20) + tx(110, 132, 'so it is one half', 17, RE))),
        ('More or less than 1/2?', f'{{b:{f(a)}}} is {{b:{wh(a)}}}. {{o:{f(b)}}} is {{o:{wh(b)}}}.', svg(150, two(a, 36, BL, 0) + two(b, 108, OR, 0))), ('Compare', f'Less than 1/2 is smaller than more than 1/2. {{y:{f(a)}}} is smaller. {{g:✓}}', svg(136, half((a, b))))],
        'Do not look only at big numbers. 4/10 has bigger numbers than 2/3, but 4/10 is smaller.', f'“Double the top. {f(a)} is less than one half. {f(b)} is more than one half.”')
def chO(a, b):
    g = lambda x: f'{x[1] - x[0]}/{x[1]}'
    return chart('Which is closer to 1?', f'{f(a)} and {f(b)}', [('Find the missing part', f'{{b:{f(a)}}} is missing {{y:{g(a)}}}. {{o:{f(b)}}} is missing {{y:{g(b)}}}.', svg(136, bar(a, 20, B5, gap=True) + bar(b, 78, O5, gap=True))),
        ('Compare the missing parts', f'{{y:{g(a)}}} is smaller than {{y:{g(b)}}}. {PN[a[1]].capitalize()} are smaller parts.', svg(150, eq(70, [(0, a[1] - a[0], a[1], '#111', YE, YE), '&lt;', (0, b[1] - b[0], b[1], '#111', YE, YE)], 34))),
        ('Closer to 1 is bigger', f'{{b:{f(a)}}} is closer to 1, so it is {{y:bigger}}. {{g:✓}}', svg(150, eq(50, [(*X(a, BL),), '&gt;', (*X(b, OR),)], 34) + tx(110, 126, 'small missing part = bigger', 15, GR)))],
        'Look at the <b>size</b> of the missing part. 10/15 is missing more parts than 1/2, but 10/15 is bigger.', f'“{f(a)} is closer to 1, so it is bigger.”')
TYPES = [dict(name='Compare with 1/2', chart=chH((3, 8), (5, 9)), finish=[halfq((2, 6), (5, 8), 1), halfq((4, 7), (3, 10))], own=[halfq((3, 7), (6, 10)), halfq((7, 12), (2, 5)), halfq((4, 8), (5, 6)), halfq((5, 12), (5, 9))]),
         dict(name='Which is closer to 1?', chart=chO((7, 8), (4, 5)), finish=[oneq((5, 6), (2, 3), 1), oneq((3, 4), (8, 9))], own=[oneq((9, 10), (6, 7)), oneq((3, 5), (7, 9)), oneq((11, 12), (7, 8)), oneq((5, 7), (4, 6))])]


def lessons(): return {}          # fraccmp.py puts TYPES at the end of g4-compare-fractions-less-than-1
