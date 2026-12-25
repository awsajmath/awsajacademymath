"""Mastery Practice: arrays, Kindergarten to Grade 2 (3 lessons), and the rule in an input-output table (Grade 3).
LIST = each lesson's 3 types; the numbers are picked by the lesson's own name."""
import random
from qa_kit import *
from qa_draw import *
from qa_perim import ex, big2, S, RT
from qa_area import bars, share, tab, dv, times

NB = lambda n, w: f'{n} {w}' if n == 1 else f'{n} {w}s'
def jumps(n, k): return dict(k='numberline', **{'from': 0}, to=n * k, step=k if n * k > 20 else 1, jumps=[[i * k, i * k + k] for i in range(n)])
class Arr(I):
    """R rows of C dots, read by the rows (by='r') or by the columns (by='c')"""
    noun = 'total'; big = True; drawit = ''
    def __init__(s, R, C, by='r', lev=1): s.R, s.C, s.by, s.lev = R, C, by, lev; s.g, s.e = (R, C) if by == 'r' else (C, R); s.w = 'row' if by == 'r' else 'column'; s.num = R * C; s.a = f'{s.num} dots'; s.eq = plus([s.e] * s.g); s.k = ('a', by, R, C); s.title = 'Count the rows' if by == 'r' else 'Count the columns'
    def ok(s): return s.R > 1 and s.C > 1 and s.R != s.C and (s.lev or s.num < 16)
    def dgiven(s): return f'Draw {s.g} {s.w}s of {s.e} dots.'
    def ask(s, draw): return f'{s.dgiven()} Find how many dots there are{" in all" if s.lev else ""}.' if draw else f'Look at the {s.w}s. Find how many dots there are in all.' if s.lev else f'Count the {s.w}s. Find how many dots there are.'
    def fin(s, a=None): return f'There are {a or s.a} in all'
    def claim(s, a): return f'there are {a}'
    def how(s): return [f'Count the {s.w}s: [[{s.g}]]', f'Count 1 {s.w}: [[{s.e}]] dots', f'Add: {s.eq} = [[{s.num}]]' if not s.lev else f'Add or multiply: {s.eq} = [[{s.num}]]']
    def did(s): return svg(130, s.pic(ring=True))
    def solve(s): return f'Solve it yourself: {s.g} × {s.e} = [[{s.num}]] dots'
    def say(s): return f'There are {s.g} {s.w}s. There are {s.e} dots in each {s.w}. / I count by {s.e}s.'
    def cv(s): return ([f'Put {s.e} counters in 1 {s.w}.', f'Make {s.g} {s.w}s like this.', f'Count by {s.e}s.'], [f'Circle each {s.w}.', f'Write {s.e} next to each {s.w}.', f'Count by {s.e}s.'])
    def tools(s): return [dict(k='array', rows=s.g, cols=s.e), dict(k='equalgroups', groups=s.g, each=s.e, total=s.num), ex(s.eq)]
    def pic(s, H=130, col=False, **k): return rows(s.R, s.C, 4, H - 8, **(dict(c='', by=s.by) if col else dict(c='#fff', by=s.by)), **k)
    def plain(s): return svg(130, s.pic())
    def blank(s): return ''
    def key(s): return svg(130, s.pic(col=True, ring=True))
    def figs(s): return svg(150, s.pic(150)), svg(150, s.pic(120, True, ring=True) + cap(f'{s.eq} = {s.num}', 145, z=18, lit=True))
    def show(s): return f'{{b:{s.g} {s.w}s}} of {{o:{s.e}}}'
    def cards(s):
        go = 'across' if s.by == 'r' else 'down'; m = (f' and {{b:{s.g}}} × {{o:{s.e}}} = {{y:{s.num}}}' if s.lev else '')
        return [(f'Count the {s.w}s', f'A {s.w} goes {{r:{go}}}. There are {{b:{s.g} {s.w}s}}.', s.pic(140, ring=True)), (f'Count 1 {s.w}', f'Each {s.w} has {{o:{s.e} dots}}.', s.pic(140, True, ring=True)), ('Add' if not s.lev else 'Add or multiply', f'{s.eq} = {{y:{s.num}}}{m}. {{g:✓}}', big2(s.eq if len(s.eq) < 20 else f'{s.g} × {s.e}', f'= {s.num}'))], f'Do not add {s.g} and {s.e}. Count <b>every</b> {s.w}.', f'“There are {s.g} {s.w}s of {s.e}. There are {s.num} in all.”'
    def wrong(s): return f'{s.g + s.e} dots', f'added {s.g} and {s.e}'
    def mine(s): return f'{{b:{s.g}}} × {{o:{s.e}}} = {{y:{s.num}}}.'
    def fix(s): return f'Count every {s.w}.'
    def fixpic(s): return s.pic(140, True, ring=True)
