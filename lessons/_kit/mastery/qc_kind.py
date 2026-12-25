"""Mastery Practice: name and sort 3D (and 2D) shapes, Kindergarten and Grade 1 (5 lessons). Drawings: qc_solid.py.
Young students circle, color, match and sort the 3D shapes; they draw the flat ones. Yellow = the shapes we choose."""
from qc_base import *
import re
from qc_solid import solid, flat

FL = ('circle', 'triangle', 'square', 'rectangle', 'pentagon', 'hexagon')
ROLL, STACK = ('sphere', 'cylinder', 'cone'), ('cube', 'cuboid', 'cylinder')
SOL = ('cube', 'cuboid', 'sphere', 'cylinder', 'cone', 'pyramid')
LIKE = {'sphere': 'round like a ball', 'cube': 'like a toy block', 'cuboid': 'like a box', 'cylinder': 'like a can', 'cone': 'like a party hat', 'pyramid': 'a shape with 1 point on top'}
FEAT = {'sphere': 'it is round all over', 'cube': 'all faces are squares', 'cuboid': 'some faces are long', 'cylinder': '2 flat circles', 'cone': '1 point and 1 circle', 'pyramid': '1 point and flat sides'}
NOT = {'cube': 'a {} is long', 'cuboid': 'a {} has only squares', 'sphere': 'a {} has flat circles', 'cylinder': 'a {} has a point', 'cone': 'a {} has no circle', 'pyramid': 'a {} has a circle', 'pentagon': 'a {} has 6 sides', 'hexagon': 'a {} has 5 sides', 'rectangle': 'a {} has 4 equal sides'}          # why the other name is wrong
FACE = {'cube': 'square', 'cuboid': 'rectangle', 'cylinder': 'circle', 'cone': 'circle', 'triangular prism': 'triangle'}
def cp(t): return t[0].upper() + t[1:]
def A(n): return ('an ' if n[0] in 'aeiou' else 'a ') + n
def ands(L): return L[0] if len(L) == 1 else ', '.join(L[:-1]) + ' and ' + L[-1]
def pc(k, x, y, z, color=''):
    if k in FL: return flat(k, x, y, z * .8, color or '#fff')
    return solid('square pyramid' if k == 'pyramid' else k, x, y, z, hide=False, shade=not color and color != 0)
