"""Mastery Practice: turns, routes on squares and patterns made by turning (6 lessons, Kindergarten to Grade 3).
On each back page 2 pictures are given and 2 are drawn by the student."""
from qb_base import *
from qb_measure import T, TN, WAY, arrw, curl, dial, cap, pl, shuf, Grid
from pics import clock
from qb_lines import gt
LY = '#FFF3B0'
SZ = {1: 'quarter', 2: 'half', 3: 'three-quarter', 4: 'full'}
DIRN = {True: 'clockwise', False: 'counterclockwise'}
SH = {'arrow': [(50, 0), (100, 52), (70, 52), (70, 115), (30, 115), (30, 52), (0, 52)], 'flag': [(0, 0), (62, 24), (10, 48), (10, 110), (0, 110)], 'corner shape': [(0, 0), (110, 0), (110, 55), (62, 55), (62, 110), (0, 110)], 'house': [(50, 0), (100, 45), (100, 105), (0, 105), (0, 45)], 'odd pentagon': [(0, 12), (78, 0), (112, 40), (92, 92), (16, 100)]}
def pic(name, cx, cy, z, q=0, fill='#fff', c='#111', w=2.6, dash=''):
    """a shape turned q quarters clockwise; z = its height"""
    P = SH[name]; X, Y = [p[0] for p in P], [p[1] for p in P]; mx, my = (max(X) + min(X)) / 2, (max(Y) + min(Y)) / 2; k = z / 112; a = math.radians(90 * q); o = []
    for x, y in P: x, y = (x - mx) * k, (y - my) * k; o.append((cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)))
    return poly(o, c, w, fill) if not dash else poly(o, c, w, fill).replace('/>', f' stroke-dasharray="{dash}"/>')
def frame(cx, cy, z): return f'<rect x="{cx - z / 2:.1f}" y="{cy - z / 2:.1f}" width="{z}" height="{z}" fill="none" stroke="#999" stroke-width="1.5" stroke-dasharray="5 5"/>'
def after(start, q): return (start + q) % 4
def two(s, start, q, cw=True, end=True, col=False, arc=True, H=150, words=True, first=False, count=False):
    """Start and End: the curved arrow around the start shows the turn. end False: an empty box to draw in;
    first: the start is colored (step 1); count: the quarters are colored and counted around the start"""
    y = 66 * H / 150; r = 47 * H / 150; e = after(start, q if cw else -q); z = 52 * H / 150
    o = ''
    if count:
        for i in range(q): a = 90 - 90 * start + (-1 if cw else 1) * 90 * i; lo = min(a, a + (-1 if cw else 1) * 90); o += wedge((56, y), r * .9, lo, lo + 90, CS[i][0], CS[i][1]) + put(pt((56, y), r * .72, lo + 45), str(i + 1), 15, CS[i][1])
        z *= .62
    o += pic(s, 56, y, z, start, LB if col or first else '#fff', BL if col or first else '#111') + (curl((56, y), r, 90 - 90 * start, q, RE if col else '#111', 2.4, cw) if arc else '')
    o += pic(s, 168, y, 52 * H / 150 * 1.25, e, LO if col else '#fff', OR if col else '#111') if end else frame(168, y, 84 * H / 150)
    return svg(H, o + (tx(56, H - 8, 'Start', 16) + tx(168, H - 8, 'End', 16) if words else ''))
def quarters(s, start, q, cw=True, H=150):
    """the answer's picture: the turn in quarters 1, 2, 3, 4"""
    v = (110, H / 2); R = H / 2 - 12; o = ''; a0 = 90 - 90 * start; sg = -1 if cw else 1
    for i in range(q): a = a0 + sg * 90 * i; lo = min(a, a + sg * 90); o += wedge(v, R * .8, lo, lo + 90, CS[i][0], CS[i][1]) + put(pt(v, R * .52, lo + 45), str(i + 1), 17, CS[i][1])
    return svg(H, o + arrw(v, pt(v, R, a0), '#777', 3.6) + (arrw(v, pt(v, R, a0 + sg * 90 * q), RE, 4.4) if q != 4 else '') + dotv(v, 4))
CV = (['Stand up. Hold your arm out.', 'Turn a quarter each time. Count.', 'Stop at the end.'], ['Draw a cross.', 'Start at the first arrow. Color each quarter.', 'Count the quarters.'])
def tt(start, q, cw=True): return dict(k='turns', start=WAY[start], turn=SZ[q], dir=DIRN[cw])
def gdir(start, q, cw):
    """the arrow turns a quarter at a time: the same way as clock hands or the other way?"""
    A = lambda k, c: ['go', 'a', 3, 3, 3 + 2 * V4[k % 4][0], 3 + 2 * V4[k % 4][1], c, '']; d = 1 if cw else -1
    return gt(6, 6, [('Clock hands go up, right, down, left.', ['tx', 'u', 3, 5.6, '12', 'w'], ['tx', 'r', 5.6, 3, '3', 'w'], ['tx', 'd', 3, .4, '6', 'w'], ['tx', 'l', .4, 3, '9', 'w']), (f'This arrow starts at ~{WAY[start]}~.', A(start, 'b')), *[(f'Turn 1 {"more " if i else ""}quarter. It points |{WAY[after(start, d * (i + 1))]}|.', A(start + d * (i + 1), 'o')) for i in range(q)],
        f'It goes {"the same way as" if cw else "the other way from"} clock hands: [{DIRN[cw]}]. // {"12, 3, 6, 9 is clockwise." if cw else "12, 9, 6, 3 is counterclockwise."} // It turns *{DIRN[cw]}*.'], ['It turns', DIRN[cw]])
def gfull(nm, start):
    """a full turn of the arrow, quarter by quarter"""
    A = lambda k, c: ['go', 'a', 3, 3, 3 + 2 * V4[k % 4][0], 3 + 2 * V4[k % 4][1], c, '']
    return gt(6, 6, [(f'The {nm} points ~{WAY[start]}~.', A(start, 'b')), *[(f'Turn 1 {"more " if i else ""}quarter. Count: |{i + 1}|.', A(start + i + 1, 'o')) for i in range(4)], f'It points [{WAY[start]}] again. // 4 quarters make a full turn. // It ends where it *started*.'], ['It points', WAY[start]])
def gnext(k, q, cw, w, last, eq, first):
    """the next shape of a pattern: the same turn 1 more time"""
    return gt(6, 6, [(f'{first} ~{WAY[k]}~.', ['go', 'a', 3, 3, 3 + 2 * V4[k][0], 3 + 2 * V4[k][1], 'b', '']), f'The rule: a |{w}| each time.', *turnto(k, q, cw), f'{last} // It is the same turn each time. // The rule: a *{w}*.'], eq)
def gpick(nm, start, q, cw, L):
    """the top of the shape as an arrow that turns quarter by quarter; the last step names the picture"""
    A = lambda k, c: ['go', 'a', 3, 3, 3 + 2 * V4[k % 4][0], 3 + 2 * V4[k % 4][1], c, '']; d = 1 if cw else -1; e = after(start, d * q)
    g = lambda first: gt(6, 6, [(first, A(start, 'b')), *[(f'{["Turn 1 quarter", "Turn 1 more quarter"][i > 0]}{"" if q == 2 or q == 4 else " " + DIRN[cw]}. Count: |{i + 1}|.', A(start + d * (i + 1), 'o')) for i in range(q)],
        f'Now the top is {WAY[e]}. It is picture [{L}]. // A {SZ[q]} turn is {pl(q, "quarter")}. // It is *{L}*.'], ['Picture', L])
    return [g(f'The arrow is the top of the {nm}. It points {WAY[start]}.'), dict(g(f'Look at the top of the {nm}. It is {WAY[start]}.'), k='gridmap')]
V4 = [(0, 1), (1, 0), (0, -1), (-1, 0)]
def gtk(face, m, draw=False):
    """the token's turn on squares: the way it faces, then the way after the turn"""
    cw = m == 'R'; w = 'right' if cw else 'left'; e = after(face, 1 if cw else -1); a, b = V4[face], V4[e]
    P = [(3, 3), (3 + 2 * a[0], 3 + 2 * a[1]), (3 + 2 * b[0], 3 + 2 * b[1])]
    return gt(6, 6, [(f'The token faces ~{WAY[face]}~.', ['pt', 'p', 3, 3, '', 'y'], ['go', 'a', *P[0], *P[1], 'b', '']),
        (f'Turn 1 quarter {DIRN[cw]}.', ['go', 'b', *P[0], *P[2], 'o', '']),
        (f'A {w} turn is {DIRN[cw]}. Now it faces [{WAY[e]}]. // The arrow after the turn is orange. // The token faces *{WAY[e]}*.' if draw else f'{cap(DIRN[cw])} is a [{w}] turn. // The orange arrow is after the turn. // It is a *{w}* turn.')], ['Now it faces' if draw else 'The token turns', WAY[e] if draw else w])
