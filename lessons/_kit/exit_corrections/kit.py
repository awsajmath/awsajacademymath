"""Names for writing the "Exit ticket corrections" words (words/*.py). build.py checks them, exit_corrections_test.js looks at them on the page.

One lesson = D['slug'] = [Q(...), ...], one Q for each exit question:
  Q(question with its answer, right answer, [wrong answers], short = the name used when a lesson has 2 questions)
  W(wrong answer, name on the button, what it means, one line for the printed page, 3 steps, (new problem, answer, same mistake),
    show = the step whose picture is printed (0, 1 or 2), use = what is on the table)
  S(step title, picture, what the teacher says)
In any words: **bold blue**; 3/4 and 1 3/4 are drawn as real fractions; use − × ÷ (not - x /) and US words.
"""
M = '−'
BLOCKS = 'base-ten blocks'
f = lambda n: f'{n:,}'


# ---------------------------------------------------------------- small helpers
def S(h, p, say): return {'h': h, 'p': p, 'say': say}
def W(w, name, means, short, steps, check, show=1, use=''):
    return {'w': w, 'name': name, 'means': means, 'short': short, 'steps': steps,
            'check': dict(zip(('q', 'a', 'same'), check)), 'show': show, 'use': use}
def Q(q, a, wrong, short=''): return {'q': q, 'a': a, 'wrong': wrong, 'short': short}
def pv(n): return n // 100, n // 10 % 10, n % 10
def B(num, **k):
    h, t, o = pv(num) if isinstance(num, int) else num
    return {'k': 'b', 'h': h, 't': t, 'o': o, **k}
def E(*l): return {'k': 'e', 'l': list(l)}
def L(end, *j): return {'k': 'l', 'j': [list(x) for x in j], 'end': end}
def F(a, b=0, **k): return {'k': 'f', 'a': a, 'b': b, **k}
def V(*d, hi=None): return {'k': 'v', 'd': [list(x) for x in d], 'hi': hi}
def C(a, b, op, **k): return {'k': 'c', 'a': str(a), 'b': str(b), 'op': op, **k}
def R(w, a, b, hi='', v=None): return {'k': 'r', 'w': str(w), 'p': [str(a), str(b)], 'hi': hi, **({'v': v} if v else {})}
def ones(n): return f'{n} one' + ('' if n == 1 else 's')
def tens(n): return f'{n} ten' + ('' if n == 1 else 's')
def hund(n): return f'{n} hundred' + ('' if n == 1 else 's')
def parts(n):
    h, t, o = pv(n)
    return ', '.join(x for x in (hund(h) if h else '', tens(t) if t or h else '', ones(o)) if x)


# ---------------------------------------------------------------- reteaches used by more than one lesson
def sub_exchange(a, b):
    """a - b with one exchange of a ten for 10 ones, in blocks."""
    (h, t, o), (H, T, O) = pv(a), pv(b)
    return [S(f'Make {a}', B(a), f'“I have {ones(o)}. Can I take away {ones(O)}?” (No)'),
            S('Exchange 1 ten', B((h, t - 1, o + 10), n={'o': 10}, g={'t': 1}), f'“1 ten is 10 ones. Now I have {ones(o + 10)}.”'),
            S(f'Take away {b}', B((h, t - 1, o + 10), n={'o': 10}, x={'h': H, 't': T, 'o': O}), f'“{parts(a - b)} are left. **{a} {M} {b} = {a - b}**”')]


def sub_exchange_100(a, b):
    """a - b with one exchange of a hundred for 10 tens."""
    (h, t, o), (H, T, O) = pv(a), pv(b)
    return [S(f'Make {a}', B(a), f'“I have {tens(t)}. Can I take away {tens(T)}?” (No)'),
            S('Exchange 1 hundred', B((h - 1, t + 10, o), n={'t': 10}, g={'h': 1}), f'“1 hundred is 10 tens. Now I have {tens(t + 10)}.”'),
            S(f'Take away {b}', B((h - 1, t + 10, o), n={'t': 10}, x={'h': H, 't': T, 'o': O}), f'“{parts(a - b)} are left. **{a} {M} {b} = {a - b}**”')]


