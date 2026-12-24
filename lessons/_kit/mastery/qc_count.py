"""Mastery Practice: count and describe 3D shapes, make them from straws, and nets, Grade 1 to 5 (7 lessons). Drawings: qc_solid.py.
A group = a part of the shape that is easy to count (the top, the bottom, the sides): blue, orange, green."""
import random
from draw import *
from content import P
from column import WHO, index
from pics import art, squares
from qc_solid import *

W3 = {'f': ('face', 'faces'), 'e': ('edge', 'edges'), 'v': ('vertex', 'vertices')}
CO, LT = [BL, OR, GR], [B5, O5, '#8CCB8F']
B4 = lambda t, b, s: {'e': [(t, range(4, 8)), (b, range(4)), (s, range(8, 12))], 'v': [('Top', range(4, 8)), ('Bottom', range(4))], 'f': [('Top and bottom', (0, 1)), ('Around the sides', (2, 3, 4, 5))]}
G = {'cube': B4('Top', 'Bottom', 'Sides'), 'cuboid': B4('Top', 'Bottom', 'Sides'),
     'triangular prism': {'e': [('1 triangle', range(3)), ('Other triangle', range(3, 6)), ('Long edges', range(6, 9))], 'v': [('1 triangle', range(3)), ('Other triangle', range(3, 6))], 'f': [('Triangles', (0, 1)), ('Rectangles', (2, 3, 4))]},
     'square pyramid': {'e': [('Bottom', range(4)), ('Up to the top', range(4, 8))], 'v': [('Bottom', range(4)), ('Top point', (4,))], 'f': [('Square', (0,)), ('Triangles', (1, 2, 3, 4))]},
     'triangular pyramid': {'e': [('Bottom', range(3)), ('Up to the top', range(3, 6))], 'v': [('Bottom', range(3)), ('Top point', (3,))], 'f': [('Bottom', (0,)), ('Around the sides', (1, 2, 3))]},
     'hexagonal prism': {'e': [('Top', range(6, 12)), ('Bottom', range(6)), ('Sides', range(12, 18))], 'v': [('Top', range(6, 12)), ('Bottom', range(6))], 'f': [('Hexagons', (0, 1)), ('Rectangles', range(2, 8))]}}
for k, g in G.items():
    for w, i in (('f', 0), ('e', 1), ('v', 2)): assert sorted(x for _, r in g[w] for x in r) == list(range(FEV[k][i])), (k, w)
FACES = {'cube': [(6, 'square')], 'cuboid': [(6, 'rectangle')], 'triangular prism': [(2, 'triangle'), (3, 'rectangle')], 'square pyramid': [(1, 'square'), (4, 'triangle')], 'triangular pyramid': [(4, 'triangle')], 'hexagonal prism': [(2, 'hexagon'), (6, 'rectangle')]}
num = lambda k, w: FEV[k]['fev'.index(w)]
def ct(n, w): return f'{n} {W3[w][n != 1]}' if w in W3 else f'{n} {w}' + ('' if n == 1 else 's')
A = lambda n: ('an ' if n[0] in 'aeiou' else 'a ') + n
Z = 126                                                       # how big 1 solid is in its picture
def one(b): return svg(150, b, 176)
def pic(k, **o): return one(solid(k, 88, 75, Z, **o))
def grp(k, w, upto=9):
    g = G[k][w][:upto]; c = {i: (LT if w == 'f' else CO)[j] for j, (_, r) in enumerate(g) for i in r}; return dict(col=c) if w == 'f' else dict(ec=c) if w == 'e' else dict(dots=c)
def seen(k): R, Fc, see, _ = turn(k); E = edges(k); fr_ = {i for i, p in enumerate(Fc) if see[i]}; ev = {i for i, e in enumerate(E) if any(set(e) <= set(Fc[j]) for j in fr_)}; vv = {v for j in fr_ for v in Fc[j]}; return dict(f=fr_, e=ev, v=vv)
def two(k1, k2, **o): return svg(150, solid(k1, 56, 62, 92, **o) + solid(k2, 164, 62, 92, **o) + tx(56, 142, 'A', 20) + tx(164, 142, 'B', 20))