class Short(Arr):
    """the last row is not finished"""
    def __init__(s, R, C, m, total=False): Arr.__init__(s, R, C); s.m, s.t = m, total; s.num = m; s.a = f'{NB(m, "more dot")}'; s.eq = f'{C} − {C - m}'; s.k = ('sh', R, C, m); s.title = 'Finish the last row'
    def ok(s): return s.R > 1 and s.C > 2 and s.C - s.m > 0
    def ask(s, draw): return 'Finish the last row. Find how many dots you draw.' if draw else 'Find how many more dots the last row needs.'
    def fin(s, a=None): return f'The last row needs {a or s.a}'
    def how(s): return [f'Count a full row: [[{s.C}]]', f'Count the last row: [[{s.C - s.m}]]', f'Draw more: [[{s.m}]] more']
    def did(s): return svg(130, s.pic(loop=(0, BL)))
    def say(s): return f'A full row has {s.C} dots. The last row has {s.C - s.m}. / I count on to {s.C}.'
    def cv(s): return ([f'Make rows of {s.C} counters.', f'Put {s.C - s.m} in the last row.', 'Add counters. Make the rows equal.'], ['Look at the row above.', 'Draw a dot under each dot.', 'Count the new dots.'])
    def tools(s): return [dict(k='partwhole', whole=s.C, parts=[s.C - s.m, '?'], answer=s.m), bars([s.C - s.m, '?'], s.C, s.m)]
    def skip(s): return tuple((s.R - 1, j) for j in range(s.C - s.m, s.C))
    def pic(s, H=130, col=False, more=False, loop=None):
        o = rows(s.R, s.C, 4, H - 8, skip=s.skip(), **dict(c='' if col else '#fff'))
        if more: k = min(208 / s.C, (H - 8) / s.R, 34); o += ''.join(f'<circle cx="{110 + (j - (s.C - 1) / 2) * k:.1f}" cy="{4 + (H - 8) / 2 + (i - (s.R - 1) / 2) * k:.1f}" r="{k * .37:.1f}" fill="{HH}" stroke="{RE}" stroke-width="2.4"/>' for i, j in s.skip())
        if loop: i, c = loop; k = min(208 / s.C, (H - 8) / s.R, 34); n = s.C if i == 0 else s.C - s.m; o += f'<rect x="{110 - s.C / 2 * k + 1:.1f}" y="{4 + (H - 8) / 2 + (i - s.R / 2) * k + 1:.1f}" width="{n * k - 2:.1f}" height="{k - 2:.1f}" rx="{k * .4:.1f}" fill="none" stroke="{c}" stroke-width="2.6"/>'
        return o
    def blank(s): return s.plain()
    def key(s): return svg(130, s.pic(more=True))
    def figs(s): return svg(150, s.pic(150)), svg(150, s.pic(120, more=True) + cap(f'{s.C - s.m} and {s.m} make {s.C}', 145, z=18, lit=True))
    def show(s): return 'Make all the rows {y:equal}.'
    def cards(s): return [('Count a full row', f'A full row has {{b:{s.C} dots}}.', s.pic(140, loop=(0, BL))), ('Count the last row', f'The last row has {{o:{NB(s.C - s.m, "dot")}}}. It is not equal.', s.pic(140, loop=(s.R - 1, OR))), ('Draw more', f'Draw {{y:{s.a}}}. Now the rows are equal. {{g:✓}}', s.pic(140, more=True))], 'An array has <b>equal</b> rows.', f'“A full row has {s.C}. The last row has {s.C - s.m}. It needs {s.m} more.”'