def cross_out(a, b, i):
    """The written method: column i gives 1 to the column on its right; the crossed-out digit is what students forget."""
    A, Bs = str(a), str(b).rjust(len(str(a))); d, e = int(A[i]), int(A[i + 1])
    big, small = ('ten', 'ones') if i == len(A) - 2 else ('hundred', 'tens')
    top = {i: str(d - 1), i + 1: str(e + 10)}; ans = str(a - b).rjust(len(A)); bd = lambda k: int(Bs[k]) if Bs[k] != ' ' else 0
    after = ' ' * i + ans[i] + ans[i + 1:]
    return [S(f'Exchange 1 {big}', C(a, Bs, M, top={i + 1: str(e + 10)}, cr=[i + 1], hi=i + 1), f'“1 {big} moves. Now I have {e + 10} {small}.”'),
            S(f'Cross out the {d}. Write {d - 1}', C(a, Bs, M, top=top, cr=[i, i + 1], hi=i), f'“I gave 1 {big} away. {d} is now **{d - 1}**.”'),
            S('Subtract each column', C(a, Bs, M, top=top, cr=[i, i + 1], ans=ans), f'“{d - 1} {M} {bd(i)} = {d - 1 - bd(i)}. The answer is **{a - b}**.”')]


def add_blocks(a, b):
    """a + b with one exchange (10 ones for 1 ten, or 10 tens for 1 hundred), in blocks."""
    (h, t, o), (H, T, O) = pv(a), pv(b); s = a + b
    if o + O > 9:
        mid = B((h + H, t + T, o + O), r=1); say = f'“{o} + {O} = {o + O}. That is more than 9 ones.”'; end = B(s, n={'t': 1}); new = '10 ones for 1 ten'
    else:
        mid = B((h + H, t + T, o + O)); say = f'“{t} + {T} = {t + T} tens. That is more than 9 tens.”'; end = B(s, n={'h': 1}); new = '10 tens for 1 hundred'
    return [S('Make both numbers', {'k': 'b2', 'a': B(a), 'b': B(b)}, f'“{a} and {b}.”'), S('Put them together', mid, say),
            S(f'Exchange {new}', end, f'“Now I have {parts(s)}. **{a} + {b} = {s}**”')]


def carry(a, b, i):
    """The written method for a + b: the new ten or hundred is written over column i."""
    n = len(str(a)); Bs = str(b).rjust(n); A = str(a); g = lambda s, k: int(s[k]) if s[k] != ' ' else 0; s = str(a + b)
    low = i + 1; tot = g(A, low) + g(Bs, low); big, small = ('ten', 'ones') if low == n - 1 else ('hundred', 'tens')
    return [S(f'Add the {small}', C(a, Bs, '+', hi=low, ans=' ' * low + s[low:]), f'“{g(A, low)} + {g(Bs, low)} = {tot}. I write {tot - 10} and keep 1 {big}.”'),
            S(f'Write the new {big}', C(a, Bs, '+', top={i: '1'}, hi=i, ans=' ' * low + s[low:]), f'“{tot} {small} is 1 {big} and {tot - 10} {small}. I write the **1** here.”'),
            S('Add the new ' + big, C(a, Bs, '+', top={i: '1'}, ans=s), f'“{g(A, i)} + {g(Bs, i)} + 1 = {g(A, i) + g(Bs, i) + 1}. The answer is **{a + b}**.”')]


def sign(a, b, op, words, blocks):
    """Used the wrong sign."""
    r = a - b if op == M else a + b
    return [S('Circle the sign', E(f'{a} (({op})) {b}'), f'“What is this sign?” ({"minus" if op == M else "plus"})'),
            S('Say what it means', E('take away' if op == M else 'put together'), '“The answer gets smaller.”' if op == M else '“The answer gets bigger.”'),
            S(words, blocks, f'“**{a} {op} {b} = {r}**”')]


