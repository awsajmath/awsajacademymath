"""Mastery Practice, Grade 3 facts: the shared parts of ga_facts.py, ga_div.py and ga_line.py (pictures, small word problems, the lesson maker)."""
import json
import random
from draw import *
from content import Pn as P, M
import decops
from decops import K, W, chR, chA, fig, lines, summed, equal_bar, n as num, un
from column import WHO, index


# ------------------------------------------------------------------ pictures
def rect(x, w, y, h, c, t='', *a, **k): return decops.rect(x, w, y, h, c, str(t), *a, **k)
def top(x1, x2, y, t, *a, **k): return decops.top(x1, x2, y, str(t), *a, **k)
def dotsq(rows, cols, x, y, s, c, cross=False):
    o = ''.join(f'<circle cx="{x + (i + .5) * s:.1f}" cy="{y + (j + .5) * s:.1f}" r="{s * .36:.1f}" fill="{c}" stroke="#222" stroke-width=".8"/>' for j in range(rows) for i in range(cols))
    return o + (f'<path d="M{x + s / 2:.1f} {y - 2}V{y + rows * s + 2:.1f}" stroke="{RE}" stroke-width="3"/>' if cross else '')
def rows2(n, p, q, y=26, H=92, lab=True, cross=False, W=170, cut=True):
    """n rows of dots: p blue columns and q orange ones (cross: they are taken away)"""
    g = 9 if q else 0; s = min(17, H / n, (W - g) / (p + q)); w = s * (p + q) + g; x = 110 - w / 2 + 8
    o = dotsq(n, p, x, y, s, B5) + (dotsq(n, q, x + p * s + g, y, s, O5, cross) if q else '')
    if lab: o += tx(x + p * s / 2, y - 7, p, 18, BL) + (tx(x + p * s + g + q * s / 2, y - 7, (M if cross else '') + str(q), 18, OR if not cross else RE) if q else '') + tx(x - 6, y + n * s / 2 + 6, n, 18, '#111', 'end')
    return o
def oline(L, J=(), y=74, q=(), C=None, zero=True):
    """an open number line: the numbers L side by side, J = what is on each jump; q = the numbers in yellow"""
    k = len(L); X = [26 + 168 * i / max(1, k - 1) for i in range(k)]; o = f'<path d="M8 {y}H212" stroke="#222" stroke-width="2.2"/>'; z = min(18, 168 / k / max(len(str(v)) for v in L) / .52)
    for i, v in enumerate(L):
        w = max(24, len(str(v)) * z * .62 + 8); o += f'<path d="M{X[i]:.1f} {y - 7}v14" stroke="#222" stroke-width="2.2"/>' + (hl(X[i] - w / 2, y + 11, w, 24) if i in q else '') + tx(round(X[i], 1), y + 29, v, round(z, 1), (C or {}).get(i, '#111'))
        if i and i - 1 < len(J) and J[i - 1] is not None: o += arc(round(X[i - 1], 1), round(X[i], 1), y - 8, True, J[i - 1], [OR, RE][(i - 1) % 2] if len(J) < 3 else OR)
    return o
def tri(w, a, b, q=None, s='×', y=30, W='#fff'):
    """a fact triangle: the whole on top, the 2 factors under it; q = 0, 1 or 2: the number we do not know"""
    t = ['?' if q == i else v for i, v in enumerate((w, a, b))]; f = [YE if q == i else c for i, c in enumerate((W, LB, LO))]; o = f'<path d="M110 {y}L58 {y + 66}H162Z" fill="none" stroke="#222" stroke-width="2"/>'
    for i, (x, Y) in enumerate(((110, y), (58, y + 66), (162, y + 66))): o += f'<circle cx="{x}" cy="{Y}" r="23" fill="{f[i]}" stroke="#222" stroke-width="1.8"/>' + tx(x, Y + 8, t[i], 21, '#111' if q == i else ('#111', BL, OR)[i])
    return o + (hl(98, y + 54, 24, 24, '#fff') + tx(110, y + 74, s, 24) if s else '')
def eqs(*r, z=25, y=46, g=46): return lines(*r, z=z, y=y, g=g)
def cells(rows, cols, y=24, H=92, p=None, W=180, a='', b=''):
    """a rectangle cut in squares; a = the label on the left, b = the label on top; p = the first p columns are blue, the others orange"""
    s = min(24, H / rows, W / cols); x = 110 - cols * s / 2 + (9 if a else 0); p = cols if p is None else p
    return ''.join(f'<rect x="{x + i * s:.1f}" y="{y + j * s:.1f}" width="{s:.1f}" height="{s:.1f}" fill="{LB if i < p else LO}" stroke="#222" stroke-width="1.3"/>' for j in range(rows) for i in range(cols)) + (tx(x - 6, y + rows * s / 2 + 6, a, 17, OR, 'end') if a else '') + (tx(x + cols * s / 2, y - 7, b, 17, BL) if b else '')
