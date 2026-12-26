"""Mastery Practice, Pre-K: add more, 2 groups, take away, how many did I add or take away, and the parts of the numbers to 10."""
from po_kit import *
AB = (LB, LO, HH)
seqt = lambda a, b: ', '.join(map(str, range(a, b + 1)))
def addt(a, b): return [dict(k='tenframe', count=a, count2=b), dict(k='partwhole', whole='?', parts=[a, b]), dict(k='cube', towers=[a, b])]
def addcv(a, b): return ([f'Put out {a} counters.', f'Put out {b} more.', 'Count all.'], [f'Draw {a} dots.', f'Draw {b} more dots.', 'Count all.'])
def losst(a, b): return [dict(k='tenframe', count=a, cross=b), dict(k='partwhole', whole=a, parts=[b, '?'])]
def losscv(a, b): return ([f'Put out {a} counters.', f'Take {b} away.', 'Count what is left.'], [f'Draw {a} dots.', f'Cross out {b}.', 'Count the others.'])
def partt(m, a): return [dict(k='partwhole', whole=m, parts=[a, '?']), dict(k='tenframe', count=a, count2=m - a)]
def partcv(m, a): return ([f'Take {m} counters.', f'Put {a} on one side.', 'Count the others.'], [f'Draw {m} dots.', f'Color {a} dots.', 'Count the others.'])
def big_(n, h=126): return svg(h, big(n, h, 56).split('>', 1)[1].rsplit('</svg>', 1)[0])

# ---------------------------------------------------------------- add
def plus1(x, y): return f'<path d="M{x - 9} {y}H{x + 9}M{x} {y - 9}V{y + 9}" stroke="#111" stroke-width="4.5" stroke-linecap="round"/>'
def more(k, a, b, col=False):
    """a things, then b more come (an arrow)"""
    s1, z = grid(a, 4, 8, 116, 108, 33, per=2 if a < 5 else 3); s2, z2 = grid(b, 158, 8, 58, 108, z, per=1 if b < 3 else 2); z2 = min(z, z2)
    return RB(2, 4, 120, 116, r=30, k=2) + put(k, s1, z, LB if col else '#fff', 1 if col else None) + put(k, s2, z2, LO if col else '#fff', a + 1 if col else None) + arr(152, 62, 128, 62, OR if col else '#111')
def come(k, a, b, nums=None, done=0):
    W = pls(k); n = a + b
    return num(f'{a} {W}. {b} more. How many now?', lambda c: more(k, a, b, c), n, nums or OPT(n), [f'Count: [[{seqt(1, a)}]]', f'Count on: [[{seqt(a + 1, n)}]]'], addt(a, b), (f'I count {a}. / Then I count on.', f'There are [{n}] {W} now.'), addcv(a, b), (f'{a} + {b} = ?', str(n), f'{n} {W} now.'), done)
def drawmore(k, a, b, done=0):
    W = pls(k); n = a + b; sp = rows([k] * n, 0, 118, y0=6, x0=6, W=208); body = lambda c: RB(2, 2, 216, 124, r=10) + put(k, sp[:n if c else a], 33, {i: LB if i < a else LO for i in range(n)} if c else '#fff', 1 if c else None)
    return todo(f'Draw {b} more {pls(k) if b > 1 else k}.', body, [f'There are [[{a}]] {W}.', f'Draw [[{b}]] more.', f'Now there are [[{n}]].'], f'{b} more. Now there are {n} {W}.', n, addt(a, b), (f'There are {a}. / I draw {b} more.', f'Now there are [{n}] {W}.'), addcv(a, b), sum_=(f'{a} + {b} = ?', str(n), f'{n} {W} now.'), done=done)
def chMore(k, a, b): W = pls(k); n = a + b; return chart('Add more', f'{{b:{a}}} {W}. {{o:{b}}} more.', [('Count', f'{{b:{seqt(1, a)}}}', svg(126, groups(k, [a], col=[LB], count=True))), ('Add more', f'{{o:{b} more}} come.', svg(126, more(k, a, b, True))), ('Count all', f'Now there are {{y:{n}}}.', svg(126, choose(OPT(n), n, 62)))], 'Do not stop. Count the new ones <b>too</b>.', f'“{a} and {b} more is {n}.”')
def chDraw(k, a, b): n = a + b; f = lambda m, c=None: svg(126, RB(2, 2, 216, 122, r=10) + put(k, rows([k] * n, 0, 116, y0=6, x0=6, W=208)[:m], 33, {i: LB if i < a else LO for i in range(n)}, c)); return chart('Draw more', f'Draw {{o:{b}}} more.', [('Look', f'There are {{b:{a}}}.', f(a)), ('Draw', f'Draw {{o:{b}}} more.', f(n)), ('Count all', f'Now there are {{y:{n}}}.', f(n, 1))], f'Draw only {b} more.', f'“Now there are {n}.”')
def both(k, a, b, nums=None, done=0, q=None, where=None):
    W = pls(k if isinstance(k, str) else 'toy'); n = a + b
    return num(q or f'How many {W} in all?', lambda c: groups(k, [a, b], col=AB if c else None, count=c), n, nums or OPT(n), [f'Count: [[{seqt(1, a)}]]', f'Count on: [[{seqt(a + 1, n)}]]'], addt(a, b), (f'I count 1 group. / I do not stop. I count on.', f'There are [{n}] {W} in all.'), addcv(a, b), (f'{a} + {b} = ?', str(n), f'{n} {W} in all.'), done)
def chBoth(k, a, b, t='Count 2 groups'): n = a + b; W = pls(k); return chart(t, f'How many {W} in all?', [('Count here', f'{{b:{a}}} {W if a > 1 else k}.', svg(126, groups(k, [a, b], col=(LB, '#fff')))), ('Count there', f'{{o:{b}}} {W if b > 1 else k}.', svg(126, groups(k, [a, b], col=AB))), ('Count all', f'{{y:{n}}} in all.', svg(126, groups(k, [a, b], col=AB, count=True)))], 'Do not start again at 1.', f'“{a} and {b} make {n}.”')
def draw2(a, b, done=0):
    n = a + b; body = lambda c: groups('dot', [a, b] if c else [None, None], col=AB, count=c, empty=(0, 1), z=30, top=(a, b))
    return todo(f'Draw {pl(a, "dot")} and {pl(b, "dot")}.', body, [f'Draw [[{a}]] here.', f'Draw [[{b}]] there.', f'Count all: [[{n}]]'], f'{pl(a, "dot")} and {pl(b, "dot")}. {n} in all.', n, addt(a, b), (f'I draw {pl(a, "dot")}. / Then I draw {pl(b, "dot")}.', f'There are [{n}] dots in all.'), addcv(a, b), sum_=(f'{a} + {b} = ?', str(n), f'{n} dots in all.'), done=done)
