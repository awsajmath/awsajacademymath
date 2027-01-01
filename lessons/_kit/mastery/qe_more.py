"""Mastery Practice: equal parts (Kindergarten, Grade 1), understand the whole (Grades 2, 3), tenths, hundredths, a fraction as a sum."""
from qe_kit import *
from qe_shape import S
from qe_group import G, bar, uneven

O_ = '#FFC98A'
nums = lambda n: [str(i + 1) for i in range(n)]
class E(S):
    """equal parts: shapes with 2, 3 or 4 parts"""
    def go(s, n): s.n, s.k = n, 1; s.a = 'equal parts'; return s
    def say(s, z, done=0):
        """is the claim about equal parts right?"""
        who = s.w(); p = s.equal(z, done); p['prompt'] = f'{who} says, “The parts of the {s.nm(z)} are equal.” Is {who} right?'; p['how'][2] = f'Is {who} right? [[{yn(even(z))}]]'; return p
    def fixeq(s, z, y):
        """not equal parts: cut the empty shape the right way"""
        n = count(z); p = s.cut(y); L = lambda r, t: svg(118, pap(z, 54, 48, 96, 80, sw=2.2) + tx(54, 110, 'not equal', 14) + r + tx(166, 110, t, 14)); y = {a: b for a, b in y.items() if a != 'sh'}
        p['prompt'] = f'These {n} parts are not equal. Draw {n} equal parts on the {s.nm(y)}.'; p['art'] = L(pap(y, 166, 48, 96, 80, lines=False, sw=2.2), 'equal'); p['fig'] = [p['art'], L(pap(y, 166, 48, 96, 80, cols=[LB] * n, sw=2.2), 'equal')]; p.pop('big', None); return p
    def uneq(s, z):
        """draw 2 parts that are not equal"""
        z = {a: b for a, b in z.items() if a != 'sh'}; b = dict(z, **({'hs': [1, 2.4]} if z['s'] == 'rows' else {'ws': [1, 2.4]})); b.pop('n', None)
        t = [fold([b], words='One part is bigger. The parts are *not equal*.', v='not equal', lb='The 2 parts:'), tab(['Step', 'What I do'], [['1. Parts', '2@1'], ['2. The same size?', 'no@2'], ['3. We have', 'not equal@3']], ['We start with {1 whole shape}.', 'Draw 1 line. Now there are |2 parts|.', 'Do not draw the line in the ~middle~. One part is bigger.', 'The 2 parts are [not equal]. // The parts are not the same size. // *Not equal*: 1 big part and 1 small part.'], ['The 2 parts:', 'not equal'], 'not equal')]
        return mk(f'Draw 1 line. Cut the {s.nm(z)} into 2 parts that are not equal.', ['How many parts? [[2]]', 'The same size? [[No]]', 'The parts are [[w|not equal]]'], 'One part is bigger. The 2 parts are not equal. Other lines are right too.', 'not equal', t, ('I do not cut in the middle. / One part is bigger.', 'The parts are [not equal].'), s.cv(2), box1(z, lines=False), box1(b, cols=s.two(b)), (box1(z, lines=False), s.after(b, 'not equal', s.two(b))))
    def chSay(s, bad, y):
        n = count(bad); return chart('Is it right?', 'Omar says, “The parts are equal.”', [('Count the parts', f'There are {{b:{n} parts}}.', svg(120, pap(bad, cy=60, w=150, h=100, cols=[LB] * n, lab=nums(n), fz=20))), ('Same size?', 'One part is {r:bigger}. The parts are {r:not equal}.', svg(120, pap(bad, cy=60, w=150, h=100, cols=s.two(bad)))), ('Is Omar right?', f'{{r:No.}} These are {{g:{n} equal parts}}. {{g:✓}}', svg(120, pap(y, cy=60, w=150, h=100, cols=['#D6ECD0'] * n)))], f'Count <b>and</b> look at the size. {n} parts are not always equal.', '“No. The parts are not the same size.”')

def equal(slug, info):
    s = E(slug, 2); g = G(slug, 2, 1, [6, 8, 10, 12]); K = s.K; Y = lambda n: [z for z in LIKE[n] if z['s'] != 'tri4']; bl = lambda n, kd='cut': s.go(n).pick(Y(n), kd + str(n))
    a, b, c, d = [s.go(m).equal(z, i == 0) for i, (m, z) in enumerate(((2, s.bad(2)), (4, s.like(4)), (3, s.like(3)), (4, s.bad(4))))]
    T1 = ('Equal parts', s.go(3).chEqual(dict(s='cols', n=3), dict(s='cols', ws=[1, 2.6, 1.2])), [a, b], [c, d, s.go(2).cut(bl(2)), s.go(4).cut(bl(4)) if K else s.uneq(dict(s='cols', n=2))])
    sh = lambda C, i=0, say=False: g.shows(C, i, say, True); ev = lambda e, n: [e] * n; g.n = 2
    T2 = ('Equal groups', g.chShow(4, [5, 3], True), [sh([4, 2], 1), sh(ev(3, 3))], [sh(ev(5, 2)), sh([3, 3, 2] if K else [4, 3, 4, 4]), g.make(8, 2), g.make(12, 3) if K else g.make(12, 4)])
    if K:
        def tr(n, good): s.go(n); return s.trio(eq=True, two=good)
        T3 = ('Which shape?', s.go(2).chWhich(s.trio(eq=True), True), [s.go(2).which(tr(2, False), 1, True), s.go(4).which(tr(4, False), 0, True)], [s.go(3).which(tr(3, False), 0, True), s.go(4).which(tr(4, True), 0, True), s.go(2).fixeq(s.bad(2, 'f'), bl(2)), s.go(4).fixeq(s.bad(4, 'f'), bl(4))])
    else: T3 = ('Is it right?', s.go(3).chSay(dict(s='cols', ws=[1, 2.6, 1.2]), dict(s='cols', n=3)), [s.say(s.bad(4, 'w'), 1), s.say(s.like(3, 'w'))], [s.say(s.like(4, 'w')), s.say(s.bad(2, 'w')), s.go(3).fixeq(s.bad(3, 'f'), bl(3)), s.go(4).fixeq(s.bad(4, 'f'), bl(4))])
    return lesson(slug, [T1, T2, T3], [s.go(3).equal(s.bad(3, 'e')), s.go(2).cut(bl(2))], info)