class Two(Arr):
    """1 array, 2 multiplications"""
    def __init__(s, R, C): Arr.__init__(s, R, C); s.k = ('tw', R, C); s.title = '1 array, 2 facts'; s.a = f'{R} × {C} = {s.num}, {C} × {R} = {s.num}'
    def ask(s, draw): return f'{s.dgiven()} Write 2 multiplications.' if draw else 'Write 2 multiplications for this array.'
    def fin(s, a=None): return f'The 2 multiplications are {a or s.a}'
    def how(s): return [f'Look at the rows: [[{s.R}]] rows of [[{s.C}]]', f'Look at the columns: [[{s.C}]] columns of [[{s.R}]]', f'Write both: {s.R} × {s.C} = [[{s.num}]] and {s.C} × {s.R} = [[{s.num}]]']
    def sq(s): return f'{s.R} × {s.C} = ?'
    def say(s): return f'I see {s.R} rows of {s.C}. I see {s.C} columns of {s.R}. / The total is the same.'
    def cv(s): return ([f'Make {s.R} rows of {s.C} counters.', 'Turn your paper. Now the rows are columns.', 'Count again. The total is the same.'], ['Circle the rows. Write a multiplication.', 'Circle the columns. Write a multiplication.', 'Check: the totals match.'])
    def tools(s): return [dict(k='array', rows=s.R, cols=s.C), tab(s.R, s.C)]
    def key(s): return svg(130, s.pic(col=True))
    def figs(s): return svg(150, s.pic(150)), svg(150, s.pic(120, True, ring=True) + cap(f'{s.R} × {s.C} = {s.C} × {s.R} = {s.num}', 145, z=17, lit=True))
    def show(s): return f'{{b:{s.R} rows}} and {{o:{s.C} columns}}'
    def cards(s): return [('Look at the rows', f'{{b:{s.R} rows}} of {s.C}: {s.R} × {s.C} = {{y:{s.num}}}.', s.pic(140, True, ring=True)), ('Look at the columns', f'{{o:{s.C} columns}} of {s.R}: {s.C} × {s.R} = {{y:{s.num}}}.', rows(s.R, s.C, 4, 132, c='', by='c', ring=True)), ('Write both', 'The total is the same. {g:✓}', cap(f'{s.R} × {s.C} = {s.num}', 56, z=30, lit=True) + cap(f'{s.C} × {s.R} = {s.num}', 108, z=30, lit=True))], 'The array did not change. So the total is the same.', f'“{s.R} rows of {s.C} make {s.num}. {s.C} columns of {s.R} make {s.num}.”'