class S3:
    def __init__(s, slug, cu='rectangular prism', kinds=None):
        s.r = random.Random(slug); s.cu, s.kinds = cu, kinds or list(G); s.bag, s.used = {}, set(); s.who = WHO[1:]; s.r.shuffle(s.who)
    def nm(s, k): return s.cu if k == 'cuboid' else k
    def w(s): s.who = s.who or s.r.sample(WHO[1:], len(WHO) - 1); return s.who.pop()
    def k(s, tag, ok=lambda k: True):
        """the next solid of this kind of problem: each comes once before one comes again"""
        b = s.bag.setdefault(tag, [])
        if not any(ok(x) for x in b): b[:] = b + s.r.sample(s.kinds, len(s.kinds))
        for x in b:
            if ok(x): b.remove(x); return x
    def cv(s, k, w): n = s.nm(k); d = {'f': 'Put a sticker on each face.', 'e': 'Run a finger along each edge.', 'v': 'Touch each corner.'}[w]; return ([f'Hold {A(n)}.', d, f'Count: {ct(num(k, w), w)}.'], [f'Look at the {n}.', 'Color each group a new color.', 'Add the groups.'])
    def hw(s, k, w):
        g = G[k][w]; N = [len(r) for _, r in g]
        lo = lambda t: t[0].lower() + t[1:]
        return [f'Count 1 group: {lo(g[0][0])} [[{N[0]}]]', 'Count the rest: ' + ' and '.join(f'[[{n}]]' for n in N[1:]), f'Add: {" + ".join(map(str, N))} = [[{ct(sum(N), w)}]]']
    def tool(s, k, w): return [dict(k='shapes3d', shape=k, ask=W3[w][1])]
    def say(s, k, w): g = G[k][w]; return ('I count each part. / I count the back too.', f'{" + ".join(str(len(r)) for _, r in g)} = [{ct(num(k, w), w)}].')
    def mk(s, q, how, ans, k, w, a, key, short, done=0, tools=None, say=None, big=True, before=None, st=''):
        p = P(q, how, ans, tools or s.tool(k, w), say or s.say(k, w), s.cv(k, w), q=True, done=done); p['st'] = st; p['fig'] = [before or a or pic(k), key]; return art(p, a, key, short, big)
    def step(s, k, w):
        """the picture with group 1 in color (faces: the shape is open too, so that we see every face)"""
        return svg(150, solid(k, 48, 75, 82, **grp(k, w, 1)) + drawnet(net(k), 160, 75, 112, 130, {i: c for i, c in netcol(k).items() if c == LT[0]})) if w == 'f' else pic(k, **grp(k, w, 1))
    def keyp(s, k, w):
        if w == 'f' and k in NETS: return svg(150, solid(k, 52, 75, 88, **grp(k, w)) + drawnet(net(k), 164, 75, 104, 130, netcol(k)))
        return pic(k, **grp(k, w))
    # ---- count
    def count(s, w, done=0, draw=False):
        k = s.k('c' + w); T = ct(num(k, w), w); W = W3[w][1]; a = pic(k)
        if not draw: return s.mk(f'How many {W} are there in all?', s.hw(k, w), T, k, w, a, s.keyp(k, w), T, done, st=s.step(k, w))
        if w == 'e': q, a = 'Draw over every edge. How many edges are there?', pic(k, light=True)
        elif w == 'v': q = 'Draw a dot on every vertex. How many vertices are there?'
        else: q = 'Draw a dot on each face we can see. How many faces are there in all?'
        return s.mk(q, s.hw(k, w), T, k, w, a, s.keyp(k, w), T, done)
    def chCount(s, w):
        k = {'f': 'cube', 'e': 'cuboid', 'v': 'cuboid'}[w]; g = G[k][w]; n = num(k, w); W = W3[w][1]; N = [len(r) for _, r in g]; t = s.nm(k)
        if w == 'f': c = [('Count 1 group', 'A face is a {y:flat side}. Top and bottom: {b:2} faces. The bottom hides.', pic(k, **grp(k, w, 1))), ('Count the rest', 'Open it flat to see them all. Around the sides: {o:4} faces.', one(drawnet(net(k), 88, 75, 150, 124, netcol(k))))]; bad = 'Do not count only the faces we see. The hidden faces count too.'
        elif w == 'v': c = [('Count 1 group', 'A vertex is a {y:corner}. The top has {b:4}.', pic(k, **grp(k, w, 1))), ('Count the rest', 'The bottom has {o:4}. One is at the back.', pic(k, **grp(k, w)))]; bad = 'There is a corner at the back too. We do not see it on a real box.'
        else: c = [('Count 1 group', 'An edge is a {y:line} where 2 faces meet. The top has {b:4}.', pic(k, **grp(k, w, 1))), ('Count the rest', 'The bottom has {o:4}. {g:4} more go from the bottom to the top.', pic(k, **grp(k, w)))]; bad = 'The dashed lines are edges at the back. Count them too.'
        z = 34 if len(N) < 3 else 30; c.append(('Add', f'{" + ".join("{" + "bog"[i] + ":" + str(x) + "}" for i, x in enumerate(N))} = {{y:{ct(n, w)}}}. {{g:✓}}', svg(120, eq(62, [y for i, x in enumerate(N) for y in ([] if not i else ['+']) + [(str(x), 0, 0, CO[i])]] + ['=', (str(n), 0, 0, '#111', None, None, YE)], z))))
        return chart(f'Count the {W}', f'How many {W} does {A(t)} have?', c, bad, f'“{" and ".join(map(str, N))} make {n}. {A(t).capitalize()} has {ct(n, w)}.”')
    # ---- some edges are not drawn
    def missing(s, done=0, draw=False, straw=False):
        k = s.k('m', lambda k: k != 'hexagonal prism'); n = num(k, 'e'); u = 'straw' if straw else 'edge'
        for _ in range(500):
            m = s.r.randint(2, {6: 2, 8: 3, 9: 3}.get(n, 4)); M = tuple(sorted(s.r.sample(range(n), m)))
            if (k, M) not in s.used and ((k, m) not in s.used or _ > 200): break
        s.used |= {(k, M), (k, m)}; D = dict.fromkeys(range(FEV[k][2]), '#111'); a = pic(k, miss=M, dots=D); key = pic(k, ec=dict.fromkeys(M, OR), dots=D, shade=False); t = s.nm(k); how = [f'Know the whole: [[{n}]] {u}s', f'Count what we see: [[{n - m}]]', f'Take away: {n} − {n - m} = [[{m}]]']; say = (f'{A(t).capitalize()} has {n} {u}s. / I see {n - m}.', f'{n} − {n - m} = [{m}]. / {m} are missing.'); T = [dict(k='partwhole', whole=n, parts=[n - m, '?'], answer=m)]
        q = f'Draw the missing {u}s of the {t}. How many did you draw?' if draw else f'This is {A(t)}. Some {u}s are missing. How many?'; p = s.mk(q, how, ct(m, u), k, 'e', a, key, str(m), done, T, say); p['sum'] = [f'{n} − {n - m} =', str(m), f'[{m}] {u}s are missing.']; return p
    def chMissing(s, straw=False):
        k, M = 'cube', (4, 5, 9); D = dict.fromkeys(range(8), '#111'); u = 'straw' if straw else 'edge'
        c = [('Know the whole', f'A cube has {{b:12 {u}s}}: 4 top, 4 bottom, 4 sides.', pic(k, ec=dict.fromkeys(range(12), BL), shade=False)), ('Count what we see', f'We see {{o:9 {u}s}}.', pic(k, miss=M, dots=D, ec={i: OR for i in range(12) if i not in M})), ('Take away', f'{{b:12}} − {{o:9}} = {{r:3}}. {{r:3 {u}s}} are missing. {{g:✓}}', pic(k, ec=dict.fromkeys(M, RE), dots=D, shade=False))]
        return chart(f'Find the missing {u}s', f'Some {u}s of the cube are missing.', c, f'The back has {u}s too. They are the dashed lines.', f'“12 take away 9 is 3. 3 {u}s are missing.”')
    # ---- which has more
    def more(s, w, done=0, draw=False):
        while 1:
            a, b = s.r.sample([k for k in s.kinds if k in G], 2)
            if num(a, w) != num(b, w) and frozenset((a, b)) not in s.used: break
        s.used.add(frozenset((a, b))); n, m = num(a, w), num(b, w); W = W3[w][1]; i = m > n; t = [a, b][i]; L = 'AB'[i]; how = [f'Count A: [[{ct(n, w)}]]', f'Count B: [[{ct(m, w)}]]', f'Compare: {max(n, m)} is more. It is [[{L}, the {s.nm(t)}]]']; key = two(a, b) + ''
        key = svg(150, ''.join(solid(k, x, 62, 92, **grp(k, w)) for k, x in ((a, 56), (b, 164))) + hl(38 + 108 * i, 124, 36, 26) + tx(56, 144, f'A {n}', 18) + tx(164, 144, f'B {m}', 18))
        q = f'Color the shape with more {W}. Which shape has more {W}?' if draw else f'Which shape has more {W}, A or B?'
        p = s.mk(q, how, f'{L}, the {s.nm(t)}. {max(n, m)} is more than {min(n, m)}.', a, w, two(a, b), key, s.nm(t), done, [dict(k='shapes3d', shapes=[a, b], ask=W)], (f'A has {n}. B has {m}. / {max(n, m)} is more.', f'The [{s.nm(t)}] has more {W}.'), st=svg(150, solid(a, 56, 62, 92, **grp(a, w)) + solid(b, 164, 62, 92) + tx(56, 144, f'A {n}', 18) + tx(164, 142, 'B', 20))); return p
    def chMore(s, w):
        a, b = 'square pyramid', 'cube'; W = W3[w][1]; n, m = num(a, w), num(b, w)
        c = [('Count A', f'The square pyramid has {{b:{ct(n, w)}}}.', pic(a, **{x: dict.fromkeys(y, LT[0] if x == 'col' else BL) for x, y in grp(a, w).items()})), ('Count B', f'The cube has {{o:{ct(m, w)}}}.', pic(b, **{x: dict.fromkeys(y, LT[1] if x == 'col' else OR) for x, y in grp(b, w).items()})), ('Compare', f'{{o:{m}}} is more than {{b:{n}}}. {{y:B}} has more. {{g:✓}}', svg(130, eq(62, [(str(m), 0, 0, OR, None, None, YE), '>', (str(n), 0, 0, BL)], 40)))]
        return chart(f'Which has more {W}?', 'A is a square pyramid. B is a cube.', c, 'A bigger drawing does not mean more. Count each shape.', f'“{m} is more than {n}. The cube has more {W}.”')
    # ---- is it right
    def right(s, w, done=0, draw=False, ok=False):
        w = s.r.choice('ev') if w == '*' else w; k = s.k('r' + w, lambda k: num(k, w) > len(seen(k)[w])); n, v = num(k, w), len(seen(k)[w]); t = s.nm(k); W = W3[w][1]; x = s.w(); T = ct(n, w)
        if draw:
            if w == 'e': q, a = f'Draw the edges at the back of the {t}. How many edges are there in all?', pic(k, hide=False, shade=False, dots=dict.fromkeys(range(FEV[k][2]), '#111'))
            elif w == 'v': q, a = f'{x} put dots on {v} vertices. Draw the missing {"dot" if n - v == 1 else "dots"}. How many vertices in all?', pic(k, dots=dict.fromkeys(seen(k)['v'], '#111'))
            else: q, a = f'{x} counted {v} faces. Color them. How many faces are there in all?', pic(k)
            return s.mk(q, [f'We see: [[{v}]]', f'At the back: [[{n - v}]]', f'In all: {v} + {n - v} = [[{T}]]'], T, k, w, a, s.keyp(k, w), T, done, say=(f'{v} are easy to see. / {n - v} more at the back.', f'In all there are [{T}].'))
        why = (f'{x} counted the hidden faces too.' if ok else f'{x} did not count the hidden {W3[w][n - v != 1]}.') if w == 'f' else f'{x} counted the back too.' if ok else f'{x} did not count the {W3[w][n - v != 1]} at the back.'
        return s.mk(f'{x} says this shape has {ct(n if ok else v, w)}. Is {x} right?', [f'Count what we see: [[{v}]]', f'Count the rest: [[{n - v}]]', f'Compare: {v} + {n - v} = [[{n}]]. Is {x} right? [[{"Yes" if ok else "No"}]]'], f'{"Yes" if ok else "No"}. It has {T}. {why}', k, w, pic(k), s.keyp(k, w), T, done, say=('I count it myself. / I count the back too.', f'It has [{T}]. / {x} is [{"right" if ok else "not right"}].'), st=pic(k, **{dict(e='ec', v='dots', f='col')[w]: dict.fromkeys(seen(k)[w], LT[0] if w == 'f' else BL)}))
    def chRight(s, w):
        w = 'e' if w == '*' else w; k = 'cube'; n, v = num(k, w), len(seen(k)[w]); W = W3[w][1]; o = {'e': 'ec', 'v': 'dots', 'f': 'col'}[w]; sc = seen(k)[w]; back = [i for i in range(n) if i not in sc]
        c1 = pic(k, **{o: dict.fromkeys(sc, LT[0] if w == 'f' else BL)}); c2 = pic(k, **{o: {**dict.fromkeys(sc, BL), **dict.fromkeys(back, RE)}}) if w != 'f' else one(drawnet(net(k), 88, 75, 150, 124, {i: '#F5A9A2' if i > 2 else LT[0] for i in range(6)}))
        c = [('Count what we see', f'We see {{b:{ct(v, w)}}}. Omar stopped here.', c1), ('Count the rest', (f'{{r:{n - v} more}} are hidden. Open the cube flat to see them.' if w == 'f' else f'{{r:{n - v} more}} {"is" if n - v == 1 else "are"} at the back.'), c2), ('Compare', f'{{b:{v}}} + {{r:{n - v}}} = {{y:{n}}}. Omar said {v}. Omar is {{r:not right}}.', svg(120, eq(62, [(str(v), 0, 0, BL), '+', (str(n - v), 0, 0, RE), '=', (str(n), 0, 0, '#111', None, None, YE)], 34)))]
        return chart('Is it right?', f'Omar says a cube has {ct(v, w)}.', c, 'Count it yourself first. Then say yes or no.', f'“A cube has {ct(n, w)}. Omar is not right.”')
    # ---- faces, edges and vertices together
    def fev(s, done=0, draw=False):
        k = s.k('fev'); a, b, c = FEV[k]; T = f'{a} faces, {b} edges, {c} vertices'; t = s.nm(k); how = [f'Count the faces: [[{a}]]', f'Count the edges: [[{b}]]', f'Count the vertices: [[{c}]]']; key = pic(k, ec=dict.fromkeys(range(b), BL), dots=dict.fromkeys(range(c), OR)); say = ('Faces are flat. Edges are lines. / Vertices are corners.', f'It has [{T}].')
        q = f'Draw the edges at the back of the {t}. Then count the faces, edges and vertices.' if draw else 'Write how many faces, edges and vertices there are.'
        return s.mk(q, how, T, k, 'e', pic(k, hide=False, shade=False, dots=dict.fromkeys(range(c), '#111')) if draw else pic(k), key, T, done, [dict(k='shapes3d', shape=k, ask='')], say, st=svg(150, solid(k, 48, 75, 82) + drawnet(net(k), 160, 75, 112, 130, netcol(k))))
    def chFev(s):
        k = 'triangular prism'; c = [('Count the faces', '{b:2 triangles} and {o:3 rectangles}: {y:5 faces}.', one(drawnet(net(k), 88, 75, 130, 134, netcol(k)))), ('Count the edges', '{b:3} and {o:3} on the triangles, {g:3} long ones: {y:9 edges}.', pic(k, **grp(k, 'e'))), ('Count the vertices', '{b:3} at one end and {o:3} at the other end: {y:6 vertices}. {g:✓}', pic(k, **grp(k, 'v')))]
        return chart('Faces, edges and vertices', 'Count them on a triangular prism.', c, 'A face is <b>flat</b>. An edge is a <b>line</b>. A vertex is a <b>corner</b>.', '“5 faces, 9 edges, 6 vertices. I counted the back too.”')
    def facesof(s, done=0, draw=False):
        k = s.k('fo'); L = FACES[k]; t = s.nm(k); T = ' and '.join(ct(n, f) for n, f in L); n = sum(x for x, _ in L); a = pic(k); D = ''.join(flat(f, x, 66, 74) + tx(x, 136, f'× {m_}', 22) for (m_, f), x in zip(L, (110,) if len(L) == 1 else (58, 162))); key = svg(150, D)
        how = ['Open it flat: see every face', 'Name each shape: ' + ', '.join(f'[[{m_}]] {f}{"s" * (m_ > 1)}' for m_, f in L), f'Count them all: [[{ct(n, "f")}]]' if len(L) == 1 else f'Count them all: {" + ".join(str(m_) for m_, _ in L)} = [[{ct(n, "f")}]]']
        q = f'Draw each kind of face of this {t}. Write how many of each. How many faces are there in all?' if draw else 'Name the shape of each face. How many faces are there in all?'
        if draw: a = onpaper(k)
        return s.mk(q, how, f'{T}. {ct(n, "f")} in all.', k, 'f', a, key, ct(n, 'f'), done, say=('I look at every face. / I name its shape.', f'{T} make [{ct(n, "f")}].'), st=svg(150, solid(k, 48, 75, 82) + drawnet(net(k), 160, 75, 112, 130)))
    def chFaces(s):
        k = 'square pyramid'; N = net(k); c = [('Open it flat', 'Open the shape. Now we see {y:every face}.', svg(150, solid(k, 52, 75, 88) + '<path d="M94 71h14v-7l14 11l-14 11v-7h-14Z" fill="%s"/>' % RE + drawnet(N, 172, 75, 90, 130))), ('Name each shape', '{b:1 square} at the bottom. {o:4 triangles} around it.', one(drawnet(N, 88, 75, 130, 134, netcol(k)))), ('Count them all', '{b:1} + {o:4} = {y:5 faces}. {g:✓}', svg(130, flat('square', 56, 52, 62, LT[0]) + tx(56, 112, '× 1', 22, BL) + flat('triangle', 164, 52, 66, LT[1]) + tx(164, 112, '× 4', 22, OR)))]
        return chart('Which shapes are the faces?', 'Look at a square pyramid. What shapes are its faces?', c, 'The bottom is a face too. We do not see it when the shape stands up.', '“1 square and 4 triangles make 5 faces.”')
    # ---- models from straws and clay balls: a straw is an edge, a ball is a vertex
    def sb(s, k): return f'{num(k, "e")} straws and {num(k, "v")} balls'
    def straws(s, done=0, draw=False):
        k = s.k('st'); t = s.nm(k); g, h = G[k]['e'], G[k]['v']; T = s.sb(k); add = lambda g: ' + '.join(str(len(r)) for _, r in g); m = tuple(g[-1][1]); D = lambda c: dict.fromkeys(range(num(k, 'v')), c)
        how = [f'Count the straws: {add(g)} = [[{num(k, "e")}]]', f'Count the balls: {add(h)} = [[{num(k, "v")}]]', f'Write both: [[w|{T}]]']; key = pic(k, shade=False, w=4, dots=D(RE), **grp(k, 'e'))
        q = f'Draw the missing straws of the {t}. How many straws and clay balls does it need in all?' if draw else f'How many straws and clay balls make this {t}?'
        return s.mk(q, how, T, k, 'e', pic(k, shade=False, w=4, dots=D('#111'), miss=m if draw else ()), key, T, done, say=('A straw is an edge. / A ball is a vertex.', f'It needs [{T}].'), st=pic(k, shade=False, w=4, **grp(k, 'e')))
    def chStraws(s):
        k = 'cuboid'; c = [('Count the straws', 'Each {y:edge} is a straw: {b:4} + {o:4} + {g:4} = 12 straws.', pic(k, shade=False, w=4, **grp(k, 'e'))), ('Count the balls', 'Each {y:corner} has a ball: {b:4} + {o:4} = 8 balls.', pic(k, shade=False, w=3, **grp(k, 'v'))), ('Write both', 'It needs {y:12 straws} and {y:8 balls}. {g:✓}', svg(130, tx(110, 52, '12 straws', 30, BL) + tx(110, 98, '8 balls', 30, OR)))]
        return chart('Straws and clay balls', f'Make a {s.nm(k)}.', c, 'Count the straws at the back too. They are dashed here.', '“12 edges, so 12 straws. 8 corners, so 8 balls.”')
    def enough(s, done=0, draw=False):
        x = s.w(); s.en = getattr(s, 'en', -1) + 1
        if draw:
            while 1:
                O = s.r.sample([k for k in s.kinds], 2)
                if num(O[0], 'e') != num(O[1], 'e') and frozenset(O) not in s.used: break
            s.used.add(frozenset(O)); i = num(O[1], 'e') < num(O[0], 'e'); a = O[i]; L = 'AB'[i]; n, v = num(a, 'e'), num(a, 'v'); h = n + s.r.randint(0, min(1, num(O[1 - i], 'e') - n - 1)); u = v + s.r.randint(0, 1)
            key = svg(150, ''.join(solid(k, z, 62, 92, **(dict(ec=dict.fromkeys(range(num(k, 'e')), GR)) if k == a else {})) for k, z in zip(O, (56, 164))) + tx(56, 142, 'A', 20) + tx(164, 142, 'B', 20))
            return s.mk(f'{x} has {h} straws and {u} clay balls. Color the shape {x} can make.', [f'A needs [[{FEV[O[0]][1]}]] straws. B needs [[{FEV[O[1]][1]}]]', f'So it is [[{L}]]'], f'{L}, the {s.nm(a)}: {n} straws, {v} balls.', a, 'e', two(*O), key, f'{n} straws and {v} balls', done, [dict(k='shapes3d', shape=a, ask='edges')], ('I count the edges of each shape. / An edge is a straw.', f'The {s.nm(a)} needs [{n} straws and {v} balls].'))
        k = s.k('en', lambda k: num(k, 'e') < 18); t = s.nm(k); n, v = num(k, 'e'), num(k, 'v'); ok = s.en % 2 == 0; m = s.r.randint(1, 2); h = n + s.r.randint(0, 2) if ok else n - m; u = v + s.r.randint(0 if ok else 1, 2); T = s.sb(k); w = 'Yes' if ok else 'No'
        why = f'{x} has enough.' if ok else f'{x} needs {m} more straw{"s" * (m > 1)}.'
        return s.mk(f'{x} has {h} straws and {u} clay balls. Can {x} make this shape?', [f'Count what it needs: [[{n}]] straws, [[{v}]] balls', f'Compare the straws: [[{"enough" if ok else "not enough"}]]', f'Compare the balls: [[enough]]. So [[{w}]]'], f'{w}. It needs {T}. {why}', k, 'e', pic(k, shade=False), pic(k, shade=False, dots=dict.fromkeys(range(v), RE), **grp(k, 'e')), T, done, say=(f'It needs {T}. / {x} has {h} and {u}.', f'[{w}]. / It needs [{T}].'), st=pic(k, shade=False, dots=dict.fromkeys(range(v), OR), ec=dict.fromkeys(range(n), BL), w=4))
    def chEnough(s):
        k = 'square pyramid'; z = lambda a, b, p, q: svg(130, tx(110, 50, a, 26, p) + tx(110, 96, b, 26, q)); c = [('Count what it needs', 'It needs {b:8 straws} and {o:5 balls}.', pic(k, shade=False, ec=dict.fromkeys(range(8), BL), dots=dict.fromkeys(range(5), OR), w=4)), ('Compare the straws', 'Sara has {r:7 straws}. {r:7} is less than {b:8}. It is not enough.', z('needs 8', 'has 7', BL, RE)), ('Compare the balls', 'Sara has {g:6 balls}. That is enough. But the {r:straws are not}. {r:No.}', z('needs 5 ✓', 'has 6', GR, OR))]
        return chart('Is it enough?', 'Sara has 7 straws and 6 balls. Can Sara make a square pyramid?', c, 'Check <b>both</b>: the straws and the balls.', '“It needs 8 straws. Sara has 7. Sara cannot make it.”')
    # ---- nets
    def netname(s, done=0, draw=False):
        k = s.k('nn'); t = s.nm(k); L = NETF[k]; N = net(k); T = ' and '.join(ct(n, f) for n, f in L); so = 'square cuboid' if k == 'cuboid' else k
        how = ['Color each kind of face', 'Count each kind: ' + ', '.join(f'[[{m_}]] {f}{"s" * (m_ > 1)}' for m_, f in L), f'Fold it up: [[w|{t}]]']; key = svg(150, drawnet(N, 60, 75, 106, 130, kindcol(k)) + solid(so, 168, 75, 88))
        q = '1 face is missing from this net. Draw it. Tell which 3D shape the net makes.' if draw else 'Tell which 3D shape this net makes.'
        return s.mk(q, how, t, k, 'f', netpic(N, (len(N) - 1,) if draw else ()), key, t, done, [dict(k='shapes3d', shape=k, show=['net'])], (f'The net has {T}. / I fold it up.', f'It makes a [{t}].'), st=svg(150, drawnet(N, 110, 75, 176, 134, kindcol(k))))
    def chNet(s):
        k = 'triangular prism'; N = net(k); c = [('Color each kind', 'A net is a 3D shape opened flat. {b:Rectangles} are blue. {o:Triangles} are orange.', one(drawnet(N, 88, 75, 130, 134, kindcol(k)))), ('Count each kind', '{b:3 rectangles} and {o:2 triangles}.', one(drawnet(N, 88, 75, 130, 134, kindcol(k), nums=[1, 2, 3, 1, 2]))), ('Fold it up', 'The rectangles go around. The triangles close the ends: a {y:triangular prism}. {g:✓}', pic(k, col={0: LT[1], 1: LT[1], 2: LT[0], 3: LT[0], 4: LT[0]}))]
        return chart('Which shape does it make?', 'Look at the net.', c, '3 rectangles go around a <b>prism</b>. In a <b>pyramid</b>, triangles meet at 1 point.', '“3 rectangles and 2 triangles make a triangular prism.”')
    def netof(s, done=0, draw=False):
        k = s.k('no' + 'pd'[draw], lambda k: k in NETS and (not draw or k not in s.last)); s.last = getattr(s, 'last', []) + [k]; s.last = s.last[-2:]; L = NETF[k]; T = [ct(n, f) for n, f in L]; t = s.nm(k); a = pic(k); key = svg(150, drawnet(net(k), 110, 75, 160, 136, kindcol(k))); two_ = [i for i, c in kindcol(k).items() if c == LT[1]]
        if k == 'cuboid': a = one(solid('square cuboid', 88, 75, Z))
        nm = lambda i: L[i][1] + 's' * (L[i][0] > 1); how = [f'Draw 1 kind of face: [[{L[0][0]}]] {nm(0)}', f'Add the other kind: [[{L[1][0]}]] {nm(1)}' if len(L) > 1 else 'Add the other kind: there is [[no]] other kind', f'Count and check: [[w|{" and ".join(T)}]]']
        q = f'{"Draw" if draw else "Think of"} the net of this {t}. Complete the sentence: The net has ...'
        if draw: a = onpaper('square cuboid' if k == 'cuboid' else k)
        return s.mk(q, how, 'The net has ' + ' and '.join(T) + '.', k, 'f', a, key, ' and '.join(T), done, [dict(k='shapes3d', shape=k, show=['net'])], ('I open the shape in my head. / I count each kind of face.', f'The net has [{" and ".join(T)}].'), st=svg(150, solid('square cuboid' if k == 'cuboid' else k, 48, 75, 82) + drawnet(net(k), 160, 75, 112, 130, kindcol(k), two_)))
    def chNetof(s):
        k = 'square pyramid'; c = [('Draw 1 kind of face', 'The bottom is {b:1 square}. Draw it first.', svg(150, drawnet(net(k), 110, 75, 160, 134, {0: LT[0]}, (1, 2, 3, 4)))), ('Add the other kind', 'Each side of the square joins {o:1 triangle}: {o:4 triangles}.', svg(150, drawnet(net(k), 110, 75, 160, 134, netcol(k), (3, 4)))), ('Count and check', '{b:1 square} + {o:4 triangles} = {y:5 faces}. A square pyramid has 5 faces. {g:✓}', svg(150, drawnet(net(k), 110, 75, 160, 134, netcol(k))))]
        return chart('Draw a net', 'Draw the net of a square pyramid.', c, 'The net must have <b>every</b> face, and each face only 1 time.', '“1 square and 4 triangles. That is every face.”')
    def cubenet(s, done=0, draw=False):
        """5, 6 or 7 squares: is it the net of a cube? (a cube has 6)"""
        s.cn = getattr(s, 'cn', -1) + 1; x = s.w(); base = CUBE[s.cn % len(CUBE)]; n = 5 if draw else (6, 5, 7, 6)[s.cn % 4]
        if n == 6: C = base
        elif n == 5: C = [c for c in base if c != (base[0] if s.cn % 2 else base[-1])]
        else: C = base + [(4, 1)] if (3, 1) in base else base + [(4, 2)]
        N = [sq_(*c) for c in C]; F6 = [sq_(*c) for c in base]; a = netpic(N); T = '6 squares'; tl = [dict(k='shapes3d', shape='cube', show=['net'])]
        if draw: return s.mk('This net of a cube is not finished. Draw the missing square. How many squares are in the net of a cube?', ['Count the faces: [[6]]', 'Count the squares: [[5]]', f'Compare: draw 1 more, [[{T}]]'], T, 'cube', 'f', a, svg(150, drawnet(F6, 110, 75, 170, 130, {i: LT[1] for i, c in enumerate(base) if c not in C})), T, done, tl, ('A cube has 6 faces. / Each face is 1 square.', f'The net has [{T}].'))
        ok = n == 6; why = 'It folds up with no gap.' if ok else f'This one has {n}.'
        return s.mk(f'{x} says this is the net of a cube. Is {x} right? How many squares are in the net of a cube?', ['Count the faces: [[6]]', f'Count the squares: [[{n}]]', f'Compare: is it right? [[{"Yes" if ok else "No"}]]'], f'{"Yes" if ok else "No"}. The net of a cube has {T}. {why}', 'cube', 'f', a, svg(150, drawnet(N, 110, 75, 170, 130, {i: LT[0] for i in range(n)}, nums=list(range(1, n + 1)))), T, done, tl, ('A cube has 6 faces. / I count the squares.', f'The net of a cube has [{T}].'))
    def chCube(s):
        c = [('Count the faces', 'A cube has {b:6 faces}. Each face is a square.', pic('cube', col={i: LT[0] for i in seen('cube')['f']})), ('Count the squares', 'This net has only {o:5 squares}.', svg(150, drawnet([sq_(*c) for c in CUBE[0][:-1]], 110, 75, 170, 130, {i: LT[1] for i in range(5)}, nums=[1, 2, 3, 4, 5]))), ('Compare', '{o:5} is not {b:6}. The {y:yellow} face is missing. {r:It does not make a cube.}', svg(150, drawnet([sq_(*c) for c in CUBE[0]], 110, 75, 170, 130, {5: YE}) + ''))]
        return chart('Is it the net of a cube?', 'Look at this net.', c, '6 squares are needed. They must also fold up with no gap and no face 2 times.', '“A cube has 6 faces, so its net has 6 squares.”')