def two_boxes(a, b, k, y=44, h=48, q=True):
    """the box method: a and b along the top, k on the left; q = the products are not known yet"""
    x = max(112, min(140, 184 * .66)); t = lambda v: '' if q else num(v * k)
    return tx(12, y + h / 2 + 7, k, 20, OR) + rect(24, x, y, h, LB, t(a), '#111', 21) + rect(24 + x, 188 - x, y, h, LO, t(b), '#111', 21) + tx(24 + x / 2, y - 8, num(a), 19, BL) + tx(24 + x + (188 - x) / 2, y - 8, num(b), 19, BL)
def split(w, a, b, y=34): return bond(110, y, num(w), num(a), num(b), '#111', BL, OR, 50, 25, 18)


# ------------------------------------------------------------------ the problems
class G(K):
    """like decops.K, but the answer can be anywhere in the line"""
    def show(s): return s.e
    def fill(s, v): return f'{s.e} = {v}'
    def fin(s): return s.fill(s.a)
    def said(s): return s.fill(f'[{s.a}]') + '.'
    def end(s): return s.fin() + '.'
    def sq(s): return f'{s.e} = ?'
    def key(s): return type(s).__name__, s.e
    def ans(s): return s.a
    def card1(s): return s.cards()[0][0][2]          # the picture of the first card, with these numbers: in Work here when step 1 is done
def prob(s, done=0, pic=False):
    p = P(s.text(), s.how(), s.ans(), s.tools(), (s.say(), s.said()), s.cv(), q=s.q, done=done, pic=svg(140, s.card1()) if done else '')
    return fig(summed(p, s.sq(), s.a, s.end()), *s.figs())
def right(s, who, ok, done=0):
    w, why = s.wrong(); assert str(w) != str(s.a), s.e; y = 'My answer is the same.' if ok else f'{who} {why}.'
    p = P((s.pre(who) if hasattr(s, 'pre') else '') + f'{who} says {s.fill(s.a if ok else w)}. Is {who} right?', [f'Solve it yourself: {s.fill("[[" + s.a + "]]")}', 'Compare: [[' + ('match' if ok else 'do not match') + ']]', f'Say why: [[w|{y}]]'], f'Yes. {s.fin()}.' if ok else f'No. {s.fin()}. {y}',
          s.tools(), (s.swhy, f'{s.fill("[" + s.a + "]")}. / {who} is [{"right" if ok else "not right"}].'), s.cv(), q=True, done=done, pic=svg(130, s.figs()[1]) if done else '')
    return fig(summed(p, s.sq(), s.a, f'So {s.fin()}. {who} is {"right" if ok else "not right"}.'), *s.figs())


# ------------------------------------------------------------------ small word problems
def one(v, u): return un(v, {'boxes': 'box', 'shelves': 'shelf', 'loaves': 'loaf'}.get(u, u[:-1] if u.endswith('s') else u) if v == 1 else u)
def ebar(k, each, whole, y=54, q=None):
    """like decops.equal_bar, but the numbers stay away from the lines"""
    c = 200 / k; t = '?' if q == 'e' else num(each); z = min(19, c / len(t) * (1.55 if len(t) > 1 and k < 7 or k < 9 else 1.3))
    return ''.join(rect(10 + i * c, c, y, 38, YE if q == 'e' else LB, t if z >= 11 or not i else '', '#111' if q == 'e' else BL, max(11, z)) for i in range(k)) + top(10, 210, y - 6, '?' if q == 'w' else num(whole), q=q == 'w') + tx(110, y + 60, f'{k} equal parts', 16, OR)