# ------------------------------------------------------------------ all the parts make 1 whole
class W(S):
    """Grade 2 says 3 fourths, Grade 3 writes 3/4"""
    def __init__(s, slug): S.__init__(s, slug, 4); s.g3 = slug[1] == '3'
    def fq(s, k, n): return f'{k}/{n}' if s.g3 else fw(k, n)
    def cvw(s, m, n): return ([f'Fold a paper strip in {n} equal parts.', f'Color {pl(m, "part")}.', 'Count the parts with no color.'], [f'Draw a bar with {n} equal parts.', f'Color {pl(m, "part")}.', 'Count the parts with no color.'])
    def howmany(s, z, done=0):
        n = count(z); q = f'The {s.nm(z)} has {n} equal parts. ' + ('What fraction is all of it?' if s.g3 else f'Complete. ___ {many(n)} = 1 whole.'); sh = f'{n}/{n}' if s.g3 else str(n); c = [LB] * n
        t = [fold([shaded(z, n)], words=f'All {n} parts: *{s.fq(n, n)}* = 1 whole.', v=s.fq(n, n), lb='1 whole:'), tab(['Look at', 'Answer'], [['Equal parts', f'{n}@1'], ['Each part', f'{s.fq(1, n)}@2'], ['1 whole', f'{s.fq(n, n)}@3']], ['The whole is cut into {equal parts}.', f'Count all the parts: |{n}|.', f'Each part is ~{s.fq(1, n)}~.', f'All the parts make 1 whole: [{s.fq(n, n)}]. // We need every part. // *{s.fq(n, n)}* = 1 whole.'], ['1 whole:', s.fq(n, n)], n)]
        return mk(q, [f'Equal parts: [[{n}]]', f'Name 1 part: [[{s.fq(1, n)}]]', f'Count them all: [[{s.fq(n, n)}]]'], f'{s.fq(n, n)} = 1 whole', sh, t, (f'There are {n} equal parts. / All of them make 1 whole.', f'[{fw(n, n)}] make 1 whole.'), s.cvw(n, n), box1(z), box1(z, cols=c), (box1(z), s.after(z, f'{fw(n, n)} = 1 whole', c)), done) | dict(w=(None, s.numb(z)))
    def eachp(s, z):
        """Grade 3: the fraction of 1 part"""
        n = count(z); p = s.howmany(z); a = f'1/{n}'; c = [O5] + ['#fff'] * (n - 1); p['prompt'] = f'The {s.nm(z)} has {n} equal parts. What fraction is each part?'; p['how'] = [f'Equal parts: [[{n}]]', f'Name 1 part: [[{a}]]', f'Count them all: [[{n}/{n}]] = 1']; p['ans'] = p['short'] = a; p['say'] = (f'There are {n} equal parts.', f'Each part is [{fw(1, n)}].'); p['key'] = box1(z, cols=c); p['fig'] = [p['art'], s.after(z, f'1 of {n} equal parts', c)]
        p['tools'] = [fold([shaded(z, 1)], 'name', lb='Each part:'), tab(['Look at', 'Answer'], [['Equal parts (bottom)', f'{n}@1'], ['Look at (top)', '1 part@2'], ['Each part', f'{a}@3']], ['The whole is cut into {equal parts}.', f'Count all the parts: |{n}|. This is the bottom number.', 'Look at ~1 part~. The top number is 1.', f'Each part is [{a}]. // 1 of {n} equal parts. // Each part is *{fw(1, n)}*.'], ['Each part:', a], a)]; return p
    def drawall(s, z):
        n = count(z); z = {a: b for a, b in z.items() if a != 'sh'}; p = s.howmany(z); c = [B5] * n
        p['prompt'] = f'Cut the {s.nm(z)} into {n} equal parts. Color 1 whole. ' + ('Write the fraction.' if s.g3 else f'Complete. ___ {many(n)} = 1 whole.'); p['how'] = [f'Draw [[{n}]] equal parts', f'Color [[{n}]] parts', f'1 whole = [[{s.fq(n, n)}]]']; p['art'] = box1(z, lines=False); p['key'] = box1(z, cols=c); p['fig'] = [p['art'], p['fig'][1]]; return p
    def tools(s, m, n):
        r = n - m; return [dict(k='paperfold', job='make1', list=[[m, n]]), tab(['Look at', 'Parts'], [['1 whole', f'{n}@0'], ['We have', f'{m}@1'], ['Still needed', f'{r}@2']], [f'1 whole is {{{s.fq(n, n)}}}.', f'|{m}| {"part is" if m == 1 else "parts are"} shaded: {s.fq(m, n)}.', f'Count the other parts: ~{r}~. We need [{s.fq(r, n)}] more. // {m} + {r} = {n}. // *{s.fq(r, n)}* more makes 1 whole.'], ['More:', s.fq(r, n)], r, hl=[0, 1, 2])]
    def more(s, z, m, done=0, draw=False):
        n = count(z); r = n - m; z = dict(z, sh=[] if draw else list(range(m))); sh = f'{r}/{n}' if s.g3 else str(r); u = 'half' if n == 2 and r == 1 else many(n)
        q = (f'Color {s.fq(m, n)} of the {s.nm(z)}. ' if draw else f'{s.fq(m, n)} of the {s.nm(z)} is shaded. ') + (f'What fraction more makes 1 whole?' if s.g3 else f'How many more {many(n)} make 1 whole?'); c = [B5 if i < m else O_ for i in range(n)]
        H = [f'Look at the whole: [[{s.fq(n, n)}]]', f'Count the parts: [[{m}]] and [[{r}]]', f'Write how much more: [[{r}{f"/{n}" if s.g3 else ""}]]']
        return mk(q, H, f'{m}/{n} + {r}/{n} = 1. The missing part is {r}/{n} of the {s.nm(z)}.' if s.g3 else f'{s.fq(r, n)} more. {fw(m, n)} and {fw(r, n)} make 1 whole.', sh, s.tools(m, n), (f'1 whole is {fw(n, n)}. / I have {fw(m, n)}.', f'[{fw(r, n)}] more {"makes" if r == 1 else "make"} 1 whole.'), s.cvw(m, n), box1(z), box1(z, cols=c), (box1(z), s.after(z, f'{m} + {r} = {n}', c)), done, sm=[f'{m}/{n} + ? = 1', f'{r}/{n}', ''] if s.g3 else None)
    def right(s, z, m, ok, done=0):
        n = count(z); r = n - m; w = r if ok else (r + 1 if r + 1 < n else r - 1 if r > 1 else m); who = s.w(); z = shaded(z, m); p = s.more(z, m, done); y = '' if ok else f' {who} did not count the parts that are not shaded.'
        p['prompt'] = f'{s.fq(m, n)} of the {s.nm(z)} is shaded. {who} says, “{cap(s.fq(w, n))} more {"makes" if w == 1 or s.g3 else "make"} 1 whole.” Is {who} right?'; p['how'] = [f'Find it yourself: [[{r}]] not shaded', f'Check with a sum: {m} + {w} = [[{m + w}]]', f'Is {who} right? [[{yn(ok)}]]']; p['ans'] = f'{yn(ok)}. It is {s.fq(r, n)} more.{y}'; p['say'] = (p['say'][0], f'[{fw(r, n)}] more {"makes" if r == 1 else "make"} 1 whole. / {who} is [{"right" if ok else "not right"}].'); return p
    def fixw(s, z, m):
        """not all the parts have color, but someone says it is 1 whole"""
        n = count(z); r = n - m; who = s.w(); p = s.more(z, m); p['prompt'] = f'{who} says, “This is 1 whole.” It is not right. Color more parts to make 1 whole. ' + ('What fraction more makes 1 whole?' if s.g3 else f'How many more {many(n)} make 1 whole?'); p.pop('big', None); p['ans'] = f'{r}/{n} of the {s.nm(z)}: {pl(r, "part")}' if s.g3 else p['ans']; return p
    # charts
    def B(s, n, k, c=B5, lab=None, top_='', bot='', **q): return bar(n, k, y=40, h=46, c=c, lab=lab, top_=top_, bot=bot, H=122, **q)
    def chAll(s, n):
        return chart('1 whole', f'{{b:{n}}} equal parts. How much is all of it?' if s.g3 else f'How many {many(n)} make 1 whole?', [('Equal parts', f'Count: {{b:{", ".join(nums(n))}}}. There are {{b:{n}}}.', svg(122, pap(dict(s='cols', n=n), cy=61, w=200, h=50, cols=[LB] * n, lab=nums(n)))), ('Name 1 part', f'1 of {n} equal parts is {{o:{fw(1, n)}}}.', svg(122, pap(dict(s='cols', n=n, sh=[0]), cy=50, w=200, h=50, c=O5) + fr(10 + 100 / n, 100, 1, n, 17))), ('Count them all', f'{{y:{fw(n, n)}}} = 1 whole. {{g:✓}}', svg(122, pap(dict(s='cols', n=n), cy=36, w=200, h=50, cols=[B5] * n) + (fr(84, 98, n, n, 20) + tx(126, 105, '= 1', 24) if s.g3 else hl(20, 74, 180, 34) + tx(110, 98, f'{fw(n, n)} = 1', 19))))],
            f'{fw(n - 1, n)} {"is" if n == 2 else "are"} <b>not</b> 1 whole. 1 part has no color.' , f'“{fw(n, n)} make 1 whole.”')
    def chMore(s, m, n):
        r = n - m; return chart('Make 1 whole', f'{{b:{s.fq(m, n)}}} is shaded. How much more makes 1 whole?', [('Look at the whole', f'1 whole is {{y:{fw(n, n)}}}.', svg(122, pap(dict(s='cols', n=n), cy=61, w=200, h=50, lab=nums(n)))), ('Count the parts', f'{{b:{m}}} {"is" if m == 1 else "are"} shaded. {{o:{r}}} {"is" if r == 1 else "are"} not shaded.', svg(122, pap(dict(s='cols', n=n), cy=61, w=200, h=50, cols=[B5] * m + ['#fff'] * r, lab=[''] * m + nums(r)))), ('Write how much more', f'{m} + {r} = {n}. {{y:{fw(r, n)}}} more. {{g:✓}}', svg(122, pap(dict(s='cols', n=n), cy=36, w=200, h=50, cols=[B5] * m + [O5] * r) + (eq(95, [(0, m, n, BL), '+', (0, r, n, OR), '=', (1, 0, 1)], 20) if s.g3 else hl(24, 74, 172, 34) + tx(110, 98, f'{m} + {r} = {n}', 23))))],
            f'Count the parts that are <b>not</b> shaded. Do not write {m} again.' if m != r else 'Count the parts that are <b>not</b> shaded.', f'“{fw(m, n)} and {fw(r, n)} make 1 whole.”')
    def chRt(s, m, n):
        r = n - m; w = r + 1; return chart('Is it right?', f'{{b:{s.fq(m, n)}}} is shaded. Omar says {s.fq(w, n)} more makes 1 whole.', [('Find it yourself', f'Count the parts with no color: {{o:{r}}}.', svg(122, pap(dict(s='cols', n=n), cy=61, w=200, h=50, cols=[B5] * m + ['#fff'] * r, lab=[''] * m + nums(r)))), ('Check with a sum', f'{m} + {w} = {{r:{m + w}}}. That is more than {n}.', svg(122, tx(110, 50, f'{m} + {w} = {m + w}', 28) + tx(110, 98, f'not {n} ✗', 26, RE))), ('Is Omar right?', f'{{r:No}}. We need {{y:{fw(r, n)}}} more. {{g:✓}}', svg(122, pap(dict(s='cols', n=n), cy=36, w=200, h=50, cols=[B5] * m + [O5] * r) + hl(24, 74, 172, 34) + tx(110, 98, f'{m} + {r} = {n}', 23)))], 'Count the parts that are not shaded. Do not guess.', f'“No. {fw(r, n)} more {"makes" if r == 1 else "make"} 1 whole.”')