def spots_(n, wide=False):
    """where n shapes go: (x, y), size, height of the picture"""
    if wide: s = 220 / n; return [(s * (i + .5), 50) for i in range(n)], min(56, s - 9), 100
    if n <= 3: s = 220 / n; return [(s * (i + .5), 50) for i in range(n)], 66 if n > 1 else 92, 104
    if n == 4: return [(42 + 110 * (i % 2), 40 + 82 * (i // 2)) for i in range(4)], 62, 164
    return [(36 + 73 * (i % 3), 38 + 82 * (i // 3)) for i in range(n)], 58, 164
def show(L, hi=(), size=None, wide=False, letters=True, white=False, box=None, no=()):
    """the shapes with their letters; hi = the ones to choose, in yellow; box = {shape: color} a line around it; no = the shapes crossed out"""
    P_, z, H = spots_(len(L), wide); o = ''; side = len(L) == 4 and not wide
    for i, (k, (x, y)) in enumerate(zip(L, P_)):
        if i in hi: o += f'<rect x="{x - z * .56:.1f}" y="{y - z * .56:.1f}" width="{z * 1.12 + (28 if side else 0):.1f}" height="{z * 1.12 + (0 if side or not letters else 20):.1f}" rx="9" fill="{YE}"/>'
        o += pc(k, x, y, z * (size[i] if size else 1), 0 if white else '')
        if box and i in box: o += f'<rect x="{x - z * .58:.1f}" y="{y - z * .58:.1f}" width="{z * 1.16 + (30 if side else 0):.1f}" height="{z * 1.16 + (0 if side or not letters else 20):.1f}" rx="9" fill="none" stroke="{box[i]}" stroke-width="3"/>'
        if i in no: o += f'<path d="M{x - z * .45:.1f} {y - z * .45:.1f}L{x + z * .45:.1f} {y + z * .45:.1f}M{x + z * .45:.1f} {y - z * .45:.1f}L{x - z * .45:.1f} {y + z * .45:.1f}" stroke="{RE}" stroke-width="4"/>'
        if letters and len(L) > 1: o += tx(x + z * .5 + 17, y + 7, 'ABCDEF'[i], 19) if side else tx(x, y + z * .5 + 17, 'ABCDEF'[i], 18)
    return svg(H, o)

def low(p, d=14):
    """room over a picture with a box, so that the box does not touch the words Work here"""
    return re.sub(r'viewBox="0 0 (\S+) (\d+)"', lambda m: f'viewBox="0 {-d} {m[1]} {int(m[2]) + d}"', p, count=1)

class Kd(Base):
    def __init__(s, slug):
        super().__init__(slug); s.K = slug[0] == 'k'; s.cu = 'rectangular prism'; s.un = {'cuboid': s.cu}
    def n(s, k): return s.un.get(k, k)
    def tl(s, L, yes, boxes, why, fin, eq, reason=None, ask='Look at each shape.'):
        """sort the shapes into 2 boxes; many shapes: the ones of a box go in together"""
        o = sorted(range(len(L)), key=lambda i: i not in yes) if len(L) > 4 else range(len(L)); say = lambda i: (reason[i not in yes] if reason and len(L) > 4 else f'{"ABCDEF"[i]} is {A(s.n(L[i]))}')
        return so([[s.n(L[i]), int(i not in yes), say(i)] for i in o], boxes, ask, fin, why, fin.replace('[', '<b>').replace(']', '</b>'), eq, ['ABCDEF'[i] for i in o])
    def pick(s, q, L, yes, how, boxes, why, done, draw=False, size=None, verb='Circle', ans=None, reason=None, letters=True, last=None):
        T_ = ands(['ABCDEF'[i] for i in sorted(yes)]); ans = ans or T_
        return s.pr(q, how + [f'{last or verb + (" them" if len(yes) > 1 else " it")}: [[{T_}]]'], ans, show(L, (), size, white=draw), show(L, yes, size), T_, [s.tl(L, yes, boxes, why, f'{verb} [{T_}].', [f'{verb}:', T_], reason)], (why, f'{verb} [{T_}].'), (['Pick up each shape.', 'Look at it and feel it.', f'Find {"the ones" if len(yes) > 1 else "the one"} we need.'], ['Look at each shape.', 'Put a dot by each one we need.', 'Check the others.']), done)
    def mix(s, tag, pool, n, no=()): L = [k for k in pool if k not in no]; return s.r.sample(L, n)
    def put(s, good, rest): L = good + rest; o = list(range(len(L))); s.r.shuffle(o); return [L[i] for i in o], {o.index(i) for i in range(len(good))}, o
    # ---- find a shape by its name
    def find(s, i, done, draw):
        t = s.nx('fd', SOL); nm = s.n(t)
        L, yes, o = s.put([t] * (2 if draw else 1), s.mix('f', SOL, 2 if draw else 3, (t,))); size = [1.05 if x != 1 or not draw else .72 for x in o]
        return s.pick(f'Color all the {nm}s.' if draw else f'Circle the {nm}.', L, yes, [f'Think: {A(nm)} is {LIKE[t]}', f'Look for it: {FEAT[t]}'], [nm, f'not {A(nm)}'], f'{A(nm).capitalize()} is {LIKE[t]}.', done, draw, size, 'Color' if draw else 'Circle')
    def chFind(s): L = ['cube', 'cone', 'sphere']; return chart('Find the shape', '{y:Circle the cone.} Look at 3 shapes: A, B and C.', [('Think', 'A cone is like a {b:party hat}.', svg(100, f'<path d="M110 14L148 88H72Z" fill="{B5}" stroke="#111" stroke-width="2.6"/><circle cx="110" cy="13" r="7" fill="{YE}" stroke="#111" stroke-width="2"/><path d="M95 46h30M84 68h52" stroke="#fff" stroke-width="6"/>')), ('Look for it', 'It has {b:1 point} and {o:1 circle}.', svg(100, pc('cone', 110, 56, 84) + f'<circle cx="110" cy="17" r="9" fill="none" stroke="{BL}" stroke-width="4"/>')), ('Circle it', '{y:B} is the cone. {g:✓}', show(L, {1}, wide=True))], 'A pyramid has a point too. But it has <b>flat</b> sides.', '“It is like a party hat. It is a cone.”')
    # ---- say the name
    def name(s, i, done, draw):
        PO = SOL if s.K else SOL + FL[:0]
        if draw:
            L = s.nx('nmL', [('cube', 'cone', 'sphere'), ('cylinder', 'pyramid', 'cuboid'), ('sphere', 'cuboid', 'cone'), ('pyramid', 'cube', 'cylinder')] if s.K else [('cylinder', 'pyramid', 'hexagon'), ('cuboid', 'pentagon', 'cone'), ('circle', 'cube', 'triangle'), ('sphere', 'rectangle', 'pyramid')]); L = list(L); N = [s.n(k) for k in L]; W_ = N[1:] + N[:1]; T_ = ', '.join(f'{"ABC"[j]} {n}' for j, n in enumerate(N))
            y = [30, 84, 138]; a = ''.join(pc(k, 30, y[j], 52) + tx(66, y[j] + 7, 'ABC'[j], 18) for j, k in enumerate(L)) + ''.join(tx(136, y[j] + 6, n, 16, '#111', 'start') if len(n) < 9 else tx(136, y[j] - 2, n.split()[0], 14, '#111', 'start') + tx(136, y[j] + 15, n.split()[1], 14, '#111', 'start') for j, n in enumerate(W_)) + ''.join(f'<circle cx="{x}" cy="{v}" r="3.5" fill="#111"/>' for v in y for x in (82, 127))
            key = svg(168, a + ''.join(f'<path d="M82 {y[j]}L127 {y[W_.index(n)]}" stroke="{c}" stroke-width="4"/>' for j, (n, c) in enumerate(zip(N, (BL, OR, GR)))))
            return s.pr('Draw a line from each shape to its name.', [f'{"ABC"[j]} is {A(n).split()[0]} [[{n}]]' for j, n in enumerate(N)], T_, svg(168, a), key, N[2], [so([[N[j], j, f'{"ABC"[j]} is {A(N[j])}'] for j in range(3)], N, 'Look at each shape. Say its name.', f'Match: [{T_}].', 'Each shape has 1 name.', f'<b>{T_}</b>', ['Match:', T_], list('ABC'))], ('I look at each shape. / I say its name.', f'[{T_}].'), (['Pick up the shape.', 'Say its name.', 'Find the word.'], ['Say the name.', 'Find the first letter.', 'Draw the line.']), done)
        t = s.nx('nm', PO if s.K else ('cuboid', 'pyramid', 'cylinder', 'pentagon', 'hexagon', 'cone', 'rectangle')); o = {'cube': 'cuboid', 'cuboid': 'cube', 'sphere': 'cylinder', 'cylinder': 'cone', 'cone': 'pyramid', 'pyramid': 'cone', 'pentagon': 'hexagon', 'hexagon': 'pentagon', 'rectangle': 'square'}[t]; N = [s.n(t), s.n(o)]; s.r.shuffle(N); nm = s.n(t)
        CL = {'cube': 'All its faces are squares', 'cuboid': 'It is long like a box', 'sphere': 'It is round all over', 'cylinder': 'It has 2 flat circles', 'cone': 'It has 1 circle and 1 point', 'pyramid': 'It has flat sides and 1 point', 'pentagon': 'It has 5 sides', 'hexagon': 'It has 6 sides', 'rectangle': 'It has 2 long sides and 2 short sides'}[t]
        c = lambda hi=0: svg(144, (hl(110 - z(nm) / 2 - 6 + (N.index(nm) * 2 - 1) * 54, 116 if len(nm) < 10 else 107, z(nm) + 12, 24 if len(nm) < 10 else 36) if hi else '') + pc(t, 110, 52, 96) + ''.join(tx(110 + d * 54, 134, x, 18) if len(x) < 10 else tx(110 + d * 54, 122, x.split()[0], 16) + tx(110 + d * 54, 138, x.split()[1], 16) for d, x in zip((-1, 1), N)))
        z = lambda x: 94 if len(x) > 9 else len(x) * 10
        return s.pr('Name the shape. Circle its name.', [f'Look at it: {CL[0].lower() + CL[1:]}', f'Check the other: {NOT[t].format(s.n(o))}', f'Say the name: [[{nm}]]'], nm, c(), c(1), nm, [so([[nm, N.index(nm), CL]], N, 'Look at the shape. Which name is right?', f'It is {A(nm).split()[0]} [{nm}].', CL + '.', f'It is {A(nm).split()[0]} <b>{nm}</b>.', ['The shape is a', nm])], (CL + '.', f'It is a [{nm}].'), (['Pick up the shape.', 'Feel its faces.', 'Say its name.'], ['Look at the faces.', 'Is there a point?', 'Say its name.']), done)
    def chName(s):
        t = s.cu; return chart('Name the shape', f'What shape is it? Is it a cube or a {t}?', [('Look at it', f'{{b:Some faces are long.}} They are rectangles.', svg(110, solid('cuboid', 110, 52, 96, hide=False, shade=False, col={0: B5, 1: B5, 2: B5, 3: B5, 4: B5, 5: B5}))), ('Check the other', 'A cube has {o:only squares}. This is not a cube.', svg(110, solid('cube', 110, 52, 84, hide=False, shade=False, col={i: O5 for i in range(6)}))), ('Say the name', f'It is a {{y:{t}}}. {{g:✓}}', svg(110, pc('cuboid', 110, 40, 76) + hl(110 - 5 * len(t) - 8, 84, 10 * len(t) + 16, 26) + tx(110, 103, t, 19)))], f'A cube and a {t} both have 6 faces. A cube has <b>only squares</b>.', f'“It is long like a box. It is a {t}.”')
    # ---- flat or solid, 2D or 3D
    def flso(s, i, done, draw):
        fw, sw = ('flat', 'solid') if s.K else ('2D', '3D')
        if i == 5 or not s.K and i == 4 and 0:
            t = s.nx('fc', ('cube', 'cylinder', 'cone', 'cuboid')); f = FACE[t]; b = '<rect x="122" y="14" width="88" height="88" rx="8" fill="none" stroke="#999" stroke-width="2" stroke-dasharray="6 5"/>'; o = {'square': 'circle', 'circle': 'square', 'rectangle': 'circle'}[f]
            q = f'{A(s.n(t)).capitalize()} is {sw}. Its face is {fw}. Draw 1 face.'
            return s.pr(q, [f'The {s.n(t)} is {sw}.', f'Its face is a [[{f}]]'], f, svg(116, pc(t, 56, 58, 92) + b), svg(116, pc(t, 56, 58, 92) + b + flat(f, 166, 58, 62, B5)), f, [so([[f, 0, f'The face of the {s.n(t)} is {A(f)}'], [o, 1, f'It has no {o} face']], ['its face', 'not its face'], f'Look at the {s.n(t)}. What shape is its flat face?', f'Draw a [{f}].', 'A face is flat.', f'The face is a <b>{f}</b>.', ['Its face:', f])], (f'The {s.n(t)} has a flat face.', f'The face is a [{f}].'), ([f'Put the {s.n(t)} on paper.', 'Draw around it.', 'Look at the shape.'], ['Look at the flat face.', 'Draw its shape.']), done)
        w = s.nx('fs', (0, 1)); n = 4 if s.K or i < 2 else 6; g = s.r.randint(2, n - 2); g = 2 if n == 4 else 3; F_, S_ = s.r.sample(FL[:4] if s.K else FL, g if not w else n - g), s.r.sample(SOL, n - g if not w else g)
        L, yes, _ = s.put(S_ if w else F_, F_ if w else S_); wd = (fw, sw)[w]; return s.pick(f'Color the {wd} shapes.' if draw else f'Circle the {wd} shapes.', L, yes, [f'{cp(fw)} shapes: thin like paper', f'{cp(sw)} shapes: we can hold them'], [wd, (sw, fw)[w]], ('A solid shape is thick. We can hold it.' if w else 'A flat shape is thin like paper.') if s.K else ('3D shapes are solid.' if w else '2D shapes are flat.'), done, draw, verb='Color' if draw else 'Circle', last='Choose', reason=(f'These are {wd}', f'These are {(sw, fw)[w]}'))
    def chFlso(s):
        fw, sw = ('flat', 'solid') if s.K else ('2D', '3D'); L = ['circle', 'sphere', 'cube', 'square']
        return chart(f'{fw.capitalize()} or {sw}?', f'Which shapes are {fw}? Which shapes are {sw}?', [(f'{fw.capitalize()} shapes', f'A {fw} shape is {{b:{"thin like paper" if s.K else "flat"}}}. We can draw it.', svg(100, flat('circle', 60, 50, 66, B5) + flat('square', 160, 50, 66, B5))), (f'{sw.capitalize() if s.K else sw} shapes', f'A {sw} shape is {{o:{"thick" if s.K else "solid"}}}. We can hold it.', svg(100, solid('sphere', 60, 50, 74, col=dict(side=O5)) + solid('cube', 160, 50, 74, hide=False, shade=False, col={i: O5 for i in range(6)}))), ('Choose', f'{{y:A and D}} are {fw}. B and C are {sw}. {{g:✓}}', show(L, {0, 3}, wide=True))], f'A circle is {fw}. A ball is <b>{sw}</b>. They are not the same.', f'“I can hold it, so it is {sw}.”')
    # ---- the odd one out
    def odd(s, i, done, draw):
        if s.slug == 'k-sort-3-d-shapes' or i in (0, 4) or i == 6 and s.K:
            t = s.nx('od', SOL); u = s.nx('od2', SOL, lambda x: x != t); L, yes, o = s.put([u], [t] * 3); size = [1 if x in (0, 1) else .7 if x == 2 else .85 for x in o]; why = f'The others are {s.n(t)}s.'; g3, g1 = f'{s.n(t)}s', f'a {s.n(u)}'; bx = ['odd one out', f'{s.n(t)}s']; T0 = f'3 shapes are {s.n(t)}s.'
        else:
            a, b, w1, w2 = s.nx('op', ((ROLL, ('cube', 'cuboid', 'pyramid'), 'a curved surface', 'only flat faces'), (('cube', 'cuboid', 'pyramid'), ROLL, 'only flat faces', 'a curved surface')) + (() if s.K else (('circle', 'square', 'triangle', 'pentagon'), SOL, '2D', '3D'),)[:0]); g = s.r.sample(a, 3); u = s.r.choice(b); L, yes, o = s.put([u], g); size = None; bx = [w2, w1]; g3, g1 = w1, w2; why = f'The others have {w1}.'; T0 = f'3 shapes have {w1}.'
        l = 'ABCD'[min(yes)]; an = f'{l}, the {s.n(u)}. {why}'
        return s.pr('Color the odd one out.' if draw else 'Which shape is the odd one out?', [f'Find 3 that go together: {g3}', f'Look at the other one: [[{g1}]]', f'Say it: [[{l}]] is the odd one out'], an, show(L, (), size, white=draw), show(L, yes, size), l, [s.tl(L, yes, bx, why, f'The odd one out is [{l}].', ['The odd one out:', l], ask='3 shapes go together. Which one does not?')], (T0, f'The odd one out is [{l}].'), (['Put the shapes in a row.', 'Find 3 that go together.', 'Take the other one out.'], ['Look at each shape.', 'Find 3 that are the same in some way.', 'Mark the other one.']), done, st=low(show(L, (), size, box={j: BL for j in range(4) if j not in yes})))
    def chOdd(s):
        if s.slug == 'k-sort-3-d-shapes': L = ['cone', 'cone', 'cube', 'cone']; a, b = '3 shapes are {b:cones}.', 'C is a {o:cube}. It is not a cone.'; bad = 'A big cone and a small cone are both <b>cones</b>.'; sy = '“3 are cones. The cube is the odd one out.”'; sz = [1, .7, 1, .85]
        else: L = ['sphere', 'cone', 'cube', 'cylinder']; a, b = 'A, B and D have a {b:curved surface}.', 'C has {o:only flat faces}.'; bad = 'Do not look at size. Look at the <b>faces</b>.'; sy = '“3 shapes are curved. The cube is the odd one out.”'; sz = None
        mark = lambda I, c: show(L, (), sz, True).replace('</svg>', ''.join(f'<circle cx="{27.5 + 55 * i}" cy="92" r="5" fill="{c}"/>' for i in ()) + ''.join(f'<rect x="{3 + 55 * i}" y="20" width="49" height="76" rx="8" fill="none" stroke="{c}" stroke-width="3"/>' for i in I) + '</svg>')
        return chart('The odd one out', 'Look at A, B, C and D. Which one does not belong?', [('Find 3 that go together', a, mark((0, 1, 3), BL)), ('Look at the other one', b, mark((2,), OR)), ('Say it', '{y:C} is the odd one out. {g:✓}', show(L, {2}, sz, True))], bad, sy)
    # ---- roll and stack
    def roll(s, i, done, draw):
        w = s.nx('rs', (0, 1)); good, rest = (STACK, ('sphere', 'cone', 'pyramid')) if w else (ROLL, ('cube', 'cuboid', 'pyramid')); g = s.nx('g', (1, 2, 2, 3)) if not draw else 2; L, yes, _ = s.put(s.r.sample(good, g), s.r.sample(rest, 4 - g)); v = 'stack' if w else 'roll'
        why = 'A shape stacks when it has a flat top and a flat bottom.' if w else 'A shape rolls when it has a curved surface.'
        return s.pick(f'Color the shapes that {v}.' if draw else f'Which shapes can {v}? Circle them.', L, yes, ['Know the word: ' + ('flat top and bottom, so it stacks' if w else 'round, so it rolls'), 'Check each one: ✓ or ✗'], [v + 's', f'does not {v}'], why, done, draw, verb='Color' if draw else 'Circle', last='Color them' if draw else 'Circle them')
    def chRoll(s):
        L = ['cube', 'sphere', 'cylinder', 'cone']; ball = f'<path d="M20 86H200" stroke="#111" stroke-width="3"/>'
        return chart('Roll or stack?', 'Which shapes can roll? Circle them.', [('Know the word', '{b:Round} shapes roll. Shapes with a {o:flat} top and bottom stack.', svg(100, ball + solid('sphere', 50, 58, 54, col=dict(side=B5)) + arr(82, 58, 122, 58) + ''.join(solid('cube', 170, y, 48, hide=False, shade=False, col={i: O5 for i in range(6)}) for y in (62, 27)))), ('Check each one', 'Can it {b:roll}? A cannot. B, C and D can.', show(L, (), wide=True, white=True).replace('</svg>', ''.join(tx(27.5 + 55 * i, 15, '✗✓'[i > 0], 20, GR if i else RE) for i in range(4)) + '</svg>')), ('Circle them', '{y:B, C and D} roll. {g:✓}', show(L, {1, 2, 3}, wide=True))], 'A cylinder can do <b>both</b>. It rolls on its side and stacks on its end.', '“B is round, so it rolls. A is flat, so it does not roll.”')
    # ---- sort into 2 groups
    def hoops(s, L, G, sol=False, lines=False, inn=None):
        """the shapes on top, 2 boxes with their names below. sol = the letters in the boxes; lines = a line from each shape to its box; inn = the shapes are in the boxes"""
        n = len(L); st = 220 / n; z = min(48, st - 9); o = ''
        for b in (0, 1):
            x = 4 + 109 * b; o += f'<rect x="{x}" y="{100 if inn is None else 6}" width="103" height="{70 if inn is None else 160}" rx="12" fill="{(B5 if not b else O5) if sol or inn == 2 else "#fff"}" {"fill-opacity=" + chr(34) + ".45" + chr(34) if sol else ""} stroke="#111" stroke-width="2.4"/>'
            t = G[b].split(' ') if len(G[b]) > 11 else [G[b]]; t = t if len(t) < 3 else [' '.join(t[:-1]), t[-1]]
            if inn is None:
                for j, w in enumerate(t): o += tx(x + 51, 117 + 15 * j, w, 14)
                if sol: o += tx(x + 51, 160, ', '.join('ABCDEF'[i] for i in range(n) if (L[i][1]) == b), 19)
                elif not lines: o += f'<path d="M{x + 14} 160h75" stroke="#777" stroke-width="1.8"/>'
        if inn is None:
            for i, (k, b) in enumerate(L): x = st * (i + .5); o += pc(k, x, 30, z) + tx(x, 76, 'ABCDEF'[i], 17) + (f'<path d="M{x:.0f} 80L{55 + 109 * b + (i - n / 2) * 7:.0f} 101" stroke="{(BL, OR)[b]}" stroke-width="3.4"/>' if lines == 2 else '')
        else:
            for b in (0, 1):
                M = [i for i in range(n) if L[i][1] == b]
                for j, i in enumerate(M): o += pc(L[i][0], 4 + 109 * b + 32, 32 + 53 * j, 46) + tx(4 + 109 * b + 78, 38 + 53 * j, 'ABCDEF'[i], 18)
        return svg(174, o)
    RULES = {'cf': (('curved surface', ROLL), ('only flat faces', ('cube', 'cuboid', 'pyramid', 'triangular prism'))), 'rl': (('rolls', ROLL), ('does not roll', ('cube', 'cuboid', 'pyramid'))), '3': (('triangle face', ('pyramid', 'triangular prism')), ('no triangle face', ('cube', 'cuboid', 'cylinder', 'sphere'))), 'fs': (('flat', FL[:4]), ('solid', SOL)), '23': (('2D', FL), ('3D', SOL)), '6': (('6 faces', ('cube', 'cuboid')), ('not 6 faces', ('pyramid', 'sphere', 'cone', 'cylinder', 'triangular prism')))}
    def two(s, tag, i, n): R_ = {'k-sort-3-d-shapes': ('cf', 'rl', 'fs'), 'k-sort-3d-shapes': ('cf', 'rl'), 'g1-sort-3d-shapes': ('cf', '3', '6'), 'g1-recognise-2d-and-3d-shapes': ('23',)}[s.slug]; (a, X), (b, Y) = s.RULES[s.nx(tag, R_)]; g = max(n - len(Y), min(len(X), s.r.choice((n // 2, (n + 1) // 2)) if n > 4 else s.nx('g4', (1, 2, 2, 2, 3)) if n == 4 else 1)); g = min(g, n - 1); L = [(k, 0) for k in s.r.sample(X, g)] + [(k, 1) for k in s.r.sample(Y, n - g)]; s.r.shuffle(L); return a, b, L
    def sort(s, i, done, draw):
        a, b, L = s.two('so', i, 4 if s.K or draw or i < 2 else 5); la, lb = [', '.join('ABCDEF'[j] for j, (k, x) in enumerate(L) if x == y) for y in (0, 1)]; T_ = f'{a}: {la}'; an = f'{a}: {la}. {b}: {lb}'; yes = {j for j, (k, x) in enumerate(L) if not x}; K_ = [k for k, _ in L]
        return s.pr('Draw a line from each shape to its group.' if draw else 'Sort the shapes. Write the letters.', ['Read the 2 names', f'Take 1 shape: A, [[{(a, b)[L[0][1]]}]]', f'Write the letters: [[{la}]] and [[{lb}]]'], an, s.hoops(L, (a, b), lines=draw), s.hoops(L, (a, b), lines=2) if draw else s.hoops(L, (a, b), True), lb, [s.tl(K_, yes, [a, b], 'Each shape goes in 1 group.', f'[{an}].', ['The groups:', an], (cp(a), cp(b)), f'2 groups: [{a}] and [{b}].')], (f'I look at each shape. / Is it {a}?' if a in ('2D', 'flat') else 'I look at each shape.', f'[{an}].'), (['Make 2 hoops.', 'Pick up 1 shape at a time.', 'Put it in its hoop.'], ['Read the 2 names.', 'Look at 1 shape at a time.', 'Write its letter in the group.']), done)
    def chSort(s):
        L, G = ([('circle', 0), ('cube', 1), ('triangle', 0), ('cone', 1)], ('2D', '3D')) if '2d' in s.slug else ([('sphere', 0), ('cube', 1), ('cone', 0), ('pyramid', 1)], ('curved surface', 'only flat faces')); w = lambda t: t if '2d' in s.slug else {'curved surface': 'a curved surface', 'only flat faces': 'only flat faces'}[t]; v = 'is' if '2d' in s.slug else 'has'; V = 'are' if v == 'is' else 'have'
        half = lambda n: s.hoops([(k, b) for k, b in L], G, True) if n else s.hoops(L, G)
        return chart('Sort the shapes', f'Make 2 groups: {G[0]} and {G[1]}.', [('Read the 2 names', f'{{b:{cp(G[0])}}} or {{o:{G[1]}}}?', half(0)), ('Take 1 shape', f'A {v} {{b:{w(G[0])}}}. B {v} {{o:{w(G[1])}}}.', s.hoops(L, G, lines=2)), ('Write the letters', f'{{b:A and C}} {V} {w(G[0])}. {{o:B and D}} {V} {w(G[1])}. {{g:✓}}', half(1))], 'Every shape must go in a group. Each shape goes in only <b>1</b> group.', f'“A {v} {w(G[0])}, so A goes in the first group.”')
    # ---- the rule, the wrong group
    def rule(s, i, done, draw):
        x = s.nx('rk', [r for r in ('cf', '3', '6')]); (a, X), (b, Y) = s.RULES[x]; n = 5
        if draw:
            g = 2; L = [(k, 0) for k in s.r.sample(X, 2)] + [(k, 1) for k in s.r.sample(Y, 3)]; j = s.r.randrange(5); l = 'ABCDE'[j]; W_ = [(k, 1 - c if q == j else c) for q, (k, c) in enumerate(L)]
            if sum(c == 0 for _, c in W_) > 3 or sum(c == 0 for _, c in W_) < 1 : return s.rule(i, done, draw)
            G = (a, b); nm = lambda c: G[c]; pic = s.box2(W_, G); key = s.box2(W_, G, cross=j); k = s.n(L[j][0])
            return s.pr('1 shape is in the wrong group. Cross it out. Write its letter.', ['Check each shape.', f'The wrong one is [[{l}]]', f'{l} goes in: [[{nm(L[j][1])}]]'], f'{l}, the {k}. It goes in: {nm(L[j][1])}.', pic, key, l, [so([[s.n(kk), c, f'{"ABCDE"[q]} is {A(s.n(kk))}'] for q, (kk, c) in enumerate(L[j:j + 1])], [a, b], f'Look at each shape. Check the shape {l}.', f'[{l}] is in the wrong group.', f'It goes in the group: {nm(L[j][1])}.', f'<b>{l}</b> is in the wrong group.', ['The wrong one:', l], [l])], ('I check each shape. / I read the names of the groups.', f'[{l}] is in the wrong group.'), (['Make the 2 hoops.', 'Check 1 shape at a time.', 'Move the wrong one.'], ['Read the names.', 'Check 1 shape at a time.', 'Cross out the wrong one.']), done)
        L = [(k, 0) for k in s.r.sample(X, 2)] + [(k, 1) for k in s.r.sample(Y, 3)]; W3 = {'cf': 'curved or flat', '3': 'triangle face or not', '6': '6 faces or not'}; o = s.r.choice([v for q, v in W3.items() if q != x and s.differs(L, q)] or ['by color']); T_ = W3[x]; op = [T_, o]; s.r.shuffle(op); f = {'cf': ('a curved surface', 'only flat faces'), '3': ('a triangle face', 'no triangle face'), '6': ('6 faces', 'more or less than 6 faces')}[x]
        c = lambda hi: s.box2(L, None, below=op, hi=hi)
        return s.pr('Find the sorting rule. Circle it.', [f'Look at group 1: [[w|{f[0]}]]', f'Look at group 2: [[w|{f[1]}]]', f'Say the rule: [[w|{T_}]]'], T_, low(c(None)), c(op.index(T_)), T_, [s.tl([k for k, _ in L], {0, 1}, ['first group', 'other group'], 'The rule must fit every shape.', f'The rule is [{T_}].', ['The rule:', T_], (f'They have {f[0]}', f'They have {f[1]}'), 'What is the same in each group?')], ('I look at 1 group. / What is the same?', f'The rule is [{T_}].'), (['Pick up the first group.', 'Feel the faces.', 'Say what is the same.'], ['Look at 1 group.', 'What do they all have?', 'Check the other group.']), done)
    def differs(s, L, q): X = s.RULES[q][0][1]; return any((k in X) != (b == 0) for k, b in L)
    def box2(s, L, G=None, cross=None, below=None, hi=None):
        o = ''
        for b in (0, 1):
            y = 4 + b * 76; M = [i for i in range(len(L)) if L[i][1] == b]; o += f'<rect x="4" y="{y}" width="212" height="70" rx="12" fill="#fff" stroke="#111" stroke-width="2.4"/>'
            x0 = 76 if G else 10
            if G:
                t = G[b].split(' '); t = t if len(t) < 3 else [t[0], ' '.join(t[1:])] if len(t[0]) < 4 and len(t) == 3 and len(' '.join(t[1:])) < 10 else t
                for j, w in enumerate(t): o += tx(40, y + 40 + (j - (len(t) - 1) / 2) * 16, w, 13)
                o += f'<path d="M76 {y}v70" stroke="#111" stroke-width="1.6"/>'
            st = (212 - x0) / max(3, len(M)) if G else 206 / 3; zz = min(50, st - 4)
            for j, i in enumerate(M):
                x = x0 + 2 + st * (j + .5); o += pc(L[i][0], x, y + 28, min(zz, 46)) + tx(x, y + 66, 'ABCDE'[i], 14)
                if cross == i: o += f'<path d="M{x - 20:.0f} {y + 8}L{x + 20:.0f} {y + 50}M{x + 20:.0f} {y + 8}L{x - 20:.0f} {y + 50}" stroke="{RE}" stroke-width="4.5"/>'
        if below:
            for j, w in enumerate(below): o += (hl(4 + 108 * j, 158, 104, 24) if hi == j else '') + tx(56 + 108 * j, 175, w, 12)
        return svg(184 if below else 154, o)
    def chRule(s): L = [('sphere', 0), ('cone', 0), ('cube', 1), ('cuboid', 1), ('pyramid', 1)]; g = lambda b: svg(110, ''.join(pc(k, x, 50, 58) for (k, c), x in zip([q for q in L if q[1] == b], (55, 150) if not b else (38, 112, 184)))); return chart('What is the rule?', 'The shapes are in 2 groups. How are they sorted?', [('Look at group 1', 'They all have a {b:curved surface}.', g(0)), ('Look at group 2', 'They all have {o:only flat faces}.', g(1)), ('Say the rule', 'The rule is {y:curved or flat}. It fits every shape. {g:✓}', svg(110, hl(20, 36, 180, 38) + tx(110, 63, 'curved or flat', 24)))], 'The rule must fit <b>every</b> shape, not only 1 or 2.', '“These are curved. Those are flat. The rule is curved or flat.”')
    # ---- riddles
    def riddle(s, i, done, draw):
        if draw:
            t = s.nx('rd', ('triangle', 'pentagon', 'hexagon', 'rectangle', 'square', 'circle')); C = {'triangle': 'It has 3 sides.', 'pentagon': 'It has 5 sides.', 'hexagon': 'It has 6 sides.', 'rectangle': 'It has 2 long sides and 2 short sides, and 4 square corners.', 'square': 'It has 4 equal sides and 4 square corners.', 'circle': 'It is round. It has no corners.'}[t]; w = s.w()
            G_ = ''.join(f'<circle cx="{20 + 20 * x}" cy="{12 + 20 * y}" r="1.7" fill="#888"/>' for x in range(10) for y in range(6)); o = {'triangle': 'square', 'pentagon': 'hexagon', 'hexagon': 'pentagon', 'rectangle': 'triangle', 'square': 'triangle', 'circle': 'square'}[t]
            sd = lambda k: {'triangle': '3 sides', 'square': '4 sides', 'rectangle': '4 sides', 'pentagon': '5 sides', 'hexagon': '6 sides', 'circle': 'no corners'}[k]
            return s.pr(f"{w}'s shape is 2D. {C} Draw it. Write its name.", ['2D means flat.', f'It has [[{sd(t)}]]' , f'It is a [[{t}]]'], t, svg(124, G_), svg(124, flat(t, 110, 62, 90, B5)), t, [so([[t, 0, f'This one has {sd(t)}'], [o, 1, f'This one has {sd(o)}']], [f"{w}'s shape", 'not this one'], C, f'It is a [{t}].', C, f'The shape is a <b>{t}</b>.', ['The shape:', t])], ('2D means flat. / I read the clue.', f'It is a [{t}].'), ([f'Read the clue.', 'Find the shape.', 'Draw around it.'], ['Read the clue.', 'Draw the sides.', 'Count them.']), done)
        CL = {'cube': ('3D', 'All its faces are squares.'), 'cylinder': ('3D', 'It has 2 circle faces.'), 'cone': ('3D', 'It has 1 circle face and 1 point.'), 'sphere': ('3D', 'It is round all over.'), 'pentagon': ('2D', 'It has 5 sides.'), 'hexagon': ('2D', 'It has 6 sides.'), 'triangle': ('2D', 'It has 3 sides.'), 'circle': ('2D', 'It is round.')}
        t = s.nx('ri', list(CL)); d, c = CL[t]; tr = {'cube': ['square', 'cuboid', 'cone'], 'cylinder': ['circle', 'cube', 'cone'], 'cone': ['circle', 'pyramid', 'cylinder'], 'sphere': ['circle', 'cylinder', 'square'], 'pentagon': ['hexagon', 'cube', 'triangle'], 'hexagon': ['pentagon', 'pyramid', 'square'], 'triangle': ['pyramid', 'square', 'cone'], 'circle': ['sphere', 'cylinder', 'square']}[t]; L, yes, _ = s.put([t], tr); w = s.w(); l = 'ABCD'[min(yes)]; bad1 = [j for j, k in enumerate(L) if (k in FL) != (t in FL)]; x1 = ['ABCD'[j] for j in bad1]; x2 = ['ABCD'[j] for j in range(4) if j not in bad1 and j not in yes]
        return s.pr(f"{w}'s shape is {d}. {c} Which shape is it?", [f'Use clue 1: {"flat" if d == "2D" else "solid"}. Cross out [[{ands(x1)}]]', f'Use clue 2: cross out [[{ands(x2)}]]', f'Say the shape: [[{l}]], the {t}'], f'{l}, the {t}', show(L), show(L, yes), l, [s.tl(L, yes, [f"{w}'s shape", 'not this one'], c, f'It is [{l}].', ['The shape:', l], ask=f'The shape is {d}. {c}')], (f'{d} means {"flat" if d == "2D" else "solid"}. / {c}', f'It is [{l}].'), (['Read the clues.', 'Pick up each shape.', 'Does it fit both clues?'], ['Cross out the ones that do not fit.', 'Read the next clue.', 'Circle the last one.']), done, st=show(L, no=bad1))
    def chRiddle(s): L = ['circle', 'cone', 'cube', 'sphere']; X = lambda I: show(L, (), None, True).replace('</svg>', ''.join(f'<path d="M{8 + 55 * i} 28L{47 + 55 * i} 72M{47 + 55 * i} 28L{8 + 55 * i} 72" stroke="{RE}" stroke-width="4"/>' for i in I) + '</svg>'); return chart('Read the clues', 'The shape is 3D. It is round all over. Which shape is it?', [('Use clue 1', '{b:3D} means solid. A is flat. {r:Cross it out.}', X((0,))), ('Use clue 2', '{o:Round all over.} B has a point. C has corners. {r:Cross them out.}', X((0, 1, 2))), ('Say the shape', 'It is {y:D, the sphere}. {g:✓}', show(L, {3}, None, True))], 'Use <b>both</b> clues. A circle is round, but it is flat.', '“It is solid and round all over. It is a sphere.”')

SET = {'k-recognise-and-name-3d-shapes': ('find', 'name', 'flso'), 'k-sort-3-d-shapes': ('odd', 'roll', 'sort'), 'k-sort-3d-shapes': ('odd', 'roll', 'sort'), 'g1-sort-3d-shapes': ('odd', 'sort', 'rule'), 'g1-recognise-2d-and-3d-shapes': ('name', 'sort', 'riddle')}
NM = dict(find=('Find the shape', 'chFind'), name=('Name the shape', 'chName'), flso=('Flat or solid?', 'chFlso'), odd=('The odd one out', 'chOdd'), roll=('Roll or stack?', 'chRoll'), sort=('Sort the shapes', 'chSort'), rule=('What is the rule?', 'chRule'), riddle=('Read the clues', 'chRiddle'))
def mk(q, I): s = Kd(q); return lesson(q, s, [(NM[k][0], getattr(s, NM[k][1])(), getattr(s, k)) for k in SET[q]], I, (0, 2) if q != 'k-recognise-and-name-3d-shapes' else (1, 0))
def lessons(): I = index(); return {q: mk(q, I[q]) for q in SET}
