"""Mastery Practice: name, count, find and draw 2D shapes (6 lessons, K to Grade 2). On each back page 2 shapes are looked at and 2 are drawn."""
import random
from qg_kit import *
from pics import squares

EQ = dict(square='Yes', rectangle='No')
RULE = dict(circle='round, with no straight sides', triangle='3 straight sides', square='4 sides, all the same', rectangle='4 sides: 2 long and 2 short', quadrilateral='4 straight sides', pentagon='5 straight sides', hexagon='6 straight sides', octagon='8 straight sides')
BLK = {'triangle', 'square', 'rectangle', 'circle', 'pentagon', 'hexagon', 'octagon', 'rhombus', 'trapezoid', 'kite', 'parallelogram'}
Q4 = ('rhombus', 'trapezoid', 'kite', 'parallelogram', 'quadrilateral')
DEMO = dict(triangle=S('triangle'), square=S('square'), rectangle=S('rectangle'), circle=S('circle'), pentagon=S('pentagon'), hexagon=S('hexagon'), octagon=S('octagon'), quadrilateral=S('trapezoid'))
def sh2(s, *show): return dict(k='shapes2d', shapes=[s.tool()], show=list(show or ('sides',)))
def blk(s, by='sides'): return dict(k='patternblocks', job='count', items=[dict(n=s.n, **(dict(r=s.rot) if s.rot else {}))], by=by)
def srt(n, ask='sides'): return dict(k='sorter', items=[n], groups=[f'{NS[n]} sides', 'other'], answers=[0], work=dict(do='shapes', of=[n], ask=ask))
CLR = ['yellow', 'blue', 'green', 'red', 'orange', 'purple']
def match(n):
    """which of 3 shapes is it?"""
    O = [x for x in ('circle', 'triangle', 'square', 'rectangle', 'pentagon', 'hexagon') if x != n and (n not in ('square', 'rectangle') or x not in ('square', 'rectangle'))][:2]
    of = [O[0], n, O[1]]; why = lambda t: 'it is round' if t == 'circle' else f'it has {NS[t]} sides'
    return dict(k='matchline', a=1, b=3, kind_a='counter', kind_b='counter', work=dict(do='find', one=f'yellow {n}', of=[f'blue {t}' for t in of], i=1, names=of, ask=f'Look at the [yellow shape]. It is {RULE[n]}.', no=[why(t) for t in O], yes=f'{cap(n)}: the same shape', fin=f'It is {an(n)}', wh=f'{cap(an(n))} is {RULE[n]}.' if n == 'circle' else f'{cap(an(n))} has {RULE[n]}.', echo=f'It is {an(n)}.', eq='The shape:', res=n))
def cvd(n): k = NS[n]; return (['Look for something round. Trace it.', 'Go all the way around.', 'Say: it is a circle.'], ['Put your pencil on a dot.', 'Draw all the way around.', 'Stop at the dot.']) if not k else ([f'Take {k} sticks.', 'Join the ends of the sticks.', f'Count: {upto(k)} sides.'], [f'Draw {k} dots.', 'Join the dots with straight lines.', f'Count: {upto(k)} sides.'])
def cvc(k, w='side'): return (['Put your finger on one ' + w + '.', f'Touch and count: {upto(k)}.', 'Stop where you started.'], [f'Mark one {w}. That is 1.', f'Mark and count: {upto(k)}.', f'Write {k}.'])

# ---- what shape is it? / draw it
def name(s, g, done=0):
    n = s.n; k = s.k; N = 'quadrilateral' if n in Q4 else n; sd = one(s, sides=k) if k else one(s, fill=LB)
    if not k: how = ['Straight sides: [[0]]', 'Is it round? [[Yes]]', 'It is [[w|a circle]]']
    else: how = [f'Count the sides: [[{k}]]', f'Look again: all the same? [[{EQ[n]}]]' if n in EQ else f'Look again: [[{k}]] corners', f'Write the name: [[w|{an(N)}]]']
    t = [sh2(s)] + ([match(n)] if n in RULE and n != 'octagon' else [srt('kite' if n in Q4 else n)] if n != 'octagon' else [])
    return mk('Write the name of this shape.', how, N, t, (f'I count {k} sides.' if k else 'It is round. / It has no straight sides.', f'It is {an(N)[:-len(N)]}[{N}].'), cvd(n) if not k else cvc(k), (one(s), sd), sd if done else one(s), sd, N, sum_=('What shape is it?', N, f'It is {an(N)}.'), done=done)
def draw(n, g, done=0, v=0):
    k = NS[n]; s = S(DEMO[n].n, v) if n in DEMO else S(n); pic = one(s, fill=LB) if not k else one(s, sides=k, corners=0)
    how = ['Is a circle round? [[Yes]]', 'Go all the way around. Stop where you started.'] if not k else [f'Draw [[{k}]] straight sides.' if n not in EQ else {'square': 'Draw [[4]] sides, all the same.', 'rectangle': 'Draw [[4]] sides: 2 long and 2 short.'}[n], 'Join the sides. Leave no gap.', f'Count the corners: [[{k}]]']
    a = 'A circle is round. It has no straight sides.' if not k else f'{cap(an(n))} has {RULE[n]}.'
    p = mk(f'Draw {an(n)}.', how, a, [sh2(DEMO[n])] + ([match(n)] if n != 'octagon' and n != 'quadrilateral' else []), ('I draw all the way around.' if not k else f'I draw {k} straight sides. / I join them up.', f'It is {an(n)[:-len(n)]}[{n}].'), cvd(n), ('', pic), '', pic, n, sum_=('What shape is it?' if not k or n == 'quadrilateral' else f'Draw {an(n)}.', n, f'It is {an(n)}.'), done=done)
    p['fig'][0] = svg(130, tx(110, 74, n, 30, BL)); return p