def onpaper(k): return svg(150, solid(k, 36, 75, 62) + f'<g transform="translate(35 0)">{squares(9, 9, 220, 150, 15)}</g>')          # a small solid and squares to draw on
def netpic(N, miss=()): return svg(150, drawnet(N, 110, 75, 176, 134, miss=miss))
NETS = ('cube', 'cuboid', 'triangular prism', 'square pyramid', 'triangular pyramid')
NETF = {k: v for k, v in FACES.items() if k in NETS} | {'cuboid': [(4, 'rectangle'), (2, 'square')], 'triangular prism': [(3, 'rectangle'), (2, 'triangle')]}
def netcol(k): N = net(k); a = {'hexagonal prism': (6, 7), 'cube': (4, 5), 'cuboid': (4, 5), 'triangular prism': (3, 4), 'square pyramid': (0,), 'triangular pyramid': (0,)}[k]; a = (0, 5) if k == 'cube' else a; return {i: LT[0 if i in a else 1] for i in range(len(N))}
def kindcol(k): L = [f for _, f in NETF[k]]; return {i: LT[L.index(n)] for i, (n, _) in enumerate(net(k))}          # the first kind of face blue, the other orange
MESH['square cuboid'] = box(.85, 1.5, .85)

def W(m_, *a): return lambda s: (lambda *b, **k: getattr(s, m_)(*a, *b, **k))
ALL = list(G); G1K = ['cube', 'cuboid', 'triangular prism', 'square pyramid', 'triangular pyramid']
def cnt(w): return (f'Count the {W3[w][1]}', W('chCount', w), W('count', w), 0)
def rig(w): return ('Is it right?', W('chRight', w), W('right', w), 1)
LIST = {
    'g1-count-edges-on-3d-shapes': (dict(kinds=ALL), [cnt('e'), ('Find the missing edges', W('chMissing'), W('missing'), 0), rig('e')]),
    'g1-count-faces-on-3d-shapes': (dict(kinds=ALL), [cnt('f'), ('Which has more faces?', W('chMore', 'f'), W('more', 'f'), 0), rig('f')]),
    'g1-count-vertices-on-3d-shapes': (dict(kinds=ALL), [cnt('v'), ('Which has more vertices?', W('chMore', 'v'), W('more', 'v'), 0), rig('v')]),
    'g2-make-3d-shapes': (dict(kinds=ALL), [('Straws and clay balls', W('chStraws'), W('straws'), 0), ('Find the missing straws', W('chMissing', True), lambda s: (lambda d=0, draw=False: s.missing(d, draw, True)), 0), ('Is it enough?', W('chEnough'), W('enough'), 0)]),
    'g2-recognise-and-describe-3d-shapes': (dict(kinds=ALL), [('Faces, edges and vertices', W('chFev'), W('fev'), 0), ('Which shapes are the faces?', W('chFaces'), W('facesof'), 0), rig('*')]),
    'g4-3d-shapes': (dict(kinds=ALL), [('Faces, edges and vertices', W('chFev'), W('fev'), 0), ('Which shapes are the faces?', W('chFaces'), W('facesof'), 0), rig('*')]),
    'g5-nets-of-3d-shapes': (dict(kinds=list(NETS)), [('Which shape does it make?', W('chNet'), W('netname'), 0), ('Draw a net', W('chNetof'), W('netof'), 0), ('Is it the net of a cube?', W('chCube'), W('cubenet'), 0)]),
}
def lesson(slug, o, T, info):
    s = S3(slug, **o); B = []; seen = set()
    def new(f):
        def g(*a, **k):
            for _ in range(60):          # no problem comes 2 times in a lesson
                p = f(*a, **k); q = p['prompt'], p['art']
                if q not in seen: seen.add(q); return p
            raise SystemExit(slug + ': the same problem again')
        return g
    for name, ch, f, r in T:
        f = new(f(s)); k = (lambda i, d=0, draw=False: f(d, draw, ok=i in (1, 2))) if r else (lambda i, d=0, draw=False: f(d, draw))
        B.append(dict(name=name, chart=ch(s)(), finish=[k(0, 1), k(1)], own=[k(2), k(3), k(4, 0, True), k(5, 0, True)]))
    for t in B:          # step 1 is ticked in the first problem: its picture has that step done
        for p in t['finish']:
            if p['done'] and p.get('st'): p['art'] = p['st']
    x = (2, 0) if T[0][0].startswith('Faces,') else (1, 2); g = slug[1]; ex = [new(T[x[0]][2](s))(0, False), new(T[x[1]][2](s))(0, True)]
    return dict(grade=g, cls='g' + g, std=info['ccss'].replace(', ', ' · '), title=info['title'], types=B, exit=ex)
def lessons(): I = index(); return {q: lesson(q, o, T, I[q]) for q, (o, T) in LIST.items()}
