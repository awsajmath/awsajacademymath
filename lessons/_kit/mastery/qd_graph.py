"""Mastery Practice: picture graphs, bar graphs, block graphs, tally charts and tables (Kindergarten to Grade 3). The graph is the question:
on each back page 2 graphs are read and on 2 the student draws the bar, the circles, the marks or the number that is missing."""
from qd_base import *
from decimals import summed

DAY = dict(Sun='Sunday', Mon='Monday', Tue='Tuesday', Wed='Wednesday', Thu='Thursday')
class Th:
    """what a graph is about, and its sentences"""
    def __init__(s, title, what, tn, one, many, cats, read, more, total, say, axis=None, low=True): s.title, s.what, s.tn, s.u, s.cats, s.read, s.more, s.total, s.say, s.n, s.low = title, what, tn, (one, many), cats, read, more, total, say, axis or f'Number of {many}', low
    def c(s, c): return c.lower() if s.low else DAY.get(c, c)
def chose(title, what, cats): return Th(title, what, 'Children', 'child', 'children', cats, 'How many children chose {a}?', 'How many {w} children chose {a} than {b}?', 'How many children voted in all?', '{n} {u} chose {a}.')
def did(title, u, verb, cats=('Omar', 'Sara', 'Ali', 'Noor', 'Huda', 'Reem'), what='Name', base=None): return Th(title, what, u.capitalize(), u[:-1], u, list(cats), 'How many ' + u + ' does {a} ' + verb[0] + '?', 'How many {w} ' + u + ' does {a} ' + verb[0] + ' than {b}?', 'How many ' + u + ' are there in all?', '{a} ' + verb[1] + ' {n} {u}.', low=False)
TH = [chose('Favorite fruit', 'Fruit', ['Apple', 'Mango', 'Kiwi', 'Grapes', 'Dates']), chose('Favorite color', 'Color', ['Red', 'Blue', 'Green', 'Pink']), chose('Favorite sport', 'Sport', ['Soccer', 'Tennis', 'Judo', 'Padel']), chose('Favorite animal', 'Animal', ['Horse', 'Cat', 'Fish', 'Camel', 'Bird']),
      did('Books we read', 'books', ('read', 'reads')), did('Shells we find', 'shells', ('find', 'finds')), did('Goals this year', 'goals', ('score', 'scores')), did('Stickers we have', 'stickers', ('have', 'has')), chose('Favorite toy', 'Toy', ['Ball', 'Kite', 'Doll', 'Car']), chose('Favorite snack', 'Snack', ['Nuts', 'Dates', 'Fruit', 'Yogurt']), chose('Favorite subject', 'Subject', ['Math', 'Art', 'Sport', 'Music'])]

UN = lambda g, n: f'{n} {g["u"][0] if n == 1 else g["u"][1]}'
NC = lambda q: (f'{int(q)}' if q % 1 == 0 else 'half a circle' if q < 1 else f'{int(q)} and a half')
def ncir(q): return 'half a circle' if q == .5 else f'{NC(q)} circle' + ('' if q == 1 else 's')
lst = lambda g, V=None: ', '.join(f'{c} {v}' for c, v in zip(g['cats'], V or g['vals']))

