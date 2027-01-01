"""Mastery Practice for Pre-K: 2D shapes. Find and name them, the same and different, shapes around us, turn them, choose one for a job (7 lessons)."""
from ps_kit import *

WHY = dict(circle='It is round', triangle='It has 3 sides', square='It has 4 sides, all the same', rectangle='It has 2 long and 2 short sides', hexagon='It has 6 sides')
RU = dict(circle='A circle is round.', triangle='A triangle has 3 sides.', square='A square has 4 sides, all the same.', rectangle='A rectangle has 2 long sides and 2 short sides.')
ASK = dict(circle='Is it round?', triangle='Does it have 3 sides?', square='Are all 4 sides the same?', rectangle='Are 2 sides long and 2 short?')
HOW1 = dict(circle='A circle is [[round]].', triangle='A triangle has [[3]] sides.', square='A square has [[4]] sides.', rectangle='A rectangle has [[2]] long sides.')
an_ = lambda n, w: f'the {w}' if n == 1 else f'the {n} {pls(w)}'
def fnd(L, w, act='circle', done=0, q=''):
    """find one kind of shape"""
    hit = [i for i, n in enumerate(L) if base(n) == w]; a = an_(len(hit), w); do = 'Color' if act == 'color' else 'Circle'
    return pick(q or (f'{do} {a}.' if act == 'color' or w != 'circle' else f'Find {a}. Put a ring on {"it" if len(hit) == 1 else "them"}.'), L, hit, [base(n) for n in L], RU[w], a, [HOW1[w], f'{do} {a}.'], ASK[w], [pls(w), 'other shapes'], WHY, act, done,
                make=(['Touch the shape.', 'Go around it with a finger.', f'{do} {a}.'], ['Look at each shape.', ASK[w], f'{do} {a}.']))
def four(L, act='circle', done=0):
    hit = [i for i, n in enumerate(L) if NS[base(n)] == 4]; do = 'Color' if act == 'color' else 'Circle'; a = f'the {len(hit)} shapes'
    return pick(f'{do} the shapes with 4 sides.', L, hit, [base(n) for n in L], 'Squares and rectangles have 4 sides.', a, ['Count the sides: [[1, 2, 3, 4]]', f'{do} {a}.'], 'Does it have 4 sides?', ['4 sides', 'other shapes'], WHY, act, done)