def groute(c, w, at, face, M):
    P = run(at, face, M); n1, t, n2 = int(M[0][1:]), M[1], int(M[2][1:]); tw_ = 'right' if t == 'R' else 'left'; a = f'{n1}, {tw_}, {n2}'
    e = after(face, 1 if t == 'R' else -1); q = (at[0] + n1 * V4[face][0], at[1] + n1 * V4[face][1]); z = (q[0] + n2 * V4[e][0], q[1] + n2 * V4[e][1])
    return gt(c, w, [('Start at the token.', ['pt', 'p', *at, 'start', 'y', 'd' if face % 2 else 'l']), (f'Count to the corner: ~{n1}~.', ['go', 'a', *at, *q, 'b', 'count']), (f'Turn |{tw_}|.', ['pt', 'q', *q, '', 'o']),
        (f'Count to the end: ~{n2}~.', ['go', 'b', *q, *z, 'g', 'count']), (f'The route is [{a}]. // Move, turn, move. // *{a}*')], ['The route:', a])
def sp(s, start, q, cw=True, shown=1, nx=1, **k): return T('spin', sh=s, start=WAY[start], q=q, cw=cw, shown=shown, next=nx, **k)
def tools(s, start, q, cw=True): return [tt(start, q, cw), sp(s, start, q if q < 4 else 4, cw)] if q < 4 else [tt(start, q, cw), T('facts', list=['quarter', 'half'], words='4 quarter turns make a *full turn*.', v='full turn', lb='4 quarters:')]
def opt(q): return ' or '.join(', '.join(f'{SZ[k]}' for k in q).rsplit(', ', 1)) + ' turn'
def stt(s, start, t='Find the start'): return f'{t}: [[{WAY[start]}]]' if s == 'arrow' and t[0] == 'L' else f'{t}: {"it points" if s == "arrow" else "the top is"} [[{WAY[start]}]]'
def what(s, start, q, O, cw=True, way=False, done=0, own=False):
    """how far does it turn? way: also the direction"""
    a = f'{SZ[q]} turn' + (f' {DIRN[cw]}' if way else ''); nm = s if s in ('arrow', 'flag', 'house') else 'shape'
    qn = f'Write the turn and the direction.' if way else f'Find the turn: {opt(O)}.'
    how = [f'Count the quarters: [[{q}]]', f'Find the direction: [[{DIRN[cw]}]]', f'Say both: a [[w|{a}]]'] if way else [stt(s, start), f'Count the quarters: [[{q}]]', f'Say the turn: a [[{a}]]']
    return mk(qn, how, f'It is a {a}.', a, tools(s, start, q, cw), (f'I count the quarters: {", ".join(str(i + 1) for i in range(q))}.' + (f' / It goes {"the same way as" if cw else "the other way from"} clock hands.' if way else ''), f'It is a [{a}].'), CV, two(s, start, q, cw), quarters(s, start, q, cw), None, f'What turn does the arrow make?', done, True, did=two(s, start, q, cw, count=True) if way else two(s, start, q, cw, first=True))
def draw(s, start, q, cw=True, way=False, done=0, ask=False):
    """the shape after a turn is drawn"""
    e = after(start, q if cw else -q); d = f' {DIRN[cw]}' if way else ''; nm = s if s in ('arrow', 'flag', 'house') else 'shape'
    if s == 'arrow': ans, sh = f'The arrow points {WAY[e]}.', WAY[e]; last = f'Look at the end: it points [[{WAY[e]}]]'
    else: sh = f'{SZ[q]} turn'; ans = f'The {nm} after a {sh}{d}.'; last = f'Look at the end: draw it after a [[{sh}]]'
    return mk(f'The {nm} makes a {SZ[q]} turn{d}. Draw it after the turn.', [stt(s, start, 'Look at the start'), f'Turn it: [[{q}]] quarter{"s" if q > 1 else ""}' + (f' [[{DIRN[cw]}]]' if way else ''), last], ans, sh, tools(s, start, q, cw) if q < 4 or sh != WAY[start] else [tt(start, q, cw), gfull(nm, start)], (f'A {SZ[q]} turn is {pl(q, "quarter")}.' + (f' / I go {"the same way as" if cw else "the other way from"} clock hands.' if way else ''), f'It points [{sh}].' if s == 'arrow' else f'I drew a [{sh}].'), CV, two(s, start, q, cw, False, arc=False), two(s, start, q, cw, col=True), None, f'The arrow points {WAY[start]}. It makes a {SZ[q]} turn {DIRN[cw]}. Which way does the arrow point now? Circle where it faces.' if s == 'arrow' else 'What turn does the arrow make?', done, True)
def choose(s, start, q, O, cw=True, way=False, done=0):
    """which of A, B, C is the shape after the turn?"""
    e = after(start, q if cw else -q); L = 'ABC'[O.index(e)]; d = f' {DIRN[cw]}' if way else ''; nm = s if s in ('arrow', 'flag', 'house') else 'shape'
    def p(col=False, first=False):
        o = pic(s, 36, 60, 56, start, LB if col or first else '#fff', BL if col or first else '#111') + ln((76, 14), (76, 136), '#999', 1.4, '5 5') + tx(36, 126, 'Start', 16)
        for i, k in enumerate(O): x = 102 + 48 * i; o += pic(s, x, 60, 37, k, LY if col and k == e else '#fff', RE if col and k == e else '#111') + tx(x, 126, 'ABC'[i], 18, RE if col and k == e else '#111')
        return svg(150, o)
    return mk(f'The {nm} makes a {SZ[q]} turn{d}. Find the picture after the turn: A, B or C.', [stt(s, start, 'Look at the start'), f'Turn it: [[{q}]] quarter{"s" if q > 1 else ""}' + (f' [[{DIRN[cw]}]]' if way else ''), f'Look at the end: it is [[{L}]]'], f'Picture {L}.', L, gpick(nm, start, q, cw, L), (f'A {SZ[q]} turn is {pl(q, "quarter")}.', f'It is [{L}].'), CV, p(), p(True), None, 'What turn does the arrow make?', done, True, did=p(first=True))
def direction(s, start, q, cw, done=0):
    w = DIRN[cw]; nm = s if s in ('arrow', 'flag', 'house') else 'shape'
    return mk('Find the way it turns: clockwise or counterclockwise.', ['Follow the arrow: start at the tail, go to the [[head]]', f'Think of a clock: the same way? [[{"Yes" if cw else "No"}]]', f'Say the way: [[{w}]]'], f'It turns {w}.', w, [gdir(start, q, cw), sp(s, start, q, cw)], (f'Clock hands turn clockwise. / This goes the {"same" if cw else "other"} way.', f'It turns [{w}].'), (['Look at a real clock.', 'Move your finger the way the hands go.', 'Is it the same way?'], ['Draw a clock.', 'Draw the curved arrow on it.', 'Compare it with 12, 1, 2, 3.']), two(s, start, q, cw), two(s, start, q, cw, col=True), None, 'What turn does the arrow make?', done, True)
def path(s, start, q, cw, done=0):
    """start and end are given: the way is drawn"""
    e = after(start, q if cw else -q); a = f'{SZ[q]} turn'; nm = s if s in ('arrow', 'flag', 'house') else 'shape'
    return mk(f'The {nm} turns {DIRN[cw]}. Draw the curved arrow at the start. Find the turn.', [f'Think of a clock: go [[{DIRN[cw]}]]', f'Count the quarters: [[{q}]]', f'Say the turn: a [[{a}]]'], f'It is a {a}.', a, tools(s, start, q, cw), (f'I go {"the same way as" if cw else "the other way from"} clock hands. / I count the quarters.', f'It is a [{a}].'), CV, two(s, start, q, cw, arc=False), two(s, start, q, cw, col=True), None, 'What turn does the arrow make?', done, True)