def whole(slug, info):
    s = W(slug); r = s.r; P_ = [n for n in ((2, 3, 4) if not s.g3 else (5, 6, 8, 4, 3))]
    def z(n, kd): return s.pick([q for q in LIKE[n] if q['s'] != 'tri4'], kd + str(n))
    if s.g3: A = (6, 4, 5, 8, 3, 6); M_ = ((5, 2), (8, 3), (6, 1), (8, 5), (5, 4), (6, 4)); X = ((4, 3, 0), (6, 3, 1), (8, 6, 1), (5, 3, 0)); FX = ((6, 5), (8, 4)); ce, cm, cr = 4, (2, 6), (3, 5)
    else: A = (3, 2, 4, 3, 2, 4); M_ = ((3, 1), (4, 2), (4, 3), (2, 1), (4, 1), (3, 2)); X = ((4, 1, 0), (3, 2, 1), (4, 3, 1), (3, 1, 0)); FX = ((4, 2), (3, 2)); ce, cm, cr = 4, (1, 4), (2, 4)
    T1 = ('1 whole', s.chAll(ce if s.g3 else 3), [s.howmany(z(A[0], 'a'), 1), (s.eachp if s.g3 else s.howmany)(z(A[1], 'a'))], [s.howmany(z(A[2], 'a')), (s.eachp if s.g3 else s.howmany)(z(A[3], 'a')), s.drawall(z(A[4], 'a')), s.drawall(z(A[5], 'a'))])
    T2 = ('Make 1 whole', s.chMore(*cm), [s.more(z(n, 'b'), m, i == 0) for i, (n, m) in enumerate(M_[:2])], [s.more(z(n, 'b'), m, draw=i > 1) for i, (n, m) in enumerate(M_[2:])])
    T3 = ('Is it right?', s.chRt(*cr), [s.right(z(n, 'c'), m, bool(ok), i == 0) for i, (n, m, ok) in enumerate(X[:2])], [s.right(z(n, 'c'), m, bool(ok)) for n, m, ok in X[2:]] + [s.fixw(z(n, 'd'), m) for n, m in FX])
    return lesson(slug, [T1, T2, T3], [s.more(z(8 if s.g3 else 4, 'e'), 2 if s.g3 else 3), s.drawall(z(5 if s.g3 else 3, 'e'))], info)