def line_up(a, b, op):
    A = str(a); bad = str(b) + ' '; good = str(b).rjust(len(A)); s = a - b if op == M else a + b
    t, o = pv(b)[1:]
    return [S(f'Say the parts of {b}', B(b), f'“{b} is {tens(t)} and {ones(o)}. It has no hundreds.”'),
            S('Line up the ones', C(A, good, op, hi=len(A) - 1), f'“The {o} goes under the {A[-1]}. Ones under ones.”'),
            S('Now work it out', C(A, good, op, ans=str(s).rjust(len(A)) if op == '+' else str(s)), f'“**{a} {op} {b} = {s}**”')]


def place(a, b, op, col):
    """a op b changes one place only: b is col hundreds, tens or ones."""
    d = [str(x) for x in pv(a)]; k = {'hundreds': 0, 'tens': 1, 'ones': 2}[col]; n = pv(b)[k]; r = a - b if op == M else a + b
    e = [''] * 3; e[k] = f'{op} {n}'; w = {0: hund, 1: tens, 2: ones}[k](n); v = [str(x) for x in pv(r)]
    return [S(f'Say what {b} is', B(b), f'“{b} is **{w}**.”'), S(f'Find the {col}', V(d, e, hi=k), f'“Only the {col} change: {d[k]} {op} {n} = {v[k]}.”'),
            S('Read the new number', V(v, hi=k), f'“**{a} {op} {b} = {r}**”')]



# ---------------------------------------------------------------- more pictures (lessons/player/exitpics.js). Colors: b blue, y yellow, r red, g green, p purple, o orange, w white, n gray
def _k(k, d, o): return {'k': k, **d, **o}
def FR(*rows, **o):
    """Fraction bars, one under the other: FR((3, 4), (6, 8, '6/8', 'y')) = (shaded, parts, word, color, last ones crossed out). (5, 4) draws 2 wholes. w = at least so many wholes."""
    return _k('fr', {'r': [list(x) for x in rows]}, o)
def FC(*r, **o):
    """Fraction circles side by side: FC((1, 4, '1/4'), (1, 2, '1/2', 'y'))."""
    return _k('fc', {'r': [list(x) for x in r]}, o)
def CK(*r, **o):
    """Clocks: CK((3, 15, '3:15')). hi = 'h' or 'm' (that hand is red), five = 1 writes 5, 10, 15 ... round it (2 = 60 at the top)."""
    return _k('ck', {'r': [list(x) for x in r]}, o)
def MO(*i, **o):
    """Money: MO('10r', '5r', '50d') riyals r, dirhams d, dollars $, cents c. x = the last x are taken away. m-pictures can put 2 side by side."""
    return _k('mo', {'i': list(i)}, o)
def OB(*rows, **o):
    """Rows of things: OB((5, 'c', 'b', 'Sam', 2)) = (how many, thing, color, word, last ones crossed out). things: c counter, sq, cube, tri, star, apple, box, cup, heart, pencil.
    num = 1 writes 1, 2, 3 under them (num = 6 starts at 6), match = 1 draws lines from row 1 to row 2, gap = 5 leaves a space after 5, per = things in a line, z = size."""
    return _k('ob', {'r': [list(x) for x in rows]}, o)
def A(r, c, **o):
    """Array of r rows and c columns. s = the first s rows blue, the rest yellow (by = 'c': columns), sq = 1 squares that touch (area), x = last ones crossed out, fill = only so many are colored,
    lb = 1 writes the 2 numbers at the sides (lb = ['a', 'b'] other words), num = 1 counts inside, t = thing."""
    if o.get('lb') == 1: o['lb'] = [None, None]
    return _k('ar', {'r': r, 'c': c}, o)