def domn(a, b, nums=None, done=0):
    n = a + b; body = lambda c: f'<g transform="translate(110 62) rotate(-90) translate(-110 -62)">{dom(110, 62, a, b, 84, 160, AB if c else None)}</g>'
    return num('Count all the dots.', body, n, nums or OPT(n), [f'Count: [[{seqt(1, a)}]]', f'Count on: [[{seqt(a + 1, n)}]]'], addt(a, b), ('I count 1 side. / Then I count on.', f'There are [{n}] dots in all.'), addcv(a, b), (f'{a} + {b} = ?', str(n), f'{n} dots in all.'), done)
def chDom(a, b): n = a + b; f = lambda c: svg(126, f'<g transform="translate(110 62) rotate(-90) translate(-110 -62)">{dom(110, 62, a, b, 84, 160, c)}</g>'); return chart('Dots on 2 sides', 'How many dots in all?', [('1 side', f'{{b:{a}}} dots.', f((B5, '#fff'))), ('The other side', f'{{o:{b}}} dots.', f((B5, O5))), ('Count all', f'{{y:{n}}} in all.', svg(126, choose(OPT(n), n, 62)))], 'Count the dots on <b>both</b> sides.', f'“{a} and {b} make {n}.”')

# ---------------------------------------------------------------- take away
def xs(sp, idx, z=15): return ''.join(f'<path d="M{sp[i][0] - z:g} {sp[i][1] - z:g}L{sp[i][0] + z:g} {sp[i][1] + z:g}M{sp[i][0] + z:g} {sp[i][1] - z:g}L{sp[i][0] - z:g} {sp[i][1] + z:g}" stroke="{RE}" stroke-width="3.4" stroke-linecap="round"/>' for i in idx)
def cross(k, a, b, nums=None, done=0):
    W = pls(k); n = a - b; sp = rowc(a); body = lambda c: put(k, sp, 34, {i: LB for i in range(n)} if c else '#fff') + (xs(sp, range(n, a)) + ''.join(nb(sp[i][0] + 11, sp[i][1] + 10, i + 1) for i in range(n)) if c else '')
    return num(f'Cross out {b}. How many are left?', body, n, nums or OPT(n), [f'Cross out [[{b}]].', f'Count the others: [[{seqt(1, n)}]]'], losst(a, b), (f'I cross out {b}. / I count the others.', f'[{n}] {W} are left.'), losscv(a, b), (f'{a} − {b} = ?', str(n), f'{n} {W} are left.'), done)
def left(k, a, b, done=0):
    """draw what is left"""
    W = pls(k); n = a - b; s1, z = grid(a, 4, 4, 100, 118, 30, per=2 if a < 7 else 3); body = lambda c: RB(2, 2, 104, 122, r=10) + RB(114, 2, 104, 122, r=10) + put(k, s1, z, {i: LB for i in range(n)} if c else '#fff') + (xs(s1, range(n, a), 12) + put(k, [(x + 112, y) for x, y in s1[:n]], z, LB, 1) if c else '')
    return todo(f'{a} {W}. Take away {b}. Draw what is left.', body, [f'Cross out [[{b}]].', f'Draw the others: [[{n}]]'], f'{n} {W if n > 1 else k}', n, losst(a, b), (f'I cross out {b}. / I draw the others.', f'I draw [{n}] {W if n > 1 else k}.'), losscv(a, b), sum_=(f'{a} − {b} = ?', str(n), f'{n} left.'), done=done)
def chCross(k, a, b):
    n = a - b; W = pls(k); sp = rowc(a); f = lambda x, c: svg(126, put(k, sp, 34, {i: LB for i in range(n)} if c else '#fff') + (xs(sp, range(n, a)) if x else '') + (''.join(nb(sp[i][0] + 11, sp[i][1] + 10, i + 1) for i in range(n)) if c else ''))
    return chart('Cross out', f'{{b:{a}}} {W}. Take away {{r:{b}}}.', [('Look', f'There are {{b:{a}}}.', f(0, 0)), ('Cross out', f'Take away {{r:{b}}}.', f(1, 0)), ('Count', f'{{y:{n}}} are left.', f(1, 1))], 'Do not count the ones with a red X.', f'“{a} take away {b} is {n}.”')
def away(k, a, b, col=False):
    n = a - b; s1, z = grid(n, 4, 8, 116, 108, 33, per=2 if n < 5 else 3); s2, z2 = grid(b, 158, 8, 58, 108, z, per=1 if b < 3 else 2); z2 = min(z, z2)
    return RB(2, 4, 120, 116, r=30, k=2) + put(k, s1, z, LB if col else '#fff', 1 if col else None) + put(k, s2, z2, OO if col else '#fff') + arr(126, 62, 152, 62, RE if col else '#111')
def go(k, a, b, w, nums=None, done=0):
    W = pls(k); n = a - b; w1 = w if b > 1 else {'swim': 'swims', 'fly': 'flies', 'drive': 'drives', 'roll': 'rolls'}[w]
    return num(f'{b} {w1} away. How many are left?', lambda c: away(k, a, b, c), n, nums or OPT(n), [f'[[{b}]] {w1} away.', f'Count the others: [[{seqt(1, n)}]]'], losst(a, b), (f'{b} {w1} away. / I count the ones that stay.', f'[{n}] {W} are left.'), losscv(a, b), (f'{a} − {b} = ?', str(n), f'{n} {W} are left.'), done)
def chGo(k, a, b, w): n = a - b; W = pls(k); return chart('Some go away', f'{{b:{a}}} {W}. {{r:{b}}} {w} away.', [('Look', f'There were {{b:{a}}}.', svg(126, groups(k, [a], col=[LB]))), ('They go', f'{{r:{b}}} {w} away.', svg(126, away(k, a, b, True))), ('Count', f'{{y:{n}}} are left.', svg(126, choose(OPT(n), n, 62)))], 'Count only the ones that <b>stay</b>.', f'“{n} are left.”')

# ---------------------------------------------------------------- how many did I add, how many did I take away: first and now
def fn(k, a, b, c=False, fill='#fff', hide=False):
    """first a, now b; the same places in both boxes"""
    m = max(a, b); sp, z = grid(m, 4, 26, 100, 96, 28, per=2 if m < 7 else 3); o = tx(54, 16, 'First', 16) + tx(166, 16, 'Now', 16) + RB(2, 22, 104, 102, r=10) + RB(114, 22, 104, 102, r=10) + put(k, sp[:a], z, {i: LB for i in range(min(a, b))} if c else '#fff'); s2 = [(x + 112, y) for x, y in sp]
    o += put(k, s2[:b] if not hide else s2[:a] if a < b else [], z, {i: LB if i < a else LO for i in range(b)} if c else '#fff')
    if c and b > a: o += ''.join(nb(s2[i][0] + 9, s2[i][1] + 8, i - a + 1, OR) for i in range(a, b))
    if c and a > b: o += xs(sp, range(b, a), 11) + ''.join(nb(sp[i][0] + 9, sp[i][1] + 8, i - b + 1) for i in range(b, a))
    return o