def chT(name, ex, cards, bad, say): return chart(name, ex, cards, bad, say)
def Q(q, H=140, s=0, cw=True): return quarters('arrow', s, q, cw, H)
def kturn(slug, r):
    A = 'arrow'; t1 = ty('Quarter turn or half turn?', chart('Quarter or half turn?', 'an arrow turns', [('Find the start', 'The arrow points {b:up}.', two(A, 0, 2, first=True, H=140)), ('Count the quarters', '{b:1}, {o:2} quarters.', Q(2)), ('Say the turn', '2 quarters: a {o:half turn}. {g:✓} Only 1 quarter: a quarter turn.', two(A, 0, 2, col=True, H=140))], 'A half turn is not 1 quarter. It is 2.', '“1 quarter: a quarter turn. 2 quarters: a half turn.”'), [what(A, 0, 2, [1, 2], done=1), what(A, 1, 1, [1, 2])], [what(A, 3, 1, [1, 2]), what(A, 2, 2, [1, 2]), draw(A, 0, 1), draw(A, 1, 2)])
    t2 = ty('Three-quarter turn or full turn?', chart('Three-quarter or full turn?', 'count the quarters', [('Find the start', 'The arrow points {b:down}.', two(A, 2, 3, first=True, H=140)), ('Count the quarters', '{b:1}, {o:2}, {g:3} quarters.', Q(3, s=2)), ('Say the turn', '3 quarters: a {o:three-quarter turn}. {g:✓} 4 quarters: a full turn.', two(A, 2, 3, col=True, H=140))], 'A full turn ends where it starts.', '“3 quarters: a three-quarter turn. 4 quarters: a full turn.”'), [what(A, 0, 3, [3, 4], done=1), what(A, 0, 4, [3, 4])], [what(A, 2, 4, [3, 4]), what(A, 3, 3, [3, 4]), draw(A, 1, 4), draw(A, 0, 3)])
    F = 'flag'; t3 = ty('After the turn', chart('After the turn', 'a flag makes a {o:half turn}', [('Look at the start', 'The top of the flag is {b:up}.', two(F, 0, 2, end=False, arc=False, H=140, first=True)), ('Turn it', 'Count {o:2 quarters}.', two(F, 0, 2, end=False, H=140)), ('Look at the end', 'The flag is {o:upside down}. {g:✓}', two(F, 0, 2, col=True, H=140))], 'Turn the whole flag. Do not flip it.', '“A half turn is 2 quarters. The flag is upside down.”'), [choose(F, 0, 2, [1, 2, 0], done=1), choose(F, 0, 1, [2, 3, 1])], [choose('house', 0, 2, [2, 1, 3]), choose('house', 1, 4, [2, 0, 1]), draw('house', 0, 1), draw(F, 1, 2)])
    return [t1, t2, t3], [what(A, 1, 2, [1, 2, 4]), draw(A, 2, 1)]
def clk(cw, H=140):
    return svg(H, clock(None, 110, H / 2, H / 2 - 12) + curl((110, H / 2), H / 2 - 5, 80 if cw else 100, 1, GR if cw else OR, 3.4, cw))
def clk2():
    """the 2 ways next to each other"""
    return svg(140, ''.join(f'<g transform="translate({x} 8) scale(.72)">{inner(clk(c))}</g>' + tx(x + (79 if x < 0 else 76), 130, t, 12.5, k) for x, c, t, k in ((-24, True, 'clockwise', GR), (86, False, 'counterclockwise', OR))))
def g1turn(slug, r):
    A = 'arrow'; t1 = ty('How far does it turn?', chart('How far does it turn?', 'count the quarters', [('Find the start', 'The arrow points {b:left}.', two(A, 3, 2, first=True, H=140)), ('Count the quarters', '{b:1}, {o:2} quarters.', Q(2, s=3)), ('Say the turn', '2 quarters: a {o:half turn}. {g:✓} 1 is a quarter, 3 is a three-quarter and 4 is a full turn.', two(A, 3, 2, col=True, H=140))], 'A full turn ends where it starts.', '“1, 2: it is a half turn.”'), [what(A, 0, 2, [1, 2, 4], done=1), what('flag', 0, 1, [1, 2, 4])], [what('house', 0, 3, [2, 3, 4]), what(A, 3, 4, [2, 3, 4]), draw('house', 0, 2), draw('flag', 0, 3)])
    t2 = ty('Which way does it turn?', chart('Which way does it turn?', 'look at clock hands', [('Follow the arrow', 'Start at the tail of the {r:curved arrow}. Go to the head.', two(A, 2, 1, col=True, H=140)), ('Think of a clock', 'Clock hands go this way: {g:clockwise}.', clk(True)), ('Say the way', 'The same way: {g:clockwise}. {g:✓} The other way: {o:counterclockwise}.', clk2())], 'Look at the head of the curved arrow. It shows the way.', '“It goes the same way as clock hands. It is clockwise.”'), [direction(A, 0, 1, True, 1), direction(A, 0, 1, False)], [direction('flag', 0, 2, False), direction('house', 1, 1, True), path(A, 1, 1, False), path(A, 1, 1, True)])
    t3 = ty('After the turn', chart('After the turn', 'a {b:quarter turn} {g:clockwise}', [('Look at the start', 'The arrow points {b:up}.', two(A, 0, 1, end=False, arc=False, H=140, first=True)), ('Turn it', 'Go {g:clockwise}. Count {b:1 quarter}.', two(A, 0, 1, end=False, H=140)), ('Look at the end', 'Now it points {o:right}. {g:✓}', two(A, 0, 1, col=True, H=140))], 'Read the direction. Counterclockwise ends on the other side.', '“Quarter turn clockwise. Now it points right.”'), [choose(A, 0, 1, [1, 3, 2], True, True, 1), choose(A, 0, 1, [1, 3, 2], False, True)], [choose(A, 1, 1, [0, 3, 2], True, True), choose('flag', 0, 2, [1, 0, 2]), draw(A, 2, 1, True, True), draw(A, 1, 1, False, True)])
    return [t1, t2, t3], [what(A, 0, 1, [1, 2, 4]), draw(A, 0, 2)]

# ------------------------------------------------------------------ routes on squares
V = [(0, 1), (1, 0), (0, -1), (-1, 0)]
STAR = lambda x, y, r, f='#fff', c='#111': '<path d="M' + 'L'.join(f'{x + (r if i % 2 == 0 else r * .42) * math.sin(math.pi * i / 5):.1f} {y - (r if i % 2 == 0 else r * .42) * math.cos(math.pi * i / 5):.1f}' for i in range(10)) + f'Z" fill="{f}" stroke="{c}" stroke-width="2"/>'
def run(at, face, M):
    x, y = at; o = [(x, y, face)]
    for m in M:
        if m in 'LR': face = (face + (1 if m == 'R' else -1)) % 4; o.append((x, y, face)); continue
        b = face if m[0] == 'F' else (face + 2) % 4
        for _ in range(int(m[1:])): x += V[b][0]; y += V[b][1]; o.append((x, y, face))
    return o
def board(c, w, at, face, M=(), show=0, H=150, goal=True, key=False, end=False):
    """squares with the token; show: the line of its route"""
    u = min(214 / c, (H - 6) / w); x0, y0 = (220 - c * u) / 2, (H + w * u) / 2; P = run(at, face, M); C = lambda x, y: (x0 + (x + .5) * u, y0 - (y + .5) * u)
    o = ''.join(ln((x0 + i * u, y0), (x0 + i * u, y0 - w * u), '#888', 1.2) for i in range(c + 1)) + ''.join(ln((x0, y0 - j * u), (x0 + c * u, y0 - j * u), '#888', 1.2) for j in range(w + 1))
    for x, y, _ in P: assert 0 <= x < c and 0 <= y < w, (at, face, M)
    e = P[-1]
    if goal: o += STAR(*C(e[0], e[1]), u * .3, YE if key else '#fff')
    if show:
        Q = [C(x, y) for x, y, _ in P]; o += '<path d="M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in Q) + f'" fill="none" stroke="{RE if key else "#111"}" stroke-width="3" stroke-linejoin="round"' + ('' if key else ' stroke-dasharray="6 5"') + '/>'
        if key:
            n = 0
            for a, b in zip(P, P[1:]):
                if a[:2] == b[:2]: n = 0; continue
                n += 1; z = C(b[0], b[1]); o += put((z[0] - u * .28, z[1] - u * .26), str(n), 14, BL)
    k = min(u * .62, 30); o += pic('arrow', *C(at[0], at[1]), k, face, LB if key else '#fff', BL if key else '#111', 2.4)
    if end: o += pic('arrow', *C(e[0], e[1]), k, e[2], LO if key else '#fff', OR if key else '#111', 2.4)
    return svg(H, o)