def G(*g, **o):
    """Equal groups in rings: G(3, 3, 3, w='3') w = word under each ring (or a list), t = thing, c = color."""
    return _k('gr', {'g': list(g)}, o)
def SH(*i, **o):
    """Shapes in a row: SH('square', dict(t='triangle', c='y', l='A', dots=1)). t: circle oval semicircle triangle isosceles scalene right-triangle square rectangle rhombus parallelogram trapezoid kite
    pentagon hexagon octagon L, a number of sides, solids cube prism tri-prism cylinder cone sphere pyramid, '?' an empty box; or p = [[x, y] ...] corners 0 to 100 (y goes down).
    c color, l word under it, rot degrees, z size (0.6 = smaller), ring = 1 circles it, x = 1 crosses it out, dots = 1 marks the corners, sides = 1 numbers the sides (or a list of words),
    sq = 1 right-angle marks at all corners (or a list of corner numbers from 0), sym = [90] lines of symmetry (degrees). per = shapes in a line, z = size of all (84)."""
    return _k('sh', {'i': [x if isinstance(x, dict) else {'t': x} for x in i]}, o)
def AN(*r, **o):
    """Angles: AN((90, 'right'), (45, 'acute')) = (degrees, word, start degrees). pro = 1 draws a protractor (use 1 angle)."""
    return _k('an', {'r': [list(x) for x in r]}, o)
def AP(*a, **o):
    """Parts of an angle on a line or round a point: AP(120, 60, w=['120°', '?'])."""
    return _k('ap', {'a': list(a)}, o)
def BG(*d, **o):
    """Graph: BG(('Red', 4), ('Blue', 7), step=1). g = 'bar', 'dots' (line plot), 'pic' (key = one picture is worth), 'tally', 'line'. hi = 0 looks at the first one. step, max for the scale."""
    return _k('bg', {'d': [list(x) for x in d]}, o)
def NL(a, b, st, **o):
    """Number line with a tick every st: NL(0, 1, .25, t=[(0, '0'), (.25, '1/4')], m=[(.75, '3/4', 'r')], j=[(0, .25, '+ 1/4')]). t = numbers under it (default all), big = 10 longer ticks (and numbers) every 10, m = arrows, j = jumps."""
    return _k('nl', {'a': a, 'b': b, 'st': st}, {k: [list(x) for x in v] if k in 'tmj' else v for k, v in o.items()})
def DG(*r, **o):
    """Hundred grids: DG((35, '0.35')) or (30, '0.3', 5) with 5 more squares in yellow. t = 1 shows tenths only."""
    return _k('dg', {'r': [list(x) for x in r]}, o)
def RL(n, at=None, **o):
    """Ruler n units long; at = (from, to) the thing over it; a = first number on it, u = unit word, sub = marks in 1 unit (2, 4, 10), w = word on the thing."""
    return _k('rl', {'n': n, **({'o': list(at)} if at else {})}, o)
def TB(*rows, **o):
    """Table: TB(['Th', 'H', 'T', 'O'], ['3', '0', '5', '2'], h=1, hi=[(1, 2)]). h = 1 first row is the heading; hi = cells to look at (None = the whole row or column). Good for big place value charts, ratios, data."""
    return _k('tb', {'r': [[str(c) for c in r] for r in rows]}, {k: [list(x) for x in v] if k == 'hi' else v for k, v in o.items()})
def CO(n, m=None, **o):
    """Coordinate grid n by m. neg = 1 four quadrants, pt = [(x, y, 'A', 'r')], pg = [([(x, y), ...], 'b')] shapes, ar = [(x1, y1, x2, y2)] arrows, mir = (x1, y1, x2, y2) mirror line, nonum = 1 no numbers."""
    return _k('co', {'n': n, **({'m': m} if m else {})}, o)