def dots(w, x=110, y=66, z=104, join=False):
    """dots to join; the side is drawn when join"""
    s = S(w); p = s.at(x, y, z); return svg(132, (s.draw(x, y, z, fill=L5, sides=len(p), num=False) if join else '') + ''.join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="6" fill="#111"/>' for a, b in p))
def drw(w, done=0):
    """join the dots"""
    k = NS[w]; a = f'a {w}'; return pic(f'Join the dots. Draw {a}.', dots(w), dots(w, join=True), ['Start at 1 dot.', 'Go from dot to dot.', f'Count the sides: [[{k}]]'], f'It is {a}. It has {k} sides.', w, [dict(k='shapes2d', shapes=[dict(name=w)], show=['sides'])], RU[w], f'It is a [{w}].', ([f'Take {k} sticks.', 'Join the ends.', f'It is {a}.'], ['Look at the dots.', 'Join them with straight lines.', f'It is {a}.']), done)
def circ1():
    f = lambda k: svg(132, (D('circle', 110, 66, 120, L5) if k else '') + (f'<circle cx="110" cy="66" r="51.6" fill="none" stroke="#777" stroke-width="3" stroke-dasharray="3 7"/>' if not k else '') + '<circle cx="110" cy="14.4" r="6" fill="#111"/>')
    return pic('Trace the circle.', f(0), f(1), ['Start at the dot.', 'Go all the way around.', 'A circle is [[round]].'], 'It is a circle. It is round.', 'circle', [dict(k='shapes2d', shapes=[dict(name='circle')], show=['sides'])], RU['circle'], 'It is a [circle].', (['Take a plate.', 'Go around it with a finger.', 'It is a circle.'], ['Look at the dot.', 'Go around.', 'Stop at the dot.']))
def mark(w, z=88, h=110):
    s = S(w); k = NS[w]
    if not k: return svg(h, D(w, 110, h / 2, z, LB) + f'<path d="M{110 - 32} {h / 2 + 5}A32 32 0 1 1 {110 + 4} {h / 2 + 32}" fill="none" stroke="{OR}" stroke-width="4"/><path d="M{110 - 6} {h / 2 + 31}l14 -7v14z" fill="{OR}"/>')
    return svg(130, s.draw(110, 66 + (6 if w == 'triangle' else 0), z if w == 'rectangle' else 78, fill=LB, sides=k))
def chF(w, L, say2=''):
    hit = [i for i, n in enumerate(L) if base(n) == w]; k = NS[w]; a = an_(len(hit), w); c2 = 'It is {o:round}.' if not k else f'Count: {{o:{upto(k)}}}.'
    return ch(f'Find {a}', f'Where {"is" if len(hit) == 1 else "are"} {a}?', [('Look', 'Look at all the shapes.', show(L)), ('Touch' if not k else 'Count', c2, mark(w)), ('Circle', f'Put a {{g:ring}} on {"it" if len(hit) == 1 else "them"}.', show(L, hit, lit=hit))], {'circle': 'A circle has <b>no</b> straight sides.', 'triangle': 'A turned triangle is <b>still</b> a triangle.', 'square': 'A rectangle has 2 <b>long</b> sides. It is not a square.', 'rectangle': 'All the sides of a square are the <b>same</b>.'}[w], say2 or f'This is a {w}. {"It is round." if not k else f"It has {k} sides."}')

# ---------------------------------------------------------------- the same and different
def odd(L, done=0):
    n = [base(x) for x in L]; i = next(i for i, x in enumerate(n) if n.count(x) == 1); o = next(x for x in n if x != n[i]); a = f'the {n[i]}'
    return pick('Circle the one that is different.', L, [i], n, f'{RU[n[i]]} / The others are {pls(o)}.', a, [f'The others are {pls(o)}: [[{len(L) - 1}]]', f'Circle {a}.'], f'Is it a {o}?'.replace(f'Is it a {o}?', 'Is it different?'), ['different', 'the same'], WHY, 'circle', done, tools=[dict(k='matchline', a=2, b=2, kind_a='counter', kind_b='counter', work=dict(do='odd', of=[toolname(x, 0) for x in L], names=n, i=i, same=pls(o), fin=f'Circle [{a}].', wh=RU[n[i]], echo=f'<b>{cap(a)}</b> is different.', eq='Different:', res=a))])
def same2(L, R, done=0):
    """join the 2 that are the same shape"""
    nl = [base(x) for x in L]; nr = [base(x) for x in R]; to = [nr.index(x) for x in nl]; T = lambda M, k: [f'{COL[(i + k) % 4]} {base(x)}' for i, x in enumerate(M)]
    return join('Join the shapes that are the same.', L, R, to, nl, nr, None, 'The same shape can be big, small or turned.', [f'{WHY[x].replace("It is", f"The {x} is").replace("It has", f"The {x} has")}' for x in nl], done, T(L, 0), T(R, 2), h=176 if len(L) > 2 else 140, z=52 if len(L) > 2 else 62)
def chOdd(): L = ['triangle', 'triangle', 'circle']; return ch('Which one is different?', '1 shape is not like the others.', [('Look', 'What do you see?', show(L)), ('Same', 'These 2 are {o:the same}.', show(L, col={0: LO, 1: LO})), ('Different', 'The {b:circle} is different.', show(L, [2], col={2: LB}))], 'Look at the <b>shape</b>, not the size.', 'The circle is different. It is round.')
def chSame(): L, R, to = ['circle', 'triangle'], ['triangle@180', 'circle'], [1, 0]; g = lambda k: lines_(L, R, to, k, h=130, zl=58, zr=58); return ch('Join the same', 'Circle to circle. Triangle to triangle.', [('Look', 'Start on the left.', g(0)), ('Join', '{b:Circle} to {b:circle}.', g(1)), ('Join', '{o:Triangle} to {o:triangle}.', g(2))], 'A turned triangle is <b>still</b> a triangle.', 'The circle is the same as this circle.')

# ---------------------------------------------------------------- shapes around us
THING = dict(button='circle', plate='circle', coin='circle', clock='circle', wheel='circle', cookie='circle', orange='circle', tent='triangle', slice='triangle', hat='triangle', sail='triangle', door='rectangle', book='rectangle', window='square', brick='rectangle')
NM = {'slice': 'pizza slice', 'hat': 'party hat', 'bear': 'teddy', 'tin': 'can'}; nm = lambda n: NM.get(base(n), base(n))
def around(L, w, act='circle', done=0):
    hit = [i for i, n in enumerate(L) if THING[n] == w]; N = [nm(n) for n in L]; a = ands([f'the {N[i]}' for i in hit]); do = 'Color' if act == 'color' else 'Circle'; wh = {N[i]: WHY[THING[n]].replace('It has 4 sides, all the same', 'It has 4 sides').replace('It has 2 long and 2 short sides', 'It has 4 sides') for i, n in enumerate(L)}
    return pick(f'{do} the {"thing that looks" if len(hit) == 1 else "things that look"} like a {w}.', L, hit, N, f'{RU[w]} / I look for this shape.', a, [HOW1[w], f'{do} [[{len(hit)}]] {"thing" if len(hit) == 1 else "things"}.'], ASK[w], [f'like a {w}', 'other shapes'], wh, act, done)
def toshape(L, R, done=0):
    to = [R.index(THING[n]) for n in L]; N = [nm(n) for n in L]; return join('Join each thing to its shape.', L, R, to, N, R, None, 'I look at the outside of the thing.', [f'The {N[i]} {"is round" if THING[n] == "circle" else f"has {NS[THING[n]]} sides"}' for i, n in enumerate(L)], done, h=176 if len(L) > 2 else 140, z=52 if len(L) > 2 else 64)
def chAround(): L = ['button', 'tent', 'plate']; return ch('Find circles around us', 'Which things look like a circle?', [('Look', 'Look at the outside.', show(L)), ('Touch', 'Go around. It is {o:round}.', svg(110, D('button', 110, 55, 92) + f'<circle cx="110" cy="55" r="39" fill="none" stroke="{OR}" stroke-width="6"/>')), ('Circle', 'Put a {g:ring} on them.', show(L, [0, 2], lit=[0, 2]))], 'The tent has <b>3 sides</b>. It is not a circle.', 'The button looks like a circle.')
def chTo(): L, R, to = ['cookie', 'slice'], ['triangle', 'circle'], [1, 0]; g = lambda k: lines_(L, R, to, k, h=130, zl=60, zr=58); return ch('Join thing and shape', 'What shape is the cookie?', [('Look', 'Look at the outside.', g(0)), ('Round?', 'The {b:cookie} is round.', g(1)), ('3 sides?', 'The {o:pizza slice} has 3 sides.', g(2))], 'Look at the <b>outside</b>, not at the small parts.', 'The cookie looks like a circle.')

# ---------------------------------------------------------------- turn a shape, fit a shape
def hole(w, x=110, y=48, z=74): return S(base(w), *([int(w.split('/')[1].split('@')[0])] if '/' in w else [0]), int(w.split('@')[1]) if '@' in w else 0).draw(x, y, z, fill='#ddd', w=2.4, ink='#111').replace('stroke="#111"', 'stroke="#111" stroke-dasharray="7 5"') if w != 'circle' else f'<circle cx="{x}" cy="{y}" r="{z / 2}" fill="#ddd" stroke="#111" stroke-width="2.4" stroke-dasharray="7 5"/>'
def fits(w, L, done=0, turned=False):
    """w = the space (with its turn); L = the shapes to choose from"""
    i = next(i for i, n in enumerate(L) if base(n) == base(w)); N = [base(n) for n in L]; a = f'the {N[i]}'; f = lambda k: svg(176, (D(w, 110, 44, 74, L5) if k else hole(w, y=44)) + g_(0, 82, body(show(L, [i] if k else []))))
    k = NS[base(w)]; r = 'The space is round.' if not k else f'The space has {k} sides.' + (' I turn the shape to fit.' if turned else '')
    return pic('Circle the shape that fits the space.', f(0), f(1), [f'The space is [[round]].' if not k else f'The space has [[{k}]] sides.', f'Circle {a}.'], cap(a) + '.', a, [asktool('Does it fit?', [toolname(n, j) for j, n in enumerate(L)], [i], ['it fits', 'no'], f'Circle [{a}].', r, f'<b>{cap(a)}</b> fits.', ('It fits:', a), names=N), match_(base(w), N, i, r)], r, f'Circle [{a}].', (['Take the shapes.', 'Turn a shape to fit.', f'{cap(a)} fits.'], ['Look at the space.', 'Count its sides.' if k else 'It is round.', f'Circle {a}.']), done)
def match_(w, N, i, r):
    O = [x for x in N if x != w]; no = lambda t: 'it is round' if t == 'circle' else f'it has {NS[t]} sides'
    return dict(k='matchline', a=1, b=3, kind_a='counter', kind_b='counter', work=dict(do='find', one=f'yellow {w}', of=[f'blue {t}' for t in N], i=i, names=N, ask=f'Look at the [yellow shape]. {r.split(". ")[0].rstrip(".")}.', no=[no(t) for t in O], yes=f'{cap(w)}: it fits', fin=f'Circle the {w}', wh=r.split(' / ')[0], echo=f'We circle <b>the {w}</b>.', eq='Circle', res=f'the {w}'))
def holes(L, R, done=0):
    """join each shape to its space"""
    N, M = [base(x) for x in L], [base(x) for x in R]; to = [M.index(x) for x in N]; H = [(lambda w: lambda x, y, z, f: D(w, x, y, z, f) if f != W else hole(w, x, y, z * .92))(w) for w in R]
    return join('Join each shape to its space.', L, H, to, N, M, None, 'I look at the sides.', [WHY[x].replace('It is', f'The {x} is').replace('It has', f'The {x} has') for x in N], done, tr=[f'shadow {toolname(x)}' for x in M], h=176 if len(L) > 2 else 140, z=52 if len(L) > 2 else 62)
def chFit(w='triangle@180', L=('triangle', 'circle', 'square')):
    b = base(w); L = list(L); i = [base(x) for x in L].index(b); return ch('Find the shape that fits', 'Which shape goes in the space?', [('Look', 'Count the sides: {o:3}.', svg(110, hole(w, 110, 55, 90))), ('Find', 'This one has {o:3 sides}.', show(L, col={i: LO})), ('Turn', 'Turn it. It {g:fits}.', svg(118, D(w, 110, 62, 80, L5) + curl(110, 62, 54)))], 'A shape can <b>turn</b>. It is still the same shape.', 'I turn the triangle. It fits.')
def chHoles(): L, R, to = ['circle', 'triangle'], ['triangle@180', 'circle'], [1, 0]; g = lambda k: lines_(L, [(lambda w: lambda x, y, z, f: D(w, x, y, z, f) if f != W else hole(w, x, y, z * .92))(w) for w in R], to, k, h=130, zl=58, zr=58); return ch('Join shape and space', 'Where does each shape go?', [('Look', 'Start on the left.', g(0)), ('Round', 'The {b:circle} goes here.', g(1)), ('3 sides', 'Turn the {o:triangle}. It fits.', g(2))], 'You can <b>slide</b>, <b>turn</b> or <b>flip</b> a shape.', 'The circle goes in the round space.')
def turned(one, L, done=0):
    """circle the same shape: it is turned"""
    w = base(one); N = [base(n) for n in L]; i = N.index(w); a = f'the {w}'; f = lambda k: svg(176, D(one, 110, 42, 74, YE if k else W) + g_(0, 82, body(show(L, [i] if k else []))) + '<path d="M14 84H206" stroke="#999" stroke-width="1.6"/>'); k = NS[w]; r = f'It has {k} sides. I turn it. It is the same shape.'
    return pic('Circle the same shape, turned.', f(0), f(1), [f'The top shape has [[{k}]] sides.', f'Circle {a}.'], cap(a) + '. It is turned.', a, [match_(w, N, i, r), asktool('Is it the same shape?', [toolname(n, j) for j, n in enumerate(L)], [i], ['the same shape', 'no'], f'Circle [{a}].', r, f'<b>{cap(a)}</b> is the same.', ('The same:', a), names=N)], r.replace('. I', '. / I'), f'Circle [{a}].', (['Cut out the shape.', 'Turn it.', 'It is the same shape.'], ['Count the sides.', 'Find the same number of sides.', f'Circle {a}.']), done)
def chTurn(): L = ['circle', 'square', 'triangle@180']; return ch('Turn a shape', 'It turns. It is still a triangle.', [('Look', 'Count the sides: {o:3}.', mark('triangle')), ('Turn', 'It turns. Still {o:3 sides}.', svg(130, S('triangle', 0, 90).draw(110, 70, 74, fill=LB, sides=3) + curl(110, 72, 58))), ('Circle', 'Find the {g:same} shape.', show(L, [2], lit=[2]))], 'Turning does <b>not</b> change the shape.', 'It is turned. It is still a triangle.')

# ---------------------------------------------------------------- a shape for a job
def scene_(w, k=0):
    """a picture with one part missing: the wheel, the door, the roof, the window"""
    q = f'stroke="#111" stroke-width="2.6" stroke-linejoin="round"'; h = lambda n, x, y, z: D(n, x, y, z, L5) if k else hole(n, x, y, z)
    house = lambda roof=True: f'<rect x="72" y="50" width="76" height="60" fill="#fff" {q}/>' + (f'<path d="M62 50L110 8L158 50Z" fill="#fff" {q}/>' if roof else '')
    if w == 'door': return svg(116, house() + f'<rect x="80" y="62" width="18" height="18" fill="#fff" {q}/>' + (f'<rect x="112" y="66" width="24" height="44" fill="{L5 if k else "#ddd"}" stroke="#111" stroke-width="2.4"{"" if k else " stroke-dasharray=" + chr(34) + "7 5" + chr(34)}/>'))
    if w == 'roof': return svg(116, house(False) + f'<rect x="101" y="78" width="18" height="32" fill="#fff" {q}/><path d="M62 50L110 8L158 50Z" fill="{L5 if k else "#ddd"}" stroke="#111" stroke-width="2.4"{"" if k else " stroke-dasharray=" + chr(34) + "7 5" + chr(34)}/>')
    if w == 'wheel': return svg(116, f'<path d="M40 82V56L62 52L82 22H130L152 52H172Q182 54 182 66V82Z" fill="#fff" {q}/><path d="M86 30H104V50H74ZM112 30H127L140 50H112Z" fill="#fff" {q}/>' + D('circle', 74, 84, 40, '#fff') + h('circle', 148, 84, 34))
    if w == 'window': return svg(116, house() + f'<rect x="80" y="70" width="20" height="40" fill="#fff" {q}/><rect x="114" y="64" width="24" height="24" fill="{L5 if k else "#ddd"}" stroke="#111" stroke-width="2.4"{"" if k else " stroke-dasharray=" + chr(34) + "7 5" + chr(34)}/>')
JOB = dict(door='rectangle', roof='triangle', wheel='circle', window='square'); JY = dict(door='A door is tall. It has 4 sides.', roof='This roof has 3 sides.', wheel='A wheel must be round to roll.', window='This window has 4 sides, all the same.')
def job(w, L, done=0):
    s = JOB[w]; N = [base(n) for n in L]; i = N.index(s); a = f'the {s}'; k = NS[s]; f = lambda c: svg(200, body(scene_(w, c)) + g_(0, 110, body(show(L, [i] if c else []))))
    return pic(f'Circle the shape for the {w}.', f(0), f(1), [f'The {w} is [[round]].' if not k else f'The {w} has [[{k}]] sides.', f'Circle {a}.'], cap(a) + '.', a, [asktool(f'Is it good for the {w}?', [toolname(n, j) for j, n in enumerate(L)], [i], [f'for the {w}', 'no'], f'Circle [{a}].', JY[w], f'We use <b>{a}</b>.', (f'The {w}:', a), names=N), match_(s, N, i, JY[w])], JY[w], f'Circle [{a}].', (['Take some shapes.', f'Try them for the {w}.', f'{cap(a)} fits.'], [f'Look at the {w}.', 'Look at each shape.', f'Circle {a}.']), done)
def jobdraw(w):
    s = JOB[w]; return pic(f'Draw the {w}.', scene_(w), scene_(w, 1), [f'The {w} is a [[{s}]].', f'Draw a {s}.'], f'Draw a {s} for the {w}.', s, [dict(k='shapes2d', shapes=[dict(name=s)], show=['sides'])], JY[w], f'I draw a [{s}].', (['Take a paper shape.', f'Put it on the {w}.', f'It is a {s}.'], [f'Look at the {w}.', 'Go around the gray space.', f'It is a {s}.']))
def chJob(): return ch('Choose a shape for a job', 'Which shape is good for a wheel?', [('Look', 'A wheel is missing.', scene_('wheel')), ('Think', 'A wheel {o:rolls}. It is {o:round}.', svg(100, D('wheel', 110, 50, 84, LO) + ar(30, 84, 74, 84, OR))), ('Choose', 'The {b:circle} is good.', scene_('wheel', 1))], 'A square does <b>not</b> roll.', 'I choose the circle. It can roll.')
def chOdd2(): L = ['square', 'triangle', 'square']; return ch('Which one does not belong?', '2 are the same. 1 is different.', [('Look', 'What do you see?', show(L)), ('Same', 'These 2 are {o:squares}.', show(L, col={0: LO, 2: LO})), ('Different', 'The {b:triangle} does not belong.', show(L, [1], col={1: LB}))], 'Say <b>why</b> it is different.', 'The triangle does not belong. It has 3 sides.')
def chFour(): L = ['circle', 'square', 'rectangle']; return ch('4 sides', 'Which shapes have 4 sides?', [('Look', 'Look at all the shapes.', show(L)), ('Count', 'Count: {o:1, 2, 3, 4}.', svg(110, S('square').draw(48, 56, 54, fill=LB, sides=4) + S('rectangle').draw(164, 56, 68, fill=LB, sides=4))), ('Circle', 'Put a {g:ring} on them.', show(L, [1, 2], lit=[1, 2]))], 'Do not count a side <b>2 times</b>.', 'This shape has 4 sides.')
def chSqRe(): L = ['rectangle', 'square', 'triangle']; return ch('Find the square', 'Square or rectangle?', [('Square', 'All the sides are {b:the same}.', mark('square')), ('Rectangle', '{o:2 long, 2 short}.', mark('rectangle', 104)), ('Circle', 'This is the {g:square}.', show(L, [1], lit=[1]))], 'A rectangle has 2 <b>long</b> sides.', 'This is a square. All the sides are the same.')

def lessons():
    O = {}
    def add(s, n1, c1, a, n2, c2, b, ex): O[s] = pk(s, [ty(n1, c1, [a[0]], a[1:]), ty(n2, c2, [b[0]], b[1:])], [ex])
    add('pk-identify-and-name-circles-and-triangles', 'Find circles', chF('circle', ['triangle', 'circle', 'square']), [fnd(['square', 'triangle', 'circle'], 'circle', done=1), fnd(['circle', 'triangle', 'square', 'circle'], 'circle'), circ1()],
        'Find triangles', chF('triangle', ['circle', 'triangle@180', 'square']), [fnd(['circle', 'square', 'triangle'], 'triangle', done=1), fnd(['triangle/1', 'circle', 'rectangle', 'triangle@180'], 'triangle'), drw('triangle')], fnd(['triangle', 'circle', 'triangle@90', 'square'], 'triangle', 'color'))
    add('pk-compare-circles-and-triangles', 'Which one is different?', chOdd(), [odd(['circle', 'triangle', 'circle'], 1), odd(['triangle@180', 'triangle', 'circle', 'triangle/1']), fnd(['triangle', 'circle', 'triangle@180', 'circle'], 'triangle', 'color')],
        'Join the same shapes', chSame(), [same2(['circle', 'triangle'], ['circle', 'triangle@90'], 1), same2(['triangle@180', 'circle', 'square'], ['circle', 'square', 'triangle']), fnd(['circle', 'triangle@90', 'triangle', 'circle'], 'circle', 'color')], odd(['circle', 'circle', 'triangle@180', 'circle']))
    add('pk-identify-and-name-shapes-with-4-sides', 'Find 4 sides', chFour(), [four(['square', 'circle', 'triangle'][:2] + ['rectangle'], done=1), four(['triangle', 'rectangle', 'square', 'circle']), four(['rectangle/2', 'circle', 'triangle', 'square'], 'color')],
        'Square or rectangle', chSqRe(), [fnd(['square', 'rectangle', 'circle'], 'square', done=1), fnd(['square', 'triangle', 'rectangle/2'], 'rectangle'), drw('square')], fnd(['rectangle', 'square', 'rectangle/2', 'triangle'], 'rectangle'))
    add('pk-shapes-in-the-environment', 'Find a shape around us', chAround(), [around(['tent', 'clock', 'door'], 'circle', done=1), around(['wheel', 'sail', 'tent', 'button'], 'triangle'), around(['orange', 'hat', 'plate', 'slice'], 'circle', 'color')],
        'Join thing and shape', chTo(), [toshape(['orange', 'tent'], ['triangle', 'circle'], 1), toshape(['hat', 'wheel', 'door'], ['circle', 'rectangle', 'triangle']), around(['cookie', 'sail', 'coin', 'hat'], 'triangle', 'color')], around(['slice', 'button', 'tent', 'clock'], 'circle'))
    add('pk-manipulate-shapes', 'Which shape fits?', chFit(), [fits('circle', ['triangle', 'circle', 'square'], 1), fits('triangle@180', ['square', 'circle', 'triangle'], turned=True), fits('square@45', ['circle', 'square', 'triangle'], turned=True)][:2] + [holes(['square', 'triangle'], ['triangle@180', 'square@45'])],
        'Join shape and space', chHoles(), [holes(['triangle', 'circle'], ['circle', 'triangle@90'], 1), holes(['circle', 'square', 'triangle'], ['square', 'triangle@180', 'circle']), holes(['rectangle', 'circle', 'triangle'], ['triangle', 'rectangle@90', 'circle'])], fits('square@45', ['triangle', 'square', 'circle'], turned=True))
    add('pk-rotate-shapes', 'The same shape, turned', chTurn(), [turned('triangle', ['circle', 'triangle@180', 'square'], 1), turned('rectangle', ['triangle', 'circle', 'rectangle@90']), fnd(['triangle@90', 'square', 'triangle@180', 'triangle'], 'triangle', 'color')],
        'Turn it to fit', chFit('triangle@90', ('circle', 'triangle', 'square')), [fits('triangle@180', ['triangle', 'square', 'circle'], 1, True), fits('rectangle@90', ['circle', 'rectangle', 'triangle'], turned=True), holes(['rectangle', 'triangle'], ['triangle@90', 'rectangle@90'])], turned('square', ['triangle', 'square@45', 'circle']))
    add('pk-select-shapes-for-a-purpose', 'Which one does not belong?', chOdd2(), [odd(['square', 'square', 'circle'], 1), odd(['circle', 'rectangle', 'circle', 'circle']), fnd(['square', 'rectangle', 'square@45', 'circle'], 'square', 'color')],
        'A shape for a job', chJob(), [job('door', ['circle', 'rectangle@90', 'triangle'], 1), job('roof', ['triangle', 'circle', 'square']), jobdraw('wheel')], job('window', ['circle', 'triangle', 'square']))
    # the skill page (skill.py): new problems for each type
    m = lambda s, *T: new(O, s, *T)
    m('pk-identify-and-name-circles-and-triangles', [fnd(['triangle@180', 'circle', 'rectangle', 'circle'], 'circle'), fnd(['square', 'circle', 'triangle'], 'circle', 'color')], [fnd(['square', 'triangle@90', 'circle', 'triangle'], 'triangle'), fnd(['circle', 'triangle@180', 'rectangle'], 'triangle', 'color')])
    m('pk-compare-circles-and-triangles', [odd(['triangle', 'circle', 'triangle@90']), odd(['circle', 'circle', 'circle', 'triangle'])], [same2(['square', 'triangle', 'circle'], ['triangle@90', 'circle', 'square']), fnd(['triangle@180', 'circle', 'triangle', 'circle'], 'triangle', 'color')])
    m('pk-identify-and-name-shapes-with-4-sides', [four(['square', 'triangle', 'circle', 'rectangle']), four(['circle', 'square@45', 'triangle@180', 'rectangle'], 'color')], [fnd(['rectangle', 'triangle', 'square', 'circle'], 'square'), drw('rectangle')])
    m('pk-shapes-in-the-environment', [around(['coin', 'tent', 'door', 'plate'], 'circle'), around(['sail', 'button', 'slice', 'clock'], 'triangle', 'color')], [toshape(['slice', 'coin', 'book'], ['rectangle', 'triangle', 'circle']), around(['hat', 'orange', 'door', 'tent'], 'triangle')])
    m('pk-manipulate-shapes', [fits('triangle@90', ['circle', 'triangle', 'square'], turned=True), holes(['circle', 'square'], ['square@45', 'circle'])], [holes(['triangle', 'square', 'circle'], ['circle', 'triangle@180', 'square']), holes(['circle', 'rectangle', 'triangle'], ['rectangle@90', 'triangle', 'circle'])])
    m('pk-rotate-shapes', [turned('triangle', ['square', 'circle', 'triangle@90']), fnd(['square@45', 'triangle', 'square', 'circle'], 'square', 'color')], [fits('triangle@90', ['rectangle', 'triangle', 'circle'], turned=True), holes(['triangle', 'rectangle'], ['rectangle@90', 'triangle@180'])])
    m('pk-select-shapes-for-a-purpose', [odd(['triangle', 'triangle', 'square', 'triangle']), fnd(['circle', 'triangle', 'circle', 'square'], 'circle', 'color')], [job('wheel', ['square', 'circle', 'triangle']), jobdraw('window')])
    return O