class X(W):
    """equal groups: b groups of a (×), a shared by b (÷)"""
    def __init__(s, *a):
        W.__init__(s, *a)
        if s.o == '×': s.e = f'{num(s.B)} × {num(s.A)}'          # groups first: 3 plates of 6 is 3 × 6
    def bar(s, y=54, q=True): return ebar(int(s.B), s.A if s.o == '×' else s.r, s.r if s.o == '×' else s.A, y, ('w' if s.o == '×' else 'e') if q else None)
    def sq(s): return s.e.replace('QR ', '') + ' = ?'
    def key(s): return 'w', s.o, *sorted((s.A, s.B) if s.o == '×' else (s.B, s.r))
    def tools(s):
        A, B, r = int(s.A), int(s.B), int(s.r)
        if s.o == '×': t = [dict(k='barmodel', mode='equal', groups=B, each=A, total='?', answer=r)]; return t + ([dict(k='column', op='×', a=str(A), b=str(B), mode='steps')] if A > 12 else [dict(k='equalgroups', groups=B, each=A, total='?')] + ([dict(k='multchart', hit=[B, A])] if B < 13 else []))
        t = [dict(k='barmodel', mode='share', total=A, groups=B, each='?', answer=r)]; return t + ([dict(k='column', op='÷', a=A, b=B, layout='short')] if A > 60 and r > 12 else []) + [dict(k='sharemat', total=A, groups=B, mode='share', answer=r)]
class Gr(X):
    """a in all, b in each group: how many groups?"""
    def key(s): return 'w', '÷', *sorted((s.B, s.r))
    def chart(s, name): return json.loads(json.dumps(W.chart(s, name)).replace('We share equally', 'We make equal groups').replace('groups</span>', 'number in each group</span>'))
    def why(s): return 'I make equal groups, / so I divide.'
    def cv(s): return ([f'Take {num(s.A)} counters.', f'Make groups of {num(s.B)}.', 'Count the groups.'], [f'Draw a bar. The whole is {num(s.A)}.', f'Each part is {num(s.B)}.', 'Count the parts.'])
    def tools(s): A, B, r = int(s.A), int(s.B), int(s.r); return [dict(k='barmodel', mode='group', total=A, each=B, answer=r), dict(k='equalgroups', groups=r, each=B, total=A)] + ([dict(k='column', op='÷', a=A, b=B, layout='short')] if r > 12 else [dict(k='countingstick', step=B, ask=[r])] if r < 11 and B < 13 else [])
    def bar(s, y=54, q=True):
        r = int(s.r); c = 200 / r
        if q: w = max(34, min(56, c)); return rect(10, w, y, 38, LO, num(s.B), OR) + rect(10 + w, 200 - w, y, 38, YE, '? groups', '#111', 18) + top(10, 210, y - 6, num(s.A), c=BL)
        z = min(19, c / len(num(s.B)) * (1.3 if r > 8 else 1.5)); return ''.join(rect(10 + i * c, c, y, 38, LO, num(s.B) if z >= 11 or not i else '', OR, max(11, z)) for i in range(r)) + top(10, 210, y - 6, num(s.A), c=BL) + tx(110, y + 60, f'{r} groups', 17)
class Tim(X):
    """b times as long as a"""
    def why(s): return f'{num(s.B)} times means / {num(s.B)} equal parts, so I multiply.'
    def how(s): return [f'Read and color: draw 1 bar and {num(s.B)} bars', *X.how(s)[1:]]
    def chart(s, name): s.col = f'Color the {{b:first amount}} and {{o:how many times}}. Draw 1 bar, then {{o:{num(s.B)} bars}} like it.'; s.reason = f'{{o:{num(s.B)} times}} means {num(s.B)} equal parts, so we {{y:multiply}}.'; return X.chart(s, name)
    def cv(s): return ([f'Make a strip of {num(s.A)} cubes.', f'Make {num(s.B)} strips like it.', 'Put them in a line. Count.'], [f'Draw 1 bar for {num(s.A)}.', f'Draw {num(s.B)} bars like it in a line.', 'Find the total.'])
    def bar(s, y=30, q=True): c = 200 / int(s.B); z = min(18, c / len(num(s.A)) * 1.5); return rect(10, c, y, 30, LB, num(s.A), BL, z) + ''.join(rect(10 + i * c, c, y + 42, 30, LO, num(s.A), OR, z) for i in range(int(s.B))) + (hl(94, y + 77, 32, 23) if q else '') + tx(110, y + 95, '?' if q else num(s.r), 19)