def SQ(*rows, **o):
    """Squares colored on a grid: SQ('bbb.', 'b...') letters are colors, . is an empty square, space is nothing. num = 1 counts them."""
    return _k('sq', {'r': list(rows)}, o)
def LB(*r, **o):
    """Lengths side by side: LB(('Pen', 6, 'b', '6 cm'), ('Key', 3)). up = 1 stands them up (heights)."""
    return _k('lb', {'r': [list(x) for x in r]}, o)
def BM(*rows, **o):
    """Bar model: each row a list of (size, word, color): BM([(12, '12'), (12, '12')], top='?'). color 'x' = nothing drawn, 'd' = dashed. l = words before the rows, top = the total over row 1."""
    return _k('bm', {'r': [[list(c) for c in r] for r in rows]}, o)
def PW(w, *p, **o):
    """Part-whole circles: PW(10, 6, '?'). hi = 'w' or a part number from 0."""
    return _k('pw', {'w': str(w), 'p': [str(x) for x in p]}, o)
def GM(cols, rows, cells, **o):
    """Area model: GM([20, 3], [4], [[80, 12]])."""
    s = lambda v: [str(x) for x in v]
    return _k('gm', {'c': s(cols), 'r': s(rows), 'a': [s(r) for r in cells]}, o)
def LD(d, n, q='', lines=(), **o):
    """Division: LD(4, 92, '23', ['−8', ' 12', '−12', '  0']). Spaces keep each digit under its place. top = {1: '1'} small number before digit 1 (short division), rem = 'R 2'."""
    return _k('dv', {'d': str(d), 'n': str(n), 'q': q, 'l': list(lines)}, o)
def HC(a, b, **o):
    """Number chart from a to b: hi = [numbers], q = [numbers shown as ?], c = numbers in a row, by = count by."""
    return _k('hc', {'a': a, 'b': b}, o)
def BS(l, r, t='', **o):
    """Balance: words on the left and right pan; t = 'l' or 'r' goes down, '' is level."""
    return _k('bs', {'l': str(l), 'r': str(r), 't': t}, o)
def JG(*r, **o):
    """Jugs: JG((300, 500, 'A', 100)) = (how full, full, word, marks every). No marks without the last one. th = 1 thermometers, lo = lowest number."""
    return _k('jg', {'r': [list(x) for x in r]}, o)
def CU(l, w, h, **o):
    """Unit cubes l by w by h (up to about 6). top = 1 colors the top layer, lb = ['4', '3', '2'] writes the lengths."""
    return _k('cu', {'l': l, 'w': w, 'h': h}, o)
def MS(p, w=(), **o):
    """A shape with measures: corners (0 to 100, y down) and the words for its sides in order. sq = [corner numbers with a right angle], in_ = word inside, ln = [(x1, y1, x2, y2, 'word')] dashed lines, c color."""
    if 'in_' in o: o['in'] = o.pop('in_')
    return _k('ms', {'p': [list(x) for x in p], 'w': list(w)}, o)
def LN(*l, **o):
    """Straight lines: LN((20, 20, 220, 20, 'k', 'a')) = (x1, y1, x2, y2, color k r b, ends: a 2 arrows, r a dot and an arrow, d 2 dots). w = [(x, y, 'word')], sq = [(x, y, turn)] right-angle marks. W, H = size (240 by 150)."""
    return _k('ln', {'l': [list(x) for x in l]}, o)
def XT(i=0):
    """The picture of the lesson's own exit ticket (i = which one, from 0). Look at it first: it must be clear when it is small."""
    return {'k': 'x', 'i': i}
def MM(*i, **o):
    """Pictures side by side: MM((B(35), '35'), (B(53), '53')). v = 1 puts them one under the other."""
    return _k('m', {'i': [list(x) if isinstance(x, tuple) else [x, ''] for x in i]}, o)
def SV(w, h, s):
    """Your own drawing (only when nothing above fits): width, height, the svg inside."""
    return {'k': 's', 'w': w, 'h': h, 's': s}