def W(c, w, at, face, M, **k): e = run(at, face, M)[-1]; return T('walk', cols=c, rows=w, at=list(at), face=WAY[face], moves=list(M), **({'goal': [e[0], e[1], 'star']} if k.pop('goal', True) else {}), **k)
CW = (['Put a small toy on the squares.', 'Move it 1 square at a time.', 'Count each square it moves into.'], ['Draw a dot in each square.', 'Do not count the start square.', 'Write 1, 2, 3 in the squares.'])
def nl(n): return dict(k='numberline', min=0, max=10)
def steps(c, w, at, face, m, done=0, draw=False):
    n = int(m[1:]); bk = m[0] == 'B'; wd = 'backward' if bk else 'forward'; a = f'{n} {wd}'; go = WAY[(face + 2) % 4 if bk else face]
    if draw: q = f'The token moves {n} squares {wd}. Draw a star where it stops.'; how = [f'See where it faces: [[{WAY[face]}]]', f'See where it moves: {wd} is [[{go}]]', f'Count the squares: [[{n}]] {wd}']; pics = board(c, w, at, face, [m], goal=False), board(c, w, at, face, [m], 1, key=True)
    else: q = 'The token moves to the star. How many squares does it move? Is it forward or backward?'; how = [f'See where it faces: [[{WAY[face]}]]', f'See where it moves: [[{go}]]', f'Count the squares: [[w|{a}]]']; pics = board(c, w, at, face, [m]), board(c, w, at, face, [m], 1, key=True)
    return mk(q, how, f'It moves {pl(n, "square")} {wd}.' if not draw else f'The star is {pl(n, "square")} {wd}.', a if not draw else str(n), [W(c, w, at, face, [m], goal=not draw), nl(n)], (f'It faces {WAY[face]}. / I count the squares, not the start.', f'It moves [{a}].' if not draw else f'I count [{n}] squares.'), CW, *pics, None, f'Start at 0. Jump {n}.', done, True)
CT = (['Stand up. Face the same way as the token.', 'Turn to your right hand or your left hand.', 'Look: which way do you face now?'], ['Turn the paper so the arrow points up.', 'Is the new arrow on the right or the left?', 'Write the word.'])
def gwhich(face, m):
    """all 4 ways, then the one after the turn"""
    cw = m == 'R'; w = 'right' if cw else 'left'; e = after(face, 1 if cw else -1); T = [['tx', f't{i}', 3 + 2.6 * V4[i][0], 3 + 2.6 * V4[i][1], WAY[i], 'w'] for i in range(4)]
    return dict(gt(6, 6, [('Here are the 4 ways.', ['pt', 'p', 3, 3, '', 'y'], *T), (f'The token faces ~{WAY[face]}~ at the start.', ['go', 'a', 3, 3, 3 + 1.9 * V4[face][0], 3 + 1.9 * V4[face][1], 'b', '']),
        (f'Turn {w}: go to the next way, {DIRN[cw]}. It faces [{WAY[e]}]. // A {w} turn is 1 quarter {DIRN[cw]}. // *{WAY[face]}*, turn {w}, *{WAY[e]}*.', ['go', 'b', 3, 3, 3 + 1.9 * V4[e][0], 3 + 1.9 * V4[e][1], 'o', ''])], ['Now it faces', WAY[e]]), k='gridmap')
def lr(face, m, done=0, draw=False, cl=False):
    """a left or a right turn; draw: the token after the turn"""
    e = (face + (1 if m == 'R' else -1)) % 4; w = 'right' if m == 'R' else 'left'; cw = m == 'R'
    if draw: q = f'The token turns {w}. Draw it after the turn.'; how = [f'Find the start: it faces [[{WAY[face]}]]', f'Find the direction: {w} is [[{DIRN[cw]}]]', f'Draw the end: it faces [[{WAY[e]}]]']; a, s = f'It faces {WAY[e]}.', WAY[e]
    else: q = 'Does the token turn left or right?'; how = [f'Find the start: it faces [[{WAY[face]}]]', f'Find the direction: [[{DIRN[cw]}]]', f'Say left or right: [[{w}]]']; a, s = f'It turns {w}.', w
    return mk(q, how, a, s, [W(3, 3, (1, 1), face, [m], ask='turn', goal=False), gtk(face, m)] if not draw else [gtk(face, m, True), gwhich(face, m)], (f'A right turn is clockwise. / A left turn is counterclockwise.', f'It faces [{s}].' if draw else f'It turns [{s}].'), CT, two('arrow', face, 1, cw, not draw, arc=not draw), two('arrow', face, 1, cw, col=True), None, 'What turn does the arrow make?', done, True, did=two('arrow', face, 1, cw, not draw, arc=not draw, first=True))
def route(c, w, at, face, M, done=0, draw=False):
    n1, t, n2 = int(M[0][1:]), M[1], int(M[2][1:]); tw_ = 'right' if t == 'R' else 'left'; a = f'{n1}, {tw_}, {n2}'
    if draw: q = f'Draw the route. Move {pl(n1, "square")}. Turn {tw_}. Move {pl(n2, "square")}. Draw a star at the end.'; pics = board(c, w, at, face, M, goal=False), board(c, w, at, face, M, 1, key=True); how = [f'Move: [[{n1}]] forward', f'Turn: [[{tw_}]]', f'Move again: [[{n2}]]. So [[w|{a}]]']
    else: q = 'Write the route to the star. Move ___ squares. Turn ___. Move ___ squares.'; pics = board(c, w, at, face, M, 1), board(c, w, at, face, M, 1, key=True); how = [f'Move: count [[{n1}]] to the corner', f'Turn: [[{tw_}]]', f'Move again: [[{n2}]]. So [[w|{a}]]']
    return mk(q, how, f'Move {n1}. Turn {tw_}. Move {n2}. ({a})', a, [W(c, w, at, face, M, ask='route'), W(c, w, at, face, M, ask='route', thing='car')][:1] + [groute(c, w, at, face, M)], (f'First {n1} squares. / Then I turn {tw_}. / Then {n2} squares.', f'The route: [{a}].'), CW, *pics, None, 'What turn does the arrow make?', done, True)
def g1move(slug, r):
    t1 = ty('Forward and backward', chart('Forward and backward', 'the token goes to the {y:star}', [('See where it faces', 'The token points {b:right}. Forward is right.', board(6, 3, (1, 1), 1, goal=False, H=120)), ('See where it moves', 'It moves right, too. It goes {b:forward}.', board(6, 3, (1, 1), 1, ['F3'], H=120)), ('Count the squares', '1, 2, 3. It moves {y:3 squares forward}. {g:✓}', board(6, 3, (1, 1), 1, ['F3'], 1, key=True, H=120))], 'Do not count the start square.', '“It moves 3 squares forward.”'),
              [steps(6, 3, (0, 1), 1, 'F4', 1), steps(6, 3, (4, 1), 1, 'B2')], [steps(6, 4, (1, 0), 0, 'F3'), steps(6, 4, (1, 1), 3, 'B4'), steps(6, 4, (0, 2), 1, 'F5', draw=True), steps(6, 4, (3, 1), 0, 'B1', draw=True) if False else steps(6, 4, (2, 3), 0, 'B2', draw=True)])
    A = 'arrow'; t2 = ty('Left turn or right turn?', chart('Left turn or right turn?', 'the token turns', [('Find the start', 'The token faces {b:left}.', two(A, 3, 1, False, first=True, H=140)), ('Find the direction', 'It makes a quarter turn {o:counterclockwise}.', clk(False)), ('Say left or right', 'Counterclockwise is a {o:left} turn. {g:✓} Clockwise is a right turn.', two(A, 3, 1, False, col=True, H=140))], 'Right is the right side of the token, not of the page.', '“Clockwise is a right turn. Counterclockwise is a left turn.”'),
              [lr(0, 'R', 1), lr(0, 'L')], [lr(1, 'R'), lr(2, 'L'), lr(3, 'R', draw=True), lr(1, 'L', draw=True)])
    M = ['F2', 'R', 'F3']; t3 = ty('Follow a route', chart('Follow a route', 'move, turn, move', [('Move', 'Count to the corner: {b:2} squares.', board(6, 4, (0, 0), 0, M, 1, H=130)), ('Turn', 'It faces up. It goes to the right: a {o:right} turn.', two(A, 0, 1, True, col=True, H=130)), ('Move again', 'Count to the star: {g:3} squares. {y:2, right, 3} {g:✓}', board(6, 4, (0, 0), 0, M, 1, key=True, H=130))], 'The turn does not move the token to a new square.', '“Move 2. Turn right. Move 3.”'),
              [route(6, 4, (0, 0), 0, ['F3', 'R', 'F4'], 1), route(6, 4, (0, 0), 1, ['F4', 'L', 'F2'])], [route(6, 4, (5, 0), 0, ['F2', 'L', 'F3']), route(6, 4, (0, 3), 1, ['F2', 'R', 'F1']), route(6, 4, (1, 0), 0, ['F1', 'R', 'F4'], draw=True), route(6, 4, (0, 0), 1, ['F5', 'L', 'F3'], draw=True)])
    return [t1, t2, t3], [lr(2, 'R'), route(6, 4, (1, 0), 0, ['F3', 'R', 'F2'])]

# ------------------------------------------------------------------ patterns
def rowp(s, start, q, cw, n, nx, col=False, H=110, gap=None, hide=()):
    N = n + nx; w = 220 / N; o = ''; z = min(w - 14, 52); y = H / 2
    for i in range(N):
        x = w * (i + .5); k = after(start, (q if cw else -q) * i); blank = i >= n or i in hide
        if blank: o += frame(x, y, min(w - 5, 64))
        if not blank or col: o += pic(s, x, y, z, k, (LO if blank else LB) if col else '#fff', (OR if blank else BL) if col else '#111', 2.4)
    return svg(H, o)