class Many(Arr):
    """the total and 1 row are known: how many rows?"""
    def __init__(s, R, C): Arr.__init__(s, R, C); s.T = R * C; s.num = R; s.a = f'{R} rows'; s.eq = f'{s.T} ÷ {C}'; s.k = ('my', R, C); s.title = 'Find how many rows'
    def ok(s): return s.R > 1 and s.C > 1
    def cnt(s): return [s.C * (i + 1) for i in range(s.R)]
    def ask(s, draw): return f'Draw an array of {s.T} dots. Put {s.C} dots in each row. Find how many rows there are.' if draw else f'An array has {s.T} dots in all. This is 1 row. Find how many rows there are.'
    def fin(s, a=None): return f'There are {a or s.a}'
    def how(s): return [f'Look at 1 row: [[{s.C}]] dots', f'Count by {s.C}s: {"".join(str(x) + ", " for x in s.cnt()[:-1])}[[{s.T}]]', f'Count the rows: [[{s.R}]]']
    def did(s): return I.did(s)
    def say(s): return f'1 row has {s.C} dots. There are {s.T} in all. / I count by {s.C}s and stop at {s.T}.'
    def cv(s): return ([f'Take {s.T} counters.', f'Make rows of {s.C}.', 'Count the rows.'], [f'Draw 1 row of {s.C} dots.', f'Draw more rows. Stop at {s.T} dots.', 'Count the rows.'])
    def tools(s): return [dict(k='array', rows=s.R, cols=s.C), dict(k='equalgroups', groups=s.R, each=s.C, total=s.T), tab(s.R, s.C)]
    def plain(s): return svg(130, rows(1, s.C, 4, 122, c='#fff'))
    def nums(s, H): k = min(208 / s.C, (H - 8) / s.R, 34); x = 110 + s.C / 2 * k + 6; return ''.join(tx(round(min(x, 196), 1), round(4 + (H - 8) / 2 + (i - (s.R - 1) / 2) * k + 6, 1), v, 16, BL, 'start') for i, v in enumerate(s.cnt()))
    def key(s): return svg(130, s.pic(col=True) if s.C * min(208 / s.C, 122 / s.R, 34) > 170 else s.pic(col=True) + s.nums(130))
    def figs(s): return svg(150, rows(1, s.C, 4, 142, c='#fff')), svg(150, s.pic(120, True) + cap(f'{s.R} rows of {s.C} make {s.T}', 145, z=18, lit=True))
    def show(s): return f'{{r:{s.T} dots}}, {{o:{s.C} in each row}}'
    def cards(s): return [('Look at 1 row', f'1 row has {{o:{s.C} dots}}. There are {{r:{s.T}}} in all.', rows(1, s.C, 4, 132)), (f'Count by {s.C}s', f'Stop at {{r:{s.T}}}: {", ".join(map(str, s.cnt()))}.', s.pic(140, True)), ('Count the rows', f'There are {{y:{s.a}}}. {{g:✓}}', big2(f'{s.R} × {s.C} = {s.T}', f'{s.R} rows'))], f'{s.T} is all the dots. It is not the number of rows.', f'“I count by {s.C}s: {", ".join(map(str, s.cnt()))}. There are {s.R} rows.”'