class L:
    """one lesson. view = pic, bar, block, tally or table; keys = what 1 circle can be, or the steps of the scale; big = the most circles or lines"""
    def __init__(s, view, keys=(1,), kinds=('read', 'more', 'total'), big=8, n=(3, 4), half=False, views=None, two=None): s.view, s.keys, s.kinds, s.big, s.n, s.half, s.views = view, keys, kinds, big, n, half, views
    def start(s, slug): s.pn = 'picture graph'; s.r = random.Random(slug); s.th = []; s.ki = 0; s.seen = set(); s.who = WHO[:]; s.r.shuffle(s.who)
    def g(s, view=None, small=False, n=None, step=None, odd=None):
        """a new graph; odd = the last thing's bar stops between 2 lines (or ends in half a circle)"""
        r = s.r; view = view or s.view
        if not s.th: s.th = TH[:]; r.shuffle(s.th)
        t = s.th.pop(); s.ki += 1; k = step or s.keys[s.ki % len(s.keys)]; n = n or r.choice(s.n); cats = r.sample(t.cats, n)
        for _ in range(5000):
            m = min(s.big, 6 if view == 'pic' and k > 1 else s.big); v = [r.randint(1, m) for _ in cats]
            if s.half and k % 2 == 0 and (odd if odd is not None else r.random() < .5): j = -1 if odd else r.randrange(n); v[j] = max(1.5, v[j] - .5)
            if len(set(v)) < n or v[-1] < 2 or v[0] < 2 or max(v) < m - 3 or max(v) - min(v) < 2 or small and sum(v) * k > 20 * (1 if k == 1 else 9): continue
            v = [int(x * k) for x in v]
            if view == 'tally' and max(v) < 7: continue
            if tuple(v) in s.seen: continue
            s.seen.add(tuple(v)); break
        else: raise AssertionError(('no graph', view, k))
        top = max(v); top = (-(-top // k) + (1 if view != 'pic' else 0)) * k
        return dict(title=t.title, what=t.what, n=t.n, tn=t.tn, u=t.u, cats=cats, vals=v, step=k, key=k, top=min(top, 10 * k) if top <= 10 * k else top, t=t, view=view)
    # ---- the picture of a graph, plain or with colors
    def pic(s, g, vals=None, table_=False, **k):
        w = g['view']; ex = {q: k[q] for q in ('col', 'hot', 'lab', 'lit') if q in k}
        if w in ('bar', 'block'): return bars(g, vals, table_, block=w == 'block', guide=k.get('guide', ()), scale=k.get('scale', False), **ex)
        if w == 'pic': return picto(g, vals, table_, key=k.get('key', False), cells=k.get('cells', False), **ex)
        V = g['vals'] if vals is None else vals; hot = {i: c for i, c in ex.get('hot', {}).items()} if ex.get('col') else {}
        hot = {i: {B5: BL, O5: OR, HH: OK}.get(c, c) for i, c in hot.items()}
        if w == 'tally': return table(g, [v if i in k.get('lab', ()) or k.get('nums') or table_ else None for i, v in enumerate(g['vals'])], tally=[v or 0 for v in V], lit=ex.get('lit', ()), hot=hot)
        return table(g, V, lit=ex.get('lit', ()), hot=hot)
    def tool(s, g, ask=(), draw=False, **k):
        V = ['?' if i in ask else v for i, v in enumerate(g['vals'])]; a = dict(answers=[g['vals'][i] for i in ask]) if ask else {}; C = [g['t'].c(c) if not g['t'].low else c for c in g['cats']]; w = g['view']
        if w in ('bar', 'block'): return dict(k='barchart', cats=C, vals=V, step=g['step'], max=g['top'], title=g['title'], axis=g['u'][1], **a)
        if w == 'pic': return dict(k='pictogram', mode='picture', cats=C, vals=V, key=g['key'], unit=g['u'][1], icon='circle', title=g['title'], **a)
        if w == 'tally': return dict(k='tally', cats=C, counts=g['vals'], head=g['what'])
        return dict(k='datatable', cols=[g['tn']], rows=C, data=[[v] for v in V], corner=g['what'], title=g['title'], **a)
    # ---- how one number is read
    def how(s, g, i):
        """the steps before "Write the number", with the titles of the chart's cards"""
        c, v, k, w = g['cats'][i], g['vals'][i], g['key'], g['view']
        if w == 'bar': return [f'Read the scale: each line is [[{k}]]', f'Go up, then across: halfway between {v - v % k} and {v - v % k + k}, [[{v}]]' if v % k else f'Go up, then across: [[{v}]]']
        if w == 'block': return [f'Find the name: {c}', f'Count the blocks: [[{v}]]']
        if w == 'table': return [f'Find the row: {c}', f'Go across: [[{v}]]']
        if w == 'tally': return [f'Count the gates: [[{", ".join(str(j) for j in range(5, v + 1, 5)) or 0}]]', f'Count on by 1s: [[{", ".join(str(j) for j in range(v - v % 5 + 1, v + 1)) or "no more"}]]']
        if k == 1: return [f'Find the row: {c}', f'Count the circles: [[{v}]]']
        f = v // k * k; return [f'Read the key: 1 circle is [[{k}]]', f'Count by {k}s: [[{", ".join(str(j) for j in range(k, f + 1, k))}]]' + (f'. Half a circle is [[{k // 2}]]' if v % k else '')]
    def first(s, g, i):
        """the graph with step 1 of the chart done on it"""
        k, w = g['key'], g['view']
        if w == 'bar': return s.pic(g, scale=True)
        if w == 'tally': return s.pic(g, **s.others(g, dict(col=True, hot={i: O5}, lit=(i,))))
        return s.pic(g, key=True) if w == 'pic' and k > 1 else s.pic(g, lit=(i,))
    def one(s, g, i): v = g['vals'][i]; return f'{g["cats"][i]}: [[{v}]]'
    def cv(s, g, i=0, draw=False):
        c, v, w = g['cats'][i], g['vals'][i], g['view']; cu = f'Make a tower of {v} cubes for {c}.' if v < 13 else f'Put {v} counters for {c} in groups of {5 if g["key"] == 5 else 10 if g["key"] == 10 else 2}.'
        return ([cu, 'Do the same for the other names.', 'Look at your towers. Talk about the numbers.'], [f'Put a finger on {c}.', {'pic': 'Move along the row. Count by the key.', 'tally': 'Move along the row. Count the gates by 5s.', 'table': 'Move along the row to the number.'}.get(w, 'Move up to the top. Move across to the number.'), f'Write {v} next to {c}.'])
    def fig(s, g, a, b=None): return [s.pic(g, *a[0:1], **(a[1] if len(a) > 1 else {})) if a else s.pic(g), s.pic(g, **b)]
    # the words for one name
    def q(s, g, i): t = g['t']; return t.read.format(a=t.c(g['cats'][i]))
    def said(s, g, i, n=None): t = g['t']; n = g['vals'][i] if n is None else n; x = t.say.format(a=t.c(g['cats'][i]), n=n, u=t.u[0] if n == 1 else t.u[1]); return x[0].upper() + x[1:]
    # ---- type 1: read
    def read(s, g, i, done=0):
        v = g['vals'][i]; k = g['key']; o = g['cats'][i]
        p = P(s.q(g, i), s.how(g, i) + [f'Write the number: [[w|{UN(g, v)}]]'], UN(g, v), [s.tool(g)], (f'I look at {g["t"].c(o)}. / {dict(bar="The bar stops at " + str(v), block="I count the blocks", pic="I count the circles", tally="I count by 5s", table="I read the number")[g["view"]]}.', s.said(g, i, f'[{v}]')), s.cv(g, i), q=True, done=done)
        s.extra(p, g, i); p['st'] = s.first(g, i); p['fig'] = [s.pic(g, lit=(i,)), s.pic(g, col=True, hot={i: O5}, lab=(i,), guide=(i,), lit=(i,), key=k > 1)]
        return art(p, s.pic(g), s.pic(g, col=True, hot={i: O5}, lab=(i,), guide=(i,), lit=(i,)), str(v), True)
    def extra(s, p, g, i):
        """a second tool: the count by the key, or the number itself"""
        v, k = g['vals'][i], g['key']
        if g['view'] == 'pic' and k > 1 and v % k == 0 and v > k: summed(p, f'{v // k} × {k} =', str(v), s.said(g, i)); p['tools'] += [dict(k='equalgroups', groups=v // k, each=k, total='?'), dict(k='countingstick', step=k, ask=[v // k])]
        elif g['view'] == 'tally' or v <= 20: p['tools'] += [dict(k='tally', n=v, hide=True) if g['view'] == 'tally' else dict(k='numberline', **{'from': 0}, to=10 if v <= 10 else 20, step=1, marks=[v])]
    def most(s, g, hi=True):
        V = g['vals']; i = V.index(max(V) if hi else min(V)); c = g['cats'][i]; b = g['view'] in ('bar', 'block'); w = 'most' if hi else 'fewest'; t = g['t']
        q = f'Which {g["what"].lower()} did the {w} children choose?' if t.low else f'Who {t.say.split(" ")[1]} the {w} {t.u[1]}?'
        p = P(q, [f'Look for the {("tallest" if hi else "shortest") if b else ("longest" if hi else "shortest") if g["view"] in ("pic",) else ("greatest" if hi else "smallest")} {"bar" if g["view"] == "bar" else "tower of blocks" if b else "row" if g["view"] == "pic" else "number"}', f'Read its number: [[{V[i]}]]', f'Write: [[w|{c}]]'], c, [s.tool(g)], (f'I look for the {w}. / I read the name.', f'[{c}] has the {w}.'), s.cv(g, i), q=True)
        p['fig'] = [s.pic(g), s.pic(g, col=True, hot={i: O5}, lab=range(len(V)), lit=(i,))]; return art(p, s.pic(g), s.pic(g, col=True, hot={i: O5}, lab=range(len(V)), lit=(i,)), c, True)
    NAME = dict(bar='bar', block='blocks', pic='circles', tally='tally marks', table='number')
    def empty(s, g, I): return [None if i in I else v for i, v in enumerate(g['vals'])]
    def drawhow(s, g, i, all_=False):
        """the 3 steps of the chart; all_ = the same for every row of the table"""
        c, v, k, w = g['cats'][i], g['vals'][i], g['key'], g['view']; more = ': do every row' if all_ else ''
        if w in ('bar', 'block'): return [f'Read the number: {c} is [[{v}]]', f'Find it on the scale: ' + (f'between {v - v % k} and [[{v - v % k + k}]]' if v % k else f'each line is [[{k}]]'), ('Draw the bar' if w == 'bar' else 'Shade the blocks') + (': do them all' if all_ else f' for {c}: stop at [[{v}]]')]
        if w == 'tally': return [f'Draw gates of 5: {c} has [[{v // 5}]]', f'Draw the other marks: [[{v % 5}]]', f'Check: count to [[{v}]]' + ('. Do every row' if all_ else '')]
        if w == 'table': return [f'Find the row {c}', f'Write [[{v}]] in the empty box']
        return [f'Read the key: 1 circle is [[{k}]]' if k > 1 else f'Read the number: {c} is [[{v}]]', f'Find how many circles: ' + (f'{c}, ' if all_ else '') + f'[[w|{NC(v / k)}]]' if k > 1 else f'Find how many circles: [[{v}]]', 'Draw them in a line' + (more or f': [[w|{ncir(v / k)}]]')]
    def dans(s, g, i):
        v, k, c = g['vals'][i], g['key'], g['cats'][i]; w = g['view']
        return dict(bar=f'{c}: a bar up to {v}.', block=f'{c}: {v} blocks.', table=f'{c}: {v}.', pic=f'{c}: {ncir(v / k)}.', tally=f'{c}: {v // 5} gate{"" if v // 5 == 1 else "s"} and {v % 5} mark{"" if v % 5 == 1 else "s"}. That is {v}.' if v > 4 and v % 5 else f'{c}: {v // 5} gate{"" if v == 5 else "s"}. That is {v}.' if v > 4 else f'{c}: {v} marks.')[w]
    def short(s, g, i): return NC(g['vals'][i] / g['key']) if g['view'] == 'pic' else str(g['vals'][i])
    def verb(s, g, i): c = g['cats'][i]; return dict(bar=f'Draw the bar for {c}.', block=f'Shade the blocks for {c}.', pic=f'Draw the circles for {c}.', tally=f'Draw the tally marks for {c}.', table='Complete the table. Write the missing number.')[g['view']]
    def dfig(s, g, i): return dict(col=True, hot={i: O5}, lab=(i,), guide=(i,), lit=(i,))
    def drawone(s, g, i, done=0, big=True):
        """the words give 1 number, the student draws it"""
        v = g['vals'][i]; E = s.empty(g, (i,)); c = g['cats'][i]
        p = P(f'{s.said(g, i)} {s.verb(g, i)}', s.drawhow(g, i), s.dans(g, i), [s.tool(g)], (f'{s.said(g, i)} / I find {c}.', f'I draw [{s.short(g, i)}].' if g['view'] != 'table' else f'I write [{v}].'), s.cv(g, i), q=True, done=done)
        x = s.again(p, g, i); p['tools'] += x
        if g['view'] == 'tally': p['st'] = s.pic(g, [v // 5 * 5 if j == i else None if e is None else e for j, e in enumerate(E)], col=True, hot={i: O5}, lit=(i,))
        else: p['st'] = s.pic(g, E, cells=True, key=g['key'] > 1, lit=() if g['view'] == 'pic' and g['key'] > 1 else (i,))
        p['fig'] = [s.pic(g, E, cells=True, lit=(i,)), s.pic(g, **s.dfig(g, i))]; return art(p, s.pic(g, E, cells=True), s.pic(g, **s.dfig(g, i)), s.short(g, i), big)
    def again(s, p, g, i):
        """more tools for 1 number: the same number as circles, a tally or a row of a table"""
        v, k, w = g['vals'][i], g['key'], g['view']; C = s.tool(g)['cats'] if w not in ('table',) else s.tool(g)['rows']; c = C[i]
        if w == 'pic' and k > 1:
            x = [dict(k='picturegraph', cats=[c], vals=[v], key=k, unit=g['u'][1], icon='dot')]
            if v % k: p['tools'] = []
            if v % k == 0 and v > k: summed(p, f'{v} ÷ {k} =', str(v // k)); x += [dict(k='equalgroups', groups=v // k, each=k, total=v)]
            return x
        t = dict(k='tally', cats=[c], counts=[v if w == 'pic' else 0], head=g['what']); d = dict(k='datatable', cols=[g['tn']], rows=C, data=[[x] for x in g['vals']], corner=g['what']); q = dict(k='pictogram', mode='picture', cats=[c], vals=[v], key=1, unit=g['u'][1], icon='circle')
        return [d] if v > 20 else [q] if w == 'tally' else [t] if w != 'pic' else [t]
    # ---- how many more
    def more(s, g, a, b, few=False, done=0):
        V = g['vals']; a, b = (a, b) if V[a] > V[b] else (b, a); d = V[a] - V[b]; t = g['t']; x, y = (b, a) if few else (a, b); w = 'fewer' if few else 'more'; ca, cb = g['cats'][a], g['cats'][b]
        p = P(t.more.format(w=w, a=t.c(g['cats'][x]), b=t.c(g['cats'][y])), [f'Read the first number: {s.one(g, a)}', f'Read the second number: {s.one(g, b)}', f'Subtract: {V[a]} − {V[b]} = [[{d}]]'], f'{d} {w}', [s.tool(g)], (f'{ca} has {V[a]}. {cb} has {V[b]}. / I subtract.', f'{V[a]} − {V[b]} = [{d}]. / That is [{d}] {w}.'), s.cv(g, a), q=True, done=done)
        s.sub(p, V[a], V[b]); F = dict(col=True, hot={a: B5, b: O5}, lab=(a, b), guide=(a, b)); p['st'] = s.pic(g, **s.others(g, dict(col=True, hot={a: B5}, lab=(a,), guide=(a,), lit=(a,)))); p['fig'] = [s.pic(g, lit=(a, b)), s.pic(g, **s.others(g, F))]; return art(p, s.pic(g), s.pic(g, **s.others(g, F)), str(d), True)
    def others(s, g, F): F = dict(F); F['hot'] = {i: F['hot'].get(i, '#666' if g['view'] in ('table', 'tally') else '#EDEFF2') for i in range(len(g['vals']))}; return F
    def sub(s, p, A, B, d=None):
        d = A - B; summed(p, f'{A} − {B} =', str(d), f'That is {d} more.'); z = 10 if A <= 10 else 20 if A <= 20 else -(-A // 10) * 10
        p['tools'] += [dict(k='barmodel', mode='compare', a=A, b=B), dict(k='numberline', **{'from': 0}, to=z, step=1 if z < 21 else 10, jumps=[[B, A, f'+{d}']])]
    def addt(s, p, L, fin=''):
        t = sum(L); summed(p, ' + '.join(map(str, L)) + ' =', str(t), fin); p['tools'] += [dict(k='barmodel', mode='partwhole', whole='?', parts=L, answer=t), dict(k='partwhole', whole='?', parts=L, answer=t)]
    def drawmore(s, g, a, b, done=0):
        """b is drawn; a is d more than b: draw a"""
        V = g['vals']; d = abs(V[a] - V[b]); up = V[a] > V[b]; E = s.empty(g, (a,)); ca, cb = g['cats'][a], g['cats'][b]; w = 'more' if up else 'fewer'
        t = g['t']; first = f'{d} {w} {t.u[1] if d > 1 or not up else t.u[0]} chose {t.c(ca)} than {t.c(cb)}.' if t.low else f'{ca} {t.say.split(" ")[1]} {d} {w} {t.u[1]} than {cb}.'
        if t.low and d == 1: first = f'1 {w} child chose {t.c(ca)} than {t.c(cb)}.'
        if not t.low and d == 1: first = f'{ca} {t.say.split(" ")[1]} 1 {w} {t.u[0]} than {cb}.'
        p = P(f'{first} {s.verb(g, a)}', [s.one(g, b), f'{V[b]} {"+" if up else "−"} {d} = [[{V[a]}]]'] + ([s.drawhow(g, a)[-1]]), s.dans(g, a), [], (f'{cb} has {V[b]}. / I {"add" if up else "subtract"} {d}.', f'{ca} has [{V[a]}].'), s.cv(g, b), q=True, done=done)
        z = 10 if max(V[a], V[b]) <= 10 else 20 if max(V[a], V[b]) <= 20 else -(-max(V[a], V[b]) // 10) * 10
        summed(p, f'{V[b]} {"+" if up else "−"} {d} =', str(V[a]), s.said(g, a)); p['tools'] = [dict(k='numberline', **{'from': 0}, to=z, step=1 if z < 21 else 10, jumps=[[V[b], V[a], f'{"+" if up else "−"}{d}']]), dict(k='partwhole', whole='?', parts=[V[b], d], answer=V[a]) if up else dict(k='partwhole', whole=V[b], parts=[d, '?'], answer=V[a])]
        F = s.others(g, dict(col=True, hot={a: O5, b: B5}, lab=(a, b), guide=(a, b))); p['fig'] = [s.pic(g, E, cells=True, lit=(b,)), s.pic(g, **F)]; return art(p, s.pic(g, E, cells=True), s.pic(g, **F), str(V[a]), True)
    # ---- in all
    def total(s, g, two=None, done=0):
        V = g['vals']; I = list(two or range(len(V))); L = [V[i] for i in I]; t = g['t']; T = sum(L); N = [t.c(g['cats'][i]) for i in I]
        q = t.total if not two else (f'How many children chose {N[0]} or {N[1]}?' if t.low else f'Find how many {t.u[1]} {N[0]} and {N[1]} {t.say.split(" ")[1].rstrip("s").replace("ha","have")} in all.')
        p = P(q, [f'Read every number: [[w|{", ".join(map(str, L))}]]', f'Add 2 at a time: {" + ".join(map(str, L))} = [[{T}]]', f'Write the answer: [[w|{UN(g, T)}]]'], f'{" + ".join(map(str, L))} = {T} {t.u[1]}', [s.tool(g)], (f'I read {"each number" if not two else "the 2 numbers"}. / I add.', f'There are [{T}] {t.u[1]}.'), s.cv(g, I[0]), q=True, done=done)
        s.addt(p, L); C = [B5, O5, HH, '#E3D7F3']; F = s.others(g, dict(col=True, hot={i: C[k] for k, i in enumerate(I)}, lab=I)); p['st'] = s.pic(g, **F); p['fig'] = [s.pic(g), s.pic(g, **F)]; return art(p, s.pic(g), s.pic(g, **F), str(T), True)
    def drawtotal(s, g, i, done=0):
        V = g['vals']; E = s.empty(g, (i,)); T = sum(V); R = [v for j, v in enumerate(V) if j != i]; t = g['t']; c = g['cats'][i]
        p = P(f'{T} children voted in all. {s.verb(g, i)}' if t.low else f'There are {T} {t.u[1]} in all. {s.verb(g, i)}', [f'Add the others: {" + ".join(map(str, R))} = [[{sum(R)}]]', f'{T} − {sum(R)} = [[{V[i]}]]', s.drawhow(g, i)[-1]], s.dans(g, i), [], (f'The others make {sum(R)}. / {T} − {sum(R)} = {V[i]}.', f'{c} has [{V[i]}].'), s.cv(g, i), q=True, done=done)
        summed(p, f'{T} − {sum(R)} =', str(V[i]), s.said(g, i)); z = 10 if T <= 10 else 20 if T <= 20 else -(-T // 10) * 10
        p['tools'] = [dict(k='numberline', **{'from': 0}, to=z, step=1 if z < 21 else 10, jumps=[[sum(R), T, f'+{V[i]}']]), dict(k='partwhole', whole=T, parts=[sum(R), '?'], answer=V[i])]
        F = s.others(g, dict(col=True, hot={i: O5, **{j: B5 for j in range(len(V)) if j != i}}, lab=range(len(V)), guide=(i,))); p['fig'] = [s.pic(g, E, cells=True), s.pic(g, **F)]; return art(p, s.pic(g, E, cells=True), s.pic(g, **F), str(V[i]), True)
    # ---- draw from a table
    def drawall(s, g, some=None, done=0):
        V = g['vals']; n = len(V); w = g['view']; k = g['key']; I = range(n) if some is None else some; E = s.empty(g, I)
        q = dict(bar='Draw the bars. Use the table.', block='Shade the blocks. Use the table.', pic='Draw the circles. Use the table.', tally='Draw the tally marks. Use the numbers.', table='')[w]
        X = [NC(v / k) if w == 'pic' else str(v) for v in V]; F = ', '.join(f'{c} {x}' for c, x in zip(g['cats'], X))
        how = s.drawhow(g, 0 if w != 'tally' else V.index(max(V)), True)
        p = P(q, how, F + '.', [s.tool(g)], ('I read a number in the table. / I draw it.', f'{g["cats"][0]} has [{X[0]}]. / {g["cats"][-1]} has [{X[-1]}].'), s.cv(g, 0), q=True, done=done)
        if w == 'pic' and k == 1 or w in ('bar', 'block', 'tally'): pass
        K = s.pic(g, table_=w != 'tally', col=True, hot={i: B5 for i in I}, lab=I, nums=True); p['fig'] = [s.pic(g, E, table_=True, cells=True), K]; A = s.pic(g, E, table_=True, cells=True); return art(p, low(A) if w == 'pic' else A, K, F, True)
    def missing(s, g, i, done=0):
        """1 bar is not drawn yet: what does it need? (the table is over the graph)"""
        V = g['vals']; v, k, w, c = V[i], g['key'], g['view'], g['cats'][i]; E = s.empty(g, (i,)); a = ncir(v / k) if w == 'pic' else str(v)
        q = dict(pic=f'{s.said(g, i)} How many circles does {c} need?', bar=f'1 bar is not done. Find the number for {c}. How high is the {c} bar?', block=f'How many blocks does {c} need?')[w]; tb = w != 'pic'
        how = [f'Look at the table. {c} is [[{v}]]' if tb else f'Find the row {c}. It needs {v}'] + (([f'1 circle is [[{k}]]', (f'{v} ÷ {k} = [[{v // k}]]' if v % k == 0 else f'{v // k} circle{"s" if v // k > 1 else ""} = {v - v % k}. Then {k // 2} more is [[half a circle]]')] if k > 1 else [f'1 circle is 1. Write: [[{a}]]']) if w == 'pic' else [f'Look at the scale. Each line is [[{k}]]', f'Halfway between {v - v % k} and {v - v % k + k}: [[{v}]]' if v % k else f'Write: [[{v}]]'])
        p = P(q, how, a if w == 'pic' else f'At {v}' if w == 'bar' else f'{v} blocks', [s.tool(g)][:tb], (f'{"The table says" if tb else c + " needs"} {v}. / I look at the {"key" if w == "pic" else "scale"}.', f'{c} needs [{a}].' if w == 'pic' else f'The bar stops at [{v}].'), s.cv(g, i), q=True, done=done)
        p['tools'] += s.again(p, g, i) if not tb else [dict(k='datatable', cols=[g['tn']], rows=s.tool(g)['cats'], data=[[x] for x in V], corner=g['what'])]
        if w == 'pic' and k == 1: p['tools'] = [dict(k='picturegraph', cats=[s.tool(g)['cats'][i]], vals=[v], key=1, unit=g['u'][1], icon='dot')] + p['tools']
        K = s.pic(g, table_=tb, col=True, hot={i: O5}, lab=(i,), lit=(i,)); p['fig'] = [s.pic(g, E, table_=tb, cells=True), K]; return art(p, s.pic(g, E, table_=tb, cells=True), K, NC(v / k) if w == 'pic' else str(v), True)
    # ---- is it right, and fix it
    def name(s, g): w = next(w for w in reversed(s.who) if w not in g['cats']); s.who.remove(w); return w
    def slip(s, g, i):
        """a mistake students make when they read the graph: (what is said, why)"""
        v, k, w = g['vals'][i], g['key'], g['view']; c = g['cats'][i]
        if w == 'pic' and k > 1: return math.ceil(v / k), f'counted the circles. 1 circle is {k}'
        if w == 'bar' and k > 1 and v % k == 0: return v // k, f'counted the lines. Each line is {k}'
        if w == 'bar' and v % k: return v - v % k + k, f'read the next line. The bar stops halfway'
        if w == 'tally' and v > 4: return v // 5 + v % 5 if v % 5 else v // 5, 'counted a gate as 1. A gate is 5'
        j = next(j for j in range(len(g['vals'])) if j != i); j = (i + 1) % len(g['vals']); return g['vals'][j], f'read {g["cats"][j]}, not {c}'
    def right(s, g, i, ok, done=0):
        w = s.name(g); v = g['vals'][i]; x, why = s.slip(g, i); y = f'{w} is right.' if ok else f'{w} {why}.'; said = v if ok else x
        sd = s.said(g, i, said); sd = sd if not g['t'].low else sd[0].lower() + sd[1:]
        p = P(f'{w} says {sd} Is {w} right?', [f'Read it yourself: [[{v}]]', f'Compare: is {said} right? [[{"Yes" if ok else "No"}]]', 'Say why: [[w|' + ('The 2 numbers are the same.' if ok else y) + ']]'], f'{"Yes" if ok else "No"}. It is {v}. ' + (y.split('. ')[1] if '. ' in y else y), [s.tool(g)], ('I read the graph myself. / Then I compare.' if g['view'] not in ('table', 'tally') else 'I read the row myself. / Then I compare.', f'It is [{v}]. / {w} is [{"right" if ok else "not right"}].'), s.cv(g, i), q=True, done=done)
        F = dict(col=True, hot={i: O5}, lab=(i,), guide=(i,), lit=(i,)); p['st'] = s.pic(g, **F); p['fig'] = [s.pic(g, lit=(i,)), s.pic(g, **F)]; return art(p, s.pic(g), s.pic(g, **F), str(v), True)
    def fix(s, g, i, done=0):
        """1 bar was drawn too short: find it, draw the part that is missing"""
        V = g['vals']; v, k, w = V[i], g['key'], g['view']; c = g['cats'][i]; W = V[:]; q = math.ceil(v / k); W[i] = max(1, q - (2 if q > 3 else 1)) * k; d = v - W[i]; who = s.name(g)
        P_ = dict(pic='row', bar='bar', block='tower')[w]; Q = f'{who} made 1 {P_} too {"short" if w != "block" else "low"}. Draw the part that is missing.'
        more = f'Draw {ncir(d / k)} more' if w == 'pic' else f'Draw {d} more' + (' blocks' if w == 'block' else '')
        end = f'{c}: {ncir(v / k)}.' if w == 'pic' else f'{c}: a bar up to {v}.' if w == 'bar' else f'{c}: {v} blocks.'
        p = P(Q, [f'Check each {P_} with the table. The mistake is [[w|{c}]]', f'The table says [[{v}]]. The graph shows [[{W[i]}]]', (f'Make it [[w|{ncir(v / k)}]]' if w == 'pic' else f'Draw the {c} bar up to [[{v}]]' if w == 'bar' else f'Draw blocks up to [[{v}]]')], end, [s.tool(g)], (f'I check each {P_}. / {c} is not right.', f'I make {c} [{s.short(g, i)}].'), s.cv(g, i), q=True, done=done)
        K = s.pic(g, table_=True, col=True, hot={i: O5}, lab=(i,), lit=(i,)); summed(p, f'{W[i]} + {d} =', str(v)); p['fig'] = [s.pic(g, W, table_=True), K]; 
        if w != 'pic' or k == 1: p['tools'] = [dict(k='numberline', **{'from': 0}, to=10 if v <= 10 else 20 if v <= 20 else -(-v // 10) * 10, step=1 if v < 21 else 10, jumps=[[W[i], v, f'+{d}']]), dict(k='barmodel', mode='partwhole', whole='?', parts=[W[i], d], answer=v)]
        else: A, D = W[i] // k, v // k - W[i] // k; summed(p, f'{A} + {D} =', str(v // k)); p['tools'] = [dict(k='numberline', **{'from': 0}, to=10, step=1, jumps=[[A, A + D, f'+{D}']]), dict(k='barmodel', mode='partwhole', whole='?', parts=[A, D], answer=A + D)]
        return art(p, s.pic(g, W, table_=True), K, s.short(g, i), True)

    # ---- the anchor charts: 3 steps, each with the graph in color
    def chart(s, kind, g=None):
        w = s.view if g is None else g['view']; r = s.r
        if g is None: g = s.g(w, n=3, small=True)
        V, C, k, t = g['vals'], g['cats'], g['key'], g['t']; i = r.randrange(3); v, c = V[i], C[i]; O3 = {j: '#EDEFF2' if w not in ('table', 'tally') else '#666' for j in range(3)}; eq = lambda n: UN(g, n)
        B = '#111'
        if kind == 'read':
            q = s.q(g, i); hot = {**O3, i: O5}; a = dict(col=True, hot=hot, lit=(i,)); say = f'{s.said(g, i)}'
            if w == 'pic' and k > 1:
                f = v // k * k; cd = [('Read the key', f'1 circle is {{y:{eq(k)}}}. It is not 1.', s.pic(g, key=True, col=True, hot=O3)), (f'Count by {k}s', f'Go along the {{o:{c}}} row: {{o:{", ".join(map(str, range(k, f + 1, k)))}}}.' + (f' Half a circle is {{o:{k // 2}}} more.' if v % k else ''), s.pic(g, **a))]
                bad = f'{c} has {ncir(v / k)}, but it is not {NC(v / k)} {t.u[1]}. Use the key.'; ti = f'Read a {s.pn}'
            elif w == 'pic': cd = [('Find the row', f'The question is about {{o:{c}}}. Put your finger on {{y:{c}}}.', s.pic(g, lit=(i,))), ('Count the circles', f'Count: {{o:{", ".join(map(str, range(1, v + 1)))}}}.', s.pic(g, **a))]; bad = f'Stay in the {c} row. Do not count the row next to it.'; ti = f'Read a {s.pn}'
            elif w == 'bar': cd = [('Read the scale', f'The numbers go up by {{y:{k}s}}.' if k > 1 else 'The numbers go up by {y:1s}.', s.pic(g, scale=True, col=True, hot=O3)), ('Go up, then across', f'Go to the top of the {{o:{c}}} bar. Go across to the {{r:scale}}.' + (f' It is halfway between {v - v % k} and {v - v % k + k}.' if v % k else ''), s.pic(g, guide=(i,), **a))]; bad = (f'Each line is {k}, not 1. Do not count the lines.' if k > 1 else 'Go to the top of the bar. Do not read the middle of the bar.'); ti = 'Read a bar graph'
            elif w == 'block': cd = [('Find the name', f'The question is about {{y:{c}}}.', s.pic(g, lit=(i,))), ('Count the blocks', f'Count up: {{o:{", ".join(map(str, range(1, v + 1)))}}}.', s.pic(g, **a))]; bad = f'1 block is 1 {t.u[0]}. Start at the bottom.'; ti = 'Read a block graph'
            elif w == 'tally':
                i = V.index(max(V)); v, c = V[i], C[i]; a = dict(col=True, hot={**O3, i: O5}, lit=(i,)); q = s.q(g, i); say = s.said(g, i); m = v // 5 * 5
                cd = [('Count the gates', f'1 {{o:gate}} is {{o:5}}. Count by 5s: {{o:{", ".join(map(str, range(5, v + 1, 5)))}}}.', s.pic(g, **a)), ('Count on by 1s', (f'Count the other marks: {{r:{", ".join(map(str, range(m + 1, v + 1)))}}}.' if v % 5 else 'There are no other marks.'), eqp([[(m, OR), ('+', B), (v % 5, RE)], [('=', B), (v, BL, 1)]]))]; bad = 'A gate has 5 marks. The mark across counts too.'; ti = 'Read a tally chart'
            else: cd = [('Find the row', f'The question is about {{y:{c}}}.', s.pic(g, lit=(i,))), ('Go across', f'Move your finger across to {{o:{v}}}.', s.pic(g, **a))]; bad = f'Stay in the same row. The number next to {C[(i + 1) % 3]} is for {C[(i + 1) % 3]}.'; ti = 'Read a table'
            cd.append(('Write the number', f'{{y:{eq(v)}}}. {{g:✓}}', eqp([[(c, B)], [(eq(v), OR, 1)]])))
            return chart(ti, q, cd, bad, f'“{say}”')
        if kind == 'more':
            a = V.index(max(V)); b = V.index(min(V)); d = V[a] - V[b]
            q = t.more.format(w='more', a=t.c(C[a]), b=t.c(C[b])); f = lambda *I: s.pic(g, col=True, hot={**O3, **{j: B5 if j == a else O5 for j in I}}, lab=I, guide=I, lit=I[-1:])
            cd = [('Read the first number', f'{C[a]} has {{b:{V[a]}}}.' + (f' (1 circle is {k}.)' if w == 'pic' and k > 1 else ''), f(a)), ('Read the second number', f'{C[b]} has {{o:{V[b]}}}.', f(a, b)), ('Subtract', f'How many more? Find the {{y:difference}}. {{g:✓}}', eqp([[(V[a], BL), ('−', B), (V[b], OR)], [('=', B), (d, GR, 1)]]))]
            return chart('How many more?', q, cd, f'The answer is not {V[a]}. We do not add. We find the difference.', f'“{V[a]} is {d} more than {V[b]}.”')
        if kind == 'total':
            hot = {0: B5, 1: O5, 2: HH}; T = sum(V); co = [BL, OR, GR]
            cd = [('Read every number', f'{C[0]} {{b:{V[0]}}}, {C[1]} {{o:{V[1]}}}, {C[2]} {{g:{V[2]}}}.', s.pic(g, col=True, hot=hot, lab=(0, 1, 2), nums=True)), ('Add 2 at a time', f'First {{b:{V[0]}}} + {{o:{V[1]}}} = {V[0] + V[1]}. Then {V[0] + V[1]} + {{g:{V[2]}}} = {{y:{T}}}.', eqp([[(V[0], BL), ('+', B), (V[1], OR), ('=', B), (V[0] + V[1], B)], [(V[0] + V[1], B), ('+', B), (V[2], GR), ('=', B), (T, B, 1)]])), ('Write the answer', f'{{y:{UN(g, T)}}} in all. {{g:✓}}', eqp([[(UN(g, T), B, 1)]]))]
            return chart('How many in all?', t.total, cd, 'Add every ' + dict(pic='row', bar='bar', block='tower', tally='row', table='row')[w] + '. Do not forget one.' + (f' 1 circle is {k}.' if w == 'pic' and k > 1 else ''), f'“{T} {t.u[1]} in all.”')
        if kind == 'draw':
            i = 1; v, c = V[1], C[1]; E = s.empty(g, (0, 1, 2)); E1 = s.empty(g, (1, 2)); x = ncir(v / k)
            if w == 'pic': cd = [('Read the key' if k > 1 else 'Read the number', f'1 circle is {{y:{eq(k)}}}. {c} is {{o:{v}}}.', s.pic(g, E, table_=True, key=True, lit=(1,))), ('Find how many circles', (f'{{o:{v}}} ÷ {{y:{k}}} = {{r:{v // k}}}' if v % k == 0 else f'{v // k * k} ÷ {k} = {v // k}. Then {k // 2} more is half a circle.') if k > 1 else f'1 circle for each one: {{r:{v} circles}}.', eqp([[(v, OR), ('÷', B), (k, B, 1)], [('=', B), (v // k if v % k == 0 else NC(v / k), RE)]]) if k > 1 else eqp([[(eq(v), OR)], [('=', B), (x, RE)]])), ('Draw them in a line', f'Start next to the name. Leave no gaps. {{g:✓}}', s.pic(g, [None, v, None], cells=True, col=True, hot={1: O5}, lab=(1,)))]; bad = (f'Do not draw {v} circles. 1 circle is {k}.' if k > 1 else 'Make the circles the same size. Then the longest row has the most.'); ti = f'Draw a {s.pn}'; say = f'“{c} is {v}. I draw {x}.”'
            elif w == 'tally':
                i = V.index(max(V)); v, c = V[i], C[i]; m = v // 5; cd = [('Draw gates of 5', f'Draw 4 marks. The {{r:5th}} mark goes across. {c} needs {{o:{m} gate{"s" if m > 1 else ""}}}.', eqpt([(m * 5, OR)])), ('Draw the other marks', f'{m * 5} and {{r:{v % 5}}} more make {{o:{v}}}.' if v % 5 else 'There are no more marks.', eqpt([(m * 5, OR), (v % 5, RE)])), ('Check', f'Count: {{g:{", ".join(map(str, list(range(5, v + 1, 5)) + list(range(m * 5 + 1, v + 1))))}}}. {{g:✓}}', s.pic(g, col=True, hot={**O3, i: O5}, lab=(i,), lit=(i,)))]
                return chart('Draw tally marks', f'{c} {v}', cd, 'The 5th mark goes across the 4 marks. Do not draw 5 marks in a line.', f'“{v} is {m} gate{"s" if m > 1 else ""} and {v % 5} mark{"" if v % 5 == 1 else "s"}.”')
            else:
                bl = w == 'block'; cd = [('Read the number', f'The table says {{y:{c}}} is {{o:{v}}}.', s.pic(g, E, table_=True, lit=(1,))), ('Find it on the scale', f'Go up to {{r:{v}}}.' + (f' It is halfway between {v - v % k} and {v - v % k + k}.' if v % k else f' Each line is {k}.' if k > 1 else ''), s.pic(g, [None, v, None], col=True, hot={1: '#fff'}, guide=(1,), lab=(1,))), ('Shade the blocks' if bl else 'Draw the bar', ('Start at the bottom. Stop at {o:%d}. {g:✓}' if bl else 'Start at 0. Stop at {o:%d}. {g:✓}') % v, s.pic(g, [None, v, None], col=True, hot={1: O5}, lab=(1,)))]
                bad = 'Shade 1 block for each one. Do not leave a gap.' if bl else f'Each line is {k}, not 1.' if k > 1 else 'Every bar starts at 0. All the bars are the same width.'; ti = 'Shade a block graph' if bl else 'Draw a bar graph'; say = f'“{c} is {v}. I {"shade" if bl else "draw the bar"} up to {v}.”'
            return chart(ti, f'{c} {v}', cd, bad, say)
        if kind == 'fix':
            x, why = s.slip(g, i)
            if w == 'tally': i = V.index(max(V)); v, c = V[i], C[i]; x, why = s.slip(g, i)
            sd = s.said(g, i, x); sd = sd if not t.low else sd[0].lower() + sd[1:]; z = [(('Look at the ' + dict(bar='scale', pic='key', block='blocks', tally='gates', table='row')[w])), f'']
            cd = [('Read it yourself', f'Read the ' + dict(tally='tally chart', table='table').get(w, 'graph') + f' first. {c} is {{o:{v}}}.', s.pic(g, col=True, hot={**O3, i: O5}, lab=(i,), lit=(i,), guide=(i,))), ('Compare', f'Dana says {{r:{x}}}. I say {{o:{v}}}. They do not match.', eqp([[('Dana', B), (x, RE, 1), ('✗', RE)], [('Me', B), (v, OR, 1), ('✓', GR)]])), ('Say why', f'{{r:Dana {why}.}}', s.pic(g, col=True, hot={**O3, i: O5}, lit=(i,), key=w == 'pic' and k > 1, scale=w == 'bar'))]
            return chart('Is it right?', f'Dana says {sd}', cd, 'Do not just say yes. Count or read it yourself.', f'“{s.said(g, i)} Dana is not right.”')

    # ---- a whole type: 2 to finish, 4 on your own (2 to read, 2 to draw)
    def type_(s, kind, view=None):
        G_ = lambda **k: s.g(view, **k); r = s.r; pick = lambda g, n=1: r.sample(range(len(g['vals'])), n); odd = s.half
        name = dict(read='Read the graph', more='How many more?', total='How many in all?', draw='Draw the graph', fix='Is it right?')[kind]; vw = view or s.view
        if vw in ('table', 'tally') and kind in ('read', 'draw'): name = dict(table='Read the table', tally='Count and draw tally marks')[vw]
        if vw in ('pic', 'bar', 'block') and kind in ('read', 'draw'): name = f'{kind.capitalize() if vw != "block" or kind == "read" else "Shade"} a ' + dict(pic=s.pn, bar='bar graph', block='block graph')[vw]
        a = lambda f, **k: (lambda g: f(g, *pick(g, 1)))(G_(**k)); b = lambda f, **k: (lambda g: f(g, *pick(g, 2)))(G_(**k)); last = lambda f, **k: (lambda g: f(g, len(g['vals']) - 1))(G_(**k)); far = lambda f, **k: (lambda g: f(g, *s.apart(g)))(G_(**k))
        o = lambda q: dict(odd=q) if s.half else {}
        if kind == 'read': F = [a(lambda g, i: s.read(g, i, 1)), last(s.read, **o(True))]; O = [s.most(G_(), r.random() < .5) if s.keys[-1] < 3 else a(s.read), last(s.read, **o(True)), a(s.drawone, **o(False)), last(s.drawone, **o(True))]
        if kind == 'more': F = [far(lambda g, i, j: s.more(g, i, j, done=1)), far(s.more)]; O = [far(s.more), far(lambda g, i, j: s.more(g, i, j, True)), far(s.drawmore), far(lambda g, i, j: s.drawmore(g, j, i))]
        if kind == 'total': F = [s.total(G_(small=True, n=3), done=1), s.total(G_(small=True))]; O = [s.total(G_(small=True, n=3)), s.total(G_(small=True, n=4)), a(s.drawtotal, small=True, n=3), a(s.drawtotal, small=True, n=3 if s.keys == (1,) else 4)]
        if kind == 'draw':
            if vw == 'tally': F = [a(lambda g, i: s.drawone(g, g['vals'].index(max(g['vals'])), 1)), s.drawall(G_())]; O = [a(lambda g, i: s.read(g, g['vals'].index(max(g['vals'])))), last(s.read), s.drawall(G_(n=3)), s.drawall(G_())]
            else: F = [last(lambda g, i: s.drawone(g, i, 1), **o(False)), s.drawall(G_(**o(True)))]; O = [last(s.missing, **o(False)), last(s.missing, **o(True)), s.drawall(G_(n=3)), s.drawall(G_(**o(True)))]
        if kind == 'fix':
            f = s.fix if vw not in ('tally', 'table') else None; ne = lambda q, **k: (lambda g: q(g, max((j for j in range(len(g['vals'])) if g['vals'][j] % g['key'] == 0), key=lambda j: g['vals'][j])))(G_(**k))
            F = [ne(lambda g, i: s.right(g, i, False, 1)), a(lambda g, i: s.right(g, i, True))]; O = [a(lambda g, i: s.right(g, i, True)), ne(lambda g, i: s.right(g, i, False))] + ([ne(f, **o(False)), ne(f, **o(False))] if f else [ne(s.redo), ne(s.redo)])
        return dict(name=name, chart=s.chart(kind) if not view else s.chart(kind, s.g(view, n=3, small=True)), finish=F, own=O)
    def apart(s, g): I = sorted(range(len(g['vals'])), key=lambda i: -g['vals'][i]); return I[0], I[s.r.randrange(1, len(I))]
    def redo(s, g, i):
        """a tally drawn wrong: draw it right"""
        p = s.drawone(g, i); w = s.name(g); v = g['vals'][i]; c = g['cats'][i]; m = v - (1 if v % 5 else 2); E = g['vals'][:]; E[i] = m
        p['prompt'] = f'{s.said(g, i)} {w} drew {m} marks. Fix the marks for {c}.'; k = ', '.join(map(str, range(m + 1, v + 1)))
        p['how'] = [f'Count the marks for {c}: [[{m}]]', f'{v} − {m} = [[{v - m}]] more', f'Draw {v - m} more. Count on: [[{k}]]']; summed(p, f'{m} + {v - m} =', str(v), s.said(g, i))
        p['tools'] = [dict(k='barmodel', mode='partwhole', whole='?', parts=[m, v - m], answer=v), dict(k='numberline', **{'from': 0}, to=10 if v <= 10 else 20, step=1, jumps=[[m, v, f'+{v - m}']])]; p['say'] = (f'I count {m} marks. / I need {v}.', f'I draw {v - m} more. / Now there are [{v}].')
        p['fig'] = [s.pic(g, E, lit=(i,)), p['fig'][1]]; return art(p, s.pic(g, E), p['key'], str(v), True)
    def lesson(s, slug, info):
        s.start(slug); T = [s.type_(k, *([s.views[j]] if s.views else [])) for j, k in enumerate(s.kinds)]; v0 = s.views[0] if s.views else None; g = s.g(v0); e1 = s.read(g, s.r.randrange(len(g['vals'])))
        g2 = s.g(s.views[1] if s.views else None); e2 = s.drawone(g2, len(g2['vals']) - 1); h = slug[1]
        return dict(grade=h, cls='g' + h, std=info['ccss'].replace(', ', ' · '), title=info['title'], types=ticked(T), exit=[e1, e2])

def eqpt(L, H=130):
    """big tally marks"""
    o, x = '', 0
    for n, c in L: d, e = gates(x + 6, H / 2, n, 44, c, 4); o += f'<g>{d}</g>'; x = e + 14 if n % 5 else e + 12
    W = max(x, 60); k = min(1.5, 200 / W); return svg(H, f'<g transform="translate({110 - W * k / 2:.1f} {H / 2 * (1 - k):.1f}) scale({k:.2f})">{o}</g>')

LIST = {'g1-draw-pictograms-1-1': L('pic', (1,), ('draw', 'more', 'fix'), 7), 'g1-interpret-pictograms-1-1': L('pic', (1,), ('read', 'more', 'total'), 7), 'g1-block-diagrams': L('block', (1,), ('read', 'draw', 'more'), 9),
        'g1-draw-pictograms-2-5-and-10': L('pic', (2, 5, 10), ('draw', 'total', 'fix'), 6, half=True), 'g1-interpret-pictograms-2-5-and-10': L('pic', (2, 5, 10), ('read', 'more', 'total'), 6, half=True),
        'g1-tables': L('table', (1,), ('read', 'more', 'total'), 10), 'g1-make-tally-charts': L('tally', (1,), ('draw', 'more', 'fix'), 14),
        'g2-draw-bar-charts': L('bar', (1, 2), ('draw', 'more', 'fix'), 8, half=True), 'g2-interpret-bar-charts': L('bar', (1, 2, 5), ('read', 'more', 'total'), 8, half=True),
        'g2-draw-pictograms': L('pic', (2, 5, 10), ('draw', 'more', 'fix'), 7, half=True), 'g2-interpret-pictograms': L('pic', (2, 5, 10), ('read', 'more', 'total'), 7, half=True),
        'g2-collect-and-represent-data': L('tally', (1,), ('draw', 'draw', 'total'), 9, views=['tally', 'pic', 'bar']),
        'g3-interpret-charts': L('bar', (2, 5, 10), ('read', 'read', 'more'), 7, half=True, views=['pic', 'bar', 'bar']), 'g3-draw-scaled-picture-and-bar-graphs': L('pic', (2, 5, 10), ('draw', 'draw', 'fix'), 7, half=True, views=['pic', 'bar', 'pic'])}
def lessons(): I = index(); return {k: v.lesson(k, I[k]) for k, v in LIST.items()}
