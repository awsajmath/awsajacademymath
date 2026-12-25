"""Mastery Practice: patterns with 2D and 3D shapes, Kindergarten and Grade 1 (2 lessons). The plain problems use 3D shapes to circle,
the drawing problems 2D shapes. The part that repeats: 1st time blue, 2nd time orange, 3rd time green."""
from qc_base import *
from qc_kind import pc, FL, cp, A

D2, D3 = ('circle', 'triangle', 'square', 'rectangle'), ('cube', 'sphere', 'cylinder', 'cone', 'pyramid')
CO, LT = (BL, OR, GR), (B5, O5, '#A9D8AE')
ORD = lambda n: f'{n}{"th" if 10 < n < 14 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")}'
def row(S, u=0, q=(), num=False, ch=None, hi=None, extra='', W=220, first=False):
    """the shapes in a row; u = lines under each part that repeats (u shapes); q = the places with an empty box; ch = the shapes to choose from, hi = the right one"""
    n = len(S); st = min(44, W / n); x0 = (W - st * n) / 2; z = st - 6; o = ''
    for i, k in enumerate(S):
        x = x0 + st * (i + .5)
        if i in q or k is None:
            o += f'<rect x="{x - z / 2:.1f}" y="{42 - z / 2:.1f}" width="{z:.1f}" height="{z:.1f}" rx="5" fill="none" stroke="#777" stroke-width="2" stroke-dasharray="5 4"/>'
            if ch: o += tx(x, 49, '?', 20)
        else: o += pc(k, x, 42, z * (1 if k in FL else .92), '#fff' if k in FL else '')
        if num: o += tx(x, 80, str(i + 1), 14 if n < 9 else 12)
    if u:
        for j in range(0, u if first else n, u): a, b = x0 + st * j + 4, x0 + st * min(j + u, n) - 4; o += f'<path d="M{a:.1f} 12V6H{b:.1f}V12" fill="none" stroke="{CO[j // u % 3]}" stroke-width="3.4"/>'
    if ch:
        for j, k in enumerate(ch): x = 110 + (j - (len(ch) - 1) / 2) * 72; o += (f'<circle cx="{x}" cy="120" r="31" fill="{YE}"/>' if hi == j else '') + pc(k, x, 120, 46, '#fff' if k in FL else '')
    return svg(154 if ch else 90, o + extra, W)