# ------------------------------------------------------------------ the rule in an In and Out table
W_ = {'+': 'add', '−': 'subtract', '×': 'multiply by', '÷': 'divide by'}
def ap(o, n, x): return x + n if o == '+' else x - n if o == '−' else x * n if o == '×' else x // n
class Rule(I):
    noun = 'rule'; title = 'Find the rule'; big = False; drawit = ''; small = False
    def __init__(s, o, n, In): s.o, s.n, s.I = o, n, In; s.O = [ap(o, n, x) for x in In]; s.a = f'{W_[o]} {n}'; s.num = n; x, y = In[0], s.O[0]; s.eq = f'{x} {o} ? = {y}'; s.k = ('ru', o, n, *In)
    def ok(s): return len(set(s.I)) == len(s.I) and min(s.O) > 0 and (s.o != '÷' or all(x % s.n == 0 for x in s.I)) and max(s.O + s.I) < 101 and s.one() and min(s.I) > 1
    def one(s):
        """no other rule turns the first input into the first output with the same sign, and only this rule is right for every pair"""
        q = {(o, n) for o in '+−×÷' for n in range(1, 60) if all((x % n == 0 if o == '÷' else 1) and ap(o, n, x) == y for x, y in zip(s.I, s.O))}; return q == {(s.o, s.n)}
    def sq(s): return s.eq
    def given(s): return f'In: {", ".join(map(str, s.I))}. Out: {", ".join(map(str, s.O))}.'
    def dgiven(s): return f'Draw an In and Out table. {s.given()}'
    def ask(s, draw): return f'{s.dgiven()} Write the rule.' if draw else 'Write the rule.'
    def fin(s, a=None): return f'The rule is {a or s.a}'
    def claim(s, a): return f'the rule is {a}'
    def bigger(s): return s.O[0] > s.I[0]
    def how(s): return [f'Look at each pair: up or down? [[{"Up" if s.bigger() else "Down"}]]', f'Try a rule: {s.I[0]} {s.o} [[{s.n}]] = {s.O[0]}', f'Check every pair: {s.I[-1]} {s.o} {s.n} = [[{s.O[-1]}]]. The rule is [[{s.a}]]']
    def solve(s): return f'Solve it yourself: {s.I[1]} {s.o} [[{s.n}]] = {s.O[1]}'
    def say(s): return f'{s.I[0]} goes in. {s.O[0]} comes out. I try: {s.a}. / Then I check every pair.'
    def cv(s): return ([f'Take {s.I[0]} counters for the first input.', f'Make it {s.O[0]}. Did you add, take away, or make equal groups?', 'Try the same with the next input.'], ['Write the In and Out numbers in a table.', 'Write what changes each input.', 'Check that it is the same for every pair.'])
    def tools(s):
        x, y, n = s.I[0], s.O[0], s.n
        return [bars([x, '?'], y, n), dict(k='partwhole', whole=y, parts=[x, '?'], answer=n)] if s.o == '+' else [bars([y, '?'], x, n), dict(k='partwhole', whole=x, parts=[y, '?'], answer=n)] if s.o == '−' else [ex(f'{y} ÷ {x}'), share(y, x, n)] if s.o == '×' else [ex(f'{x} ÷ {y}'), share(x, y, n)]
    def ar(s, i, w, y): return ''
    def tb(s, H=130, I=None, O=None, lit=(), low=None): return table(I or s.I, O or s.O, (H - 72) / 2 if low is None else low, lit=lit)
    def full(s, draw): return f'{s.a[0].upper()}{s.a[1:]}.'
    def plain(s): return svg(120, s.tb(120))
    def key(s): return svg(120, s.tb(100, low=6) + cap(f'{s.a}', 108, z=20, lit=True))
    def figs(s): return svg(130, s.tb(130)), svg(130, s.tb(100, low=6) + cap(f'{s.I[0]} {s.o} {s.n} = {s.O[0]}', 116, z=20, lit=True))
    def show(s): return 'What changes In to {y:Out}?'
    def cards(s): up = s.bigger(); return [('Look at each pair', f'{{b:{s.I[0]}}} goes in. {{o:{s.O[0]}}} comes out. The number goes {{r:{"up" if up else "down"}}}.', s.tb(140)), ('Try a rule', f'{s.I[0]} {s.o} {{y:{s.n}}} = {s.O[0]}. So try {{y:{s.a}}}.', big2(f'{s.I[0]} {s.o} ? = {s.O[0]}', f'{s.o} {s.n}')), ('Check every pair', f'The rule works each time. {{g:✓}}', ''.join(tx(110, 40 + i * 34, f'{x} {s.o} {s.n} = {y} ✓', 22, GR) for i, (x, y) in enumerate(list(zip(s.I, s.O))[1:4])))], 'Do not check only 1 pair. The rule must work for <b>every</b> pair.', f'“{s.I[0]} goes in and {s.O[0]} comes out. The rule is {s.a}. I check every pair.”'
    def wrong(s):
        d = s.O[0] - s.I[0]
        if s.o in '×÷': return (f'add {d}', 'checked only the first pair') if d > 0 else (f'subtract {-d}', 'checked only the first pair')
        return (f'subtract {s.n}', 'mixed up In and Out') if s.o == '+' else (f'add {s.n}', 'mixed up In and Out')
    def mine(s): return f'{s.I[0]} {s.o} {s.n} = {s.O[0]}. {s.I[1]} {s.o} {s.n} = {s.O[1]}. {{y:{s.a}}}.'
    def fix(s): return 'Check every pair.'
    def fixpic(s): return ''.join(tx(110, 36 + i * 32, f'{x} {s.o} {s.n} = {y} ✓', 22, GR) for i, (x, y) in enumerate(zip(s.I, s.O)))