# ------------------------------------------------------------------ tenths
def tline(m=None, ask=False, c='#111', labs=True, H=130, count_=False):
    """0 to 1 in tenths; an arrow at m tenths"""
    x = lambda i: 14 + i * 19.2; o = f'<path d="M14 70H206" stroke="#222" stroke-width="2.4"/>' + ''.join(f'<path d="M{x(i):.1f} {58 if i in (0, 10) else 62}V{82 if i in (0, 10) else 78}" stroke="#222" stroke-width="{2.6 if i in (0, 10) else 1.8}"/>' for i in range(11)) + tx(14, 104, '0', 19) + tx(206, 104, '1', 19)
    if m is not None: o += arr(x(m), 22, x(m), 54, c) + (tx(x(m), 16, '?', 19, c) if ask else (fr(x(m) + (18 if m == 1 else -18), 26, m, 10, 17, c) if m in (1, 9) else fr(x(m), 104, m, 10, 17, c)) if not count_ else '')
    if count_: o += ''.join(tx(round(x(i), 1), 52 if i != m else 100, i, 13, OR) for i in range(1, (m or 0) + 1))
    return svg(H, o)
class Tn(S):
    def __init__(s, slug): S.__init__(s, slug, 10); s.g3 = True
    BAR, FRM = dict(s='cols', n=10), dict(s='grid', cols=5, rows=2)
    def nm(s, z): return 'bar' if z['s'] == 'cols' else 'ten frame'
    def after(s, z, t, col=None, num=True): return S.after(s, z, t, col, num)
    def draw(s, z, m, done=0): p = s.color(z, m, 10, done); return p
    def line(s, m, done=0, draw=False):
        F_ = f'{m}/10'; a = tline(m, True) if not draw else tline(); k = tline(m, c=RE); q = f'Draw an arrow at {F_} on the number line.' if draw else 'What fraction is at the arrow?'
        t = [dict(k='fractionlines', dens=[10], marks=[F_]), tab(['Look at', 'Answer'], [['Equal parts from 0 to 1', '10@1'], ['Jumps from 0', f'{m}@2'], ['Fraction', f'{F_}@3']], ['Look at the line from {0 to 1}.', 'It has |10| equal parts. Each jump is 1/10.', f'Jump from 0: ~{pl(m, "jump")}~.', f'{pl(m, "jump")} of 1/10 {"is" if m == 1 else "are"} [{F_}]. // Count the jumps, not the marks. // The arrow is at *{F_}*.'], ['At the arrow:', F_], F_)]
        return mk(q, ['Count the parts: [[10]]', f'Count the jumps: [[{m}]]', f'{"The arrow goes at" if draw else "Write the fraction:"} [[{F_}]]'], f'The arrow is at {F_} of the line: {pl(m, "jump")} from 0.', F_, t, ('Each jump is 1 tenth. / I count the jumps from 0.', f'The arrow is at [{fw(m, 10)}].'), ([f'Put your finger on 0.', f'Make {pl(m, "jump")} on the line.', f'Say: {fw(m, 10)}.'], ['Draw a line from 0 to 1.', 'Cut it into 10 equal parts.', f'Count {pl(m, "jump")}.']), a, k, (a, k), done, sm=['What fraction is at the arrow?', F_, ''])
    def right(s, z, m, ok, done=0):
        who = s.w(); z = shaded(z, m); p = s.name(z, done); w = m if ok else 10 - m; p['prompt'] = f'{who} says, “{w}/10 of the {s.nm(z)} is shaded.” Is {who} right?'; p['how'] = [f'Shaded parts: [[{m}]]', f'Compare: {w}/10 and [[{m}/10]]', f'Is {who} right? [[{yn(ok)}]]']; p['w'] = (None, s.numb(z, m))
        p['ans'] = f'{yn(ok)}. {m}/10 of the {s.nm(z)} is shaded.' + ('' if ok else f' {who} counted the parts that are not shaded.'); p['say'] = (p['say'][0], f'[{fw(m, 10)}] {"is" if m == 1 else "are"} shaded. / {who} is [{"right" if ok else "not right"}].'); return p
    def fixt(s, z, w, m):
        """w parts have color, m are needed"""
        who = s.w(); p = s.color(z, m, 10); e = lambda x, y, **k: pap(dict(z, sh=list(range(x))), 110, y, 196, 38, sw=2, **k); p['prompt'] = f'{who} wants to show {m}/10. The first {s.nm(z)} is not right. Color {m}/10 on the second one.'
        L = lambda b, t: svg(134, e(w, 23) + tx(110, 58, 'not right', 14) + b + tx(110, 128, t, 14)); p['art'] = L(e(0, 92), 'right'); p['key'] = L(e(m, 92, c=O5), f'{m} of 10'); p['fig'] = [p['art'], p['key']]; p['ans'] = f'Color any {m} of the 10 equal parts. This is {m}/10 of the {s.nm(z)}. {who} colored {w} parts.'; return p
    def chName(s, m): B = dict(s='cols', n=10); return chart('Name the tenths', 'How much is shaded?', [('Equal parts', 'There are {b:10} equal parts. The bottom number is {b:10}.', svg(122, pap(B, cy=61, w=200, h=50, cols=[LB] * 10, lab=nums(10), fz=14))), ('Shaded parts', f'{{o:{m}}} are shaded. The top number is {{o:{m}}}.', svg(122, pap(B, cy=61, w=200, h=50, cols=[O5] * m + ['#fff'] * (10 - m), lab=nums(m) + [''] * (10 - m), fz=14))), ('Write the fraction', f'{m} of 10 equal parts is {{y:{m}/10}}. {{g:✓}}', svg(122, hl(76, 18, 68, 88) + fr(110, 62, m, 10, 36)))], 'Count <b>all</b> the parts for the bottom number, not only the white ones.', f'“{m} tenths of the bar is shaded.”')
    def chLine(s, m): return chart('Tenths on a line', 'What fraction is at the arrow?', [('Count the parts', 'From 0 to 1 there are {b:10} equal parts. Each one is {b:1/10}.', tline()), ('Count the jumps', f'Start at 0. Count {{o:{m} jumps}}.', tline(m, c=OR, count_=True)), ('Write the fraction', f'{m} jumps of 1/10 is {{y:{m}/10}}. {{g:✓}}', tline(m, c=RE))], 'Start at <b>0</b>. Count the jumps, not the marks.', f'“{m} jumps from 0. The arrow is at {m} tenths.”')
    def chRt(s, m): B = dict(s='cols', n=10); return chart('Is it right?', f'Omar says, “{10 - m}/10 of the bar is shaded.”', [('Shaded parts', f'{{b:{m}}} parts are shaded.', svg(122, pap(B, cy=61, w=200, h=50, cols=[B5] * m + ['#fff'] * (10 - m), lab=nums(m) + [''] * (10 - m), fz=14))), ('Compare', f'It is {{b:{m}/10}}, not {{r:{10 - m}/10}}.', svg(122, fr(60, 60, m, 10, 32, BL) + tx(110, 70, 'not', 18) + fr(162, 60, 10 - m, 10, 32, RE))), ('Is Omar right?', f'{{r:No.}} Omar counted the {{r:white}} parts.', svg(122, pap(B, cy=61, w=200, h=50, cols=[B5] * m + ['#fff'] * (10 - m), lab=[''] * m + nums(10 - m), fz=14)))], 'The top number is the <b>shaded</b> parts.', f'“No. {m} tenths is shaded.”')