CP = (['Trace the first shape on thin paper.', 'Slide it on. Turn it until it fits.', 'Turn it again the same way.'], ['Draw an arrow for the top of each shape.', 'Write the turn between the shapes.', 'Do the same turn again.'])
def pat(s, start, q, cw=True, n=4, nx=1, mode='draw', done=0, way=True):
    w = f'{SZ[q]} turn' + (f' {DIRN[cw]}' if way and q != 2 else ''); L = lambda i: WAY[after(start, (q if cw else -q) * i)]
    if mode == 'what': qn = 'Find the turn the shape makes each time.' if q == 2 or not way else 'Write the turn and the direction the shape makes each time.'; how = [f'Look at 2 shapes: [[{L(0)}]], then [[{L(1)}]]', f'Count the quarters: [[{q}]]', f'Say the turn: a [[w|{w}]]']; ans, sh = f'A {w}.', w; a, k = rowp(s, start, q, cw, n, 0), rowp(s, start, q, cw, n, 0, True); nx = 0
    elif mode == 'own': qn = f'Make a pattern. Each shape makes a {w}. Draw {nx} more shapes.'; how = [f'Turn shape 1: a [[w|{w}]]', 'Draw shape 2', f'Turn it again: a [[w|{w}]]']; ans, sh = f'Each shape makes a {w}.', w; a, k = rowp(s, start, q, cw, n, nx), rowp(s, start, q, cw, n, nx, True)
    elif mode == 'pick':
        e = after(start, (q if cw else -q) * n); O = [e, after(e, 1), after(e, 2)]; O = [O[1], O[0], O[2]] if (start + n + q) % 2 else [O[2], O[1], O[0]]; l = 'ABC'[O.index(e)]; qn = 'Find the next shape: A, B or C.'; how = [f'Look at 2 shapes: [[{L(0)}]], then [[{L(1)}]]', f'Find the turn: a [[w|{w}]]', f'Turn it again: shape [[{l}]]']; ans, sh = f'Shape {l}.', l
        def p(col):
            t = inner(rowp(s, start, q, cw, n, 1, col, 84)); return svg(150, t + ''.join(pic(s, 60 + 50 * i, 106, 30, z_, LY if col and z_ == e else '#fff', RE if col and z_ == e else '#111', 2.2) + tx(60 + 50 * i, 145, 'ABC'[i], 17, RE if col and z_ == e else '#111') for i, z_ in enumerate(O)))
        a, k = p(False), p(True)
    else:
        qn = 'Draw the next shape.' if nx == 1 else f'Draw the next {nx} shapes.'
        if s == 'arrow': ans = 'The next arrow points ' + L(n) + '.' if nx == 1 else 'The next arrows point ' + ' and '.join(L(n + i) for i in range(nx)) + '.'; sh = L(n) if nx == 1 else ' and '.join(L(n + i) for i in range(nx))
        else: ans, sh = f'Turn it a {w} each time.', w
        pt_ = 'it points' if s == 'arrow' else 'the top is'
        if nx > 1: how = [f'Find the turn: a [[w|{w}]]', f'Turn the last one: {pt_} [[{L(n)}]]', f'Turn it again: [[{L(n + 1)}]]. So [[w|{sh}]]' if s == 'arrow' else f'Turn it again: a [[w|{w}]]']
        else: how = [f'Look at 2 shapes: [[{L(0)}]], then [[{L(1)}]]', f'Find the turn: a [[w|{w}]]', f'Turn it again: {pt_} [[{sh}]]' if s == 'arrow' else f'Turn it again: a [[w|{w}]]']
        a, k = rowp(s, start, q, cw, n, nx), rowp(s, start, q, cw, n, nx, True)
    o_ = mk(qn, how, ans, sh, [sp(s, start, q, cw, n, max(nx, 1)), gnext(after(start, (q if cw else -q) * (n - 1)), q, cw, w, f'It is picture [{sh}].', ['Picture', sh], 'The last arrow points' if s == 'arrow' else f'The top of the last {s} points') if mode == 'pick' else tt(start, q, cw)], (f'The shape makes a {w} each time.', f'The next shape: [{sh}].' if mode in ('draw', 'pick') else f'It is a [{sh}].'), CP, a, k, None, 'What turn does the arrow make?', done, True)
    return fin(o_, f'So it is picture {sh}.') if mode == 'pick' else o_
def missing(s, start, q, cw, hide, n=5, done=0):
    w = f'{SZ[q]} turn' + (f' {DIRN[cw]}' if q != 2 else ''); k = after(start, (q if cw else -q) * hide); sh = WAY[k] if s == 'arrow' else w
    return mk('1 shape is missing. Draw it.', [f'Find the turn: a [[w|{w}]]', f'Turn shape {hide} the same way', f'The missing arrow points [[{sh}]]' if s == 'arrow' else f'Draw it after a [[w|{w}]]'], f'The missing arrow points {sh}.' if s == 'arrow' else f'Turn shape {hide}: a {w}.', sh, [sp(s, start, q, cw, hide, 1), gnext(after(start, (q if cw else -q) * (hide - 1)), q, cw, w, f'The missing arrow points [{sh}].', ['It points', sh], 'The arrow before the gap points') if s == 'arrow' else tt(start, q, cw)], (f'The shape makes a {w} each time.', f'I draw it after the turn: [{sh}].'), CP, rowp(s, start, q, cw, n, 0, hide=[hide]), rowp(s, start, q, cw, n, 0, True, hide=[hide]), None, 'What turn does the arrow make?', done, True)
def g1pat(slug, r):
    A, F, H_, L = 'arrow', 'flag', 'house', 'corner shape'; R = lambda *a, **k: rowp(*a, H=100, **k)
    t1 = ty('What comes next?', chart('What comes next?', 'arrows that turn', [('Look at 2 shapes', 'The arrow points {b:up}. Then it points {o:right}.', two(A, 0, 1, col=True, H=130)), ('Find the turn', 'It makes a {y:quarter turn clockwise} each time.', R(A, 0, 1, True, 4, 1)), ('Turn it again', 'It pointed left. Now it points {o:up}. {g:✓}', R(A, 0, 1, True, 4, 1, True))], 'Turn the <b>last</b> shape, not the first one.', '“It makes a quarter turn each time. Next, it points up.”'), [pat(A, 0, 2, done=1), pat(A, 1, 1)], [pat(F, 0, 2, mode='pick'), pat(A, 0, 1, False, mode='pick', n=3), pat(H_, 0, 1, n=4), pat(A, 1, 2, n=4)])
    t2 = ty('Find the turn', chart('Find the turn', 'the {b:flag} turns each time', [('Look at 2 shapes', 'Start with shape 1. End with shape 2.', two(F, 0, 2, arc=False, col=True, H=130)), ('Count the quarters', '{b:1}, {o:2} quarters.', Q(2, 130)), ('Say the turn', 'The flag makes a {y:half turn} each time. {g:✓}', R(F, 0, 2, True, 4, 0, True))], 'Check the next 2 shapes, too. The turn is always the same.', '“2 quarters. It is a half turn each time.”'), [pat(F, 0, 2, mode='what', done=1), pat(H_, 0, 1, mode='what')], [pat(F, 0, 1, False, mode='what'), pat(H_, 1, 2, mode='what'), pat(L, 0, 1, n=1, nx=3, mode='own'), pat(F, 0, 2, n=1, nx=3, mode='own')])
    t3 = ty('Next 2 shapes', chart('Next 2 shapes', 'the {b:house} turns', [('Find the turn', 'It makes a {y:quarter turn clockwise} each time.', R(H_, 0, 1, True, 3, 2)), ('Turn the last one', 'Turn shape 3. This is shape {o:4}.', R(H_, 0, 1, True, 4, 1)), ('Turn it again', 'Turn shape 4. This is shape {o:5}. {g:✓}', R(H_, 0, 1, True, 3, 2, True))], 'Do the turn 2 times. The 2 new shapes are not the same.', '“Turn it. Draw it. Turn it again. Draw it.”'), [pat(A, 0, 1, n=3, nx=2, done=1), pat(F, 0, 2, n=3, nx=2)], [missing(A, 2, 1, True, 2), missing(A, 0, 2, True, 3), pat(A, 0, 1, False, n=3, nx=2), pat(H_, 1, 1, n=3, nx=2)])
    return [t1, t2, t3], [pat(A, 3, 1), pat(H_, 0, 2, mode='what')]