def added(k, a, b, nums=None, done=0):
    d = b - a; return num('Circle how many I added.', lambda c: fn(k, a, b, c), d, nums or OPT(d), [f'First [[{a}]]. Now [[{b}]].', f'Count the new ones: [[{seqt(1, d)}]]'], partt(b, a), (f'First there were {a}. / I count the new ones.', f'I added [{d}].'), ([f'Put out {a} counters.', f'Add more. Stop at {b}.', 'Count the new ones.'], [f'Draw {a} dots.', f'Draw more. Stop at {b}.', 'Count the new dots.']), (f'{a} + ___ = {b}', str(d), f'I added {d}.'), done)
def make(k, a, b, done=0):
    d = b - a; W = pls(k); sp = rows([k] * b, 0, 118, y0=6, x0=6, W=208); body = lambda c: RB(2, 2, 216, 124, r=10) + put(k, sp[:b if c else a], 33, {i: LB if i < a else LO for i in range(b)} if c else '#fff') + (''.join(nb(sp[i][0] + 11, sp[i][1] + 10, i + 1) for i in range(b)) if c else '')
    return todo(f'Draw more {W}. Make {b}.', body, [f'There are [[{a}]].', f'Count on: [[{seqt(a + 1, b)}]]', f'I add [[{d}]].'], f'{d} more. Now there are {b}.', d, partt(b, a), (f'There are {a}. / I draw and count on to {b}.', f'I add [{d}].'), ([f'Put out {a} counters.', f'Add more. Stop at {b}.', 'Count the new ones.'], [f'Draw {a} dots.', f'Draw more. Stop at {b}.', 'Count the new dots.']), sum_=(f'{a} + ___ = {b}', str(d), f'I add {d}.'), done=done)
def chAdded(k, a, b): d = b - a; return chart('How many did I add?', f'First {{b:{a}}}. Now {{y:{b}}}.', [('First', f'There were {{b:{a}}}.', svg(126, fn(k, a, b))), ('Now', f'The {{o:new}} ones are {{o:orange}}.', svg(126, fn(k, a, b, 1))), ('Count the new', f'I added {{y:{d}}}.', svg(126, choose(OPT(d), d, 62)))], 'Count only the <b>new</b> ones.', f'“I added {d}.”')
def chMake(k, a, b): d = b - a; sp = rows([k] * b, 0, 116, y0=6, x0=6, W=208); f = lambda m, n: svg(126, RB(2, 2, 216, 122, r=10) + put(k, sp[:m], 33, {i: LB if i < a else LO for i in range(b)}) + (''.join(nb(sp[i][0] + 11, sp[i][1] + 10, i + 1) for i in range(m)) if n else '')); return chart(f'Make {b}', f'There are {{b:{a}}}. Make {{y:{b}}}.', [('Count', f'There are {{b:{a}}}.', f(a, 1)), ('Draw more', f'Say {{o:{seqt(a + 1, b)}}}.', f(b, 1)), ('How many new?', f'I added {{y:{d}}}.', svg(126, choose(OPT(d), d, 62)))], f'<b>Stop</b> at {b}.', f'“I added {d}. Now there are {b}.”')
def took(k, a, b, nums=None, done=0):
    d = a - b; return num('Circle how many I took away.', lambda c: fn(k, a, b, c), d, nums or OPT(d), [f'First [[{a}]]. Now [[{b}]].', f'Count the X: [[{seqt(1, d)}]]'], partt(a, b), (f'First there were {a}. / Now there are {b}.', f'I took away [{d}].'), ([f'Put out {a} counters.', f'Take away some. Leave {b}.', 'Count the ones you took.'], [f'Draw {a} dots.', f'Cross out dots. Leave {b}.', 'Count the crosses.']), (f'{a} − ___ = {b}', str(d), f'I took away {d}.'), done)
def leave(k, a, b, done=0):
    d = a - b; W = pls(k); sp = rows([k] * a, 0, 118, y0=6, x0=6, W=208); body = lambda c: RB(2, 2, 216, 124, r=10) + put(k, sp, 33, {i: LB for i in range(b)} if c else '#fff') + (xs(sp, range(b, a)) + ''.join(nb(sp[i][0] + 11, sp[i][1] + 10, i + 1) for i in range(b)) if c else '')
    return todo(f'Cross out some {W}. Leave {b}.', body, [f'Keep [[{b}]].', f'Cross out the others: [[{d}]]'], f'{d} crossed out. {b} are left.', d, partt(a, b), (f'I keep {b}. / I cross out the others.', f'I take away [{d}].'), ([f'Put out {a} counters.', f'Take away some. Leave {b}.', 'Count the ones you took.'], [f'Draw {a} dots.', f'Cross out dots. Leave {b}.', 'Count the crosses.']), sum_=(f'{a} − ___ = {b}', str(d), f'I take away {d}.'), done=done)
def chTook(k, a, b): d = a - b; return chart('How many are gone?', f'First {{b:{a}}}. Now {{y:{b}}}.', [('First', f'There were {{b:{a}}}.', svg(126, fn(k, a, b))), ('Now', 'The {r:red X} is gone.', svg(126, fn(k, a, b, 1))), ('Count the X', f'I took away {{y:{d}}}.', svg(126, choose(OPT(d), d, 62)))], 'Do not count the ones that are <b>still here</b>.', f'“I took away {d}.”')
def chLeave(k, a, b): d = a - b; sp = rows([k] * a, 0, 116, y0=6, x0=6, W=208); f = lambda n, x: svg(126, RB(2, 2, 216, 122, r=10) + put(k, sp, 33, {i: LB for i in range(b)} if n else '#fff') + (''.join(nb(sp[i][0] + 11, sp[i][1] + 10, i + 1) for i in range(b)) if n else '') + (xs(sp, range(b, a)) if x else '')); return chart(f'Leave {b}', f'There are {a}. Leave {{b:{b}}}.', [('Keep', f'Count {{b:{b}}}. Keep them.', f(1, 0)), ('Cross out', 'Put a {r:red X} on the others.', f(1, 1)), ('Count the X', f'I took away {{y:{d}}}.', svg(126, choose(OPT(d), d, 62)))], 'Keep first. Then cross out.', f'“I took away {d}. {b} are left.”')