class Two(G):
    """b groups of a, then c go away"""
    q = True; name = 'Solve in 2 steps'
    def __init__(s, a, b, c, t): s.A, s.B, s.C, s.t = a, b, c, t; s.m = a * b; s.r = s.m - c; s.u = t[2]; s.a = one(s.r, s.u); s.e = f'{b} × {a}'
    def key(s): return 'w2', *sorted((s.A, s.B))
    def ok(s): return s.r > 1 and s.C < s.m * .6
    def words(s, c):
        g = {'a': 'b', 'b': 'o', 'c': 'r'}; v = dict(a=s.A, b=s.B, c=s.C); f = lambda x: re.sub(r'(QR )?\{([abc])\}', lambda m: (lambda t: '{' + g[m[2]] + ':' + t + '}' if c else t)((m[1] or '') + str(v[m[2]])), x)
        return f(s.t[0]) + ' ' + ('{y:' + s.t[1] + '}' if c else s.t[1])
    def text(s): return s.words(False)
    def sq(s): return f'{s.e} {M} {s.C} = ?'
    def how(s): return ['Read and color: draw equal parts', f'Multiply: {s.B} × {s.A} = [[{s.m}]]', f'Subtract: {s.m} {M} {s.C} = [[{s.a}]]']
    def end(s): return f'The answer is {s.a}.'
    def said(s): return f'{s.B} × {s.A} = [{s.m}]. / {s.m} {M} {s.C} = [{s.r}].'
    def say(s): return 'First I find all of them. / Then I take some away.'
    def cv(s): return ([f'Make {s.B} groups of {s.A}.', f'Count all: {s.m}.', f'Take away {s.C}.'], [f'Draw a bar with {s.B} equal parts of {s.A}.', f'Cut {s.C} off the end.', 'Find the part that is left.'])
    def tools(s): return [dict(k='equalgroups', groups=s.B, each=s.A, total='?'), dict(k='barmodel', mode='partwhole', whole=s.m, parts=[s.C, '?'], answer=s.r), dict(k='expression', expr=f'{s.B} × {s.A} {M} {s.C}')]
    def bar(s, st, y=40):
        c = 200 / s.B; z = min(17, c / len(str(s.A)) * (1.3 if s.B > 8 else 1.5)); o = ''.join(rect(10 + i * c, c, y, 30, LB, s.A, BL, z) for i in range(s.B)) + top(10, 210, y - 5, '?' if not st else s.m, q=not st); w = max(40, 200 * s.C / s.m)
        return o + (rect(10, 200 - w, y + 40, 30, YE, '?' if st == 1 else s.r, '#111', 18) + rect(210 - w, w, y + 40, 30, OO, f'{M}{s.C}', RE, 17) if st else '')
    def figs(s): return s.bar(0), s.bar(2)
    def chart(s, name):
        return chart(name, s.words(True), [('Read and color', f'There are {{o:{s.B} groups}} of {{b:{s.A}}}. {{r:{s.C}}} go away.', svg(130, s.bar(0))), ('Multiply', f'Find all of them: {{o:{s.B}}} × {{b:{s.A}}} = {{y:{s.m}}}.', svg(130, s.bar(1))), ('Subtract', f'{s.m} {M} {{r:{s.C}}} = {{y:{s.r}}}. The answer is {s.a}. {{g:✓}}', svg(130, s.bar(2)))], f'Do not stop at {s.m}. Some go away.', f'“First I multiply. Then I subtract. The answer is {s.a}.”')
def word(s, done=0):
    if isinstance(s, Two): p = P(s.words(bool(done)), s.how(), s.a, s.tools(), (s.say(), s.said()), s.cv(), q=True, done=done, pic=svg(130, s.bar(0)) if done else ''); return fig(summed(p, s.sq(), str(s.r), s.end()), *s.figs())
    p = decops.word(s, done); p['how'] = p['how'][:]; return p


# ------------------------------------------------------------------ the stories: numbers 2 to 12 fit in every one
MUL = [('There are {b} bags. Each bag has {a} dates.', 'How many dates in all?', 'dates'), ('A room has {b} rows of chairs. Each row has {a} chairs.', 'How many chairs in all?', 'chairs'), ('Sara buys {b} packs of pens. Each pack has {a} pens.', 'How many pens does Sara have?', 'pens'),
       ('{b} children each read {a} pages.', 'How many pages in all?', 'pages'), ('A shelf has {a} books.', 'How many books are on {b} shelves like this?', 'books'), ('A ticket costs QR {a}.', 'Find the cost of {b} tickets.', 'QR'), ('There are {b} teams. Each team has {a} players.', 'How many players in all?', 'players'), ('Hamad fills {b} plates. Each plate has {a} cookies.', 'How many cookies in all?', 'cookies'), ('A box holds {a} eggs.', 'How many eggs are in {b} boxes?', 'eggs')]