# ------------------------------------------------------------------ N, E, S, W and clocks
NS = ['north', 'east', 'south', 'west']; NL = 'NESW'
def rose(start, q=0, cw=True, col=False, H=150, end=True, c='#111'):
    v = (110, H / 2); R = H / 2 - 24; o = ''.join(put(pt(v, R + 13, 90 - 90 * i), NL[i], 17) for i in range(4)) + f'<circle cx="110" cy="{H / 2}" r="{R}" fill="none" stroke="#999" stroke-width="1.3"/>' + (inner(quarters('arrow', start, q, cw, H)) if False else '')
    a0 = 90 - 90 * start; sg = -1 if cw else 1
    if col:
        for i in range(q): a = a0 + sg * 90 * i; lo = min(a, a + sg * 90); o += wedge(v, R * .8, lo, lo + 90, CS[i % 4][0], CS[i % 4][1]) + put(pt(v, R * .52, lo + 45), str(i % 4 + 1), 15, CS[i % 4][1])
    return svg(H, o + arrw(v, pt(v, R - 2, a0), '#777' if col else c, 3.8) + (arrw(v, pt(v, R - 2, a0 + sg * 90 * q), RE, 4.4) if col and q % 4 else '') + dotv(v, 4))
def face(start, q, cw, who, done=0, draw=False, words=True):
    e = after(start, q if cw else -q); d = f' {DIRN[cw]}' if q in (1, 3) else ''; n = (lambda i: NS[i]) if words else (lambda i: NL[i])
    qn = f'{who} faces {n(start)}. {who} makes a {SZ[q]} turn{d}. ' + (f'Draw the arrow after the turn. Write the way it points.' if draw else f'Find the way {who} faces now.')
    return mk(qn, [f'Find the start: [[{n(start)}]]', f'Turn: [[{q}]] quarter{"s" if q > 1 else ""}{d}', f'Read the end: [[{n(e)}]]'], f'{who} faces {n(e)}.', n(e), [dict(k='turns', start=NS[start], turn=SZ[q], dir=DIRN[cw]), sp('arrow', start, q, cw)] if q < 4 else [dict(k='turns', start=NS[start], turn=SZ[q], dir=DIRN[cw]), T('facts', list=['quarter', 'half'], words=f'4 quarter turns make a full turn. It ends at the start: *{n(e)}*.', v=n(e), lb='The end:')], (f'I start at {n(start)}. / I count {pl(q, "quarter")}.', f'Now {who} faces [{n(e)}].'), (['Write N, E, S and W on the floor.', f'Stand in the middle. Face {NL[start]}.', 'Turn. Count the quarters.'], ['Draw the arrow at the start.', 'Color each quarter.', 'Read the letter at the end.']), rose(start), rose(start, q, cw, True), None, f'{who} faces {NS[start]}. {who} makes a {SZ[q]} turn {DIRN[cw]}. Which way does {who} face now?', done, True, did=rose(start, c=BL))
def gtwice(s, m, e, N):
    P = [(3 + 2 * V4[i][0], 3 + 2 * V4[i][1]) for i in (s, m, e)]
    return gt(6, 6, [('North is up. East is right.', ['tx', 'n', 3, 5.7, 'north', 'w'], ['tx', 's', 3, .3, 'south', 'w'], ['tx', 'e', 5.4, 3.4, 'east', 'w'], ['tx', 'w', .6, 3.4, 'west', 'w']), (f'Start at ~{N[s]}~.', ['go', 'a', 3, 3, *P[0], 'b', '']),
        (f'After turn 1: |{N[m]}|.', ['-', 'a'], ['go', 'b', 3, 3, *P[1], 'o', '']), (f'After turn 2: [{N[e]}]. // Turn 2 starts at {N[m]}. // Now: *{N[e]}*', ['-', 'b'], ['go', 'c', 3, 3, *P[2], 'g', ''])], ['Now', N[e]])
def twice(start, t1, t2, who, done=0, draw=False, words=True):
    """2 turns one after the other: (quarters, clockwise)"""
    m, e = after(start, t1[0] if t1[1] else -t1[0]), 0; e = after(m, t2[0] if t2[1] else -t2[0]); n = (lambda i: NS[i]) if words else (lambda i: NL[i]); nm = lambda t: f'a {SZ[t[0]]} turn' + (f' {DIRN[t[1]]}' if t[0] in (1, 3) else ''); tot = (t1[0] if t1[1] else -t1[0]) + (t2[0] if t2[1] else -t2[0])
    k = lambda: svg(150, ''.join(f'<g transform="translate({x} 0) scale(.5)">{inner(v)}</g>' for x, v in ((0, rose(start, *t1, True)), (110, rose(m, *t2, True)))).replace('font-size="17"', 'font-size="26"').replace('font-size="15"', 'font-size="26"') + tx(55, 104, f'1st: {n(m)}', 16) + tx(165, 104, f'2nd: {n(e)}', 16, RE))
    return mk(f'{who} faces {n(start)}. Turn 1: {nm(t1)[2:]}. Turn 2: {nm(t2)[2:]}. ' + (f'Draw the last arrow. Write the way it points.' if draw else 'Find the way ' + who + ' faces now.'), [f'Do turn 1: now [[{n(m)}]]', f'Start from there: [[{t2[0]}]] quarter{"s" if t2[0] > 1 else ""}{" " + DIRN[t2[1]] if t2[0] in (1, 3) else ""}', f'Read the end: [[{n(e)}]]'], f'{who} faces {n(e)}.', n(e), [gtwice(start, m, e, NS), sp('arrow', m, t2[0], t2[1])], (f'After turn 1, {who} faces {n(m)}. / Turn 2 starts there.', f'Now {who} faces [{n(e)}].'), (['Stand up. Do turn 1. Stop.', 'Do turn 2 from there.', 'Which way do you face?'], ['Draw the arrow after turn 1.', 'Start there for turn 2.', 'Draw the last arrow.']), rose(start), k(), None, f'{who} faces {NS[start]}. {who} makes {nm(t1)}. Then {who} makes {nm(t2)}. Find the way {who} faces now.', done, True, did=rose(start, *t1, True))
def mhand(a, b, H=150, col=False, end=True, first=False):
    """the long hand goes from a to b, clockwise"""
    v = (110, H / 2); R = H / 2 - 6; q = (b - a) % 12 // 3 or 4; A = lambda n: 90 - 30 * n; o = clock(None, 110, H / 2, R)
    if col:
        s = ''
        for i in range(q): s += wedge(v, R * .55, A(a) - 90 * (i + 1), A(a) - 90 * i, CS[i][0], CS[i][1])
        o += s
    elif end: o += curl(v, R * .42, A(a), q, '#111', 2)
    return svg(H, o + arrw(v, pt(v, R * .7, A(a)), BL if first else '#777' if col or end and q != 4 else '#111', 3.4) + (arrw(v, pt(v, R * .7, A(b)), RE if col else '#111', 4.2) if q != 4 and (end or col) else '') + dotv(v, 4))
def turnto(start, q, cw=True, i='a', k=0, col='o', lab=None):
    """steps of an arrow that turns q quarters; lab: what each way is called"""
    d = 1 if cw else -1; lab = lab or WAY; A = lambda n, c: ['go', i, 3, 3, 3 + 2 * V4[n % 4][0], 3 + 2 * V4[n % 4][1], c, '']
    return [((f'Turn 1 more quarter: |{lab[after(start, d * (j + 1))]}|. That is {j + 1} quarters.' if j else f'Turn 1 quarter {DIRN[cw]}: |{lab[after(start, d)]}|.'), A(start + d * (j + 1), col)) for j in range(q)]
def allat(start, q, cw, i='b', col='g', k=1.4):
    """the same turn in 1 step"""
    d = 1 if cw else -1; e = after(start, d * q); W3 = [WAY[after(start, d * (j + 1))] for j in range(q)]
    return (f'Go {pl(q, "quarter")} {DIRN[cw]}: {", ".join(W3[:-1] + ["|" + W3[-1] + "|"])}.', ['go', i, 3, 3, 3 + k * V4[e][0], 3 + k * V4[e][1], col, ''])
CLK = ['12', '3', '6', '9']
def hand(a, b, q, last, eq):
    """the long hand turns a quarter at a time on squares"""
    s = a % 12 // 3; return gt(6, 6, [(f'The long hand starts at ~{a}~.', *[['tx', f't{i}', 3 + 2.6 * V4[i][0], 3 + 2.6 * V4[i][1], CLK[i], 'w'] for i in range(4)], ['go', 'a', 3, 3, 3 + 2 * V4[s][0], 3 + 2 * V4[s][1], 'b', '']), *turnto(s, q, lab=CLK), last], eq)