def tenths(slug, info):
    s = Tn(slug); B, F_ = s.BAR, s.FRM; z = shaded
    return lesson(slug, [('Name the tenths', s.chName(3), [s.name(z(B, 2), 1), s.name(z(F_, 6))], [s.name(z(B, 7)), s.name(z(F_, 9)), s.draw(B, 4), s.draw(F_, 8)]), ('Tenths on a number line', s.chLine(4), [s.line(3, 1), s.line(6)], [s.line(1), s.line(8), s.line(5, draw=True), s.line(9, draw=True)]),
        ('Is it right?', s.chRt(3), [s.right(B, 4, False, 1), s.right(F_, 5, True)], [s.right(B, 8, True), s.right(F_, 1, False), s.fixt(B, 4, 6), s.fixt(F_, 7, 3)])], [s.name(z(F_, 3)), s.line(7, draw=True)], info)

# ------------------------------------------------------------------ hundredths
def sq100(n=0, H=140, c=GY, c2=None, x0=None, z=130, cols=None):
    """a hundred square; n shaded: whole columns, then squares from the top; c2 = the color of the extra squares"""
    u = z / 10; x0 = 110 - z / 2 if x0 is None else x0; y0 = (H - z) / 2; t, r = divmod(n, 10); o = f'<rect x="{x0}" y="{y0}" width="{z}" height="{z}" fill="#fff"/>'
    if t: o += f'<rect x="{x0}" y="{y0}" width="{t * u:.1f}" height="{z}" fill="{c}"/>'
    if r: o += f'<rect x="{x0 + t * u:.1f}" y="{y0}" width="{u:.1f}" height="{r * u:.1f}" fill="{c2 or c}"/>'
    return svg(H, o + f'<path d="{"".join(f"M{x0 + i * u:.1f} {y0}v{z}M{x0} {y0 + i * u:.1f}h{z}" for i in range(1, 10))}" stroke="#555" stroke-width="1"/><path d="{"".join(f"M{x0 + i * u:.1f} {y0}v{z}" for i in range(1, 10))}" stroke="#222" stroke-width="1.6"/><rect x="{x0}" y="{y0}" width="{z}" height="{z}" fill="none" stroke="#222" stroke-width="2.6"/>')