# ---------------------------------------------------------------- 2 parts of a number
def ten(n, c=None, n2=0, y0=20, s=42):
    """a ten frame: n dots (black, or colored), then n2 more"""
    return fr10(n + n2, 5, y0, s, (LB if n2 == 0 else LO) if c else '#333', bool(c), n if n2 else 0, LB if c else None)
def ten2(n, m, c=False): return fr10(n + m, 5, 20, 42, '#fff' if not c else LO, bool(c), n, '#333' if not c else LB)
def missing10(n, nums=None, done=0):
    d = 10 - n; return num('How many more make 10?', lambda c: ten(n, c, d if c else 0), d, nums or OPT(d, 1, 9), [f'There are [[{n}]] dots.', f'Count the empty: [[{seqt(1, d)}]]'], partt(10, n), (f'There are {n} dots. / I count the empty boxes.', f'{n} and [{d}] make 10.'), partcv(10, n), (f'{n} + ___ = 10', str(d), f'{d} more make 10.'), done)
def fill10(n, done=0):
    d = 10 - n; return todo('Draw dots. Make 10.', lambda c: ten(n, c, d if c else 0), [f'There are [[{n}]] dots.', f'Fill the empty boxes: [[{d}]] dots'], f'{d} more dots. {n} and {d} make 10.', d, partt(10, n), (f'There are {n} dots. / I fill the empty boxes.', f'{n} and [{d}] make 10.'), partcv(10, n), H=112, sum_=(f'{n} + ___ = 10', str(d), f'{d} more make 10.'), done=done)