# ---- how many sides, how many corners (vertices)?
def dots(s): return svg(130, ''.join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="6" fill="{GR}"/>' for a, b in s.at(110, 65, 90)))
def count(s, w, g, done=0, draws=False):
    k = s.k; W = pls(w); N = NAME[k] if s.n not in ('square', 'rectangle') else s.n; mark = dict(sides=k) if w == 'side' else dict(corners=k); pic = one(s, **mark)
    if draws:
        q = f'Draw a shape with {k} {"straight " if w == "side" else ""}{W}.'; a = f'Any shape with {k} straight sides and {k} {pls("vertex") if w == "vertex" else "corners"}. ' + (f'It is {an(NAME[k])}.' if k != 4 else 'A square and a rectangle are 2 ways.')
        how = [f'Draw the dots: [[{k}]]', 'Join the dots: straight lines', f'Close and count: [[{k}]] {W}']
        p = mk(q, how, a, tools(s, w), (f'I need {k} {W}. / I draw and I count.', f'My shape has [{k} {W}].'), cvd(NAME[k] if k != 4 else 'square'), (svg(130, tx(110, 74, f'{k} {W}', 28, BL)), pic), dots(s) if done else '', pic, str(k), sum_=(f'How many {W} does {an(NAME[k] if k != 4 else "square")} have?', f'{k} {W}'), done=done); return p
    how = [f'Start at one {w}: [[1]]', f'Go around: 1, [[{upto(k, 2)}]]', f'Write the number: [[{k}]]']
    return mk(f'How many {W}?', how, f'{k} {W}', tools(s, w), (f'I mark each {w} one time. / I stop where I started.', f'It has [{k} {W}].'), cvc(k, w), (one(s), pic), one(s, z=100 if k > 6 else 74, **(dict(sides=1) if w == 'side' else dict(corners=1))) if done else one(s), pic, f'{k} {W}', sum_=(f'How many {W} does {an(N if N != "quadrilateral" else "square")} have?', f'{k} {W}'), done=done)
def tools(s, w): n = s.n if s.n not in Q4 else 'kite'; return [sh2(DEMO[n] if n in DEMO and n not in ('square', 'rectangle') else S(n), w == 'side' and 'sides' or 'vertices'), blk(S(n)) if w == 'side' else srt(n, 'vertices') if n != 'octagon' else tabtool(['corners', 'count'], [['1 to 4', '4@1'], ['5 and 6', '6@2'], ['7 and 8', '8@3']], ['Mark each [corner] one time.', 'Count: 1, 2, 3, 4.', 'Count on: 5, 6.', 'Count on: 7, 8. It has [8 vertices].'], ('Vertices:', '8 vertices'), 'A vertex is a corner.', 'An octagon has *8* vertices.')]
def both(s, done=0):
    k = s.k; a = f'{k} sides and {k} vertices'; pic = one(s, sides=0, corners=k); pic2 = svg(130, s.draw(56, 65, 72, sides=k) + s.draw(166, 65, 72, corners=k)); n = 'kite' if s.n in Q4 else s.n
    return mk('How many sides? How many vertices?', [f'Count the sides: [[{k}]]', f'Count the vertices: [[{k}]]', f'Write both: [[{k}]] sides and [[{k}]] vertices'], a, [srt(n, 'both') if n not in ('octagon',) else sh2(DEMO[n], 'sides', 'vertices'), sh2(S(n), 'sides', 'vertices')], ('I mark each side one time. / Then I mark each vertex.', f'It has [{a}].'), cvc(k), (one(s), pic2), one(s, sides=k) if done else one(s), pic2, f'{k} sides', sum_=(f'How many sides does {an(n)} have?', f'{k} sides', f'It has {a}.'), done=done)
def bothdraw(k, w, done=0):
    n = {3: 'triangle', 4: 'rectangle', 5: 'pentagon', 6: 'hexagon', 8: 'octagon'}[k]; s = DEMO[n]; pic = svg(130, s.draw(110, 65, 84, sides=0, corners=k)); N = NAME[k]
    return mk(f'Draw a shape with {k} {w}. Write its name.', [f'Draw [[{k}]] straight sides.', f'Count the vertices: [[{k}]]', f'Name: [[w|{N}]]'], f'Any shape with {k} straight sides. It is {an(N)}.', [sh2(s if k != 4 else S('trapezoid'), 'sides', 'vertices')] + ([srt(n if k != 4 else 'kite')] if k != 8 else []), (f'I draw {k} straight sides. / I count {k} vertices.', f'It is {an(N)[:-len(N)]}[{N}].'), cvd(n), (svg(130, tx(110, 74, f'{k} {w}', 28, BL)), pic), '', pic, N, sum_=('What shape is it?', N, f'It is {an(N)}.'), done=done)

# ---- find the shapes
def fit4(s, want): return s.k == 4 if want == 'quadrilateral' else s.n == want or want == 'sides4' and s.k == 4
def find(L, want, done=0, paint=False):
    hit = [i for i, s in enumerate(L) if fit4(s, want)]; ab = [LET[i] for i in hit]; a = ands(ab); W = pls(want); rule = RULE[want]; k = NS[want]; col = {i: B5 for i in hit}
    pic = grid_(L, col=col, ring=hit); no = [LET[i] for i in range(len(L)) if i not in hit]
    it = [dict(n=s.n if s.n != 'quadrilateral' else 'kite', l=LET[i], **(dict(r=s.rot) if s.rot else {})) for i, s in enumerate(L)]; nm = lambda s: 'triangle' if s.k == 3 else s.n if s.n in ('circle', 'square', 'rectangle', 'pentagon', 'hexagon') else 'kite'
    why = lambda s: 'It is round' if not s.k else f'It has {s.k} sides'
    t2 = boxtool([(f'{CLR[i % 6]} {nm(s)}' if nm(s) != 'kite' else 'word 4 sides', 0 if i in hit else 1, why(s), LET[i]) for i, s in enumerate(L)], [W, 'other shapes'], f'We look for [{W}]: {rule}.', f'The {W} are [{a}].', f'{cap(W)} have {rule}.' if k else 'Circles are round.', f'<b>{a}</b> are {W}.', (f'{cap(W)}:', a))
    how = [f'Rule: {rule.replace(str(k), "[[" + str(k) + "]]", 1) if k else "[[w|round]]"}', f'Check: not [[{", ".join(no)}]]', f'{"Color" if paint else "Write"}: [[{", ".join(ab)}]]']
    q = f'Color all the {W}.' if paint else f'Which shapes are {W}? Write the letters.'
    return mk(q, how, a, [t2] + ([dict(k='patternblocks', job='find', want=want, items=it)] if want in ('triangle', 'square', 'circle', 'rectangle', 'pentagon', 'hexagon') and all(z['n'] in BLK for z in it) else []), (f'I look for {rule}.' if k else 'I look for round shapes.', f'The {W} are [{a}].'), (['Point to each shape.', 'Count its sides.' if k else 'Is it round?', 'Say yes or no.'], ['Touch each shape.', 'Put a check or an X.', 'Write the letters.']), (grid_(L), pic), grid_(L), pic, a, done=done)
def other(want, notn, done=0):
    """draw a quadrilateral that is not a square"""
    s = S('trapezoid'); pic = one(s, sides=4)
    return mk(f'Draw a {want} that is not {an(notn)}.', ['Draw [[4]] straight sides.', 'Not all the sides are [[w|the same]].' if notn == 'square' else 'Make 1 side [[w|lean]]. Then a corner is not square.', 'Count the vertices: [[4]]'], f'Any shape with 4 straight sides that is not {an(notn)}.', [sh2(s), srt('kite')], ('I need 4 straight sides. / ' + ('I make some sides longer.' if notn == 'square' else 'I make 1 side lean.'), f'It is a [{want}].'), cvd('rectangle'), (svg(130, S(notn).draw(110, 65, 74 if notn == 'square' else 110) + f'<path d="M66 20L154 110M154 20L66 110" stroke="{RE}" stroke-width="4"/>'), pic), '', pic, want, sum_=('What shape is it?', want, f'It is a {want}.'), done=done)

# ---- is it right?
def claim(s, said, w, done=0):
    ok = said == s.n or said == NAME.get(s.k); k = s.k; a = f'{"Yes" if ok else "No"}. It has {k} sides. ' + (f'{cap(an(said))} has {NS[said]} sides.' if not ok else f'It is {an(said)}.'); pic = one(s, sides=k)
    return mk(f'{w} says it is {an(said)}. Is {w} right?', [f'Count the sides: [[{k}]]', f'Think of the name: {an(said)} has [[{NS[said]}]]', f'Compare: the same? [[{"Yes" if ok else "No"}]]'], a, tools(s, 'side'), (f'I count {k} sides. / {cap(an(said))} has {NS[said]} sides.', f'It has [{k} sides]. {w} is [{"right" if ok else "not right"}].'), cvc(k), (one(s), pic), pic if done else one(s), pic, f'{k} sides', sum_=(f'How many sides does {an(NAME[k] if k != 4 else "square")} have?', f'{k} sides'), done=done)
def side(L, h=112, **k): z = 78; o = L[0].draw(56, h / 2, z) + (L[1].draw(164, h / 2, z - 12, **k) if L[1] else f'<rect x="114" y="6" width="100" height="{h - 12}" rx="8" fill="none" stroke="#555" stroke-width="1.8" stroke-dasharray="6 5"/>'); return svg(h, o)
def fix(n, bad, w, done=0):
    k = NS[n]; s = DEMO[n]
    return mk(f'{w} wants to draw {an(n)}. This is not {an(n)}. Draw {an(n)} in the box.', [f'{cap(an(n))} has [[{k}]] sides.', f'Draw [[{k}]] straight sides.', f'Count the corners: [[{k}]]'], f'{w} drew {bad.k} sides. {cap(an(n))} has {RULE[n]}.', [sh2(s)] + ([match(n)] if n != 'octagon' else []), (f'{w} drew {bad.k} sides. / I need {k} sides.', f'It is {an(n)[:-len(n)]}[{n}].'), cvd(n), (side([bad, None]), side([bad, s], sides=k)), side([bad, None]), one(s, sides=k), n, tall=False, sum_=(f'Draw {an(n)}.', n), done=done)

# ---- sticks: what can we build? how many sticks?
def rods(L, y=36, balls=0):
    n = len(L); o = ''
    for i, l in enumerate(L): x = 110 + (i - (n - 1) / 2) * 34; o += f'<rect x="{x - 4}" y="{8 + (74 - l)}" width="8" height="{l}" rx="3" fill="#fff" stroke="#222" stroke-width="2"/>'
    for i in range(balls): o += f'<circle cx="{110 + (i - (balls - 1) / 2) * 34}" cy="106" r="9" fill="#fff" stroke="#222" stroke-width="2"/>'
    return svg(122, o)
def built(n, v=0):
    s = DEMO[n]; p = s.at(110, 61, 86); o = ''
    for i, (a, b) in enumerate(p): c, d = p[(i + 1) % len(p)]; o += f'<path d="M{a:.1f} {b:.1f}L{c:.1f} {d:.1f}" stroke="{OR}" stroke-width="9"/>'
    return svg(122, o + ''.join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="9" fill="{HH}" stroke="{GR}" stroke-width="2.4"/>' for a, b in p))
STK = dict(triangle=[66, 66, 66], square=[66] * 4, rectangle=[72, 72, 40, 40], pentagon=[60] * 5, hexagon=[56] * 6)
def stk(n): return dict(k='patternblocks', job='sticks', make=[n], balls=NS[n])
def canbuild(n, done=0, draws=False):
    k = NS[n]; L = STK[n]; same = {'square': 'the same length', 'rectangle': '2 long and 2 short'}.get(n, ''); q = 'Write the shape you can build with all of these.' if not draws else f'You have {k} sticks' + (f', {"all " if n == "square" else ""}{same}' if same else '') + '. Draw the shape you can build.'
    how = [f'Count the sticks: [[{k}]]' if not draws else f'{k} sticks make [[{k}]] sides.', f'Count the balls: [[{k}]]' if not draws else f'How many corners? [[{k}]]', f'Write the shape: [[w|{an(n)}]]']
    return mk(q, how, cap(an(n)) + '.' if draws else n, [stk(n), sh2(DEMO[n]) if draws else match(n)] if n != 'rectangle' else [match(n), sh2(DEMO[n])], ('The sticks are the sides. / The balls are the corners.', f'I can build {an(n)[:-len(n)]}[{n}].'), cvd(n), (rods(L, balls=k), built(n)), '' if draws else rods(L, balls=k), built(n), n, sum_=(f'What shape is it?' if not draws else f'Draw {an(n)}.', n), done=done)
def sticks(s, done=0, draws=False):
    k = s.k; q = 'How many sticks make this shape?' if not draws else f'Draw a shape you can build with {k} sticks.'; pic = one(s, sides=k); N = NAME[k]
    return mk(q, ['Look at the sides: 1 stick each', f'Count the sides: [[{k}]]', f'Write the number: [[{k}]]'] if not draws else [f'Draw [[{k}]] straight sides.', 'Join the sides. Leave no gap.', f'Sticks: [[{k}]]'], f'{k} sticks' if not draws else f'Any shape with {k} straight sides.', [sh2(s if s.n not in Q4 else S('kite')), blk(s)], ('1 side is 1 stick. / I count the sides.', f'I need [{k}] sticks.'), cvc(k), (one(s) if not draws else rods([60] * k), pic), '' if draws else one(s, sides=1) if done else one(s), pic, str(k), sum_=(f'How many sides does {an(N if k != 4 else "square")} have?', f'{k} sides', f'{k} sides need {k} sticks.'), done=done)
def finish(s, g, done=0, draws=False):
    k = s.k; n = s.n if s.n not in Q4 else 'quadrilateral'; m = {'triangle': 2, 'square': 1, 'rectangle': 1, 'pentagon': 4}.get(s.n, 0) % k; op = one(s, miss=m); red = lambda: svg(130, s.draw(110, 65, 100, miss=m) + (lambda p: f'<path d="M{p[m][0]:.1f} {p[m][1]:.1f}L{p[(m + 1) % k][0]:.1f} {p[(m + 1) % k][1]:.1f}" stroke="{RE}" stroke-width="5" stroke-linecap="round"/>')(s.at(110, 65, 100)))
    q = 'Draw the missing side. How many sides are there now?' if draws else 'One side is missing. Write the name of the whole shape.'
    how = [f'Count the sides: [[{k - 1}]]', 'Draw 1 more side', f'Name the shape: [[w|{an(n)}]]']
    return mk(q, how, n if not draws else f'{k} sides. It is {an(n)}.', [sh2(s), blk(s)], (f'I see {k - 1} sides. / 1 more side makes {k}.', f'It is {an(n)[:-len(n)]}[{n}]. / It has [{k} sides].'), cvd(n if n != 'quadrilateral' else 'rectangle'), (op, red()), op, red(), f'{k} sides' if draws else n, sum_=(f'How many sides does {an(n if n != "quadrilateral" else "square")} have?', f'{k} sides') if draws else ('What shape is it?', n, f'It is {an(n)}.'), done=done)

# ---- on squares (Grade 1: draw 2D shapes)
def ongrid(l, w, x=None, col=None, cols=8, rows=5):
    s = 24; X, Y = (220 - cols * s) / 2, (130 - rows * s) / 2; o = squares(cols, rows, s=s)
    if l: x = (cols - l) // 2 if x is None else x; y = (rows - w) // 2; o += f'<rect x="{X + x * s:g}" y="{Y + y * s:g}" width="{l * s}" height="{w * s}" fill="{col or "none"}" fill-opacity=".45" stroke="#111" stroke-width="3.4"/>'
    if col: o += tx(X + (x + l / 2) * s, Y + y * s - 6 if y > 0 else Y + y * s + 18, l, 17, BL) + tx(X + x * s - 9, Y + (y + w / 2) * s + 6, w, 17, OR)
    return svg(130, o)
def across(l, w): X, Y = 14 + (8 - l) // 2 * 24, 5 + (5 - w) // 2 * 24; return ongrid(l, w).replace('</svg>', f'<path d="M{X} {Y}h{l * 24}" stroke="{BL}" stroke-width="6"/>' + tx(X + l * 12, Y - 7, l, 17, BL) + '</svg>')
def gridshape(l, w, done=0, draws=False):
    n = 'square' if l == w else 'rectangle'; pic = ongrid(l, w, col=LB)
    q = 'Is it a square or a rectangle? How long is each side?' if not draws else f'Draw a square. Make each side {l} squares long.' if l == w else f'Draw a rectangle. Make it {l} squares long and {w} squares tall.'
    a = f'{an(n)}. ' + (f'Each side is {l} squares long.' if l == w else f'It is {l} squares long and {w} squares tall.'); a = cap(a)
    how = [f'Count across: [[{l}]] squares', f'Count down: [[{w}]] squares', f'Name the shape: [[w|{an(n)}]]'] if not draws else [f'Draw [[{l}]] squares across.', f'Draw [[{w}]] squares down.', f'Draw the other 2 sides. Count the corners: [[4]]']
    return mk(q, how, a, [sh2(DEMO[n]), match(n)], (f'I count {l} across and {w} down.', f'It is {an(n)[:-len(n)]}[{n}].'), ([f'Put {l} cubes in a row.', f'Make {w} rows.', f'It is {an(n)}.'], [f'Draw {l} squares across.', f'Draw {w} squares down.', 'Draw the other 2 sides.']), (ongrid(l, w) if not draws else ongrid(0, 0), pic), across(l, w) if done and not draws else ongrid(l, w) if not draws else ongrid(0, 0), pic, n, sum_=('What shape is it?', n, f'It is {an(n)}.') if not draws else (f'Draw {an(n)}.', n), done=done)

# ---- the charts
c3 = chart
def pc(s, h=130, z=84, **k): return svg(h, s.draw(110, h / 2, z, **k))
def chName(s, g):
    k, n = s.k, s.n; N = n
    c = [('Count the sides', f'Touch each side. Count {{o:{upto(k)}}}.', pc(s, sides=k)), ('Look again', 'All {b:4 sides} are the same.' if n == 'square' else '{b:2 long} sides and {b:2 short} sides.' if n == 'rectangle' else f'There are {{g:{k} corners}} too.', pc(s, sides=k, num=False) if n in EQ else pc(s, corners=k)), ('Write the name', f'It has {{o:{k} sides}}. It is {{y:{an(N)}}}.', big(N, 130, 32))]
    return c3('Name the shape', 'What shape is it?', c, 'A turned square is still a square.' if g == 'K' else f'Shapes can look different. {k} sides is always {an(NAME[k])}.', f'“It has {k} sides. It is {an(N)}.”')
def chCount(s, w):
    k = s.k; W = pls(w); mk1 = (lambda i: dict(sides=i)) if w == 'side' else (lambda i: dict(corners=i)); c = OR if w == 'side' else GR; q = 'o' if w == 'side' else 'g'
    return c3(f'Count the {W}', f'How many {W}?', [('Start at one ' + w, f'Mark it. That is {{{q}:1}}.', pc(s, **mk1(1))), ('Go around', f'Mark each {w} one time. Count {{{q}:{upto(k)}}}.', pc(s, **mk1(k))), ('Write the number', f'The last number is {{y:{k}}}.', big(f'{k} {W}', 130, 32))],
              f'Stop where you started. Do not count the first {w} <b>two times</b>.', f'“It has {k} {W}.”' if w == 'side' else f'“A vertex is a corner. It has {k} vertices.”')
def chBoth(s): k = s.k; return c3('Count sides and vertices', 'How many sides? How many vertices?', [('Count the sides', f'A side is a straight line. Count {{o:{upto(k)}}}.', pc(s, sides=k)), ('Count the vertices', f'A vertex is a corner. Count {{g:{upto(k)}}}.', pc(s, corners=k)), ('Write both', f'{{o:{k} sides}} and {{g:{k} vertices}}. It is the {{y:same number}}.', svg(130, tx(110, 58, f'{k} sides', 27, OR) + tx(110, 98, f'{k} vertices', 27, GR)))], 'One vertex, two <b>vertices</b>. Mark each one so you do not count it again.', f'“{k} sides, {k} vertices.”')
def chDraw(n):
    k = NS[n]; s = DEMO[n]; p = s.at(110, 65, 90); d = ''.join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="6" fill="{GR}"/>' for a, b in p)
    return c3(f'Draw a shape with {k} sides', f'Draw {an(n)}.', [('Draw the dots', f'{{g:{k} dots}} for {{g:{k} corners}}.', svg(130, d)), ('Join the dots', f'Use a ruler. Draw {{o:{k} straight sides}}.', svg(130, s.draw(110, 65, 90, sides=k, num=False) + d)), ('Close and count', f'Leave no gap. Count {{o:{upto(k)}}}. {{g:✓}}', pc(s, sides=k))], 'The last side must meet the first side. Leave <b>no</b> gap.', f'“I draw {k} sides. It is {an(n)}.”')
def chFind(L, want):
    hit = [i for i, s in enumerate(L) if fit4(s, want)]; k = NS[want]; W = pls(want); no = [i for i in range(len(L)) if i not in hit]; X = lambda f: grid_(L, h=130, **f)
    return c3(f'Find the {W}', f'Which shapes are {W}?', [('Rule', f'{cap(an(want))} has {{o:{RULE[want]}}}.', pc(DEMO[want], sides=k)), ('Check', f'{ands([LET[i] for i in no])}: {{r:no}}. The number of sides is not {k}.', X(dict(col={i: OO for i in no}))), ('Write', f'{{y:{ands([LET[i] for i in hit])}}} have {k} sides.', X(dict(col={i: YE for i in hit})))], f'Big, small or turned: it is still {an(want)}.', f'“{ands([LET[i] for i in hit])} are {W}. They have {k} sides.”')
def chClaim(s, said):
    k = s.k; return c3('Is it right?', f'Omar says it is {an(said)}.', [('Count the sides', f'It has {{o:{k} sides}}.', pc(s, sides=k)), ('Think of the name', f'{cap(an(said))} has {{b:{NS[said]} sides}}.', pc(DEMO[said], fill=LB)), ('Compare', f'{{o:{k}}} is not {{b:{NS[said]}}}. {{r:Omar is not right.}}', svg(130, hl(30, 34, 50, 56, LO) + tx(55, 76, k, 40, OR) + hl(140, 34, 50, 56, LB) + tx(165, 76, NS[said], 40, BL) + tx(110, 76, '✗', 36, RE)))], 'Do not trust how it looks. Count the sides.', f'“It has {k} sides. It is not {an(said)}.”')
def chSticks(n): k = NS[n]; s = DEMO[n]; return c3('Build with sticks', 'Which shape can you build?', [('Count the sticks', f'{{o:{k} sticks}} make {k} sides.', rods(STK[n], balls=k)), ('Count the balls', f'{{g:{k} balls}} make {k} corners.', built(n)), ('Write the shape', f'{k} sides and {k} corners: {{y:{an(n)}}}.', big(n, 122, 32))], 'Use <b>all</b> the sticks. Leave no gap.', f'“{k} sticks and {k} balls make {an(n)}.”')
def chNeed(s): k = s.k; return c3('How many sticks?', 'How many sticks do you need?', [('Look at the sides', 'Each {o:side} is 1 stick.', pc(s, sides=1)), ('Count the sides', f'Touch and count {{o:{upto(k)}}}.', pc(s, sides=k)), ('Write the number', f'{k} sides need {{y:{k} sticks}}.', rods([66] * k))], 'Count each side <b>one</b> time.', f'“{k} sides. I need {k} sticks.”')
def chFinish(s): k = s.k; n = s.n; m = {'square': 1, 'triangle': 2, 'pentagon': 4}.get(n, 1); return c3('Finish the shape', 'One side is missing.', [('Count the sides', f'We see {{o:{k - 1} sides}}.', pc(s, miss=m)), ('Draw 1 more side', 'Use a {r:straight} line. Close the gap.', svg(130, s.draw(110, 65, 84, miss=m) + (lambda p: f'<path d="M{p[m][0]:.1f} {p[m][1]:.1f}L{p[(m + 1) % k][0]:.1f} {p[(m + 1) % k][1]:.1f}" stroke="{RE}" stroke-width="5"/>')(s.at(110, 65, 84)))), ('Name the shape', f'{k - 1} and 1 more is {{o:{k} sides}}. It is {{y:{an(n)}}}.', pc(s, sides=k))], 'A shape has no gap. Every side meets the next side.', f'“{k - 1} sides and 1 more. It is {an(n)}.”')
def chGrid(l, w):
    X, Y = 14 + (8 - l) // 2 * 24, 5 + (5 - w) // 2 * 24; g = lambda o: ongrid(l, w).replace('</svg>', o + '</svg>')
    return c3('Shapes on squares', 'Is it a square or a rectangle?', [('Count across', f'The shape is {{b:{l} squares}} long.', across(l, w)), ('Count down', f'The shape is {{o:{w} squares}} tall.', g(f'<path d="M{X} {Y}v{w * 24}" stroke="{OR}" stroke-width="6"/>' + tx(X - 9, Y + w * 12 + 6, w, 17, OR))), ('Name the shape', f'{{b:{l}}} and {{o:{w}}} are not the same. It is {{y:a rectangle}}.', ongrid(l, w, col=LB))], 'Count the squares, not the lines.', f'“{l} long, {w} tall. It is a rectangle.”')

def ty_(name, ch, fin, own): return dict(name=name, chart=ch, finish=fin, own=own)
def lessons():
    O = {}
    ty = ty_
    s = 'k-recognise-and-name-2d-shapes'; r = random.Random(s); w = who(r)
    T, Q, R, C = (lambda v=0, a=0: S('triangle', v, a)), (lambda a=0: S('square', 0, a)), (lambda v=0, a=0: S('rectangle', v, a)), (lambda: S('circle'))
    O[s] = lesson(s, [
        ty('Name the shape', chName(Q(), 'K'), [name(T(), 'K', 1), name(R(), 'K')], [name(C(), 'K'), name(Q(45), 'K'), draw('triangle', 'K'), draw('rectangle', 'K')]),
        ty('Count the sides', chCount(T(3), 'side'), [count(Q(), 'side', 'K', 1), count(T(1), 'side', 'K')], [count(R(1), 'side', 'K'), count(T(2), 'side', 'K'), count(T(), 'side', 'K', draws=True), count(Q(), 'side', 'K', draws=True)]),
        ty('Find the shapes', chFind([T(), Q(), C(), T(1, 180)], 'triangle'), [find([Q(), T(), Q(20), R()], 'square', 1), find([T(), C(), T(0, 180), Q()], 'triangle')], [find([R(), C(), T(), C(), T(1), R(2)], 'rectangle'), find([T(2), Q(), T(1), C(), R(), T(3, 180)], 'triangle'), find([C(), Q(), T(), C(), R(), Q(45)], 'circle', paint=True), find([Q(), T(), R(1), Q(30), C(), Q(45)], 'square', paint=True)])],
        [name(T(0, 180), 'K'), draw('circle', 'K')])
    s = 'k-build-and-draw-shapes'
    O[s] = lesson(s, [
        ty('Build with sticks', chSticks('square'), [canbuild('triangle', 1), canbuild('square')], [canbuild('rectangle'), canbuild('pentagon'), canbuild('triangle', draws=True), canbuild('square', draws=True)]),
        ty('How many sticks?', chNeed(T()), [sticks(Q(), 1), sticks(T(1))], [sticks(R()), sticks(S('hexagon')), sticks(T(), draws=True), sticks(S('pentagon'), draws=True)]),
        ty('Finish the shape', chFinish(Q()), [finish(T(), 'K', 1), finish(R(), 'K')], [finish(T(3), 'K'), finish(Q(), 'K'), finish(R(2), 'K', draws=True), finish(S('pentagon'), 'K', draws=True)])],
        [sticks(R(1)), draw('triangle', 'K')])
    P5, P6, P8 = (lambda v=0, a=0: S('pentagon', v, a)), (lambda v=0, a=0: S('hexagon', v, a)), (lambda v=0: S('octagon', v)); K4 = S('kite')
    for s, W in (('g1-count-sides-on-2d-shapes', 'side'), ('g1-count-vertices-on-2d-shapes', 'vertex')):
        r = random.Random(s); w = who(r); b = W == 'side'
        A = [P5(), T(1), P6(1), S('trapezoid')] if b else [R(), P6(), P5(1), P8()]
        B = [S('rhombus'), P5(2), P6(2), T(4)] if b else [P5(3), T(2), P6(1), P5(1)]
        O[s] = lesson(s, [
            ty(f'Count the {pls(W)}', chCount(P6() if b else P5(), W), [count(A[0], W, '1', 1), count(A[1], W, '1')], [count(A[2], W, '1'), count(A[3], W, '1'), count(P5(), W, '1', draws=True), count(P6() if b else S('trapezoid'), W, '1', draws=True)]),
            ty('Name the shape', chName(P5(1), '1') if b else chName(P6(2), '1'), [name(B[1], '1', 1), name(P6(), '1') if b else name(B[2], '1')], [name(B[2] if b else P5(1), '1'), name(P8() if b else P8(1), '1'), draw('triangle' if b else 'hexagon', '1'), draw('pentagon' if b else 'octagon', '1')]),
            ty('Is it right?', chClaim(K4, 'triangle') if b else chClaim(P5(2), 'hexagon'), [claim(P6(2), 'pentagon', w(), 1), claim(T(3), 'triangle', w())], [claim(P5(1), 'pentagon', w()), claim(S('trapezoid') if b else P6(1), 'triangle' if b else 'octagon', w()), fix('hexagon' if b else 'pentagon', P5() if b else S('trapezoid'), w()), fix('triangle', K4, w())])],
            [count(P8() if b else S('quadrilateral'), W, '1'), count(T() if b else P6(), W, '1', draws=True)])
    s = 'g1-draw-2d-shapes'; r = random.Random(s); w = who(r)
    O[s] = lesson(s, [
        ty('Shapes on squares', chGrid(5, 3), [gridshape(3, 3, 1), gridshape(4, 2)], [gridshape(6, 3), gridshape(4, 4), gridshape(2, 2, draws=True), gridshape(6, 2, draws=True)]),
        ty('Finish the shape', chFinish(P5()), [finish(T(1), '1', 1), finish(P6(), '1')], [finish(P5(1), '1'), finish(P6(2), '1'), finish(P5(3), '1', draws=True), finish(P8(), '1', draws=True)]),
        ty('Draw a shape', chDraw('hexagon'), [count(T(), 'side', '1', 1, draws=True), count(P5(), 'vertex', '1', draws=True)], [claim(P5(2), 'hexagon', w()), claim(S('quadrilateral'), 'triangle', w()), count(P6(), 'vertex', '1', draws=True), draw('octagon', '1')])],
        [gridshape(7, 3), draw('pentagon', '1')])
    s = 'g2-recognise-and-describe-2d-shapes'; Qd = S('quadrilateral')
    O[s] = lesson(s, [
        ty('Count sides and vertices', chBoth(P5()), [both(T(4), 1), both(P6(1))], [both(P5(2)), both(S('trapezoid')), bothdraw(6, 'vertices'), bothdraw(3, 'sides')]),
        ty('Name the shape', chName(P5(3), '2'), [name(P6(), '2', 1), name(Qd, '2')], [name(P5(1), '2'), name(P6(1), '2'), draw('hexagon', '2', v=2), draw('octagon', '2')]),
        ty('Find the shapes', chFind([K4, T(), S('trapezoid'), P5()], 'quadrilateral'), [find([P5(), T(1), P5(1), P6()], 'pentagon', 1), find([T(), S('rhombus'), Q(), P5(3)], 'quadrilateral')], [find([P6(), P5(), P6(1), T(2), P6(2), Q()], 'hexagon'), find([S('trapezoid'), P5(1), K4, P6(), R(), T(1)], 'quadrilateral'), other('quadrilateral', 'square'), other('quadrilateral', 'rectangle')])],
        [both(P8()), draw('pentagon', '2')])
    return O

# ---- the skill pages (skill.py): new problems for each type
def skill_more():
    T, Q, R, C = (lambda v=0, a=0: S('triangle', v, a)), (lambda a=0: S('square', 0, a)), (lambda v=0, a=0: S('rectangle', v, a)), (lambda: S('circle'))
    P5, P6, P8 = (lambda v=0, a=0: S('pentagon', v, a)), (lambda v=0, a=0: S('hexagon', v, a)), (lambda v=0, a=0: S('octagon', v, a)); K4, TZ, RH = S('kite'), S('trapezoid'), S('rhombus')
    return {
        'k-recognise-and-name-2d-shapes': [[name(T(1), 'K'), name(Q(), 'K'), name(R(2), 'K'), name(T(2, 90), 'K'), draw('square', 'K'), name(Q(20), 'K')],
                                           [count(T(), 'side', 'K'), count(R(), 'side', 'K'), count(Q(45), 'side', 'K'), count(T(1, 180), 'side', 'K'), count(R(2), 'side', 'K')],
                                           [find([Q(), C(), T(1), C()], 'circle'), find([T(), R(1), Q(), R()], 'rectangle'), find([T(1), Q(), T(0, 180), C()], 'triangle', paint=True), find([R(), Q(45), C(), Q()], 'square')]],
        'k-build-and-draw-shapes': [[canbuild('hexagon'), canbuild('rectangle', draws=True), canbuild('pentagon', draws=True), canbuild('hexagon', draws=True)],
                                    [sticks(T()), sticks(S('pentagon')), sticks(Q(45)), sticks(S('kite')), sticks(Q(), draws=True), sticks(S('hexagon'), draws=True)],
                                    [finish(T(1), 'K'), finish(R(1), 'K'), finish(S('pentagon'), 'K'), finish(T(2), 'K', draws=True), finish(Q(), 'K', draws=True)]],
        'g1-count-sides-on-2d-shapes': [[count(P5(1), 'side', '1'), count(P6(), 'side', '1'), count(K4, 'side', '1'), count(T(2), 'side', '1'), count(P8(1), 'side', '1'), count(TZ, 'side', '1', draws=True)],
                                        [name(P5(3), '1'), name(P6(1), '1'), name(T(1), '1'), name(P5(1), '1'), name(T(2, 90), '1'), draw('hexagon', '1')],
                                        [claim(P6(1), 'hexagon', 'Sara'), claim(P5(), 'hexagon', 'Omar'), claim(T(2), 'triangle', 'Noor'), claim(K4, 'pentagon', 'Ali'), fix('pentagon', P6(), 'Hana')]],
        'g1-count-vertices-on-2d-shapes': [[count(P6(2), 'vertex', '1'), count(T(1), 'vertex', '1'), count(P5(), 'vertex', '1'), count(K4, 'vertex', '1'), count(P8(1), 'vertex', '1'), count(T(), 'vertex', '1', draws=True)],
                                           [name(P5(), '1'), name(T(3), '1'), name(P6(3), '1'), name(P5(2), '1'), name(P8(), '1'), draw('triangle', '1')],
                                           [claim(P5(), 'pentagon', 'Sara'), claim(P6(2), 'pentagon', 'Omar'), claim(TZ, 'triangle', 'Noor'), claim(P6(), 'hexagon', 'Ali'), fix('hexagon', P5(1), 'Hana')]],
        'g1-draw-2d-shapes': [[gridshape(5, 2), gridshape(5, 5), gridshape(3, 2), gridshape(3, 3, draws=True), gridshape(4, 3, draws=True), gridshape(5, 1, draws=True), gridshape(4, 4, draws=True)],
                              [finish(T(2), '1'), finish(P5(), '1'), finish(P8(), '1'), finish(P6(), '1', draws=True), finish(P5(2), '1', draws=True), finish(T(3), '1', draws=True)],
                              [draw('hexagon', '1'), draw('triangle', '1'), claim(P6(1), 'pentagon', 'Sara'), count(T(), 'vertex', '1', draws=True), draw('rectangle', '1'), claim(P5(), 'pentagon', 'Omar')]],
        'g2-recognise-and-describe-2d-shapes': [[both(P6()), both(T(1)), both(P5(1)), both(K4), bothdraw(5, 'vertices'), bothdraw(4, 'sides'), bothdraw(8, 'sides')],
                                                [name(P5(), '2'), name(P8(1), '2'), name(TZ, '2'), name(P6(2), '2'), draw('quadrilateral', '2'), draw('triangle', '2')],
                                                [find([P6(), P8(), P5(1), P6(2)], 'hexagon'), find([T(1), K4, P5(), R()], 'quadrilateral'), find([P5(2), T(), K4, T(3)], 'triangle'), find([P5(), P6(1), P5(3), Q()], 'pentagon', paint=True)]]}