class H_:
    def __init__(s, slug): s.r = random.Random(slug); s.who = [w for w in WHO if w != 'Omar']; s.r.shuffle(s.who)
    def w(s): return s.who.pop()
    def col(s, n): return f'{pl(n // 10, "column")} of 10' if not n % 10 else f'{pl(n % 10, "small square")}' if n < 10 else f'{pl(n // 10, "column")} of 10 and {pl(n % 10, "more square")}'
    def T(s, n, split=False):
        t, r = divmod(n, 10); F_ = f'{n}/100'; A = f'{t}/10 + {r}/100' if split else F_; R_ = [['Full columns', f'{t}', f'{t * 10}@1'], ['Extra squares', f'{r}', f'{r}@2'], ['In all', '', f'{n}@3']]
        if split:
            I = [[f'{pl(t, "full column")}', 0, f'1 column is 1/10. {t} of them make {t}/10'], [f'{pl(r, "extra square")}', 1, f'1 small square is 1/100. {r} of them make {r}/100']]
            return [dict(k='sorter', items=[x[0] for x in I], groups=['tenths', 'hundredths'], work=dict(do='boxes', items=[[f'word {x[0]}', x[1], x[2]] for x in I], boxes=['tenths', 'hundredths'], ask=f'Which part of [{F_}] is tenths? Which part is hundredths?', fin=f'{F_} is [{A}].', why='1 column is 1 tenth. 1 small square is 1 hundredth.', echo=f'{F_} is <b>{A}</b>.', eq=[F_ + ' =', A], hot=0, ans=A)), tab(['Look at', 'How many', 'Fraction'], [['Full columns', f'{t}@1', f'{t}/10@1'], ['Extra squares', f'{r}@2', f'{r}/100@2'], ['In all', '', f'{F_}@0']], [f'{{{F_}}} is {n} of 100 small squares.', f'There are |{t}| full columns. 1 column is 1/10. This is |{t}/10|.', f'There {"is" if r == 1 else "are"} ~{r}~ more: ~{r}/100~.', f'{F_} = [{A}]. // 1/10 is the same as 10/100. // *{t}* tenths and *{r}* hundredths.'], [F_ + ' =', A], A, hl=[2, 0, 1, 2])]
        return [dict(k='decimalgrid', shaded=n), tab(['Look at', 'How many', 'Small squares'], R_, ['The big square has {100} small squares.', f'Full columns: {t}. 10 in each one: |{t * 10}|.', f'Extra squares: ~{r}~.', f'{n} of 100 is [{F_}]. // The bottom number is 100: all the small squares. // *{fw(n, 100)}*.'], ['Shaded:', F_], F_, hl=[-1, 0, 1, 2])]
    def cv(s, n): return ([f'Take a hundred square.', f'Cover {s.col(n)}.', f'Say: {fw(n, 100)}.'], ['Draw a big square. Think of 10 columns of 10.', f'Color {s.col(n)}.', 'Write how many out of 100.'])
    def name(s, n, done=0):
        F_ = f'{n}/100'; t, r = divmod(n, 10); k = sq100(n, c=B5, c2=O5); return mk('What fraction of the big square is shaded?', [f'Full columns: [[{t * 10}]] squares', f'Extra squares: [[{r}]]', f'Write the fraction: [[{F_}]]'], F_, F_, s.T(n), ('The big square has 100 small squares. / I count the shaded ones.', f'[{fw(n, 100)}] {"is" if n == 1 else "are"} shaded.'), s.cv(n), sq100(n), k, (sq100(n), k), done)
    def draw(s, n, tail=''):
        F_ = f'{n}/100'; k = sq100(n, c=B5, c2=O5); return mk(f'Color {F_} of the big square.', ['Small squares in all: [[100]]', f'Color [[{n}]] small squares'], f'Color {s.col(n)}. This is {F_} of the big square.', F_, s.T(n), ('The big square has 100 small squares.', f'I color {n}. / This is [{fw(n, 100)}].'), s.cv(n), sq100(), k, (sq100(), k))
    def split(s, n, done=0, draw=False):
        t, r = divmod(n, 10); F_ = f'{n}/100'; A = f'{t}/10 + {r}/100'; a = sq100(0 if draw else n); k = sq100(n, c=B5, c2=O5)
        return mk((f'Color {F_} of the big square. ' if draw else f'{F_} of the big square is shaded. ') + f'Write {F_} as tenths and hundredths.', [f'Full columns: [[{t}/10]]', f'Extra squares: [[{r}/100]]', f'Write the sum: [[w|{A}]]'], f'{F_} = {A}', A, s.T(n, True), ('1 column is 1 tenth. 1 small square is 1 hundredth. / I count both.', f'{F_} is [{A}].'), s.cv(n), a, k, (a, k), done, sm=[f'{F_} =', A, ''])
    def right(s, n, ok, done=0):
        """the mistake: 1 column counted as 1 small square"""
        who = s.w(); w = n if ok else n // 10 + n % 10; p = s.name(n, done); p['prompt'] = f'{who} says, “{w}/100 of the big square is shaded.” Is {who} right?'; p['sum'] = ['What fraction of the big square is shaded?', f'{n}/100', '']; p['how'] = [f'Small squares: [[{n}]]', f'Compare: {w}/100 and [[{n}/100]]', f'Is {who} right? [[{yn(ok)}]]']; p['ans'] = f'{yn(ok)}. {n}/100 of the big square is shaded.' + ('' if ok else ' 1 column is 10 squares.'); p['say'] = (p['say'][0], f'[{fw(n, 100)}] are shaded. / {who} is [{"right" if ok else "not right"}].'); return p
    def fix(s, w, n):
        who = s.w(); p = s.draw(n); sub = lambda v: re.sub(r'^<svg[^>]*>|</svg>$', '', v); f = lambda **k: svg(122, sub(sq100(w, H=100, x0=6, z=92)) + tx(52, 114, 'not right', 14) + sub(sq100(x0=122, z=92, H=100, **k)) + tx(168, 114, 'right', 14)); p['prompt'] = f'{who} wants to show {n}/100. The first square is not right. Color {n}/100 on the second one.'; p['art'] = f(); p['key'] = f(n=n, c=B5, c2=O5); p['fig'] = [p['art'], p['key']]; p['ans'] = f'Color {s.col(n)}. This is {n}/100 of the square.'; return p
    def chName(s, n): t, r = divmod(n, 10); return chart('Name the hundredths', 'What fraction of the big square is shaded?', [('Full columns', f'1 column is 10 small squares. {t} columns are {{b:{t * 10}}}.', sq100(t * 10, H=122, z=114, c=B5)), ('Extra squares', f'There are {{o:{r}}} more. {t * 10} + {r} = {n}.', sq100(n, H=122, z=114, c=B5, c2=O5)), ('Write the fraction', f'{n} of {{b:100}} small squares is {{y:{n}/100}}. {{g:✓}}', svg(122, hl(66, 18, 88, 88) + fr(110, 62, n, 100, 34)))], 'The bottom number is <b>100</b>, not 10. Count the small squares.', f'“{n} hundredths of the square is shaded.”')
    def chSplit(s, n): t, r = divmod(n, 10); return chart('Tenths and hundredths', f'Write {n}/100 as tenths and hundredths.', [('Full columns', f'1 column is {{b:1/10}}. There are {{b:{t}}}: {{b:{t}/10}}.', sq100(t * 10, H=122, z=114, c=B5)), ('Extra squares', f'1 small square is {{o:1/100}}. There are {{o:{r}}}: {{o:{r}/100}}.', sq100(n, H=122, z=114, c=B5, c2=O5)), ('Write the sum', f'{{b:{t} tenths}} and {{o:{r} hundredths}}. {{g:✓}}', svg(122, eq(61, [(0, n, 100), '=', (0, t, 10, BL), '+', (0, r, 100, OR)], 25)))], '1 column is a <b>tenth</b>. 1 small square is a <b>hundredth</b>.', f'“{n} hundredths is {t} tenths and {r} hundredths.”')
    def chRt(s, n): t = n // 10; return chart('Is it right?', f'Omar says, “{t}/100 of the square is shaded.”', [('Small squares', f'{t} columns of 10 are {{b:{n}}} small squares.', sq100(n, H=122, z=114, c=B5)), ('Compare', f'It is {{b:{n}/100}}, not {{r:{t}/100}}.', svg(122, fr(56, 60, n, 100, 28, BL) + tx(110, 70, 'not', 18) + fr(164, 60, t, 100, 28, RE))), ('Is Omar right?', f'{{r:No.}} Omar counted {{r:columns}}, not small squares.', sq100(t, H=122, z=114, c=O5))], f'1 column is <b>10</b> hundredths, not 1.', f'“No. {t} columns are {n} hundredths.”')
def hundredths(slug, info):
    s = H_(slug); return lesson(slug, [('Name the hundredths', s.chName(24), [s.name(30, 1), s.name(12)], [s.name(56), s.name(7), s.draw(45), s.draw(80)]), ('Tenths and hundredths', s.chSplit(36), [s.split(23, 1), s.split(51)], [s.split(68), s.split(92), s.split(14, draw=True), s.split(79, draw=True)]),
        ('Is it right?', s.chRt(40), [s.right(50, False, 1), s.right(9, True)], [s.right(34, False), s.right(71, True), s.fix(6, 60), s.fix(52, 25)])], [s.name(48), s.split(63, draw=True)], info)