def chFill(n): d = 10 - n; return chart('Make 10', f'There are {{b:{n}}}. Make {{y:10}}.', [('Count', f'There are {{b:{n}}}.', svg(126, ten(n, 1))), ('Look', f'{{o:{d}}} boxes are empty.', svg(126, ''.join(hl(6 + i % 5 * 42, 21 + i // 5 * 42, 40, 40) for i in range(n, 10)) + ten(n, 1).replace('fill="#fff"', 'fill="none"'))), ('Fill them', f'{{b:{n}}} and {{o:{d}}} make {{y:10}}.', svg(126, ten(n, 1, d)))], 'Put <b>1</b> dot in each box.', f'“{n} and {d} make 10.”')
def shape_in(k, n, sp, z, cols): return put(k, sp, z, cols)
def color2(k, a, b, frame=False, done=0):
    """color a red, the others blue"""
    n = a + b; W = pls(k); R_, B_ = '#F0807A', '#8DBBF0'; sp = rowc(n, 112, 8); body = (lambda c: put(k, sp, 36, {i: R_ if i < a else B_ for i in range(n)} if c else '#fff')) if not frame else (lambda c: fr10(n, 5, 20, 42, '#fff' if not c else B_, False, a, R_ if c else '#fff'))
    return begun(todo(f'Color {a} red. Color the others blue.', body, [f'Color [[{a}]] red.', f'The others are blue: [[{b}]]'], f'{a} red and {b} blue. {a} and {b} make {n}.', b, partt(n, a), (f'I color {a} red. / I color the others blue.', f'{a} red and [{b}] blue make {n}.'), partcv(n, a), H=126, sum_=(f'{a} + ___ = {n}', str(b), f'{b} are blue.'), done=done), svg(126, put(k, sp, 36, {i: R_ for i in range(a)}) if not frame else fr10(n, 5, 20, 42, '#fff', False, a, R_)), done)
def white(a, b, k=None, nums=None, done=0):
    """2 parts in 1 picture: black and white. How many are white?"""
    n = a + b; sp = rowc(n, 112) if k else 0; body = (lambda c: ten2(a, b, c)) if not k else (lambda c: put(k, sp, 36, {i: ('#333' if not c else LB) if i < a else ('#fff' if not c else LO) for i in range(n)}) + (''.join(nb(sp[i][0] + 11, sp[i][1] + 10, i - a + 1) for i in range(a, n)) if c else ''))
    return num('How many are white?', body, b, nums or OPT(b), [f'There are [[{n}]]. [[{a}]] are black.', f'Count the white: [[{seqt(1, b)}]]'], partt(n, a), (f'{a} are black. / I count the white ones.', f'{a} black and [{b}] white make {n}.'), partcv(n, a), (f'{a} + ___ = {n}', str(b), f'{b} are white.'), done)
def chColor(k, a, b, frame=False):
    n = a + b; R_, B_ = '#F0807A', '#8DBBF0'; sp = rowc(n, 112, 8); f = (lambda i_, j_: svg(126, put(k, sp, 36, {i: (R_ if i_ else '#fff') if i < a else (B_ if j_ else '#fff') for i in range(n)}))) if not frame else (lambda i_, j_: svg(126, fr10(n, 5, 20, 42, B_ if j_ else '#fff', False, a, R_ if i_ else '#fff')))
    return chart(f'2 parts of {n}', f'{{r:{a} red}} and {{b:{b} blue}}.', [('Color 1 part', f'{{r:{a}}} {"is" if a == 1 else "are"} red.', f(1, 0)), ('Color the others', f'{{b:{b}}} {"is" if b == 1 else "are"} blue.', f(1, 1)), ('Put together', f'{{r:{a}}} and {{b:{b}}} make {{y:{n}}}.', big_(n))], 'Color each one <b>1 time</b>.', f'“{a} and {b} make {n}.”')
def other(k, m, a, w=('in', 'out'), q=None, nums=None, done=0):
    """m in all, a here; the other part is hidden"""
    b = m - a; W = pls(k); return num(q or f'{m} {W} in all. How many are {w[1]}?', lambda c: groups(k, [a, b if c else None], col=AB if c else None, top=w, count=c), b, nums or OPT(b, 1, max(3, m)), [f'There are [[{a}]] {w[0]}.', f'Count on to {m}: [[{seqt(a + 1, m)}]]'], partt(m, a), (f'I see {a}. / I count on to {m}.', f'There are [{b}] {w[1]}.'), partcv(m, a), (f'{a} + ___ = {m}', str(b), f'{b} {w[1]}.'), done)
def dother(k, m, a, w=('in', 'out'), done=0):
    b = m - a; W = pls(k); return todo(f'{m} {W} in all. Draw the others.', lambda c: groups(k, [a, b if c else None], col=AB if c else None, top=w, count=c, empty=(1,)), [f'There are [[{a}]] {w[0]}.', f'Count on to {m}: [[{seqt(a + 1, m)}]]', f'Draw [[{b}]].'], f'{b} {W if b > 1 else k}. {a} and {b} make {m}.', b, partt(m, a), (f'I see {a}. / I draw and count on to {m}.', f'{a} and [{b}] make {m}.'), partcv(m, a), sum_=(f'{a} + ___ = {m}', str(b), f'I draw {b}.'), done=done)
def chOther(k, m, a, w): b = m - a; W = pls(k); return chart('Find the other part', f'{{y:{m}}} {W} in all.', [('Count this part', f'{{b:{a}}} {w[0]}.', svg(126, groups(k, [a, None], col=AB, top=w))), (f'Count on to {m}', f'Say {{o:{seqt(a + 1, m)}}}.', svg(126, groups(k, [a, b], col=AB, top=w, count=True))), ('How many?', f'{{o:{b}}} {w[1]}.', svg(126, choose(OPT(b, 1, max(3, m)), b, 62)))], f'<b>Stop</b> at {m}.', f'“{a} and {b} make {m}.”')
def part(k, a, b, i, w, nums=None, done=0):
    """count 1 part"""
    n = (a, b)[i]; m = (a, b)[1 - i]; W = pls(k); return num(f'How many {W} are {w[i]}?', lambda c: groups(k, [a, b], col=[HH if j == i else '#fff' for j in (0, 1)] if c else None, top=w, count=c and i == 0), n, nums or OPT(n, 1, 5), [f'Look {w[i]}.', f'Count: [[{seqt(1, n)}]]'], [dict(k='counters', n=n), dict(k='tenframe', count=n)] , (f'I look only {w[i]}.', f'There are [{n}] {W} {w[i]}.' if n > 1 else f'There is [{n}] {k} {w[i]}.'), partcv(a + b, m), done=done)
def chPart(k, a, b, w, i=1):
    """i = the part they ask for; the other part comes first"""
    W = pls(k); n = (a, b)[i]; o = 1 - i; f = lambda q: svg(126, groups(k, [a, b], col=[(LB, LO)[j] if j == q else '#fff' for j in (0, 1)], top=w)); return chart('Look at 1 part', f'How many {W} are {w[i]}?', [(cap(w[o]), f'{{{"bo"[o]}:{(a, b)[o]}}} {w[o]}. Do not count.', f(o)), (cap(w[i]), f'{{{"bo"[i]}:{seqt(1, n)}}}', f(i)), ('Circle', f'{{y:{n}}} {w[i]}.', svg(126, choose([n - 1, n, n + 1], n, 62)))], f'Look only <b>{w[i]}</b>.', f'“{a} {w[0]}. {b} {w[1]}. {a + b} in all.”')
def makes(m, C, hit, done=0, color=False):
    """which card makes m?"""
    L = [(lambda x, y, f, p=p: dom(x, y, *p, 58, 112).replace('fill="#fff"', f'fill="{f}"', 1) if False else (RB(x - 33, y - 60, 66, 120, 'none', f, 12, 0) if f != '#fff' else '') + dom(x, y, *p, 56, 110), f'word {p[0]} and {p[1]}', f'{p[0]} and {p[1]}') for p in C]; a, b = C[hit]; assert [sum(p) == m for p in C].count(True) == 1 and a + b == m
    return pick(f'{"Color" if color else "Circle"} the card that makes {m}.', L, hit, ['Count the dots on each card.', f'{"Color" if color else "Circle"} [[{a}]] and [[{b}]].'], f'Does it make [{m}]?'.replace('[', '').replace(']', ''), [f'makes {m}', 'not'], f'The card with [{a} and {b}] makes {m}.', f'{a} and {b} make {m}.', ('I count all the dots on each card.', f'[{a} and {b}] make {m}.'), ([f'Make each card with counters.', 'Count all.', f'Find {m}.'], ['Touch the dots on 1 card.', 'Count all.', f'Find {m}.']), H=130, color=color, tools=[dict(k='partwhole', whole=m, parts=[a, '?'])] if False else None, done=done)
def chMakes(m, C, hit): a, b = C[hit]; f = lambda S: svg(130, ''.join((RB(110 + (i - 1) * 72 - 34, 3, 68, 124, GR, YE, 14, 3) if S == 'r' and i == hit else '') + dom(110 + (i - 1) * 72, 65, *p, 56, 110, (B5, O5) if i == hit and S else None) for i, p in enumerate(C))); return chart(f'Make {m}', f'Which card makes {{y:{m}}}?', [('Look', f'Count the dots on each card.', f(0)), ('2 parts', f'{{b:{a}}} and {{o:{b}}} make {m}.', f(1)), ('Circle', f'This card makes {{y:{m}}}.', f('r'))], 'Count the dots on <b>both</b> parts.', f'“{a} and {b} make {m}.”')
def plates(P, cols=None, hit=(), H=128):
    n = len(P); w = 216 / n; o = ''
    for i, m in enumerate(P):
        x = 2 + w * (i + .5); r = min(w / 2 - 3, 50)
        if i in hit: o += RB(x - w / 2 + 1, 62 - r - 8, w - 2, 2 * r + 16, GR, YE, 14, 3)
        o += f'<circle cx="{x:.1f}" cy="62" r="{r:.1f}" fill="{(cols or {}).get(i, "#fff")}" stroke="#222" stroke-width="2"/>'
        if m: sp, z = grid(m, x - r * .72, 62 - r * .72, r * 1.44, r * 1.44, 24, 1 if m == 1 else 2); o += put('dot', sp, min(z, 22), '#333')
    return o
def pairs2(m, P, done=0, color=False):
    """4 plates; 2 of them make m"""
    H_ = [(i, j) for i in range(4) for j in range(i + 1, 4) if P[i] + P[j] == m]; assert len(H_) == 1, (m, P); i, j = H_[0]; a, b = P[i], P[j]
    s = lambda c: svg(126, plates(P, {i: LB, j: LO} if c else None, (i, j) if c and not color else ()))
    t = [asktool(f'Which 2 make {m}?', [f'{p} dots' for p in P], [i, j], ['yes', 'no'], f'The plates with [{a} and {b}] make {m}.', f'{a} and {b} make {m}.', f'<b>{a}</b> and <b>{b}</b> make {m}.', ('2 parts:', f'{a} and {b}'), names=[str(p) for p in P]), boxtool([(f'{p} dots', 0 if q in (i, j) else 1, f'This plate has {p}', str(p)) for q, p in enumerate(P)], [f'makes {m}', 'not'], f'Find 2 plates that make [{m}].', f'[{a} and {b}] make {m}.', 'We count the dots on 2 plates.', f'{a} and {b} make {m}.', ('2 parts:', f'{a} and {b}'))]
    return mk(f'{"Color" if color else "Circle"} 2 plates that make {m}.', ['Count the dots on each plate.', f'{"Color" if color else "Circle"} [[{a}]] and [[{b}]].'], f'{a} and {b}', t, ('I count the dots on each plate. / I put 2 plates together.', f'[{a} and {b}] make {m}.'), ([f'Take {m} counters.', 'Make 2 groups.', 'Find the 2 plates.'], ['Count each plate.', 'Try 2 plates.', f'Count all. Is it {m}?']), (s(0), s(1)), s(0), s(1), f'{a} and {b}', done=done)
def chPairs(m, P): i, j = [(i, j) for i in range(4) for j in range(i + 1, 4) if P[i] + P[j] == m][0]; a, b = P[i], P[j]; return chart(f'2 plates make {m}', f'Which 2 plates make {{y:{m}}}?', [('Take 1 plate', f'It has {{b:{a}}}.', svg(126, plates(P, {i: LB}))), ('Find its friend', f'Count on to {m}: {{o:{seqt(a + 1, m)}}}.', svg(126, plates(P, {i: LB, j: LO}))), ('Circle both', f'{{b:{a}}} and {{o:{b}}} make {{y:{m}}}.', svg(126, plates(P, {i: LB, j: LO}, (i, j))))], 'Circle <b>2</b> plates, not 1.', f'“{a} and {b} make {m}.”')
def three(k, P, hide=False, done=0, nums=None):
    """10 in 3 parts"""
    a, b, c_ = P; W = pls(k); t = [dict(k='partwhole', whole=10, parts=[a, b, '?']), dict(k='tenframe', count=a + b, count2=c_)]; cv = (['Take 10 counters.', f'Put {a} here and {b} there.', 'Count the others.'], ['Draw 10 dots.', f'Circle {a}. Circle {b}.', 'Count the others.']); s = (f'{a + b} + ___ = 10', str(c_), f'{c_} in the last group.')
    if hide: return num(f'10 {W} in all. How many are hidden?', lambda c: groups(k, [a, b, c_ if c else None], col=AB if c else None, count=c, rx=28), c_, nums or OPT(c_), [f'I see [[{a}]] and [[{b}]].', f'Count on to 10: [[{seqt(a + b + 1, 10)}]]'], t, (f'I count {a} and {b}. / I count on to 10.', f'[{c_}] are hidden.'), cv, s, done)
    return todo('Draw dots here. Make 10.', lambda c: groups(k, [a, b, c_ if c else None], col=AB if c else None, count=c, rx=28, empty=(2,)), [f'I see [[{a}]] and [[{b}]].', f'Count on to 10: [[{seqt(a + b + 1, 10)}]]', f'Draw [[{c_}]].'], f'{c_} dots. {a} and {b} and {c_} make 10.', c_, t, (f'I count {a} and {b}. / I draw and count on to 10.', f'I draw [{c_}] dots.'), cv, sum_=s, done=done)
def chThree(k, P): a, b, c = P; return chart('3 parts make 10', f'{{b:{a}}}, {{o:{b}}} and {{y:?}} make 10.', [('Count 2 parts', f'{{b:{a}}} and {{o:{b}}}.', svg(126, groups(k, [a, b, None], col=AB, count=True, rx=28))), ('Count on to 10', f'Say {{g:{seqt(a + b + 1, 10)}}}.', svg(126, groups(k, P, col=AB, count=True, rx=28))), ('How many?', f'The last part is {{y:{c}}}.', svg(126, choose(OPT(c), c, 62)))], '<b>Stop</b> at 10.', f'“{a} and {b} and {c} make 10.”')
def frame3(P, i, nums=None, done=0):
    """a full ten frame in 3 looks: how many of 1 kind?"""
    F = ('#333', '#fff', '#B9B9B9'); N = ('black', 'white', 'gray'); n = P[i]; st = sum(P[:i])
    def body(c):
        o = ''; L = [j for j, m in enumerate(P) for _ in range(m)]
        for q in range(10):
            X, Y = 5 + (q % 5 + .5) * 42, 20 + (q // 5 + .5) * 42; o += f'<rect x="{X - 21:g}" y="{Y - 21:g}" width="42" height="42" fill="#fff" stroke="#111" stroke-width="1.8"/><circle cx="{X:g}" cy="{Y:g}" r="14.5" fill="{AB[L[q]] if c else F[L[q]]}" stroke="#111" stroke-width="1.6"/>' + (tx(X, Y + 6, q - st + 1, 17) if c and L[q] == i else '')
        return o
    o_ = [m for j, m in enumerate(P) if j != i]
    return num(f'How many are {N[i]}?', body, n, nums or OPT(n), ['There are [[10]] dots.', f'Count the {N[i]}: [[{seqt(1, n)}]]'], [dict(k='counters', n=n), dict(k='partwhole', whole=10, parts=o_ + ['?'])], (f'I look only at the {N[i]} dots.', f'There are [{n}] {N[i]} dots.'), (['Take 10 counters in 3 colors.', 'Sort them.', 'Count 1 color.'], ['Draw 10 dots.', 'Use 3 colors.', 'Count 1 color.']), (f'{sum(o_)} + ___ = 10', str(n), f'{n} are {N[i]}.'), done)
def color3(P, done=0):
    C = ('#F0807A', '#8DBBF0', '#FFE27A'); a, b, c_ = P; col = {q: C[j] for q, j in enumerate([j for j, m in enumerate(P) for _ in range(m)])}; sp = rows(['dot'] * 10, 0, 108, y0=8, x0=6, W=208); body = lambda c: put('circle', sp, 42, col if c else '#fff')
    return begun(todo(f'Color {a} red, {b} blue. Color the others yellow.', body, [f'Color [[{a}]] red.', f'Color [[{b}]] blue.', f'Color the others yellow: [[{c_}]]'], f'{a} red, {b} blue and {c_} yellow. They make 10.', c_, [dict(k='partwhole', whole=10, parts=[a, b, '?']), dict(k='tenframe', count=a + b, count2=c_)], (f'I color {a} red and {b} blue. / The others are yellow.', f'[{c_}] are yellow.'), (['Take 10 counters in 3 colors.', 'Sort them.', 'Count each color.'], ['Draw 10 dots.', 'Use 3 colors.', 'Count each color.']), H=124, sum_=(f'{a + b} + ___ = 10', str(c_), f'{c_} are yellow.'), done=done), svg(124, put('circle', sp, 42, {q: v for q, v in col.items() if q < a + b})), done)
def chCol3(P): C = ('#F0807A', '#8DBBF0', '#FFE27A'); a, b, c = P; L = [j for j, m in enumerate(P) for _ in range(m)]; sp = rows(['dot'] * 10, 0, 108, y0=8, x0=6, W=208); f = lambda m: svg(126, put('circle', sp, 42, {q: C[j] for q, j in enumerate(L) if j < m})); return chart('3 colors make 10', f'{{r:{a} red}}, {{b:{b} blue}}, {{y:{c} yellow}}.', [('Color 2 parts', f'{{r:{a}}} red and {{b:{b}}} blue.', f(2)), ('Color the others', f'{{y:{c}}} are yellow.', f(3)), ('Put together', f'{a} and {b} and {c} make {{y:10}}.', big_(10))], 'Color each dot <b>1 time</b>.', f'“{a} and {b} and {c} make 10.”')

# ---------------------------------------------------------------- a butterfly: spots on 2 wings
def fly(a, b, c=False, num=False):
    """a on the left wings, b on the right wings (None = empty)"""
    o = ''
    for s, m in ((-1, a), (1, b)):
        o += f'<g transform="translate(110 62) scale({s} 1)"><path d="M6 -12C20 -60 92 -66 94 -34C96 -8 60 0 8 2C60 4 86 18 78 40C70 64 16 58 6 14Z" fill="#fff" stroke="#222" stroke-width="2.2" stroke-linejoin="round"/></g>'
        P = {0: [], 1: [(50, -26)], 2: [(36, -26), (66, -30)], 3: [(36, -26), (66, -30), (44, 26)], 4: [(36, -26), (66, -30), (32, 22), (58, 28)], 5: [(28, -20), (50, -36), (72, -28), (32, 22), (58, 28)]}[m or 0]; P = [q for y0 in (0, 1) for q in sorted([q for q in P if (q[1] > 0) == y0], key=lambda q: s * q[0])]
        for i, (x, y) in enumerate(P): o += f'<circle cx="{110 + s * x}" cy="{62 + y}" r="8.5" fill="{(LB if s < 0 else LO) if c else "#333"}" stroke="#111" stroke-width="1.5"/>' + (tx(110 + s * x, 62 + y + 5, i + 1 + (a if s > 0 else 0), 14) if num else '')
    return o + '<ellipse cx="110" cy="62" rx="6.5" ry="32" fill="#777" stroke="#111" stroke-width="1.6"/><path d="M107 31Q102 18 94 14M113 31Q118 18 126 14" fill="none" stroke="#111" stroke-width="2"/>'
def spotsn(a, b, nums, done=0):
    n = a + b; return num('How many spots in all?', lambda c: fly(a, b, c, c), n, nums, [f'Count 1 side: [[{seqt(1, a)}]]', f'Count on: [[{seqt(a + 1, n)}]]'], addt(a, b), ('I count 1 side. / Then I count on.', f'There are [{n}] spots in all.'), addcv(a, b), (f'{a} + {b} = ?', str(n), f'{n} spots in all.'), done)
def wingd(m, a, done=0):
    b = m - a; return todo(f'Draw spots here. Make {m}.', lambda c: fly(a, b if c else None, c, c), [f'I see [[{a}]] spots.', f'Count on to {m}: [[{seqt(a + 1, m)}]]', f'Draw [[{b}]].'], f'{b} spots. {a} and {b} make {m}.', b, partt(m, a), (f'I see {a} spots. / I draw and count on to {m}.', f'{a} and [{b}] make {m}.'), partcv(m, a), H=126, sum_=(f'{a} + ___ = {m}', str(b), f'I draw {b} spots.'), done=done)
def chFly(a, b): n = a + b; return chart('Count the spots', 'How many spots in all?', [('1 side', f'{{b:{a}}} spots.', svg(126, fly(a, None, 1, 1))), ('The other side', f'Count on: {{o:{seqt(a + 1, n)}}}.', svg(126, fly(a, b, 1, 1))), ('Circle', f'{{y:{n}}} in all.', svg(126, choose([6, 7, 8], n, 62)))], 'Count <b>both</b> sides.', f'“{a} and {b} make {n}.”')
def chWing(m, a): b = m - a; return chart(f'Make {m}', f'The whole is {{y:{m}}}.', [('Count', f'{{b:{a}}} spots here.', svg(126, fly(a, None, 1, 1))), ('Draw and count', f'Say {{o:{seqt(a + 1, m)}}}.', svg(126, fly(a, b, 1, 1))), ('How many?', f'{{b:{a}}} and {{o:{b}}} make {{y:{m}}}.', big_(m))], f'<b>Stop</b> at {m}.', f'“{a} and {b} make {m}.”')

def lessons():
    O = {}; T_ = type_; TURN[0] = 0
    s = 'pk-add-more'; O[s] = pk(s, [T_('Add more', chMore('car', 4, 2), [come('ball', 3, 2, done=1)], [come('fish', 6, 2), draw2(5, 4)]), T_('Draw more', chDraw('star', 4, 3), [drawmore('flower', 2, 2, 1)], [come('cat', 5, 1), drawmore('ball', 6, 3)])], [drawmore('apple', 4, 3)])
    s = 'pk-combine-2-groups'; O[s] = pk(s, [T_('Count 2 groups', chBoth('ball', 2, 3), [both('star', 3, 1, done=1)], [both('apple', 2, 4), draw2(4, 3)]), T_('Dots on 2 sides', chDom(4, 2), [domn(2, 1, done=1)], [domn(5, 2), draw2(1, 4)])], [both('car', 2, 5)])
    s = 'pk-take-away'; O[s] = pk(s, [T_('Cross out', chCross('apple', 6, 2), [cross('cookie', 4, 1, done=1)], [cross('ball', 9, 2), left('star', 5, 3)]), T_('Some go away', chGo('fish', 7, 3, 'swim'), [go('bird', 5, 2, 'fly', done=1)], [go('car', 8, 2, 'drive'), left('flower', 6, 1)])], [cross('leaf', 7, 3)])
    s = 'pk-how-many-did-i-add'; O[s] = pk(s, [T_('How many did I add?', chAdded('ball', 3, 5), [added('star', 4, 5, done=1)], [added('apple', 5, 8), make('car', 2, 6)]), T_('Make the number', chMake('cookie', 4, 6), [make('ball', 3, 4, 1)], [added('flower', 6, 8), make('star', 5, 9)])], [make('apple', 6, 7)])
    s = 'pk-how-many-did-i-take-away'; O[s] = pk(s, [T_('How many are gone?', chTook('ball', 6, 4), [took('apple', 4, 3, done=1)], [took('star', 8, 5), leave('car', 6, 2)]), T_('Leave some', chLeave('cookie', 7, 5), [leave('flower', 5, 2, 1)], [took('fish', 7, 5), leave('ball', 9, 5)])], [took('leaf', 5, 2)])
    s = 'pk-bonds-to-10-2-parts'; O[s] = pk(s, [T_('Make 10', chFill(7), [missing10(8, done=1)], [missing10(5), fill10(6)]), T_('2 colors make 10', chColor('circle', 4, 6, True), [color2('circle', 5, 5, True, 1)], [white(7, 3), color2('circle', 2, 8, True)])], [fill10(9)])
    s = 'pk-bonds-to-10-3-parts'; O[s] = pk(s, [T_('3 parts make 10', chThree('dot', (5, 3, 2)), [three('dot', (4, 4, 2), True, 1)], [three('fish', (3, 4, 3), True), three('dot', (5, 4, 1))]), T_('3 colors make 10', chCol3((3, 5, 2)), [color3((4, 3, 3), done=1)], [frame3((3, 3, 4), 2), color3((2, 4, 4))])], [three('dot', (2, 5, 3))])
    s = 'pk-composition'; O[s] = pk(s, [T_('Count the whole', chBoth('apple', 3, 2, 'Parts and whole'), [both('ball', 1, 2, (1, 5), 1)], [both('star', 2, 2, (1, 5)), draw2(1, 4)]), T_('2 parts', chColor('star', 1, 3), [color2('circle', 1, 2, done=1)], [white(3, 2, 'square', (1, 5)), color2('flower', 4, 1)])], [color2('apple', 2, 3)])
    s = 'pk-composition-of-1-2-and-3'; N = [1, 2, 3]; O[s] = pk(s, [T_('Count all', chBoth('apple', 2, 1), [both('leaf', 1, 1, N, 1)], [both('ball', 1, 2, N), draw2(1, 1)]), T_('Find the card', chMakes(3, [(1, 1), (2, 1), (1, 0)], 1), [makes(2, [(2, 1), (1, 0), (1, 1)], 2, 1)], [makes(3, [(1, 2), (1, 1), (0, 1)], 0), color2('apple', 1, 2)])], [draw2(2, 1)])
    s = 'pk-composition-of-1-5'; w = ('in', 'out'); O[s] = pk(s, [T_('In and out', chPart('ball', 3, 2, w), [part('ball', 1, 2, 1, w, N, 1)], [part('star', 4, 1, 0, w, (1, 5)), draw2(2, 3)]), T_('Find the other part', chOther('ball', 5, 3, w), [other('ball', 3, 2, w, None, N, 1)], [other('car', 4, 1, w, None, (1, 5)), dother('ball', 5, 4, w)])], [other('leaf', 5, 1, w, None, (1, 5))])
    s = 'pk-composition-of-4-and-5'; O[s] = pk(s, [T_('Count 1 part', chPart('bird', 2, 3, ('in', 'out'), 0), [part('cat', 3, 1, 0, ('in', 'out'), (1, 5), 1)], [part('bird', 1, 4, 1, ('in', 'out'), (1, 5)), color2('fish', 3, 2)]), T_('Find the other part', chOther('bird', 5, 2, ('in', 'out')), [other('star', 4, 2, nums=N, done=1)], [other('cat', 5, 4, nums=N), dother('leaf', 4, 3)])], [dother('apple', 5, 2)])
    s = 'pk-composition-of-6-7-and-8'; N6 = [6, 7, 8]; O[s] = pk(s, [T_('Count the spots', chFly(4, 3), [spotsn(3, 3, N6, 1)], [spotsn(4, 4, N6), draw2(5, 2)]), T_('Draw the other part', chWing(6, 4), [wingd(7, 4, 1)], [other('dot', 8, 5, nums=(1, 5)), wingd(6, 2)])], [wingd(8, 3)])
    s = 'pk-composition-to-10'; O[s] = pk(s, [T_('Find 2 plates', chPairs(6, [4, 1, 2, 3]), [pairs2(5, [3, 1, 2, 5], 1)], [pairs2(7, [4, 2, 1, 3]), pairs2(9, [5, 3, 4, 2], color=True)]), T_('Find the other part', chOther('dot', 8, 5, ('in', 'out')), [other('dot', 6, 5, nums=N, done=1)], [other('cookie', 10, 6, nums=(1, 5)), dother('dot', 7, 5)])], [pairs2(8, [2, 5, 1, 3])])
    # the skill page (skill.py): new problems for each type
    N, m = [1, 2, 3], lambda s, *T: new(O, s, *T)
    m('pk-add-more', [come('star', 4, 3), draw2(3, 5)], [come('apple', 7, 1), drawmore('leaf', 5, 2)])
    m('pk-combine-2-groups', [both('flower', 3, 3), draw2(2, 5)], [domn(4, 4), draw2(3, 2)])
    m('pk-take-away', [cross('fish', 8, 3), left('apple', 6, 4)], [go('bird', 7, 3, 'fly'), left('car', 5, 1)])
    m('pk-how-many-did-i-add', [added('ball', 2, 4), make('leaf', 4, 8)], [added('car', 3, 7), make('flower', 6, 9)])
    m('pk-how-many-did-i-take-away', [took('car', 6, 5), leave('star', 7, 4)], [took('ball', 9, 6), leave('apple', 5, 4)])
    m('pk-bonds-to-10-2-parts', [missing10(4), fill10(7)], [white(6, 4), color2('circle', 3, 7, True)])
    m('pk-bonds-to-10-3-parts', [three('star', (2, 2, 6), True), three('dot', (3, 5, 2))], [frame3((4, 4, 2), 2), color3((5, 2, 3))])
    m('pk-composition', [both('fish', 3, 1, (1, 5)), draw2(2, 1)], [white(1, 3, 'circle', (1, 5)), color2('star', 3, 2)])
    m('pk-composition-of-1-2-and-3', [both('star', 2, 1, N), draw2(1, 2)], [makes(2, [(1, 1), (2, 1), (0, 1)], 0), color2('ball', 1, 1)])
    m('pk-composition-of-1-5', [part('leaf', 2, 3, 0, w, (1, 5)), draw2(4, 1)], [other('star', 5, 2, w, None, (1, 5)), dother('apple', 4, 2, w)])
    m('pk-composition-of-4-and-5', [part('fish', 2, 2, 0, ('in', 'out'), (1, 5)), color2('cat', 1, 4)], [other('ball', 4, 3, nums=[1, 2, 3]), dother('star', 5, 3)])
    m('pk-composition-of-6-7-and-8', [spotsn(5, 2, N6), draw2(5, 3)], [other('dot', 6, 4, nums=(1, 5)), wingd(7, 5)])
    m('pk-composition-to-10', [pairs2(10, [3, 5, 1, 5]), pairs2(6, [2, 5, 4, 3], color=True)], [other('star', 9, 5, nums=(1, 5)), dother('dot', 10, 7)])
    return O