def big(S, u=0):
    """6 big boxes to draw in, 3 and 3"""
    return svg(142, ''.join(f'<rect x="{14 + 66 * (j % 3)}" y="{8 + 66 * (j // 3)}" width="60" height="60" rx="7" fill="none" stroke="#777" stroke-width="2" stroke-dasharray="6 5"/>' + (pc(k, 44 + 66 * (j % 3), 38 + 66 * (j // 3), 48, LT[j // u % 3]) if k else '') for j, k in enumerate(S)))
class Pt(Base):
    def __init__(s, slug): super().__init__(slug); s.K = slug[0] == 'k'
    def unit(s, tag, D, i):
        """a part that repeats: AB, ABB, AAB or ABC"""
        f = s.nx('f' + tag, ('AB', 'ABB', 'AAB', 'ABC') if i > 1 else ('AB', 'ABC'))
        for _ in range(99):
            L = s.r.sample(D, 3); U = [L['ABC'.index(c)] for c in f]
            if (tag, tuple(U)) not in s.__dict__.setdefault('usd', set()): break
        s.usd.add((tag, tuple(U))); return U
    def say(s, U): return ', '.join(U)
    def cv(s, U): return (['Put the shapes in a row.', f'Say the part: {s.say(U)}.', 'Do it again.'], ['Say the pattern.', 'Draw a line under each part.', 'Look at the next place.'])
    def nxt(s, i, done, draw):
        U = s.unit('n', D2 if draw else D3, i); u = len(U); n = 5 if u == 2 or i % 2 else 6 if i > 1 else 5; k = 1 if i != 5 else 2; n = min(n, 7 - k); R_ = [U[j % u] for j in range(n)]; N = [U[(n + j) % u] for j in range(k)]; T_ = ', '.join(N); o = s.r.choice([x for x in dict.fromkeys(U) if x != N[0]]); ch = [N[0], o]; s.r.shuffle(ch)
        P_ = dict(k='cube', towers=[n], work=dict(do='parts', row=R_, u=u, next=k)); full = R_ + N
        if draw: q, a, key = ('Draw the next shape.' if k == 1 else 'Draw the next 2 shapes.'), row(R_ + [None] * k), row(full, u)
        else: q, a, key = 'What comes next? Circle it.', row(R_ + [None], ch=ch), row(full, u, ch=ch, hi=ch.index(N[0]))
        return s.pr(q, ['Say it: name each shape', f'Find the part: [[w|{s.say(U)}]]', f'What comes next? [[{T_}]]'], T_, a, key, T_, [P_, dict(k='patternmaker', pattern='AB', items='shapes', repeats=2, blanks=k, work=dict(do='seq', row=R_, unit=u, blanks=k, ask='next'))], (f'It goes {s.say(U)}, again and again.', f'Next: [{T_}].'), s.cv(U), done)
    def chNxt(s): return chart('What comes next?', 'Look at the pattern. What comes after the last shape?', [('Say it', 'Cube, ball, cube, ball, cube ...'.replace('ball', 'sphere'), row(['cube', 'sphere'] * 2 + ['cube', None])), ('Find the part', 'This part repeats: {b:cube, sphere}, {o:cube, sphere}.', row(['cube', 'sphere'] * 2 + ['cube', None], 2)), ('What comes next?', 'After a cube comes a {y:sphere}. {g:✓}', row(['cube', 'sphere'] * 3, 2))], 'Look at the <b>whole</b> part that repeats, not only the last shape.', '“Cube, sphere, cube, sphere, cube. Next is a sphere.”')
    def gap(s, i, done, draw):
        U = s.unit('g', D2 if draw else D3, i); u = len(U); n = 6; R_ = [U[j % u] for j in range(n)]; g = s.nx('gp', (1, 2, 3, 4)); two = s.K and i == 5; G = [g, g + 1] if two else [g]; T_ = ', '.join(R_[j] for j in G); ch = [R_[g], s.r.choice([x for x in dict.fromkeys(U) if x != R_[g]])]; s.r.shuffle(ch)
        rows = [[f'Part {r + 1}'] + [f'pic {R_[r * u + c]}' + ('@1' if r * u + c in G else '') for c in range(u)] for r in range(n // u)]
        T = tb(['Part'] + [ORD(c + 1) for c in range(u)], rows, [f'The part that repeats is {{{s.say(U)}}}. Look at each part.', f'Each part must be the same. The missing {"shapes are" if two else "shape is a"} [{T_}]. // Each part is the same. // Missing: *{T_}*.'], ['Missing:', T_], [-1, g // u])
        sh_ = [None if j in G else k for j, k in enumerate(R_)]; a = row(sh_) if draw else row(sh_, ch=ch); key = row(R_, u) if draw else row(R_, u, ch=ch, hi=ch.index(R_[g]))
        return s.pr(('Draw the missing shapes.' if two else 'Draw the missing shape.') if draw else 'Which shape is missing? Circle it.', ['Say it: name each shape', f'Find the part: [[w|{s.say(U)}]]', f'Fill the gap: [[{T_}]]'], T_, a, key, T_, [T], (f'It goes {s.say(U)}, again and again.', f'Missing: [{T_}].'), s.cv(U), done)
    def chGap(s): U = ['cone', 'cube', 'cube']; return chart('Find the missing shape', 'One shape is missing. Which shape is it?', [('Say it', 'Cone, cube, cube, cone, ?, cube.', row(U + ['cone', None, 'cube'])), ('Find the part', 'This part repeats: {b:cone, cube, cube}.', row(U + ['cone', None, 'cube'], 3)), ('Fill the gap', 'After the cone comes a {y:cube}. {g:✓}', row(U * 2, 3, extra=f'<rect x="150" y="20" width="33" height="44" rx="6" fill="none" stroke="{GR}" stroke-width="3.4"/>'))], 'Look <b>before</b> and <b>after</b> the gap.', '“It goes cone, cube, cube. A cube is missing.”')
    # Kindergarten: make a pattern, is it a pattern
    def make(s, i, done, draw):
        if draw:
            U = s.unit('m', D2, i); u = len(U); R_ = [U[j % u] for j in range(6)]; J = s.say(R_)
            return s.pr(f'Draw a pattern: {s.say(U)}. Then it repeats.', [f'Find the part. Do it again: [[w|{s.say(U)}]]'] , J, big([None] * 6), big(R_, u), s.say(U), [dict(k='cube', towers=[6], work=dict(do='parts', row=R_, u=u, ans=None, eq='The part:', fin=f'Draw it again: [{s.say(U)}].'))], (f'I draw {s.say(U)}. / I draw it again.', f'The part that repeats is [{s.say(U)}].'), s.cv(U), done)
        yes = i in (1, 2); U = s.unit('i', D2 + D3[:4], 0 if yes else i); u = len(U); R_ = [U[j % u] for j in range(6)]
        if not yes:
            U = U if u == 2 else U[:2]; u = 2; k = s.nx('br', (3, 4)); R_ = [U[j % 2] for j in range(6)]; R_[k] = U[(k + 1) % 2]
        T_ = 'Yes' if yes else 'No'; bad = '' if yes else f'<rect x="{2 + 220 / 6 * k:.1f}" y="20" width="33" height="44" rx="6" fill="none" stroke="{RE}" stroke-width="3.6"/>'
        T = dict(k='cube', towers=[6], work=dict(do='parts', row=R_, u=u, eq='A repeating pattern?', ans='Yes', fin='Each part is the same. Is it a repeating pattern? [Yes].')) if yes else dict(k='patternmaker', pattern='AB', items='shapes', repeats=2, blanks=0, work=dict(do='seq', row=R_, unit=2, ask='is'))
        why = 'The same part comes again.' if yes else f'After {A(R_[k - 1])} must come {A(R_[k + 1] if R_[k + 1:] and R_[k + 1] != R_[k] else U[k % 2])}.'
        return s.pr('Is this a repeating pattern? Write yes or no.', [f'Find the part: {s.say(U)}', 'Do it again: say what must come next', f'Compare: does it repeat? [[{T_}]]'], f'{T_}. {why}', row(R_), row(R_, u, extra=bad), T_, [T], (f'It starts {s.say(U)}. / I check each part.', f'Is it a repeating pattern? [{T_}].'), s.cv(U), done, st=row(R_, u, first=True))
    def chMake(s): U = ['circle', 'triangle']; X = row(['circle', 'triangle', 'circle', 'triangle', 'triangle', 'triangle'], 2, extra=f'<rect x="{2 + 220 / 6 * 4:.1f}" y="20" width="33" height="44" rx="6" fill="none" stroke="{RE}" stroke-width="3.6"/>'); return chart('Make a pattern', 'Is this a repeating pattern?', [('Find the part', 'It starts with {b:circle, triangle}.', row(['circle', 'triangle', 'circle', 'triangle', 'triangle', 'triangle'], 2, first=True)), ('Do it again', 'It must go {o:circle, triangle}, {g:circle, triangle}.', row(U * 3, 2)), ('Compare', 'A circle must come here. {r:No}, it does not repeat.', X)], 'In a repeating pattern, <b>every</b> part is the same.', '“The part is circle, triangle. It must come again and again.”')
    # Grade 1: the 10th shape
    def nth(s, i, done, draw):
        U = s.unit('t', D2 if draw or i % 2 else D3[:4], i if i > 1 else 0); u = len(U); n = 6; N = s.nx('N', (8, 9, 10, 11, 12) if i > 1 else (8, 9)); R_ = [U[j % u] for j in range(n)]; full = [U[j % u] for j in range(N)]; T_ = full[-1]; q = f'The pattern goes on. {"Draw" if draw else "Name"} the {ORD(N)} shape.'
        ls = [j for j in range(1, N + 1) if U[(j - 1) % u] == T_]; T = dict(k='cube', towers=[n], work=dict(do='parts', row=R_, u=u, next=N - n, eq=f'The {ORD(N)} shape:', ans=T_, fin=f'Go on to {N}. The {ORD(N)} shape is a [{T_}].', echo=f'The {ORD(N)} is a <b>{T_}</b>.'))
        a = row(R_, num=True) if not draw else svg(154, row(R_, num=True).split('>', 1)[1][:-6] + '<rect x="78" y="90" width="64" height="60" rx="6" fill="none" stroke="#777" stroke-width="2" stroke-dasharray="6 5"/>' + tx(68, 126, ORD(N), 18, '#111', 'end'))
        return s.pr(q, [f'Find the part: [[w|{s.say(U)}]]', f'Go on to {N}: say the shapes', f'Check: the {ORD(N)} shape is a [[{T_}]]'], T_, a, row(full, u, num=True, extra=f'<rect x="{220 - (220 / N + min(44, 220 / N)) / 2 - 0:.1f}" y="24" width="{220 / N:.1f}" height="60" rx="5" fill="none" stroke="{GR}" stroke-width="3"/>'), T_, [T], (f'It goes {s.say(U)}. / I go on to {N}.', f'The {ORD(N)} shape is a [{T_}].'), s.cv(U), done, st=row(R_, u, num=True))
    def chNth(s): U = ['square', 'circle']; f = U * 4; return chart('Find the 8th shape', 'The pattern goes on. What is the 8th shape?', [('Find the part', 'This part repeats: {b:square, circle}.', row(U * 3, 2, num=True)), ('Go on to 8', '7 is a {b:square}. 8 is a {o:circle}.', row(f, 2, num=True)), ('Check', 'All the circles: 2, 4, 6, {y:8}. The 8th shape is a {y:circle}. {g:✓}', row(f, 0, num=True, extra=''.join(f'<circle cx="{13.75 + 27.5 * j}" cy="42" r="13" fill="none" stroke="{OR}" stroke-width="3"/>' for j in (1, 3, 5, 7))))], 'Count from the <b>first</b> shape, not from the last one we see.', '“Square, circle. I go on to 8. The 8th shape is a circle.”')
def mk(q, I): s = Pt(q); return lesson(q, s, [('What comes next?', s.chNxt(), s.nxt), ('Find the missing shape', s.chGap(), s.gap), ('Make a pattern', s.chMake(), s.make) if s.K else ('Find the 8th shape', s.chNth(), s.nth)], I, (1, 0) if s.K else (2, 0))
def lessons(): I = index(); return {q: mk(q, I[q]) for q in ('k-patterns-with-2d-and-3d-shapes', 'g1-make-patterns-with-2d-and-3d-shapes')}