# ------------------------------------------------------------------ a fraction as a sum
CL = [B5, O5, '#9BD0A0', '#FFE45C']
PT = ['<path d="M0 0H9V9H0Z" fill="#fff"/><path d="M-2 11L11 -2" stroke="#222" stroke-width="2"/>', '<path d="M0 0H9V9H0Z" fill="#fff"/><circle cx="4.5" cy="4.5" r="2.2" fill="#222"/>', '<path d="M0 0H9V9H0Z" fill="#BDBDBD"/>', '<path d="M0 0H9V9H0Z" fill="#fff"/><path d="M0 4.5H9M4.5 0V9" stroke="#222" stroke-width="1.3"/>']
def two(n, L, cols=None, lab=False, cut=True, H=126):
    """bars of n parts, 1 bar for each whole; the pieces of L in colors, or (plain) each in its own pattern; lab = the fraction under each piece"""
    N = sum(L); b = max(1, -(-N // n)); h = min(46, (H - (26 if lab else 0) - 8) / b - 8); y0 = (H - b * (h + 8) + 8 - (36 if lab else 0)) / 2; u = 200 / n; o = ''
    if not cols and len(L) > 1:
        ID = f'q{n}{"".join(map(str, L))}'; o += '<defs>' + ''.join(f'<pattern id="{ID}{i}" width="9" height="9" patternUnits="userSpaceOnUse">{p}</pattern>' for i, p in enumerate(PT)) + '</defs>'; cols = [f'url(#{ID}{i})' for i in range(4)]
    c = cols or [GY] * len(L); F_ = [c[i % len(c)] for i, k in enumerate(L) for _ in range(k)]; F_ += ['#fff'] * (b * n - len(F_))
    for j in range(b):
        y = y0 + j * (h + 8); o += (''.join(f'<rect x="{10 + i * u:.2f}" y="{y:.1f}" width="{u:.2f}" height="{h:.1f}" fill="{F_[j * n + i]}" stroke="#222" stroke-width="1.8"/>' for i in range(n)) if cut else f'<rect x="10" y="{y:.1f}" width="200" height="{h:.1f}" fill="#fff" stroke="#222" stroke-width="2"/>')
    if lab:
        p = 0
        for k in L: o += fr(round(10 + (p + k / 2) * u, 1), y0 + h + 24, k, n, 14 if len(L) > 5 else 17); p += k
    return svg(H, o)
def nl(L, n):
    S_ = sum(L); f = lambda i: round(sum(L[:i]) / n, 12); return dict(k='numberline', den=n, marks=[f'{S_}/{n}' if S_ < n else S_ / n], jumps=[[f(i), f(i + 1), f'{k}/{n}'] for i, k in enumerate(L)], **{'from': 0, 'to': -(-S_ // n)})
class D(S):
    def __init__(s, slug): S.__init__(s, slug, 5)
    def sumt(s, L, n): return ' + '.join(f'{k}/{n}' for k in L)
    def cv(s, L, n): return ([f'Take {pl(sum(L), f"piece")} of 1/{n}.', f'Make groups of {ands([str(k) for k in L])}.' if len(L) < 5 else 'Put them in a line.', 'Write a fraction for each group.'], [f'Draw a bar with {n} equal parts.', 'Color each group with its own color.', 'Write a fraction for each color.'])
    def T(s, L, n, unit=False):
        N = sum(L); F_ = f'{N}/{n}'; R_ = s.sumt(L, n); I = [[f'Piece {i + 1}', f'{k}/{n}@{min(i + 1, 3)}'] for i, k in enumerate(L)]
        return [tab(['Piece', 'Fraction'], I + [['In all', F_ + '@0']], [f'The whole has {n} equal parts. {{{F_}}} is colored.', f'Piece 1 is |{L[0]}/{n}|.', f'Piece 2 is ~{L[1]}/{n}~.' if len(L) > 1 else '', (f'Write a plus sign between the pieces: ' if len(L) < 3 else f'Do the same for each piece: ') + f'{F_} = [{R_}]. // {" + ".join(str(k) for k in L)} = {N}. The bottom number stays {n}. // The pieces make *{F_}*.'], [F_ + ' =', R_], R_, hl=[len(I), 0, 1, list(range(2, len(I))) or 1]), nl(L, n)]
    def H(s, L, n):
        N = sum(L); return ([f'Count all the parts: [[{n}]]', f'Name each piece: {ands([f"[[{k}/{n}]]" for k in L])}'] if max(L) > 1 else [f'Look at 1 part: [[1/{n}]]', f'Count the parts: [[{N}]]']) + [f'Write the sum: {N}/{n} = [[w|{s.sumt(L, n)}]]']
    def mk(s, q, L, n, a, done=0, ans=None, big=False):
        N = sum(L); R_ = s.sumt(L, n); k_ = two(n, L, CL * 4, lab=N <= n); return mk(q, s.H(L, n), ans or f'{N}/{n} = {R_}', R_, s.T(L, n), (f'Each part is 1/{n}. / I name each piece.', f'{N}/{n} is [{R_}].'), s.cv(L, n), a, k_, (a, k_), done, big=big, sm=[f'{N}/{n} =', R_, ''])
    def read(s, L, n, done=0): return s.mk(f'Look at the patterns in the bar. Write {sum(L)}/{n} as a sum.', L, n, two(n, L), done)
    def draw(s, a, N, n): return s.mk(f'Color {a}/{n} of the bar blue. Color more parts red to make {N}/{n} in all. Write the sum.', [a, N - a], n, two(n, [0]))
    def unit(s, N, n, done=0, draw=False): return s.mk((f'Cut the bar into {n} equal parts and color {N}/{n} of it. ' if draw else '') + f'Write {N}/{n} as a sum of unit fractions.', [1] * N, n, two(n, [0], cut=False) if draw else two(n, [N]), done)
    def mixed(s, w, k, n, done=0, draw=False):
        L = [n] * w + [k]; N = sum(L); m = f'{w} {k}/{n}'; R_ = s.sumt(L, n); C_ = [B5, B5, B5][:w] + [O5]; a = two(n, [N]) if not draw else two(n, [0] * 1 + [0], H=126) ; e = svg(126, ''.join(f'<rect x="10" y="{y:.1f}" width="200" height="{h:.1f}" fill="#fff" stroke="#222" stroke-width="2"/>' for h in [min(44, 104 / (w + 1) - 8)] for y in [(126 - (w + 1) * (h + 8) + 8) / 2 + i * (h + 8) for i in range(w + 1)]))
        if draw: a = e
        k_ = two(n, L, C_); t = [tab(['Piece', 'Fraction'], [[f'Whole {i + 1}', f'{n}/{n}@1'] for i in range(w)] + [['The rest', f'{k}/{n}@2'], ['In all', f'{m}@0']], [f'{m} is {{{pl(w, "whole")}}} and {k}/{n} more.', f'Each whole is |{n}/{n}|.', f'The rest is ~{k}/{n}~.', f'{m} = [{R_}]. // 1 whole has {n} parts of 1/{n}. // *{pl(w, "whole")}* and {fw(k, n) if n in ONE else str(k) + "/" + str(n)}.'], [m + ' =', R_], R_, hl=[w + 1, list(range(w)), w, w + 1]), dict(k='fractioncircles', den=n, shaded=N)]
        q = (f'Cut the bars into {many(n)} and color {m}. ' if draw else '') + f'Write {m} as a sum. Use {n}/{n} for each whole.'
        return mk(q, [f'See the whole: 1 whole = [[{n}/{n}]]', f'See the rest: [[{k}/{n}]]', f'Write the sum: {m} = [[w|{R_}]]'], f'{m} = {R_}', R_, t, (f'Each whole is {n}/{n}. / There {"is" if w == 1 else "are"} {pl(w, "whole")} and {k}/{n} more.', f'{m} is [{R_}].'), (['Take fraction strips.', f'Lay {pl(w, "whole")} and {k} pieces of 1/{n}.', f'Change each whole for {n} pieces.'], [f'Draw {pl(w + 1, "bar")}. Cut each one into {n} parts.', f'Color {m}.', 'Write a fraction for each bar.']), a, k_, (a, k_), done, big=False)
def decompose(slug, info):
    s = D(slug); b = lambda n, L, **k: two(n, L, k.pop('c', CL * 4), H=120, **k); ONE.update({7: 'seventh', 9: 'ninth'})
    C1 = chart('Break it into pieces', 'Write 5/6 as a sum.', [('Count all the parts', 'The bar has {b:6} equal parts. {y:5} have color.', b(6, [5], c=['#FFE45C'])), ('Name each piece', '{b:2 parts} are blue: 2/6. {o:3 parts} are orange: 3/6.', b(6, [2, 3], lab=True)), ('Write the sum', 'Put + between them. {g:✓}', svg(120, eq(62, [(0, 5, 6), '=', (0, 2, 6, BL), '+', (0, 3, 6, OR)], 27)))], 'Do not add the bottom numbers. The parts are still <b>sixths</b>.', '“5 sixths is 2 sixths and 3 sixths.”')
    C2 = chart('Unit fractions', 'Write 3/4 as a sum of unit fractions.', [('Look at 1 part', 'A unit fraction has {b:1} on top. Each part is {b:1/4}.', b(4, [1])), ('Count the parts', '3/4 is {o:3 parts}. Write 1/4 {o:3 times}.', b(4, [1, 1, 1], lab=True)), ('Write the sum', '{o:3} unit fractions make 3/4. {g:✓}', svg(120, eq(38, [(0, 3, 4), '='], 24) + eq(90, [(0, 1, 4, BL), '+', (0, 1, 4, OR), '+', (0, 1, 4, GR)], 24)))], 'Count the unit fractions: 3 on top means <b>3</b> of them.', '“3 fourths is 3 parts of 1 fourth.”')
    C3 = chart('Wholes and parts', 'Write 1 2/5 as a sum.', [('See the whole', '1 whole is 5 parts of 1/5: {b:5/5}.', b(5, [5, 0])), ('See the rest', 'There are {o:2/5} more.', b(5, [5, 2])), ('Write the sum', 'Each whole is {b:5/5}. Then add the rest. {g:✓}', svg(120, eq(62, [(1, 2, 5), '=', (0, 5, 5, BL), '+', (0, 2, 5, OR)], 26)))], '1 whole is 5/5, <b>not</b> 1/5.', '“1 and 2 fifths is 5 fifths and 2 fifths.”')
    return lesson(slug, [('Break it into pieces', C1, [s.read([3, 1], 5, 1), s.read([2, 4], 7)], [s.read([4, 3], 8), s.read([1, 5, 2], 9), s.draw(3, 7, 10), s.draw(2, 6, 8)]), ('Unit fractions', C2, [s.unit(2, 3, 1), s.unit(3, 5)], [s.unit(4, 6), s.unit(5, 8), s.unit(4, 5, draw=True), s.unit(3, 8, draw=True)]),
        ('Wholes and parts', C3, [s.mixed(1, 1, 3, 1), s.mixed(1, 3, 4)], [s.mixed(2, 1, 4), s.mixed(2, 4, 5), s.mixed(1, 5, 6, draw=True), s.mixed(2, 2, 3, draw=True)])], [s.read([4, 2], 10), s.mixed(1, 3, 5, draw=True)], info)

def lessons():
    I = index(); F_ = {'k-equal-parts': equal, 'g1-equal-and-unequal-parts': equal, 'g2-understand-the-whole': whole, 'g3-understand-the-whole': whole, 'g3-tenths-as-fractions': tenths, 'g3-hundredths-as-fractions': hundredths, 'g4-decompose-a-fraction-into-a-sum-of-fractions-equations-and-drawings': decompose}
    return {k: f(k, I[k]) for k, f in F_.items()}

# ------------------------------------------------------------------ the skill pages (skill.py): new problems for each type
def skill_more():
    O = {}
    for slug, X, M in (('k-equal-parts', ([3, 3], [5, 3], [4, 4], [2, 4], [2, 2, 2]), ((10, 2), (6, 2), (6, 3), (9, 3))), ('g1-equal-and-unequal-parts', ([4, 4], [5, 3, 4], [6, 6], [3, 3, 3], [2, 5, 2, 3]), ((10, 2), (9, 3), (8, 4), (15, 3)))):
        g = G(slug + ' skill', 2, 1, [6, 8]); O[slug] = [[], [g.shows(C, 0, False, True) for C in X] + [g.make(*m) for m in M], []]
    s = Tn('g3-tenths-as-fractions skill'); B, F_ = s.BAR, s.FRM; z = shaded
    O['g3-tenths-as-fractions'] = [[s.name(z(B, 3)), s.name(z(F_, 4)), s.name(z(B, 9)), s.name(z(F_, 7)), s.name(z(B, 5)), s.draw(B, 6), s.draw(F_, 1)], [s.line(2), s.line(5), s.line(9), s.line(4), s.line(3, draw=True), s.line(8, draw=True), s.line(1, draw=True)], [s.right(B, 3, True), s.right(F_, 7, False), s.right(B, 6, False), s.right(F_, 2, True), s.fixt(B, 7, 8), s.fixt(F_, 4, 9)]]
    s = H_('g3-hundredths-as-fractions skill')
    O['g3-hundredths-as-fractions'] = [[s.name(25), s.name(60), s.name(9), s.name(83), s.name(41), s.draw(32), s.draw(70)], [s.split(37), s.split(85), s.split(16), s.split(74), s.split(49), s.split(28, draw=True)], [s.right(20, False), s.right(65, True), s.right(43, False), s.right(90, True), s.fix(8, 80), s.fix(13, 31)]]
    s = D('g4-decompose skill')
    O['g4-decompose-a-fraction-into-a-sum-of-fractions-equations-and-drawings'] = [[s.read([2, 3], 6), s.read([5, 2], 8), s.read([3, 3], 10), s.read([1, 2, 3], 7), s.draw(2, 5, 6), s.draw(4, 7, 9)], [s.unit(3, 4), s.unit(5, 6), s.unit(2, 5), s.unit(4, 9), s.unit(6, 7)], [s.mixed(1, 2, 5), s.mixed(2, 3, 4), s.mixed(1, 7, 8), s.mixed(2, 1, 3), s.mixed(1, 4, 6), s.mixed(2, 1, 5, draw=True)]]
    return O