SHARE = [('{b} children share {a} stickers equally.', 'How many stickers does each child get?', 'stickers'), ('Noor puts {a} apples equally into {b} bowls.', 'How many apples are in each bowl?', 'apples'), ('{a} students stand in {b} equal lines.', 'How many students are in each line?', 'students'), ('{b} toy cars cost QR {a}. They cost the same.', 'Find the cost of 1 toy car.', 'QR'), ('Ali plants {a} seeds in {b} equal rows.', 'How many seeds are in each row?', 'seeds')]
GROUP = [('A baker has {a} cakes. Each box holds {b} cakes.', 'How many boxes does the baker fill?', 'boxes'), ('There are {a} players. Each team has {b} players.', 'How many teams are there?', 'teams'), ('Huda has {a} flowers. Huda puts {b} flowers in each vase.', 'How many vases does Huda need?', 'vases'), ('{a} books go on shelves. Each shelf holds {b} books.', 'How many shelves are needed?', 'shelves'), ('Yusuf has {a} beads. One ring needs {b} beads.', 'How many rings can Yusuf make?', 'rings')]
TWO = [('A pack has {a} pens. The class has {b} packs. {c} pens break.', 'How many pens still work?', 'pens'), ('A box holds {a} eggs. Ali has {b} boxes. Ali uses {c} eggs.', 'How many eggs are left?', 'eggs'), ('A team has {a} players. There are {b} teams. {c} players go home.', 'How many players are left?', 'players'), ('A bag has {a} dates. Reem buys {b} bags. The family eats {c} dates.', 'How many dates are left?', 'dates'),
       ('A shelf has {a} books. There are {b} shelves. Students take {c} books.', 'How many books are left?', 'books'), ('One bunch has {a} flowers. Aisha has {b} bunches. Aisha gives away {c} flowers.', 'How many flowers are left?', 'flowers'), ('A van has {a} seats. There are {b} vans. {c} seats are empty.', 'How many seats are full?', 'seats'), ('A row has {a} chairs. There are {b} rows. Workers take away {c} chairs.', 'How many chairs are left?', 'chairs')]


# ------------------------------------------------------------------ one lesson
class Make:
    def __init__(s, slug):
        s.slug = slug; s.r = random.Random(slug); s.R = s.r.randrange; s.seen = set(); s.who = [w for w in WHO if w != 'Omar']; s.r.shuffle(s.who); s.oks = [False, True] + s.r.sample([False, True, True, False], 4)
    def pick(s, make, f=lambda x: True):
        for _ in range(60000):
            x = make()
            if x is None or not x.ok() or x.key() in s.seen or not f(x): continue
            s.seen.add(x.key()); return x
        raise SystemExit(f'no numbers for {s.slug}')
    def cyc(s, L):
        """one choice from L for each problem, in order (the chart first)"""
        q = [L[:], None, -1]
        def g():
            if q[2] != len(s.seen): q[1] = q[0].pop(0) if q[0] else s.r.choice(L); q[2] = len(s.seen)
            return q[1]
        return g
    def type(s, name, ch, fin, own): return dict(name=name, chart=ch, finish=[fin(0), fin(1)], own=[own(i) for i in range(4)])
    def three(s, mk, f=lambda x: True, c=lambda x: True, name=None, order=None):
        """a chart and 6 problems of one kind; order = a key: the easier ones first"""
        x = s.pick(mk, lambda x: f(x) and c(x)); L = [s.pick(mk, f) for _ in range(6)]
        if name: x.title = name
        if order: L.sort(key=order)
        return s.type(name or x.title, chA(x), lambda i: prob(L[i], 1 - i, True), lambda i: prob(L[2 + i]))
    def right(s, mk, f=lambda x: True, c=lambda x: True):
        bad = lambda x: x.wrong() and str(x.wrong()[0]) not in ('', x.a); g = lambda x: bad(x) and f(x); x = s.pick(mk, lambda x: g(x) and c(x))
        return s.type('Is it right?', chR(x), lambda i: right(s.pick(mk, g), s.who[i], s.oks[i], 1 - i), lambda i: right(s.pick(mk, g), s.who[i + 2], s.oks[i + 2]))
    def words(s, name, L, mk):
        """L = 7 stories: the chart, 2 to finish, 4 to do; mk(story) makes the numbers"""
        x = [s.pick(lambda: mk(t)) for t in L]; return s.type(name, x[0].chart(name), lambda i: word(x[1 + i], 1 - i), lambda i: word(x[3 + i]))
    def out(s, types, ex, info): g = s.slug[1]; return dict(grade=g, cls='g' + g, std=info['ccss'].replace(', ', ' · '), title=info['title'], types=types, exit=ex)


def lessons(): return {}