def minute(a, b, done=0, draw=False, ra=False):
    q = (b - a) % 12 // 3 or 4; w = f'{SZ[q]} turn'
    if draw: qn = f'The long hand is at {a}. It makes a {w}. Draw it after the turn. Which number does it point to?'; how = [f'Find the start: [[{a}]]', f'Count the quarters: [[{q}]]', f'Find the end: it points to [[{b}]]']; ans, sh = f'It points to {b}.', str(b)
    elif ra: qn = f'The long hand turns from {a} to {b}. Find the number of right angles.'; how = [f'Find the start: [[{a}]]', f'Count the quarters: [[{q}]]', f'Say the turn: [[{q}]] right angle{"" if q == 1 else "s"}']; ans, sh = pl(q, 'right angle') + '.', str(q)
    else: qn = f'The long hand turns from {a} to {b}. Find the turn.'; how = [f'Find the start: [[{a}]]', f'Count the quarters: [[{q}]]', f'Say the turn: a [[{w}]]']; ans, sh = f'It is a {w}.', w
    t = [dict(k='clock', h=12, m=b % 12 * 5)] if a == 12 and q < 4 and not draw and not ra else []
    h_ = hand(a, b, q, f'It points to [{b}]. // A {w} is {pl(q, "quarter")}. // 3 numbers each time: *{b}*.' if draw else f'I count [{q}]. // Each quarter turn is 1 right angle. // *{pl(q, "right angle")}*.', ['It points to' if draw else 'Right angles:', sh]) if draw or ra else dict(k='turns', start=WAY[a % 12 // 3], turn=SZ[q], dir='clockwise')
    return mk(qn, how, ans, sh, t + [h_, sp('arrow', a % 12 // 3, q) if q < 4 else T('facts', list=['quarter', 'half'], words=f'4 quarter turns make a full turn. The answer is *{sh}*.', v=sh, lb='The answer:')][:3 - len(t)], ('Clock hands turn clockwise. / Each quarter is 3 numbers.', f'The answer is [{sh}].'), (['Use a clock with hands.', f'Put the long hand on {a}.', 'Turn it. Count each quarter.'], ['Draw a cross on the clock: 12, 3, 6, 9.', f'Start at {a}. Color the quarters.', 'Count them.']), mhand(a, b, end=not draw), mhand(a, b, col=True), None, f'The minute hand turns from {a} to {b}.' if a == 12 and not draw else 'What turn does the arrow make?', done, True, did=mhand(a, b, end=not draw, first=True))
def chRose(start, q, cw, who, one=True):
    e = after(start, q if cw else -q); return chart('Which way now?', f'{who} faces {{b:{NS[start]}}} and turns', [('Find the start', f'{who} faces {{b:{NS[start]}}}.', rose(start, H=140, c=BL)), ('Turn', f'A {SZ[q]} turn {DIRN[cw]}: count {{o:{pl(q, "quarter")}}}.', rose(start, q, cw, True, 140)), ('Read the end', f'Now {who} faces {{y:{NS[e]}}}. {{g:✓}}', rose(e, H=140, c=RE))], 'Read the direction. Clockwise is the way clock hands go.', f'“Start at {NS[start]}. {pl(q, "quarter")} {DIRN[cw]}. Now {who} faces {NS[e]}.”')
def chTwice(): return chart('2 turns', 'a quarter turn {b:clockwise}, then a {o:half turn}', [('Do turn 1', 'Start at north. 1 quarter clockwise: {b:east}.', rose(0, 1, True, True, 140)), ('Start from there', 'Turn 2 starts at {b:east}. Count {o:2 quarters}.', rose(1, 2, True, True, 140)), ('Read the end', 'The arrow points to {y:west}. {g:✓}', boxed(['north', '{b:east}', '{y:west}'], 140, 24))], 'Do not go back to the start for turn 2.', '“After turn 1: east. After turn 2: west.”')
def g2turn(slug, r):
    A = 'arrow'; w = shuf(r, WHO)
    t1 = ty('Size and direction', chart('Size and direction', 'the {b:arrow} turns', [('Count the quarters', '{b:1 quarter}: it is a quarter turn.', two(A, 0, 1, False, count=True, H=140)), ('Find the direction', 'It goes the {o:other way} from clock hands: counterclockwise.', clk(False)), ('Say both', 'It is a quarter turn {y:counterclockwise}. {g:✓}', boxed(['quarter turn', '{y:counterclockwise}'], 140, 22))], 'Say the size <b>and</b> the direction.', '“It is a quarter turn counterclockwise.”'), [what(A, 0, 1, [], True, True, 1), what(A, 1, 3, [], True, True)], [what('flag', 0, 1, [], False, True), what('house', 0, 3, [], False, True), draw(A, 1, 1, False, True), draw(A, 2, 3, True, True)])
    t2 = ty('North, east, south, west', chRose(0, 1, True, w[0]), [face(0, 2, True, w[1], 1), face(1, 1, True, w[2])], [face(0, 3, False, w[3]), face(3, 1, True, w[4]), face(2, 1, False, w[5], draw=True), face(1, 3, True, w[6], draw=True)])
    t3 = ty('2 turns', chTwice(), [twice(0, (1, True), (1, True), w[7], 1), twice(3, (1, True), (2, True), w[1])], [twice(1, (2, True), (1, True), w[2]), twice(2, (1, False), (2, True), w[3]), twice(0, (2, True), (1, False), w[4], draw=True), twice(3, (2, True), (2, True), w[5], draw=True)])
    return [t1, t2, t3], [what(A, 2, 1, [], True, True), face(0, 1, False, w[6])]
def abt(start, q, cw, q2, yn, e1, e2):
    """turn A and turn B from the same start"""
    S = lambda i, c, t: (t, ['go', i, 3, 3, 3 + 2 * V4[start][0], 3 + 2 * V4[start][1], c, '']); W2 = WAY[e1] + (' both times' if e1 == e2 else f', then {WAY[e2]}'); end = lambda t: f'{t} [{yn}]. // It points {W2}. // Turn A: {WAY[e1]}. Turn B: *{WAY[e2]}*.'
    A, B = [allat(start, q, cw, 'a', 'o', 2)], [allat(start, q2, not cw, 'b', 'g', 2)]
    return [gt(6, 6, [S('a', 'b', f'Turn A. Start at ~{WAY[start]}~.'), *A, ('Turn B. Start again.', ['-', 'a'], S('b', 'b', '')[1]), *B, end('Do they end in the same place?')], ['The same place?', yn]),
            dict(gt(6, 6, [S('s', 'b', f'The arrow starts at ~{WAY[start]}~.'), (f'After turn A it points |{WAY[e1]}|.', ['-', 's'], ['go', 'a', 3, 3, 3 + 2 * V4[e1][0], 3 + 2 * V4[e1][1], 'o', '']), (f'After turn B it points |{WAY[e2]}|.', ['go', 'b', 3, 3, 3 + 1.4 * V4[e2][0], 3 + 1.4 * V4[e2][1], 'g', '']), end('Is it the same way?')], ['The same way?', yn]), k='gridmap')]
def QT(q): return '3 quarters' if q == 3 else f'{SZ[q]} turn'
def same(start, q, cw, who, ok, done=0):
    """2 different turns: do they end in the same place?"""
    q2 = 4 - q if ok else q; e1, e2 = after(start, q if cw else -q), after(start, -q2 if cw else q2); assert (e1 == e2) == ok; yn = 'Yes' if ok else 'No'; n1, n2 = f'a {SZ[q]} turn {DIRN[cw]}', f'a {SZ[q2]} turn {DIRN[not cw]}'
    art_ = lambda d: svg(150, f'<g transform="translate(27 0) scale(.75)">{inner(d)}</g>' + tx(110, 122, f'A: {QT(q)} {DIRN[cw]}', 13.5) + tx(110, 142, f'B: {QT(q2)} {DIRN[not cw]}', 13.5))
    k = svg(150, ''.join(f'<g transform="translate({x} 12) scale(.5)">{inner(v)}</g>' for x, v in ((0, quarters('arrow', start, q, cw)), (110, quarters('arrow', start, q2, not cw)))).replace('font-size="17"', 'font-size="26"') + tx(55, 116, WAY[e1], 17, RE) + tx(165, 116, WAY[e2], 17, RE))
    return mk(f'The arrow points {WAY[start]}. {who} says turns A and B end in the same place. Is {who} right?', [f'Go {DIRN[cw]}: it points [[{WAY[e1]}]]', f'Go the other way: it points [[{WAY[e2]}]]', f'Compare: the same place? [[{yn}]]'], f'{yn}. The arrow points {WAY[e1]}' + (' both times.' if ok else f', then {WAY[e2]}.'), yn, abt(start, q, cw, q2, yn, e1, e2), ('I do the first turn. / Then I start again and do the other turn.', f'[{yn}]. It points {WAY[e1]}' + (' both times.' if ok else f' and {WAY[e2]}.')), CV, art_(dial(0, start)), k, None, 'What turn does the arrow make?', done, True, did=art_(quarters('arrow', start, q, cw)))
def otherway(start, q, cw, done=0):
    q2 = 4 - q; e = after(start, q if cw else -q); w = f'{SZ[q2]} turn {DIRN[not cw]}'
    return mk(f'The arrow makes a {SZ[q]} turn {DIRN[cw]}. Draw it. Write the other way to end there.', [f'Draw it: it points [[{WAY[e]}]]', f'The other way: [[{q2}]] quarter{"s" if q2 > 1 else ""}', f'Compare: a [[w|{w}]]'], f'{cap(WAY[e])}. The other way: a {w}.', w, [tt(start, q2, not cw), gt(6, 6, [(f'The arrow starts at ~{WAY[start]}~.', ['go', 'a', 3, 3, 3 + 2 * V4[start][0], 3 + 2 * V4[start][1], 'b', '']), allat(start, q, cw, 'a', 'o', 2), ('Start again. Go the other way to the same place.', ['go', 'b', 3, 3, 3 + 1.4 * V4[start][0], 3 + 1.4 * V4[start][1], 'g', '']), allat(start, q2, not cw), f'The other way is a [{w}]. // 4 quarters make a full turn. // {q} and {q2} make *4*.'], ['The other way:', w])], (f'The arrow points {WAY[e]}. / Both turns make 4 quarters.', f'The other way: a [{w}].'), CV, dial(0, start), quarters('arrow', start, q2, not cw), None, 'What turn does the arrow make?', done, True)
def g3turn(slug, r):
    w = shuf(r, WHO)
    t1 = ty('The long hand of a clock', chart('The long hand of a clock', 'from {b:12} to {o:9}', [('Find the start', 'The long hand is at {b:12}.', mhand(12, 9, 140, first=True)), ('Count the quarters', '12 to 3, 3 to 6, 6 to 9: {o:3 quarters}.', mhand(12, 9, 140, col=True)), ('Say the turn', '3 quarters are a {y:three-quarter turn}. It is 3 right angles. {g:✓}', boxed(['3 quarters', '{y:three-quarter turn}'], 140, 20))], 'Clock hands always turn clockwise.', '“12, 3, 6, 9. It is a three-quarter turn.”'), [minute(12, 6, 1), minute(3, 6)], [minute(12, 9), minute(6, 3, ra=True), minute(12, 3, draw=True), minute(9, 3, draw=True)])
    t2 = ty('North, east, south, west', chRose(3, 3, True, w[0]), [face(1, 2, True, w[1], 1), face(2, 1, False, w[2])], [face(0, 3, True, w[3]), twice(0, (1, True), (2, True), w[4]), face(3, 1, False, w[5], draw=True), twice(1, (1, True), (1, True), w[6], draw=True)])
    t3 = ty('2 ways to the same place', chart('2 ways to the same place', 'start at up, end at {r:right}', [('Go clockwise', '1 quarter: a quarter turn {b:clockwise}. It points {r:right}.', quarters('arrow', 0, 1, True, 140)), ('Go the other way', '3 quarters: a three-quarter turn {o:counterclockwise}. It points {r:right}.', quarters('arrow', 0, 3, False, 140)), ('Compare', '1 quarter and 3 quarters make 4. {y:Same place.} {g:✓}', boxed(['{b:1} + {o:3} = 4', '{y:same place}'], 140, 23))], 'A quarter turn each way does <b>not</b> end in the same place.', '“1 quarter one way and 3 quarters the other way. Same place.”'), [same(1, 1, True, w[7], True, 1), same(0, 1, True, w[1], False)], [same(2, 3, True, w[2], True), same(3, 1, False, w[3], False), otherway(0, 1, False), otherway(1, 3, False)])
    return [t1, t2, t3], [minute(12, 3), twice(2, (1, True), (2, True), w[4])]
LIST = {'k-describe-turns': kturn, 'g1-describe-turns': g1turn, 'g1-describe-movement-and-turns': g1move, 'g1-shape-patterns-with-turns': g1pat, 'g2-turns-and-angles': g2turn, 'g3-understand-angles-as-turns': g3turn}
def lessons():
    I = index(); return {s: build(s, *f(s, random.Random(s)), I) for s, f in LIST.items()}

# ------------------------------------------------------------------ the skill pages (skill.py): new problems for each type
def skill_more():
    A, F, H, L = 'arrow', 'flag', 'house', 'corner shape'
    return {
        'k-describe-turns': [[what(A, 0, 1, [1, 2]), what(A, 2, 1, [1, 2]), what(A, 1, 2, [1, 2]), draw(A, 3, 1), draw(A, 0, 2), draw(A, 3, 2), what(A, 3, 2, [1, 2])],
                             [what(A, 1, 3, [3, 4]), what(A, 1, 4, [3, 4]), what(A, 2, 3, [3, 4]), draw(A, 1, 3), draw(A, 2, 4), draw(A, 2, 3), what(A, 3, 4, [3, 4])],
                             [choose(F, 2, 2, [0, 1, 3]), choose(H, 0, 1, [3, 1, 2]), choose(F, 0, 3, [1, 2, 3]), draw(F, 0, 1), draw(H, 0, 2), draw(F, 2, 2)]],
        'g1-describe-turns': [[what(A, 1, 1, [1, 2, 4]), what(F, 0, 3, [2, 3, 4]), what(H, 0, 2, [1, 2, 3]), what(A, 2, 4, [2, 3, 4]), draw(H, 0, 1), draw(F, 0, 2), draw(H, 0, 3), draw(A, 1, 2)],
                              [direction(A, 2, 1, True), direction(A, 3, 1, False), direction(H, 0, 1, False), direction(F, 0, 1, True), path(A, 0, 1, True), path(A, 0, 1, False), path(A, 2, 1, True)],
                              [choose(A, 3, 1, [2, 0, 1], True, True), choose(A, 2, 1, [1, 3, 0], False, True), choose(F, 0, 1, [3, 2, 1], True, True), choose(H, 0, 2, [1, 2, 0]), draw(A, 0, 1, True, True), draw(A, 3, 1, False, True), draw(A, 0, 1, False, True)]],
        'g1-describe-movement-and-turns': [[steps(6, 3, (1, 1), 1, 'F4'), steps(6, 3, (5, 1), 1, 'B3'), steps(6, 4, (2, 3), 2, 'F2'), steps(6, 3, (4, 2), 3, 'F3', draw=True), steps(6, 4, (3, 0), 0, 'F2', draw=True), steps(6, 3, (3, 1), 1, 'B2', draw=True)],
                                           [lr(3, 'L'), lr(1, 'L'), lr(3, 'R'), lr(0, 'R', draw=True), lr(0, 'L', draw=True), lr(2, 'L', draw=True)],
                                           [route(6, 4, (1, 1), 1, ['F3', 'L', 'F2']), route(6, 4, (0, 0), 0, ['F2', 'R', 'F5']), route(6, 4, (0, 3), 1, ['F4', 'R', 'F3']), route(6, 4, (0, 3), 1, ['F3', 'R', 'F2'], draw=True), route(6, 4, (5, 0), 0, ['F1', 'L', 'F4'], draw=True)]],
        'g1-shape-patterns-with-turns': [[pat(A, 2, 1), pat(A, 3, 2), pat(F, 0, 1), pat(H, 0, 2, mode='pick'), pat(A, 2, 1, False), pat(F, 0, 1, mode='pick', n=3)],
                                         [pat(H, 0, 2, mode='what', n=3), pat(A, 0, 1, mode='what'), pat(A, 1, 2, mode='what'), pat(A, 2, 1, False, mode='what'), pat(H, 0, 1, n=1, nx=3, mode='own'), pat(A, 0, 2, n=1, nx=3, mode='own')],
                                         [pat(A, 1, 1, n=3, nx=2), pat(A, 1, 2, n=3, nx=2), pat(F, 0, 1, n=3, nx=2), missing(A, 0, 1, True, 3), missing(A, 1, 2, True, 2), missing(F, 0, 1, True, 3)]],
        'g2-turns-and-angles': [[what(A, 0, 1, [], True, True), what(A, 2, 1, [], False, True), what(H, 0, 1, [], True, True), what(F, 0, 3, [], True, True), draw(A, 0, 1, True, True), draw(A, 3, 1, False, True), draw(A, 0, 3, True, True), draw(A, 2, 1, True, True)], [], []],
        'g3-understand-angles-as-turns': [[minute(6, 9), minute(6, 12), minute(3, 12), minute(9, 12), minute(12, 9, ra=True), minute(3, 9, ra=True), minute(9, 12, ra=True), minute(12, 6, draw=True), minute(3, 6, draw=True), minute(6, 3, draw=True)], [], []]}