class Use(Rule):
    """the rule is given: find the last output"""
    title = 'Use the rule'; noun = 'missing number'
    def __init__(s, o, n, In): Rule.__init__(s, o, n, In); s.num = s.O[-1]; s.a = str(s.num); s.r = f'{W_[o]} {n}'; s.eq = f'{In[-1]} {o} {n}'; s.k = ('us', o, n, *In)
    def sq(s): return s.eq + ' = ?'
    def ask(s, draw): return f'The rule is {s.r}. Draw an In and Out table. In: {", ".join(map(str, s.I))}. Fill in every Out. Find the last Out.' if draw else f'The rule is {s.r}. Find the missing number.'
    def full(s, draw): return f'{s.a}. Out: {", ".join(map(str, s.O))}.' if draw else s.a
    def fin(s, a=None): return f'The missing number is {a or s.a}'
    def how(s): return [f'Read the rule: {s.r}. {s.I[0]} {s.o} {s.n} = [[{s.O[0]}]]', f'Use the rule: {s.eq} = [[{s.num}]]', f'Fill in the table: write [[{s.num}]]']
    def say(s): return f'The rule is {s.r}. The last number in is {s.I[-1]}. / I do {s.eq}.'
    def cv(s): return ([f'Take {s.I[-1]} counters.', f'Do the rule: {s.r}.', 'Count the counters now.'], ['Write the rule at the top.', f'Write {s.eq}.', 'Work it out. Write it in the Out row.'])
    def tools(s):
        x, n, y = s.I[-1], s.n, s.num; m = {'+': bars([x, n], a=y), '−': bars([n, '?'], x, y), '×': dict(k='barmodel', mode='equal', groups=n, each=x, total='?', answer=y), '÷': share(x, n, y)}[s.o]
        return [dict(k='ruletable', rule={'−': '-'}.get(s.o, s.o) + str(n), inputs=s.I, outputs=s.O[:-1] + ['?'], answer=y), m]
    def plain(s): return svg(120, s.tb(120, O=s.O[:-1] + [None]))
    def key(s): return svg(120, s.tb(120, lit={(1, len(s.O) - 1)}))
    def figs(s): return svg(130, s.tb(130, O=s.O[:-1] + [None])), svg(130, s.tb(100, low=6, lit={(1, len(s.O) - 1)}) + cap(f'{s.eq} = {s.num}', 116, z=20, lit=True))
    def show(s): return f'The rule is {{y:{s.r}}}.'
    def cards(s): return [('Read the rule', f'The rule is {{y:{s.r}}}. Do it to every number in.', s.tb(140, O=s.O[:-1] + [None])), ('Use the rule', f'The last number in is {{b:{s.I[-1]}}}.', big2(s.eq, f'= {s.num}')), ('Fill in the table', f'The missing number is {{y:{s.num}}}. {{g:✓}}', s.tb(140, lit={(1, len(s.O) - 1)}))], 'Use the In number. Do not count on from the last Out number.', f'“The rule is {s.r}. {s.I[-1]} goes in. {s.num} comes out.”'

# ------------------------------------------------------------------ which lesson has what
def arr(R, C, by='r', lev=1): return lambda r, i: Arr(r.randint(*R), r.choice(C), by, lev)
def short(r, i): C = r.randint(3, 6); return Short(r.randint(2, 4), C, r.randint(1, C - 1))
def two(r, i): return Two(r.randint(2, 5), r.choice((2, 3, 4, 5, 6, 10)))
def many(r, i): return Many(r.randint(2, 6), r.choice((2, 3, 4, 5, 10)))
def mix(R, C): return lambda r, i: Arr(r.randint(*R), r.choice(C), 'rc'[i % 2])
def rule(K, ops='+−×÷'):
    def f(r, i):
        o = ops[(i + (K is Use)) % len(ops)]; n = r.randint(2, 9) if o in '+−' else r.choice((2, 3, 4, 5, 10)); m = 4
        In = sorted(r.sample(range(2, 11) if o in '+×' else range(n + 1, n + 14), m)) if o != '÷' else [n * x for x in sorted(r.sample(range(2, 11), m))]
        return K(o, n, In)
    return f
LIST = {
    'k-make-arrays': [(arr((2, 4), (2, 3, 4, 5), 'r', 0), S), (arr((2, 4), (2, 3, 4, 5), 'c', 0), S), (short, S)],
    'g1-use-arrays': [(arr((2, 5), (2, 3, 4, 5, 6)), S), (arr((2, 5), (2, 3, 4, 5, 6), 'c'), S), (mix((2, 5), (2, 3, 4, 5, 6)), RT)],
    'g2-use-arrays': [(two, S), (many, S), (mix((3, 6), (2, 3, 4, 5, 10)), RT)],
    'g3-find-the-rule-in-an-input-output-table': [(rule(Rule), S), (rule(Use), S), (rule(Rule), RT)],
}
def lessons(): I_ = index(); return {s: lesson(s, L, I_[s]) for s, L in LIST.items()}
