"""Mastery Practice: equal parts and halves, thirds, fourths of a shape, Kindergarten to Grade 3. On each back page 2 plain shapes are
read and 2 are cut, colored or drawn by the student. LIST = what a lesson is about: k of n equal parts."""
from qe_kit import *

FIX = lambda z, k=1: [B5 if i < k else '#fff' for i in range(count(z))]

class S:
    """one lesson: k of n parts; K = Kindergarten (words, no fractions); u = its word for not equal"""
    def __init__(s, slug, n, k=1):
        s.slug, s.n, s.k = slug, n, k; s.K = slug[0] == 'k'; s.r = random.Random(slug); s.used = {}; s.who = [w for w in WHO if w != 'Omar']; s.r.shuffle(s.who)
        s.f = ('half' if n == 2 and s.K else fw(k, n)); s.F = s.f if s.K else f'{k}/{n}'
        s.a = 'half' if n == 2 else 'a ' + ONE[n] if k == 1 else f'{fw(k, n)}'
    def pick(s, L, kind=''):
        """a shape that this kind of question has not had"""
        U = s.used.setdefault(kind, set()); M = [z for z in L if key(z) not in U]
        if not M: U.clear(); M = L
        z = s.r.choice(M[:3]); U.add(key(z)); return dict(z)
    def pickn(s, L, kind):
        """an empty shape with a name (square, circle, ...) that this kind of question has not had"""
        U = s.used.setdefault(kind + ' name', set()); M = [z for z in L if s.nm(z) not in U] or L; z = s.pick(M, kind); U.add(s.nm(z)); return z
    def like(s, n=None, kind='', k=0): return shaded(s.pick(LIKE[n or s.n], kind), k)
    def bad(s, n=None, kind='', k=0):
        z = s.pick(BAD[n or s.n], kind + 'x'); W = z.get('ws') or z.get('hs') or [1]
        return shaded(z, k)
    def w(s): return s.who.pop()
    def nm(s, z): return 'circle' if z['s'] == 'circle' else 'triangle' if z['s'][:3] == 'tri' else 'square' if z.get('sq') or z['s'] == 'x' else 'rectangle'
    def cv(s, n=None, k=0):
        n = n or s.n; c = f' Color {k}.' if k else ''
        return ([f'Take a paper shape.', f'Fold it in {n} equal parts.' + c, 'Lay one part on the others. Do they match?'], ['Draw the shape.', f'Draw lines to make {n} equal parts.' + c, 'Check: are the parts the same size?'])
    # ---- the picture for the Steps: the parts in color, the answer under it
    def after(s, z, t, col=None, num=True):
        n = count(z); return svg(158, pap(z, cy=64, h=108, cols=col or [LB] * n, lab=[str(i + 1) for i in range(n)] if num else None, fz=min(22, 120 / n)) + hl(20, 126, 180, 28, YE) + tx(110, 147, t, min(18, 172 / len(t) / .53)))
    def numb(s, z, k=None):
        """the ticked step: the parts are counted"""
        n = count(z); return box1(z, lab=[str(i + 1) for i in range(k or n)] + [''] * (n - (k or n)), fz=min(24, 130 / n))
    def two(s, z):
        """not equal: the biggest part orange, the smallest green"""
        A = [size(p) for p in polys(z, 0, 0, 100, 100)]; b, m = A.index(max(A)), A.index(min(A)); return [O5 if i == b else '#9BD0A0' if i == m else '#fff' for i in range(len(A))]
    # ---- 1. are the parts equal?
    def equal(s, z, done=0, q='', cutq=False):
        n, ok = count(z), even(z); eq = 'equal' if ok else 'not equal'; y = ok and (not cutq or n == s.n)
        why = f'There are {n} equal parts.' if ok else f'The {n} parts are not equal.'
        if cutq: Q = f'Is the {s.nm(z)} cut in half?' if s.n == 2 else f'Is the {s.nm(z)} cut into {many(s.n)}?'; 
        else: Q = f'Are the parts of the {s.nm(z)} equal?'
        sh = yn(y); H = [f'Count the parts: [[{n}]]', f'Same size? [[{yn(ok)}]]', f'Write yes or no: [[{sh}]]']; lb = ('Cut in half?' if s.n == 2 else f'Cut into {many(s.n)}?') if cutq else 'Equal parts?'
        t = [fold([z], words=f'*{sh}*. {why}', v=sh, lb='Equal parts?' if not cutq else lb), tab(['Look at', 'Answer'], [['How many parts?', f'{n}@1'], ['The same size?', f'{"yes" if ok else "no"}@2'], [lb, f'{sh}@3']], ['Look at the {whole shape}. Then look at its parts.', f'Count the parts: |{n}|.', f'Are they the same size? ~{yn(ok)}~.', f'{why} The answer is [{sh}]. // Equal parts are all the same size. // {why.replace("not equal", "*not equal*").replace(str(n) + " equal", "*" + str(n) + "* equal")}'], [lb, sh], sh)]
        return mk(Q + ' Write yes or no.', H, f'{sh}. {why}', sh, t, ('I count the parts. / Then I look at the size.', f'[{sh}]. / {why}'), s.cv(n), box1(z), box1(z, cols=[LB] * n if ok else s.two(z)), (box1(z), s.after(z, eq, None if ok else s.two(z))), done) | dict(w=(None, s.numb(z)))
    def cut(s, z, done=0, col=0):
        """draw the lines (and color)"""
        n = count(z); z = {a: b for a, b in z.items() if a != 'sh'}; ln = 1 if n == 2 else 2; sh = f'{n} equal parts' if not col else s.a if s.K else s.F
        Q = f'Draw {"1 line" if n == 2 else "lines"}. Cut the {s.nm(z)} into {n} equal parts.' + (f' Color {s.F if not s.K else s.a}{"" if s.K else " of it"}.' if col else '')
        H = [f'How many parts? [[{n}]]', 'Draw. The same size? [[Yes]]'] + ([f'Color [[{col}]] of the {n} parts: {sh}'] if col else [])
        A = (f'Color {col} of the {n} equal parts.' if col else f'{n} equal parts.') + (' Other ways are right too.' if z['s'] != 'tri4' else ''); c = FIX(z, col) if col else [LB] * n
        if col: A = f'Color {col} of the {n} equal parts.' + (' Other ways are right too.' if z['s'] != 'tri4' else '')
        g = (f'Now {col} of {n} equal parts is colored: [{s.a if s.K else sh}].' if col else f'There are [{sh}].')
        t = [fold([dict(z, sh=list(range(col)))], words=(f'{col} of {n} equal parts: *{s.a if s.K else sh}*.' if col else f'The parts match: *{sh}*.'), v=(s.a if s.K else sh), lb='We make:', say1=f'Cut the shape into {n} parts. Are they equal?'),
             tab(['Step', 'What I do'], [['1. How many parts?', f'{n}@1'], ['2. The same size?', 'yes@2']] + ([['3. Color', f'{pl(col, "part")}@3']] if col else [['3. We have', f'{sh}@3']]), [f'We start with {{1 whole shape}}.', f'We want |{n} parts|.', 'Every part must be ~the same size~.', g + f' // Fold on the line. The parts match. // *{n}* equal parts.'], ['We make:', s.a if s.K else sh], n)]
        return mk(Q, H, A, sh, t, (f'I make {n} parts. / They are the same size.', (f'I color [{col}] of the {n} parts.' if col else f'I made [{n}] equal parts.')), s.cv(n, col), box1(z, lines=False), box1(z, cols=c), (box1(z, lines=False), s.after(z, sh, c)), done)
    # ---- 2. is it a half?
    def isit(s, z, done=0, say=''):
        """z has shaded parts: does it show k of n?"""
        n, m, ok = count(z), len(z['sh']), even(z); y = ok and m * s.n == s.k * n; sh = yn(y); a = s.F if not s.K else s.a
        why = (f'{m} of {n} equal parts {"is" if m == 1 else "are"} shaded.') if ok else f'The {n} parts are not equal.'
        H = [f'Equal parts? [[{yn(ok)}]]', f'Shaded parts: [[{m}]] of [[{n}]]', f'Write yes or no: [[{sh}]]']
        if say: Q = f'{say} says, “{cap(a)} of the {s.nm(z)} is shaded.” Is {say} right?' if s.k == 1 or not s.K else ''; H = [f'Equal parts? [[{yn(ok)}]]', H[1], f'Is {say} right? [[{sh}]]']
        else: Q = f'Is {a} of the {s.nm(z)} shaded? Write yes or no.'
        A = f'{sh}. {why}'
        t = [fold([z], words=f'*{sh}*. {why}', v=sh, lb=f'Is it {s.a}?' if s.K else f'Is it {s.f}?', say1=f'Look at the parts. Are they equal?'),
             tab(['Look at', 'Answer'], [['Equal parts?', f'{yn(ok).lower()}@1'], ['Parts in all', f'{n}@2'], ['Shaded parts', f'{m}@2'], [f'Is it {s.a if s.K else s.f}?', f'{sh}@3']], [f'{cap(s.a if s.K else s.f)} means {{{s.k} of {s.n} equal parts}}.', f'Are the parts equal? |{yn(ok)}|.', f'There are ~{n}~ parts. ~{m}~ {"is" if m == 1 else "are"} shaded.', f'{why} The answer is [{sh}]. // The parts must be equal. Then count. // *{s.k}* of *{s.n}* equal parts.'], [f'Is it {s.a if s.K else s.f}?', sh], sh, hl=[-1, 0, [1, 2], 3])]
        return mk(Q, H, A, sh, t, ('I look for equal parts. / Then I count.', f'[{sh}]. / {why}'), s.cv(s.n, s.k), box1(z), box1(z, c=B5) if y else box1(z, cols=s.two(z)) if not ok else box1(z, c=O5), (box1(z), s.after(z, 'equal parts' if ok else 'not equal', None if ok else s.two(z)) if not ok else s.after(z, f'{m} of {n} equal parts', [B5 if i < m else '#fff' for i in range(n)])), done)
    def color(s, z, k=None, n=None, done=0):
        """a cut shape, to color"""
        N = count(z); n, k = n or s.n, k or s.k; m = k * N // n; z = dict(z, sh=[]); f = fw(k, n) if not s.K else s.a; F_ = f'{k}/{n}' if not s.K else s.a; c = FIX(z, m); sh = (F_ if not s.K else 'half' if n == 2 else 'fourth')
        t = [fold([dict(z, sh=list(range(m)))], words=f'{m} of {N} equal parts: *{F_}*.', v=F_, lb='We color:', say1='Look at the parts. Are they equal?'),
             tab(['Look at', 'Answer'], [['Equal parts', f'{N}@1'], ['Color', f'{m}@2'], ['We have', f'{F_}@3']], ['Look at the {parts}. They are the same size.', f'Count all the equal parts: |{N}|.', f'Color ~{pl(m, "part")}~.', f'{m} of {N} equal parts {"is" if m == 1 else "are"} [{F_}]. // It can be any part{"" if m == 1 else "s"}. // *{m}* of *{N}* equal parts.'], ['We color:', F_], F_)]
        return mk(f'Color {F_} of the {s.nm(z)}.', [f'Count the equal parts: [[{N}]]', f'Color [[{m}]] {"part" if m == 1 else "parts"}'], f'Color any {m} of the {N} equal parts. This is {F_} of the {s.nm(z)}.', sh, t, (f'There are {N} equal parts.', f'I color [{m}]. / This is [{s.a if s.K else f}].'), s.cv(N, m), box1(z), box1(z, cols=c), (box1(z), s.after(z, f'{m} of {N} equal parts', c)), done)
    # ---- 3. how much is shaded?
    def name(s, z, done=0):
        n, m = count(z), len(z['sh']); F_ = f'{m}/{n}'
        t = [fold([z], 'name'), tab(['Look at', 'Answer'], [['Shaded parts (top)', f'{m}@2'], ['Equal parts (bottom)', f'{n}@1'], ['Fraction', f'{F_}@3']], ['Look at the {parts}. They are the same size.', f'Count all the equal parts: |{n}|. This is the bottom number.', f'Count the shaded parts: ~{m}~. This is the top number.', f'{m} of {n} equal parts {"is" if m == 1 else "are"} [{F_}]. // The bottom number tells all the equal parts. // *{fw(m, n)}*.'], ['Shaded:', F_], F_, hl=[-1, 1, 0, 2])]
        return mk(f'How much of the {s.nm(z)} is shaded? Write the fraction.', [f'Equal parts: [[{n}]]', f'Shaded parts: [[{m}]]', f'Write the fraction: [[{F_}]]'], F_, F_, t, (f'There are {n} equal parts. / {m} {"is" if m == 1 else "are"} shaded.', f'[{fw(m, n)}] {"is" if m == 1 else "are"} shaded.'), s.cv(n, m), box1(z), box1(z, c=B5), (box1(z), s.after(z, f'{m} of {n} equal parts', [B5 if i < m else '#fff' for i in range(n)])), done) | dict(w=(None, s.numb(z)))
    # ---- 4. which shape?
    def which(s, Z, done=0, eq=False, kd=None):
        """A, B, C: the ones that show k of n, or (eq) the ones with equal parts"""
        good = [i for i, z in enumerate(Z) if even(z) and (eq or len(z['sh']) * s.n == s.k * count(z))]; L = ['ABC'[i] for i in good]; A = ands(L); a = 'equal parts' if eq else s.a if s.K else s.F; many_ = len(L) > 1
        I = [dict(z, l='ABC'[i]) for i, z in enumerate(Z)]
        why = {i: ('not equal' if not even(z) else 'equal' if eq else f'{len(z["sh"])} of {count(z)} parts') for i, z in enumerate(Z)}
        Q = (f'Which shapes {"have" if eq else "show"} {a}? Write the letters.' if many_ else f'Which shape {"has" if eq else "shows"} {a}? Write the letter.')
        no = [i for i in range(3) if not even(Z[i])]; H = [f'Cross out: [[{ands(["ABC"[i] for i in no])}]]', 'Count the parts: ' + ', '.join(f'{"ABC"[i]} [[{why[i].replace(" parts", "") if not eq else count(Z[i])}]]' for i in range(3) if i not in no), f'Write the letter{"s" if many_ else ""}: [[{A}]]']
        v = f'{"have" if many_ else "has"} equal parts' if eq else f'{"show" if many_ else "shows"} {s.a if s.K else s.f}'
        t = [fold(I, 'equal') if eq and len({count(Z[i]) for i in good}) == 1 else fold(I, 'which', want=[s.k, s.n]) if not eq else fold(I, 'equal', lb='Equal parts:', v=A),
             tab(['Shape', 'What I see'] + ([] if eq else []), [['ABC'[i], f'{why[i]}@{i + 1}'] for i in range(3)], [('We look for {equal parts}: all the same size.' if eq else f'We look for {{{s.k} of {s.n} equal parts}}.')] + [f'Look at {"ABC"[i]}: ' + ('|', '~', '|')[i] + why[i] + ('|', '~', '|')[i] + '.' for i in range(2)] + [f'C: {why[2]}. So [{A}] {v}. // The parts must be the same size. // *{A}* {v}.'], [('Equal parts:' if eq else cap(s.a if s.K else s.f) + ':'), A], A)]
        return mk(Q, H, f'{A}. ' + ('The parts are the same size.' if eq else 'The other shapes do not.' if len(L) == 1 else 'The other shape does not.'), A, t, ('I look at each shape. / Are the parts equal?', f'[{A}] {v}.'), s.cv(s.n, 0 if eq else s.k), three(Z), three(Z, hit=good, c=B5), (three(Z), three(Z, hit=good, c=B5)), done, big=False) | dict(w=(None, xx(three(Z), no)))
    def trio(s, two=False, eq=False, kind='t'):
        n, k = s.n, s.k; oth = [m for m in ((2, 3, 4) if k == 1 else (3, 4)) if m != n]; sq = lambda L: [z for z in L if z.get('sq') or z['s'] in ('circle', 'x', 'tri4', 'triU')]
        g = lambda: shaded(s.pick(sq(LIKE[n]), kind), 0 if eq else k); b = lambda m=n: shaded(s.pick(sq(BAD[m]), kind + 'b'), 0 if eq else min(k, m - 1)); o = lambda: shaded(s.pick(sq(LIKE[s.r.choice(oth)]), kind + 'o'), 0 if eq else 1 if k == 1 else 2)
        if eq: Z = [g(), g() if two else b(), b()]
        else: Z = [g(), g() if two else o(), b()]
        while True:
            s.r.shuffle(Z)
            if two or Z[0] is not None: return Z
    # ---- 5. the mistake, drawn the right way
    def fix(s, z, y, done=0):
        """z is wrong; y = the empty shape for the right drawing"""
        n, k = s.n, s.k; a = s.a if s.K else s.F; wrong = f'The {count(z)} parts are not equal.' if not even(z) else f'{len(z["sh"])} of {count(z)} parts is not {s.f if not s.K else s.a}.'
        y = {q: b for q, b in y.items() if q != 'sh'}; w = 96
        L = lambda right, c=GY: svg(118, pap(z, 54, 48, w, 80, c=c, sw=2.2) + tx(54, 110, 'not right', 14) + right)
        c = FIX(y, k); q0 = L(pap(y, 166, 48, w, 80, lines=False, sw=2.2) + tx(166, 110, 'right', 14)); q1 = L(pap(y, 166, 48, w, 80, cols=c, sw=2.2) + tx(166, 110, f'{k} of {n}', 15, GR), O5)
        t = [fold([shaded(y, k)], words=f'{k} of {n} equal parts: *{a}*.', v=a, lb='The right way:', say1=f'Make {n} parts. Are they equal?'),
             tab(['Look at', 'Answer'], [['Make', f'{n} equal parts@1'], ['Color', f'{pl(k, "part")}@2'], ['Now it is', f'{a}@3']], [f'The drawing is {{not right}}. {wrong}', f'Make |{n} equal parts|.', f'Color ~{k}~.', f'Now {k} of {n} equal parts is colored: [{a}]. // All the parts must be the same size. // *{a}*.' if k == 1 else f'Now {k} of {n} equal parts are colored: [{a}]. // All the parts must be the same size. // *{a}*.'], ['The right way:', a], a)]
        return mk(f'This is not {a}. Draw it the right way on the {s.nm(y)}.' if s.K else f'This does not show {a} of the {s.nm(z)}. Draw it the right way on the {s.nm(y)}.', [f'Make [[{n}]] equal parts', f'Color [[{k}]] {"part" if k == 1 else "parts"}'], f'Make {n} equal parts. Color {k} to show {a}. Other ways are right too.' if s.K else f'{a} is {k} of {n} equal parts. Other ways are right too.', a, t, ('The parts must be equal.', f'I make [{n}] equal parts. / I color [{k}].'), s.cv(n, k), q0, box1(y, cols=c), (q0, q1), done, big=False)

    # ---- the charts
    def ch(s, h, b): return svg(h, b)
    def chEqual(s, z, bad, cutq=False):
        n = count(z); C = [LB, LO, HH, TT] ; big = dict(cy=60, w=150, h=100)
        return chart('Equal parts' if not cutq else ('Cut in half' if n == 2 else f'Cut into {many(n)}'), 'Are the parts equal?' if not cutq else ('Is it cut in half?' if n == 2 else f'Is it cut into {many(n)}?'), [
            ('Count the parts', f'Touch each part: {{b:{", ".join(str(i + 1) for i in range(n))}}}.', svg(120, pap(z, **big, lab=[str(i + 1) for i in range(n)], cols=[LB] * n, fz=26))),
            ('Same size?', '{g:Same size}: the parts match. {r:Not the same}: one part is bigger.', svg(120, pap(z, 56, 48, 92, 72, cols=['#D6ECD0'] * n) + tx(56, 108, 'equal ✓', 17, GR) + pap(bad, 166, 48, 92, 72, cols=s.two(bad)) + tx(166, 108, 'not equal', 17, RE))),
            ('Write yes or no', (f'{n} parts, all the same size: {{y:yes}}. {{g:✓}}' if not cutq or n > 2 else '2 equal parts: {y:yes}. It is cut in half. {g:✓}'), svg(120, hl(62, 36, 96, 46) + tx(110, 70, 'Yes', 32)))],
            f'{n} parts are not always equal. Look at the <b>size</b>.', f'“There are {n} parts. They are the same size.”')
    def chIs(s, z, bad, title=None, ex=None):
        n, k = s.n, s.k; a = s.a if s.K else s.f; c = FIX(z, k)
        return chart(title or f'Find {s.a}', ex or f'Is {a} shaded?', [
            ('Equal parts?' if s.K else 'Equal parts', f'All the parts must be {{b:the same size}}. {{b:{n}}} equal parts.', svg(120, pap(z, cy=60, w=150, h=100, cols=[LB] * n, lab=[str(i + 1) for i in range(n)], fz=24))),
            ('Shaded parts', f'{{o:{k}}} of the {{b:{n}}} parts {"is" if k == 1 else "are"} shaded.', svg(120, pap(z, cy=60, w=150, h=100, cols=[O5 if i < k else '#fff' for i in range(n)], lab=[str(i + 1) if i < k else '' for i in range(n)], fz=24))),
            ('Write yes or no' if s.K else 'Write the fraction', f'{k} of {n} equal parts {"is" if k == 1 else "are"} {{y:{a}}}. {{g:✓}}', svg(120, (hl(62, 20, 96, 46) + tx(110, 54, 'Yes', 32) + tx(110, 98, f'It is {a}.', 24, GR)) if s.K else hl(74, 8, 72, 100) + fr(110, 58, k, n, 38)))],
            f'These {count(bad)} parts are <b>not</b> equal, so this is not {a}: ' + mini(bad, k), f'“{k} of {n} equal parts {"is" if k == 1 else "are"} {a}.”')
    def chWhich(s, Z, eq=False):
        good = next(i for i, z in enumerate(Z) if even(z) and (eq or len(z['sh']) * s.n == s.k * count(z))); a = 'equal parts' if eq else s.a if s.K else s.f; bad = [i for i, z in enumerate(Z) if not even(z)]; L = 'ABC'
        oth = [i for i in range(3) if i != good and i not in bad]; o3 = lambda **k: three(Z, 120, **k)
        return chart('Which shape?', f'Which shape {"has" if eq else "shows"} {a}?', [
            ('Cross out', f'{{r:{ands([L[i] for i in bad])}}}: the parts are not equal. ' + ('Cross {them} out.'.format(them='them') if len(bad) > 1 else 'Cross it out.'), xx(o3(c=O5), bad)),
            ('Count the parts', (f'We need {{b:{s.k}}} of {{b:{s.n}}} equal parts. ' + ''.join(f'{{r:{L[i]}}} has {len(Z[i]["sh"])} of {count(Z[i])}.' for i in oth)) if not eq else f'{{b:{L[good]}}} has {{b:{count(Z[good])}}} parts. They match.', xx(o3(c=B5), bad + oth)),
            ('Write the letter', f'{{y:{L[good]}}} {"has" if eq else "shows"} {a}. {{g:✓}}', o3(hit=(good,), c=B5))],
            'Look at the <b>size</b> first. Then count the parts.', f'“{L[good]} {"has" if eq else "shows"} {a}.”')
    def chRight(s, bad, y):
        n, k = s.n, s.k; a = s.a if s.K else s.f; m = count(bad); T_ = 'The parts are not equal.' if not even(bad) else f'It is {len(bad["sh"])} of {m} parts.'
        return chart('Is it right?', f'Omar says, “This shows {a}.”', [
            ('Equal parts?', f'Are they {{b:the same size}}? ' + ('{r:No}. One part is bigger.' if not even(bad) else f'Yes. There are {{r:{m}}} parts.'), svg(120, pap(bad, cy=60, w=150, h=100, cols=s.two(bad) if not even(bad) else None, c=O5))),
            ('Shaded parts', f'{{o:{len(bad["sh"])}}} of {m} parts {"is" if len(bad["sh"]) == 1 else "are"} shaded. ' + ('But the parts are {r:not equal}.' if not even(bad) else ''), svg(120, pap(bad, 60, 60, 94, 84, c=O5) + tx(164, 58, 'No.', 28, RE) + tx(164, 90, f'not {a}', min(18, 104 / len('not ' + a) / .53)))),
            ('Is Omar right?', f'{{r:No.}} The right way: {{b:{n} equal parts}}, color {{b:{k}}}. {{g:✓}}', svg(120, pap(y, cy=60, w=150, h=100, cols=FIX(y, k))))],
            f'Do not only count the parts. {cap(many(n)) if n > 2 else "Halves"} must be <b>equal</b>.', f'“{"No" }. {T_ if not even(bad) else "It is " + str(len(bad["sh"])) + " of " + str(m) + " parts, not " + a + "."}”')
def xx(v, I): return v.replace('</svg>', ''.join(f'<path d="M{220 / 3 * (i + .5) - 26:.1f} 20l52 60m0 -60l-52 60" stroke="{RE}" stroke-width="4"/>' for i in I) + '</svg>')
def mini(z, k):
    p = pap(shaded(z, k), 34, 22, 60, 38, c=O5, sw=1.8); return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 68 44" style="height:8mm;vertical-align:middle" aria-hidden="true">{p}</svg>'

def recog(slug, n, k, info):
    s = S(slug, n, k); o = 3 if n == 2 else 2 if n == 3 else 3; ty = []; bk = lambda kind: s.bad(kind=kind, k=k); lk = lambda kind: s.like(kind=kind, k=k)
    off = lambda kind: shaded(s.pick(LIKE[4 if n == 3 else 3 if k == 1 else 4], kind + 'o'), 2 if k == 3 else 1)          # equal parts, but not the right number
    Y = [z for z in LIKE[n] if z['s'] != 'tri4']; blank = lambda kind: s.pickn(Y, kind)
    if s.K:
        ty.append((f'Find {s.a}', s.chIs(lk('c'), bk('c')), [s.isit(bk('i'), 1), s.isit(lk('i'))], [s.isit(lk('i')), s.isit(off('i')), s.color(s.like(kind='col')), s.color(s.like(kind='col'))]))
    else:
        ds = [n] + [m for m in ((3, 4, 2) if n == 2 else (2, 4, 3) if n == 3 else (3, 2, 4)) if m != n]; nm = lambda m, K, kind='n': s.name(shaded(s.pick(LIKE[m], kind + str(m)), K))
        F1 = s.name(shaded(s.pick(LIKE[n], f'n{n}'), k), 1); ty.append(('How much is shaded?', s.chIs(lk('c'), bk('c'), 'How much is shaded?', 'Write the fraction.'), [F1, nm(ds[1], 1)], [nm(n, k), nm(ds[2], 1) if k == 1 else nm(4, 1), s.color(s.like(kind='col')), s.color(s.like(kind='col'))]))
    ty.append(('Which shape?', s.chWhich(s.trio()), [s.which(s.trio(), 1), s.which(s.trio())], [s.which(s.trio()), s.which(s.trio(two=True)), s.cut(blank('cut'), 0, k), s.cut(blank('cut'), 0, k)]))
    ty.append(('Is it right?', s.chRight(bk('r'), blank('r')), [s.isit(bk('w'), 1, s.w()), s.isit(lk('w'), 0, s.w())], [s.isit(off('w'), 0, s.w()), s.isit(lk('w'), 0, s.w()), s.fix(bk('w'), blank('fx')), s.fix(off('w'), blank('fx'))]))
    return lesson(slug, ty, [s.isit(bk('i'), 0) if s.K else s.name(lk(f'n{n}')), s.cut(blank('cut'), 0, k)], info)

def find(slug, n, info):
    """Kindergarten: cut it, color it, is it right"""
    s = S(slug, n, 1); lk = lambda kind, k=0: s.like(kind=kind, k=k); bk = lambda kind, k=0: s.bad(kind=kind, k=k); Y = [z for z in LIKE[n] if z['s'] != 'tri4']; off = lambda kind, k=0: shaded(s.pick(LIKE[3], kind + 'o'), k)
    ty = [('Cut in half' if n == 2 else 'Cut into fourths', s.chEqual(s.pick(Y, 'c'), s.bad(kind='c'), True), [s.equal(bk('q'), 1, cutq=True), s.equal(lk('q'), cutq=True)], [s.equal(off('q'), cutq=True), s.equal(lk('q'), cutq=True), s.cut(s.pickn(Y, 'cut')), s.cut(s.pickn(Y, 'cut'))]),
          (f'Find {s.a}', s.chIs(lk('c2'), bk('c2')), [s.isit(lk('i', 1), 1), s.isit(bk('i', 1))], [s.isit(off('i', 1)), s.isit(lk('i', 1)), s.color(lk('col')), s.color(lk('col'))]),
          ('Is it right?', s.chRight(bk('r', 1), s.pick(Y, 'r')), [s.isit(bk('w', 1), 1, s.w()), s.isit(lk('w', 1), 0, s.w())], [s.isit(lk('w', 1), 0, s.w()), s.isit(bk('w', 1), 0, s.w()), s.fix(bk('w', 1), s.pickn(Y, 'fx')), s.fix(off('w', 1), s.pickn(Y, 'fx'))])]
    return lesson(slug, ty, [s.equal(bk('q'), cutq=True), s.cut(s.pickn(Y, 'cut'), 0, 1)], info)

def lessons():
    I = index(); L = {}
    for g in ('k-recognise-a-half-of-an-object-or-a-shape', 'g1-recognise-a-half'): L[g] = recog(g, 2, 1, I[g])
    for g in ('k-recognise-a-quarter-of-an-object-or-a-shape', 'g1-recognise-a-quarter'): L[g] = recog(g, 4, 1, I[g])
    L['g1-recognise-a-third'] = recog('g1-recognise-a-third', 3, 1, I['g1-recognise-a-third']); L['g1-recognise-three-quarters'] = recog('g1-recognise-three-quarters', 4, 3, I['g1-recognise-three-quarters'])
    for g, n in (('k-find-a-half-of-an-object-or-a-shape', 2), ('k-find-a-quarter-of-an-object-or-a-shape', 4)): L[g] = find(g, n, I[g])
    return L
