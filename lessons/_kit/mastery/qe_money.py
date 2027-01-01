"""Mastery Practice: Qatari coins and notes (Kindergarten, Grade 1). An amount = a whole number of dirhams; a note is 100 times its riyals.
On each back page 2 pictures of money are read and the student draws the money in 2."""
from qe_kit import *

R_ = {1: 17, 5: 18.5, 10: 20, 25: 22, 50: 24}; NOTE = (66, 36)
REAL = {1: ('#E3A67C', '#9C5A2E'), 5: ('#E3A67C', '#9C5A2E'), 10: ('#E3A67C', '#9C5A2E'), 25: ('#DADEE3', '#7D858F'), 50: ('#DADEE3', '#7D858F'), 100: ('#CDE8C4', '#3E8E41'), 500: ('#E8D2B8', '#8B5A2B'), 1000: ('#C8DAF2', '#2F5FA8'), 5000: ('#F4C7C2', '#B83A32'), 10000: ('#BFE5E3', '#1F8A86')}
def am(v): q, d = divmod(v, 100); return f'{d} dh' if not q else f'QR {q}' if not d else f'QR {q} and {d} dh'
def nm(v): return 'note' if v >= 100 else 'coin'
def one(v, x, y, col=False, k=1):
    """a coin or a note with its middle at x, y (the colors of the kit's coins tool)"""
    f, e = REAL[v] if col else ('#fff', '#222')
    if v >= 100: w, h = NOTE[0] * k, NOTE[1] * k; return f'<rect x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="4" fill="{f}" stroke="{e}" stroke-width="2.2"/><rect x="{x - w / 2 + 4:.1f}" y="{y - h / 2 + 4:.1f}" width="{w - 8:.1f}" height="{h - 8:.1f}" rx="2" fill="none" stroke="{e}" stroke-width="1"/>' + tx(round(x, 1), round(y + 6 * k, 1), f'QR {v // 100}', round(17 * k if v < 10000 else 15 * k, 1))
    r = R_[v] * k; return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" stroke="{e}" stroke-width="2.2"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r - 3:.1f}" fill="none" stroke="{e}" stroke-width=".9"/>' + tx(round(x, 1), round(y + 1.5 * k, 1), str(v), round(15.5 * k, 1)) + tx(round(x, 1), round(y + 10.8 * k, 1), 'dh', round(9.6 * k, 1), w=600)
def flow(L, W, H, col=False, run=None, x0=0, y0=0, k=1.5, hit=(), lab=None, gap=6):
    """the money in rows, as big as fits; run = the words under each one; hit = ringed; lab = letters under"""
    ex = 17 if run or lab else 0; dm = lambda v, k: (NOTE[0] * k, NOTE[1] * k) if v >= 100 else (2 * R_[v] * k,) * 2
    while True:
        rows, cur, x = [], [], 0
        for i, v in enumerate(L):
            w = dm(v, k)[0]; w = max(w, len(run[i]) * 7.6 if run else 0)
            if cur and x + w > W - 4: rows.append((cur, x - gap)); cur, x = [], 0
            cur.append((i, v, w)); x += w + gap
        if cur: rows.append((cur, x - gap))
        hh = [max(dm(v, k)[1] for _, v, _ in r[0]) + ex + gap for r in rows]
        if sum(hh) <= H or k < .6: break
        k -= .05
    y = y0 + (H - sum(hh) + gap) / 2; o = ''
    for (r, w), h in zip(rows, hh):
        x = x0 + (W - w) / 2; m = h - ex - gap
        for i, v, ww in r:
            cx, cy = x + ww / 2, y + m / 2
            if i in hit: a, b = dm(v, k); o += f'<rect x="{cx - a / 2 - 4:.1f}" y="{cy - b / 2 - 4:.1f}" width="{a + 8:.1f}" height="{b + 8:.1f}" rx="{8 if v >= 100 else b / 2 + 4:.1f}" fill="none" stroke="{GR}" stroke-width="3.4"/>'
            o += one(v, cx, cy, col, k) + (tx(round(cx, 1), round(y + m + 15, 1), (run or lab)[i], 14, RE if run else '#111') if run or lab else ''); x += ww + gap
        y += h
    return o
def runs(L):
    q = all(v >= 100 for v in L); s, o = 0, []
    for v in L: s += v; o.append(str(s // 100) if q else str(s % 100) if v < 100 else str(s // 100))
    return o
def pic(L, col=False, run=False, H=130, **k): return svg(H, flow(L, 220, H, col, runs(L) if run else None, **k))
def ask(t=''): return svg(130, f'<rect x="8" y="8" width="204" height="114" rx="12" fill="#fff" stroke="#777" stroke-width="2" stroke-dasharray="7 6"/>' + (tx(110, 72, t, min(26, 190 / max(1, len(t)) / .55)) if t else ''))
def make(v, F=(5000, 1000, 500, 100, 50, 25, 10, 5, 1)):
    o = []
    for f in F:
        while v >= f: o.append(f); v -= f
    return o
def tset(L): B, C = [v // 100 for v in L if v >= 100], [v for v in L if v < 100]; return dict(k='coins', **({'bills': B} if B else {}), **({'coins': C} if C else {}))
def names(L): return ' + '.join(am(v) for v in L)
def kinds(L): return [(v, L.count(v)) for v in sorted(set(L), reverse=True)]
def cv(v): return ([f'Take play coins and notes.', f'Put down the biggest ones first.', f'Count on to {am(v)}.'], ['Draw a circle for a coin and a box for a note.', 'Write its number on each one.', 'Write the total under each one.'])
def cvr(t, c, how): m, sh = {'find': ('Find the one with', 'Circle the one you need.'), 'count': (f'Find each {t} with', 'Circle the ones you need. Count them.'), 'draw': (f'Take a {t} with', 'Write the number on each one.'), 'most': ('Put them in order. Find', 'Circle the one you need.')}[how]; return ([f'Take play {t}s.', 'Read the number on each one.', f'{m} {am(c)}.'], [f'Draw a {"circle" if c < 100 else "box"} for each {t}.', 'Write the number on each one.' if how != 'draw' else 'Count what you draw.', sh])

class Mn:
    def __init__(s, slug): s.K = slug[0] == 'k'; s.r = random.Random(slug); s.fill(); s.seen = set()
    def fill(s): s.who = [w for w in WHO if w != 'Omar']; s.r.shuffle(s.who)
    def w(s):
        if not s.who:
            s.fill()
            if s.who[-1] == s.last: s.who.reverse()
        s.last = s.who.pop(); return s.last
    def rnd(s, kind, n):
        """n coins or notes; every amount once in a lesson"""
        for i in range(9999):
            if i % 300 == 299: n += 1
            c = lambda F, m: sorted((s.r.choice(F) for _ in range(m)), reverse=True); q = [100, 500, 1000, 1000, 5000]; d = [1, 5, 10, 10, 25, 50]
            L = c(d, n) if kind == 'dh' else c(q, n) if kind == 'qr' else c(q, n // 2) + c(d, n - n // 2); v = sum(L)
            if v in s.seen or len(set(L)) < 2 or sum(x for x in L if x < 100) > 99 or sum(x for x in L if x >= 100) > 9900 or max(L.count(x) for x in L) > 3 or kind == 'mix' and not v % 100: continue
            s.seen.add(v); return L
    def what(s, L): return 'coins' if max(L) < 100 else 'notes' if min(L) >= 100 else 'notes and coins'
    def T(s, L, e='', eq='Total:', A=None):
        """the money, then a table: each kind, how many, how much"""
        v = sum(L); K_ = kinds(L); n = len(K_); a = A or am(v); C = [am(x * m) for x, m in K_]; dig = '|~'
        rows = [[am(x) + ' ' + nm(x) + ('s' if m > 1 else ''), f'{m}@0', f'{am(x * m)}@1'] for x, m in K_] + [['In all', '', f'{am(v)}@2']]
        return [tset(L), tab(['Money', 'How many', 'How much'], rows, ['Count {each kind}. Start with the biggest.', 'Find how much each kind makes: |' + ', '.join(C) + '|.', f'Put them together: [{am(v)}]. ' + (e.strip() + ' ' if e else '') + f'// Read the number on each {nm(L[0]) if s.what(L) != "notes and coins" else "coin and note"}. // It is *{am(v)}*.'], [eq, a], a, hl=[list(range(n)), list(range(n)), n])]
    def H(s, L):
        v = sum(L); N, C = [x for x in L if x >= 100], [x for x in L if x < 100]
        if N and C: return [f'Count the notes: [[{am(sum(N))}]]', f'Count the coins: [[{am(sum(C))}]]', f'Write both: [[w|{am(v)}]]']
        return [f'Biggest first: [[{am(max(L))}]]', f'Count on: [[w|{", ".join(runs(sorted(L, reverse=True))[1:])}]]', f'Write the total: [[{am(v)}]]']
    def key(s, L): L = sorted(L, reverse=True); return pic(L, True, True)
    def mix(s, L): M = L[:]; s.r.shuffle(M); return M
    def count(s, L, done=0):
        v = sum(L); a = pic(L if done else s.mix(L)); return mk('How much money is there?', s.H(L), am(v), am(v), s.T(L), ('I start with the biggest. / Then I count on.', f'There is [{am(v)}].'), cv(v), a, s.key(L), (a, s.key(L)), done)
    def draw(s, v, F=None, extra=''):
        L = make(v, F) if F else make(v); w_ = s.what(L); return mk(f'Draw {w_} that make {am(v)}.{extra}', [f'Biggest first: [[{am(L[0])}]]', f'Go on to [[{am(v)}]]'], f'{names(L)} = {am(v)}. Other {w_} can be right too.', am(v), s.T(L), ('I start with the biggest one that fits. / Then I count on.', f'I stop at [{am(v)}].'), cv(v), '', s.key(L), (ask(am(v)), s.key(L)))
    # ---- who has more
    def rows2(s, A, B, a, b, col=False, hit=None):
        o = ''
        for i, (n, L) in enumerate(((A, a), (B, b))):
            y = 2 + i * 84; o += (f'<rect x="1" y="{y - 1}" width="218" height="82" rx="8" fill="#EAF6EA" stroke="{GR}" stroke-width="3"/>' if hit == i else '') + tx(5, y + 46, n, 15, a='start') + flow(L, 154, 80, col, x0=64, y0=y, k=1, gap=4)
        return svg(172, o)
    def more(s, a, b, done=0):
        A, B = s.w(), s.w(); va, vb = sum(a), sum(b); W = A if va > vb else B; hi, lo = max(va, vb), min(va, vb); p = s.rows2(A, B, a, b); k = s.rows2(A, B, a, b, True, 0 if va > vb else 1)
        t = [tab(['Name', 'Money', 'How much'], [[A, names(a) + '@1', f'{am(va)}@1'], [B, names(b) + '@2', f'{am(vb)}@2']], ['Count the money of {each child}.', f'{A} has |{am(va)}|.', f'{B} has ~{am(vb)}~.', f'{am(hi)} is more than {am(lo)}. [{W}] has more. // More coins does not always mean more money. // *{W}* has more money.'], ['More money:', W], W, hl=[-1, 0, 1, 0 if W == A else 1]), dict(k='sorter', items=[A, B], groups=['more', 'less'], work=dict(do='boxes', items=[[f'word {A}', 0 if W == A else 1, f'{A} has {am(va)}'], [f'word {B}', 0 if W == B else 1, f'{B} has {am(vb)}']], boxes=['more', 'less'], ask='Count the money of [each child]. Start with the biggest.', fin=f'[{W}] has more money.', why=f'{am(hi)} is more than {am(lo)}.', echo=f'<b>{W}</b> has more.', eq=['More money:', W], hot=0, ans=W))]
        return mk('Who has more money?', [f'Count for {A}: [[{am(va)}]]', f'Count for {B}: [[{am(vb)}]]', f'Compare: [[{W}]] has more'], f'{W}. {am(hi)} is more than {am(lo)}.', W, t, ('I count the money of each child. / Then I compare.', f'[{W}] has more. / {am(hi)} is more than {am(lo)}.'), cv(hi), p, k, (p, k), done)
    def drawmore(s, L, d):
        """draw the money of a friend who has d more"""
        A, B = s.w(), s.w(); v = sum(L) + d; M = make(v); a = pic(s.mix(L), H=100); s.seen.add(v)
        p = mk(f'{A} has this money. {B} has {am(d)} more. Draw the money of {B}.', [f'{A} has [[{am(v - d)}]]', f'{am(v - d)} and {am(d)} make [[{am(v)}]]'], f'{am(v)}: {names(M)}. Other ways {"work too" if len(M) < 5 else "too"}.', am(v), s.T(M), (f'{A} has {am(v - d)}. / I count on {am(d)}.', f'{B} has [{am(v)}].'), cv(v), a, s.key(M), (a, s.key(M)), big=False); return p
    # ---- is it right
    def bad(s, L):
        """a real mistake: (what is said, why)"""
        v = sum(L); N, C = [x for x in L if x >= 100], [x for x in L if x < 100]; n = len(L)
        if N and C: return f'{sum(N) // 100 + sum(C)} dh', 'added riyals and dirhams'
        return (f'{n} dh' if C else f'QR {n}'), f'counted how many {"coins" if C else "notes"} there are'
    def right(s, L, ok, done=0):
        who = s.w(); v = sum(L); w, why = s.bad(L); p = s.count(L, done); p['prompt'] = f'{who} says, “This is {am(v) if ok else w}.” Is {who} right?'; p['how'] = [f'Count it yourself: [[{am(v)}]]', f'Compare: {am(v) if ok else w} and [[{am(v)}]]', f'Is {who} right? [[{yn(ok)}]]']; p['w'] = (None, pic(sorted(L, reverse=True), False, True))
        p['ans'] = f'{yn(ok)}. It is {am(v)}.' + ('' if ok else f' {who} {why}.'); p['say'] = (p['say'][0], f'It is [{am(v)}]. / {who} is [{"right" if ok else "not right"}].'); p['sum'] = ['How much money is there?', am(v), '']; return p
    def fix(s, L, v):
        """L is not v: draw v"""
        who = s.w(); M = make(v); p = s.draw(v); a = pic(s.mix(L), H=112); p['prompt'] = f'{who} wants to show {am(v)}. This is not right. Draw {am(v)} the right way.'; p['art'] = a; p['fig'][0] = a; p['ans'] = f'{names(M)} = {am(v)}. {who} has {am(sum(L))}.'; p['sum'] = [f'Draw {s.what(M)} that make {am(v)}.', am(v), '']; return p
    # ---- choose
    def choose(s, L, n, done=0):
        """L: the money on the table; the first n make the amount, and no other way does"""
        G_ = sorted(L[:n], reverse=True); v = sum(G_); B = s.mix(L); A = names(G_); t = nm(L[0]) + 's'; from_ = B[:]; hit = []
        for x in G_: hit.append(next(i for i, y in enumerate(B) if y == x and i not in hit))
        import itertools; W = {tuple(sorted(c)) for m in range(1, len(L) + 1) for c in itertools.combinations(L, m) if sum(c) == v}; assert len(W) == 1, (L, W)
        no = [x for x in L]; [no.remove(x) for x in G_]; a = pic(B, H=130); k = svg(130, flow(B, 220, 130, True, hit=hit))
        T_ = [s.two([[am(x), 0 if x in G_ else 1, f'{am(x)} is part of {am(v)}' if x in G_ else f'{am(x)} is too much'] for x in sorted(set(B))], 'take it', 'leave it', f'We need [{am(v)}]. Which {t} do we take?', f'[{A}] makes {am(v)}.', f'Count on: {", ".join(runs(G_))}.', f'The {t} make <b>{am(v)}</b>.', [am(v) + ' =', A], A), tab([cap(nm(L[0])), 'Do I use it?', 'Total'], [[am(x), 'yes@1', f'{am(sum(G_[:i + 1]))}@1'] for i, x in enumerate(G_)] + [[am(x), 'no@2', ''] for x in no], [f'We need {{{am(v)}}}. Start with the biggest one that fits.', f'Take |{" and ".join(am(x) for x in G_)}|.', f'Do not take ~{" or ".join(am(x) for x in no)}~. It is too much.', f'[{A}] makes {am(v)}. // Count on: {", ".join(runs(G_))}. // The {t} make *{am(v)}*.'], [am(v) + ' =', A], A, hl=[-1, list(range(n)), list(range(n, len(L))), list(range(n))])]
        return mk(f'Which {t} make {am(v)}? Write them.', [f'Biggest that fits: [[{am(G_[0])}]]', f'Still needed: [[{am(v - G_[0])}]]', f'Write them: [[w|{A}]]'], f'{A} = {am(v)}', A, T_, ('I take the biggest one that fits. / Then I find what is still needed.', f'[{A}] makes {am(v)}.'), cv(v), a, k, (a, k), done)
    def sets(s, A3, v, done=0):
        """3 sets A, B, C; 1 makes the amount"""
        g = [i for i, L in enumerate(A3) if sum(L) == v]; assert len(g) == 1; g = g[0]; Lt = 'ABC'[g]
        def P3(col=False, hit=None): return svg(136, ''.join((f'<rect x="1" y="{1 + i * 45}" width="218" height="44" rx="8" fill="#EAF6EA" stroke="{GR}" stroke-width="3"/>' if hit == i else '') + tx(12, 30 + i * 45, 'ABC'[i], 19) + flow(L, 184, 42, col, x0=30, y0=2 + i * 45, k=1, gap=5) for i, L in enumerate(A3)))
        t = [tab(['Set', 'Money', 'How much'], [['ABC'[i], names(L) + f'@{min(i, 1) + 1}', f'{am(sum(L))}@{min(i, 1) + 1}'] for i, L in enumerate(A3)], [f'We look for {{{am(v)}}}. Count each set.', f'A is |{am(sum(A3[0]))}|.', f'B is ~{am(sum(A3[1]))}~. C is ~{am(sum(A3[2]))}~.', f'[{Lt}] makes {am(v)}. // Count each set, biggest first. // Set *{Lt}* is {am(v)}.'], [am(v) + ':', Lt], Lt, hl=[-1, 0, [1, 2], g]), dict(k='sorter', items=list('ABC'), groups=[am(v), 'not ' + am(v)], work=dict(do='boxes', items=[[f'word {"ABC"[i]}', 0 if i == g else 1, f'{"ABC"[i]} makes {am(sum(L))}'] for i, L in enumerate(A3)], boxes=[am(v), 'not ' + am(v)], ask=f'We look for [{am(v)}]. Count each set.', fin=f'Set [{Lt}] makes {am(v)}.', why='Count the biggest first, then count on.', echo=f'Set <b>{Lt}</b>.', eq=[am(v) + ':', Lt], hot=0, ans=Lt))]
        return mk(f'Which set makes {am(v)}? Write the letter.', [f'Count A: [[{am(sum(A3[0]))}]]', f'Count B and C: [[{am(sum(A3[1]))}]], [[{am(sum(A3[2]))}]]', f'Write the letter: [[{Lt}]]'], f'{Lt}. {names(A3[g])} = {am(v)}', Lt, t, ('I count each set. / I start with the biggest.', f'Set [{Lt}] makes {am(v)}.'), cv(v), P3(), P3(True, g), (P3(), P3(True, g)), done)
    def exact(s, L):
        v = sum(L); n = len(L); t = nm(L[0]); thing = 'A pen' if v < 100 else 'A book' if v < 3000 else 'A bag'; p = s.draw(v); p['prompt'] = f'{thing} costs {am(v)}. Pay with {n} {t}s. Draw the {n} {t}s.'; p['how'] = [f'Biggest one that fits: [[{am(L[0])}]]', f'Still needed: [[{am(v - L[0])}]]', f'{names(L)} = [[{am(v)}]]']; p['ans'] = f'{names(L)} = {am(v)}'; p['tools'] = s.T(L); p['key'] = s.key(L); p['fig'][1] = p['key']; return p
    # ---- the charts
    def chCount(s, L):
        L = sorted(L, reverse=True); v = sum(L); N, C = [x for x in L if x >= 100], [x for x in L if x < 100]; f = lambda M, r=False: pic(M, True, r, 122)
        if N and C: return chart('Count notes and coins', 'How much money is there?', [('Count the notes', f'Biggest first: {{b:{", ".join(runs(N))}}}. This is {{b:{am(sum(N))}}}.', f(N, True)), ('Count the coins', f'Biggest first: {{o:{", ".join(runs(C))}}}. This is {{o:{am(sum(C))}}}.', f(C, True)), ('Write both', 'Riyals first, then dirhams. {g:✓}', svg(122, tx(60, 48, am(sum(N)), 28, BL) + tx(124, 48, 'and', 18) + tx(178, 48, am(sum(C)), 24, OR) + hl(20, 66, 180, 38) + tx(110, 92, am(v), 21)))], f'Do not add {sum(N) // 100} and {sum(C)}. Riyals and dirhams are <b>not</b> the same.', f'“{am(sum(N))} and {am(sum(C))}.”')
        t = 'coins' if C else 'notes'; return chart(f'Count {t}', 'How much money is there?', [('Biggest first', f'Read the number on each {t[:-1]}. The biggest is {{b:{am(L[0])}}}.', f(L)), ('Count on', f'Add 1 {t[:-1]} at a time: {{r:{", ".join(runs(L))}}}.', f(L, True)), ('Write the total', f'The last number is the total: {{y:{am(v)}}}. {{g:✓}}', svg(122, hl(35, 36, 150, 52) + tx(110, 74, am(v), 34)))], f'{len(L)} {t} are <b>not</b> {am(len(L) * (1 if C else 100))}. Look at the number on each one.', f'“{", ".join(am(x) if i == 0 else y for i, (x, y) in enumerate(zip(L, runs(L))))}. It is {am(v)}.”')
    def chMore(s, a, b):
        va, vb = sum(a), sum(b); hi, lo = max(va, vb), min(va, vb); W = 'Reem' if va > vb else 'Ali'; r = lambda c, h=None: s.rows2('Reem', 'Ali', a, b, c, h)
        return chart('Who has more?', 'Who has more money, Reem or Ali?', [('Count for Reem', f'Reem has {{b:{am(va)}}}.', pic(sorted(a, reverse=True), True, True, 122)), ('Count for Ali', f'Ali has {{o:{am(vb)}}}.', pic(sorted(b, reverse=True), True, True, 122)), ('Compare', f'{am(hi)} is more than {am(lo)}. {{y:{W}}} has more. {{g:✓}}', r(True, 0 if va > vb else 1))], f'More {s.what(a + b)} do <b>not</b> always make more money. Count how much.', f'“{W} has more. {am(hi)} is more than {am(lo)}.”')
    def chRight(s, L):
        v = sum(L); w, why = s.bad(L); L = sorted(L, reverse=True); z = lambda t: min(26, 116 / len(t) / .53)
        return chart('Is it right?', f'Omar says, “This is {w}.”', [('Count it yourself', f'Biggest first. I count {{b:{am(v)}}}.', pic(L, True, True, 122)), ('Compare', 'Look at the 2 {y:amounts}. They do not match.', svg(122, tx(30, 42, 'Omar', 17) + hl(62, 16, 122, 38) + tx(123, 43, w, z(w), RE) + tx(30, 98, 'Me', 17) + hl(62, 72, 122, 38) + tx(123, 98, am(v), z(am(v)), BL) + tx(202, 72, '✗', 30, RE))), ('Is Omar right?', f'No. {{r:Omar {why}.}}', svg(122, tx(110, 46, 'No.', 30, RE) + hl(16, 62, 188, 40) + tx(110, 90, f'It is {am(v)}', min(24, 180 / len('It is ' + am(v)) / .53))))], 'Count first. Then say yes or no.', f'“No. It is {am(v)}.”')
    def chChoose(s, L, n):
        G_ = L[:n]; v = sum(G_); t = nm(L[0]); f = lambda h: svg(122, flow(L, 220, 122, True, hit=h)); return chart(f'Choose {t}s', f'Which {t}s make {{y:{am(v)}}}?', [('Biggest that fits', f'{{b:{am(G_[0])}}} is not too much. Take it.', f((0,))), ('Still needed', f'We need {{o:{am(v - G_[0])}}} more. Take {{o:{" and ".join(am(x) for x in G_[1:])}}}.', f(range(n))), ('Write them', f'{names(G_)}. Count on: {{r:{", ".join(runs(G_))}}}. It makes {{y:{am(v)}}}. {{g:✓}}', pic(G_, True, True, 122))], f'Do not take too much. Stop when you get to <b>{am(v)}</b>.', f'“{" and ".join(am(x) for x in G_)} make {am(v)}.”')
    def chSets(s, A3, v):
        g = next(i for i, L in enumerate(A3) if sum(L) == v); p = s.sets(A3, v); b = next(i for i in range(3) if i != g); return chart('Which set?', f'Which set makes {{y:{am(v)}}}?', [('Count A', f'Start with the biggest. A is {{b:{am(sum(A3[0]))}}}.', pic(sorted(A3[0], reverse=True), True, True, 122)), ('Count B and C', f'B is {{o:{am(sum(A3[1]))}}}. C is {{o:{am(sum(A3[2]))}}}.', p['art']), ('Write the letter', f'{{y:{"ABC"[g]}}} makes {am(v)}. {{g:✓}}', p['key'])], 'Do not count how many. Count how <b>much</b>.', f'“Set {"ABC"[g]} makes {am(v)}.”')

    # ================================================================ Kindergarten
    def tally(s, c, n, A, say_, eq='Total:'):
        L = [c] * n; R = [am(c * (i + 1)) for i in range(n)]; return [tset(L), tab([cap(nm(c)), 'Say'], [[f'{nm(c)} {i + 1}', f'{(i + 1) * c // (100 if c >= 100 else 1)}@1'] for i in range(n)], [f'Each {nm(c)} is {{{am(c)}}}.', f'Count by {c}s: |{", ".join(runs(L))}|.' if c < 100 else f'Count: |{", ".join(runs(L))}|.', say_], [eq, A], A, hl=[-1, list(range(n)), n - 1])]
    def many(s, c, n, done=0, draw=False):
        """n coins of c: how much?"""
        L = [c] * n; v = c * n; a = pic(L); q = f'Draw {n} coins of {am(c)}. How much money is it?' if draw else 'How much money is there?'
        return mk(q, [f'Read the coin: [[{am(c)}]]', f'Count by {c}s: [[w|{", ".join(runs(L))}]]', f'Write the total: [[{am(v)}]]'], f'{am(v)}', am(v), s.tally(c, n, am(v), f'The last number is the total: [{am(v)}]. // Every coin is {am(c)}. // {n} coins make *{am(v)}*.'), (f'I count by {c}s.', f'There is [{am(v)}].'), cv(v), '' if draw else a, s.key(L), (ask(f'{n} coins') if draw else a, s.key(L)), done)
    TH = [('a pencil', 20), ('a sticker', 5), ('an eraser', 15), ('a balloon', 30)]
    def need(s, c, n, thing, extra=2, done=0, draw=False):
        v = c * n; L = [c] * n; B = [c] * (n + extra); a = pic(B); k = svg(130, flow(B, 220, 130, True, runs(L) + [' '] * extra, hit=range(n)))
        q = f'{thing} costs {am(v)}. Draw {am(c)} coins to pay for it.' if draw else f'{thing} costs {am(v)}. How many {am(c)} coins make {am(v)}?'; A = pl(n, 'coin')
        return mk(q, [f'Read the coin: [[{am(c)}]]', f'Count to the price: [[w|{", ".join(runs(L))}]]', f'Count the coins: [[{n}]]'], f'{A} of {am(c)}' if draw else A, A, s.tally(c, n, A, f'Stop at {am(v)}. We need [{A}]. // {n} coins of {am(c)} make {am(v)}. // *{A}*.', 'We need:'), (f'I count by {c}s to {v}.', f'I need [{A}].'), cv(v), '' if draw else a, s.key(L) if draw else k, (ask(am(v)) if draw else a, s.key(L) if draw else k), done, sm=[f'How many {am(c)} coins make {am(v)}?', A, ''])
    def rightK(s, c, n, ok, done=0):
        who = s.w(); v = c * n; p = s.many(c, n, done); p['prompt'] = f'{who} says, “{n} coins. This is {am(v) if ok else am(n)}.” Is {who} right?'; p['how'][2] = f'Is {who} right? [[{yn(ok)}]]'; p['ans'] = f'{yn(ok)}. It is {am(v)}.' + ('' if ok else f' Each coin is {am(c)}, not 1 dh.'); p['sum'] = ['How much money is there?', am(v), '']; p['say'] = (p['say'][0], f'It is [{am(v)}]. / {who} is [{"right" if ok else "not right"}].'); return p
    def fixK(s, c, n, w):
        who = s.w(); v = c * n; p = s.need(c, n, 'x', draw=True); a = pic([c] * w, H=112); p['prompt'] = f'{who} wants to show {am(v)}. This is not right. Draw {am(v)} with {am(c)} coins.'; p['art'] = a; p['fig'] = [a, s.key([c] * n)]; p['ans'] = f'{pl(n, "coin")} of {am(c)}. {who} has {am(c * w)}.'; return p
    # ---- know the coins and notes
    def two(s, I, b0, b1, ask, fin, why, echo, eq, ans): return dict(k='sorter', items=[x[0] for x in I], groups=[b0, b1], work=dict(do='boxes', items=[[f'word {a}', b, c] for a, b, c in I], boxes=[b0, b1], ask=ask, fin=fin, why=why, echo=echo, eq=eq, hot=0, ans=str(ans)))
    def Tf(s, B, good, A, eq, ask_, fin, bx=None): L6 = 'ABCDEF'; g = B[good[0]]; b0, b1 = bx or (am(g), 'not ' + am(g)); return [s.two([[L6[i], 0 if i in good else 1, f'{L6[i]} says {am(x)}'] for i, x in enumerate(B)], b0, b1, re.sub(r'\{(.*?)\}', r'[\1]', ask_), f'The answer is [{A}].', f'{L6[good[0]]} says {am(g)}.', f'<b>{A}</b> is {am(g)}.', [eq, A], A), tab(['Letter', 'It says'], [['ABCDEF'[i], f'{am(x)}@{1 if i not in good else 2}'] for i, x in enumerate(B)], [ask_, f'Read the numbers: |{", ".join(am(x) for i, x in enumerate(B) if i not in good)}|.', f'~{am(B[good[0]])}~ is {"ABCDEF"[good[0]]}.', fin], [eq, A], A, hl=[-1, [i for i in range(len(B)) if i not in good], good, good])]
    def lett(s, B, col=False, hit=()): return svg(130, flow(B, 220, 130, col, lab=list('ABCDEF'[:len(B)]), hit=hit, gap=10))
    def find(s, B, i, done=0):
        c = B[i]; t = nm(c); A = 'ABCDEF'[i]; T_ = s.Tf(B, [i], A, am(c) + ':', f'We look for {{{am(c)}}}. Read the number on each {t}.', f'The answer is [{A}]. // The number tells how much it is worth. // *{A}* is the {am(c)} {t}.')
        return mk(f'Which {t} is {am(c)}? Write the letter.', [f'Read the number: [[{c // 100 if c >= 100 else c}]]', f'Read each {t}: [[w|{", ".join(str(x // 100 if x >= 100 else x) for x in B)}]]', f'Write the letter: [[{A}]]'], A, A, T_, (f'I read the number on each {t}.', f'[{A}] is {am(c)}.'), cvr(t, c, 'find'), s.lett(B), s.lett(B, True, (i,)), (s.lett(B), s.lett(B, True, (i,))), done)
    def draw1(s, c, n=1):
        t = nm(c); L = [c] * n; o = 'circle' if c < 100 else 'box'; A = am(c) if n == 1 else pl(n, t); q = f'Draw a {am(c)} {t}. Write the number on it.' if n == 1 else f'Draw {n} {t}s of {am(c)}.'
        T_ = [(dict(k='tenframe', count=n) if c < 100 else dict(k='numbertrack', to=n + 2, mark=[n], **{'from': 1})) if n > 1 else s.two([['circle', 0 if c < 100 else 1, 'A coin is a circle'], ['box', 1 if c < 100 else 0, 'A note is a box']], f'a {t}', 'a note' if c < 100 else 'a coin', f'Draw a [{am(c)} {t}]. What shape is it?', f'Draw a {o}. Write [{am(c)}] on it.', 'The number tells how much it is worth.', f'A {o} with <b>{am(c)}</b>.', ['I draw:', am(c)], am(c)), tab(['Step', 'What I do'], [['1. Shape', f'{o}@0'], ['2. Number', f'{am(c)}@1'], ['3. How many', f'{pl(n, t)}@2']], [f'A {t} is a {{{o}}}.', f'Write the number on it: |{am(c)}|.', (f'Draw 1. It is [{am(c)}].' if n == 1 else f'Draw [{pl(n, t)}].') + f' // The number tells how much it is worth. // {pl(n, t)} of *{am(c)}*.'], ['I draw:', A], A, hl=[0, 1, 2])]
        return mk(q, [f'Draw [[{n}]] {o}{"" if n == 1 else "s" if o == "circle" else "es"}', f'Write the number: [[{am(c)}]]'] + ([f'I have [[{A}]]'] if n > 1 else []), (f'A {o} with {am(c)}' if n == 1 else f'{pl(n, t)}. Each one says {am(c)}.'), A if n == 1 else n, T_, (f'A {t} is a {o}.', f'I write [{am(c)}] on it.' if n == 1 else f'I draw [{pl(n, t)}] of {am(c)}.'), cvr(t, c, 'draw'), '', pic(L, True), (ask(f'{pl(n, t)}'), pic(L, True)), sm=['How many counters are there?', str(n), ''] if n > 1 else None)
    def howm(s, B, c, done=0):
        t = nm(c); n = B.count(c); a = pic(B); hit = [i for i, x in enumerate(B) if x == c]; k = svg(130, flow(B, 220, 130, True, hit=hit)); A = str(n)
        T_ = [s.two([[am(x), 0 if x == c else 1, f'{pl(m, t)} of {am(x)}'] for x, m in kinds(B)], am(c), 'not ' + am(c), f'We look for [{am(c)}]. Read each {t}.', f'There are [{n}] {t}s of {am(c)}.', 'Read the number, not the size.', f'<b>{n}</b> {t}s of {am(c)}.', [am(c) + f' {t}s:', A], A), tab([cap(t), 'How many'], [[am(x), f'{m}@{1 if x == c else 2}'] for x, m in kinds(B)], [f'We look for {{{am(c)}}} {t}s.', f'Touch and count: |{", ".join(str(i + 1) for i in range(n))}|.', 'The ~others~ have a different number.', f'There are [{n}] {t}s of {am(c)}. // Read the number, not the size. // *{n}* {t}s of {am(c)}.'], [am(c) + f' {t}s:', A], A, hl=[-1, [i for i, (x, m) in enumerate(kinds(B)) if x == c], [i for i, (x, m) in enumerate(kinds(B)) if x != c], [i for i, (x, m) in enumerate(kinds(B)) if x == c]])]
        return mk(f'How many {am(c)} {t}s are there?', [f'Read the number: [[{c // 100 if c >= 100 else c}]]', f'Circle and count: [[{", ".join(str(i + 1) for i in range(n))}]]', f'Write how many: [[{n}]]'], pl(n, t), n, T_, (f'I look for {am(c)}. / I count each one.', f'There are [{n}].'), cvr(t, c, 'count'), a, k, (a, k), done)
    def most(s, B, done=0, least=False):
        t = nm(B[0]); c = min(B) if least else max(B); i = B.index(c); A = 'ABCDEF'[i]; w = 'least' if least else 'more' if len(B) == 2 else 'most'; mw = f'the {w}' if w != 'more' else w; o = sorted(B); T_ = s.Tf(B, [i], A, f'Worth {mw}:', f'Read the {{number}} on each {t}.', f'{am(c)} is worth {mw}: [{A}]. // From small to big: {", ".join(am(x) for x in o)}. // *{am(c)}* is worth {mw}.', (mw, 'more' if least else 'less'))
        return mk(f'Which {t} is worth {mw}? Write the letter.', [f'Read each {t}: [[w|{", ".join(str(x // 100 if x >= 100 else x) for x in B)}]]', f'Find the {"smallest" if least else "biggest"}: [[{c // 100 if c >= 100 else c}]]', f'Write the letter: [[{A}]]'], f'{A}. {am(c)} is worth {mw}.', A, T_, (f'I read the numbers. / I find the {"smallest" if least else "biggest"} one.', f'[{A}] is worth {mw}.'), cvr(t, c, 'most'), s.lett(B), s.lett(B, True, (i,)), (s.lett(B), s.lett(B, True, (i,))), done)
    def drawbig(s, B):
        t = nm(B[0]); c = max(B); p = s.draw1(c); p['prompt'] = f'{ands([am(x) for x in B[:-1]]) if len(B) > 2 else am(B[0])}{", " if len(B) > 2 else " "}or {am(B[-1])}: which is worth {"the most" if len(B) > 2 else "more"}? Draw it.'.replace(' and ', ', ') ; o = sorted(B); p['how'] = [f'The biggest number: [[{c // 100 if c >= 100 else c}]]', f'Draw the [[{am(c)}]] {t}']; p['ans'] = f'{am(c)} is worth {"the most" if len(B) > 2 else "more"}.'; p['say'] = (f'I find the biggest number.', f'[{am(c)}] is worth {"the most" if len(B) > 2 else "more"}.')
        p['tools'] = [s.two([[am(x), 0 if x == c else 1, f'{am(x)} is ' + ('the most' if x == c else 'less')] for x in B], 'the most', 'less', 'Read the [numbers].', f'[{am(c)}] is worth the most.', 'The biggest number is worth the most.', f'Draw <b>{am(c)}</b>.', ['Worth the most:', am(c)], am(c)), tab([cap(t), 'Worth'], [[am(x), f'{"the most" if x == c else "less"}@{2 if x == c else 1}'] for x in B], [f'Read the {{numbers}}.', f'|{" and ".join(am(x) for x in o[:-1])}| {"is" if len(B) == 2 else "are"} less.', f'[{am(c)}] is worth the most. // The biggest number is worth the most. // Draw *{am(c)}*.'], ['Worth the most:', am(c)], am(c), hl=[-1, [i for i, x in enumerate(B) if x != c], B.index(c)])]; q = pic(B, H=130, k=1.25); p['fig'] = [ask('which one?'), pic([c], True)]; return p
def kcount(slug, I):
    s = Mn(slug); c10 = pic([10] * 4, True, True, 122)
    C1 = chart('Count the coins', 'How much money is there?', [('Read the coin', 'Each coin is {b:10 dh}.', pic([10] * 4, True, H=122)), ('Count by 10s', 'Say {r:10, 20, 30, 40}.', c10), ('Write the total', 'The last number is the total: {y:40 dh}. {g:✓}', svg(122, hl(35, 36, 150, 52) + tx(110, 74, '40 dh', 34)))], '4 coins are <b>not</b> 4 dh. Each coin is 10 dh.', '“10, 20, 30, 40. It is 40 dh.”')
    C2 = chart('How many coins?', 'A ball costs {y:15 dh}. How many {b:5 dh} coins do you need?', [('Read the coin', 'Each coin is {b:5 dh}.', pic([5] * 5, True, H=122)), ('Count to the price', 'Say {r:5, 10, 15}. Stop at 15.', svg(122, flow([5] * 5, 220, 122, True, ['5', '10', '15', ' ', ' '], hit=(0, 1, 2)))), ('Count the coins', 'You need {y:3 coins}. {g:✓}', svg(122, flow([5] * 3, 220, 74, True) + hl(56, 80, 108, 36) + tx(110, 106, '3 coins', 24)))], 'Stop at the price. You do not need <b>all</b> the coins.', '“5, 10, 15. I need 3 coins.”')
    C3 = chart('Is it right?', 'Omar says, “3 coins. This is 3 dh.”', [('Read the coin', 'Each coin is {b:5 dh}, not 1 dh.', pic([5] * 3, True, H=122)), ('Count by 5s', 'Say {r:5, 10, 15}. It is {y:15 dh}.', pic([5] * 3, True, True, 122)), ('Is Omar right?', 'No. {r:Omar counted the coins}, not the money.', svg(122, tx(110, 46, 'No.', 30, RE) + hl(36, 62, 148, 40) + tx(110, 91, 'It is 15 dh', 24)))], 'Read the number on the coin first.', '“No. 3 coins of 5 dh make 15 dh.”')
    return lesson(slug, [('Count the coins', C1, [s.many(1, 5, 1), s.many(10, 3)], [s.many(5, 4), s.many(10, 6), s.many(1, 7, draw=True), s.many(5, 3, draw=True)]), ('How many coins?', C2, [s.need(10, 2, 'A pencil', 2, 1), s.need(5, 2, 'A sticker', 3)], [s.need(10, 4, 'A balloon'), s.need(5, 5, 'An eraser', 1), s.need(5, 4, 'A card', draw=True), s.need(10, 5, 'A small toy', draw=True)]),
        ('Is it right?', C3, [s.rightK(10, 2, False, 1), s.rightK(1, 6, True)], [s.rightK(5, 6, False), s.rightK(10, 5, True), s.fixK(10, 3, 5), s.fixK(5, 2, 4)])], [s.many(10, 7), s.need(5, 1 + 5, 'A pen', draw=True)], I)
def know(slug, I, F):
    """F = 5 kinds of coins or notes, small to big"""
    s = Mn(slug); a, b, c, d, e = F; t = nm(a); N = lambda v: am(v); f = lambda B, **k: s.lett(B, True, **k); o = 'circle' if a < 100 else 'box'; B0 = [d, a, c]
    C1 = chart(f'Find the {t}', f'Which {t} is {{y:{N(c)}}}?', [('Read the number', f'We look for {{y:{c // 100 if c >= 100 else c}}}.', svg(130, hl(50, 40, 120, 56) + tx(110, 80, N(c), 34))), (f'Read each {t}', f'A is {{b:{N(d)}}}. B is {{b:{N(a)}}}. C is {{o:{N(c)}}}.', f(B0)), ('Write the letter', f'{{y:C}} is {N(c)}. {{g:✓}}', f(B0, hit=(2,)))], ('dh means dirhams. The <b>number</b> tells which coin it is.' if a < 100 else 'QR means riyals. The <b>number</b> tells which note it is.'), f'“C is the {N(c)} {t}.”')
    B1 = [b, c, b, a, b]; C2 = chart(f'How many {t}s?', f'How many {{y:{N(b)}}} {t}s are there?', [('Read the number', f'We look for {{y:{b // 100 if b >= 100 else b}}}.', svg(130, hl(50, 40, 120, 56) + tx(110, 80, N(b), 34))), ('Circle and count', f'Circle each {N(b)} {t}. Count: {{r:1, 2, 3}}.', svg(130, flow(B1, 220, 130, True, hit=(0, 2, 4)))), ('Write how many', f'There are {{y:3}} {t}s of {N(b)}. {{g:✓}}', svg(130, hl(80, 24, 60, 76) + tx(110, 82, '3', 54)))], f'Do not count all the {t}s. Count only {N(b)}.', f'“There are 3 {t}s of {N(b)}.”')
    B2 = [c, e, b]; C3 = chart('Worth the most', f'Which {t} is worth the most?', [(f'Read each {t}', f'Read: {{b:{", ".join(str(x // 100 if x >= 100 else x) for x in B2)}}}.', f(B2)), ('Find the biggest', f'{{o:{e // 100 if e >= 100 else e}}} is the biggest number.', svg(130, tx(40, 78, str(b // 100 if b >= 100 else b), 26) + tx(102, 78, str(c // 100 if c >= 100 else c), 30) + hl(138, 38, 76, 56) + tx(176, 80, str(e // 100 if e >= 100 else e), 36, OR))), ('Write the letter', f'{{y:B}} is worth the most: {N(e)}. {{g:✓}}', f(B2, hit=(1,)))], ('Do not look at the size of the coin. Read the <b>number</b>.' if a < 100 else 'Read the <b>number</b>, not the color.'), f'“{N(e)} is worth the most.”')
    return lesson(slug, [(f'Find the {t}', C1, [s.find([c, a, b], 2, 1), s.find([a, d, b], 1)], [s.find([b, c, a, d], 1), s.find([d, a, e, c], 2), s.draw1(b), s.draw1(d)]), (f'How many {t}s?', C2, [s.howm([a, c, c, b], c, 1), s.howm([d, b, d, a, d], d)], [s.howm([c, a, b, a, a, a], a), s.howm([e, d, e, b, c, d], e), s.draw1(c, 3), s.draw1(b, 5)]),
        ('Which is worth more?', C3, [s.most([a, d], 1), s.most([b, a, c])], [s.most([c, e, d]), s.most([d, b, e], least=True), s.drawbig([b, d]), s.drawbig([a, e, c])])], [s.find([c, e, a, b], 3), s.draw1(e, 2)], I)
def counting(slug, I, kind, two=False):
    s = Mn(slug); A = {'dh': ([50, 10, 5], [25, 10, 1], [10, 10, 1, 1]), 'qr': ([5000, 1000, 500], [1000, 1000, 100], [1000, 500, 100, 100]), 'mix': ([1000, 500, 25, 10], [500, 50, 10], [1000, 100, 25, 5])}[kind]; A = ([1000, 1000, 50, 5], [1000, 25, 5], None) if two else A; [s.seen.add(sum(x)) for x in A if x]; n0 = 4 if kind == 'mix' else 3; rn = lambda n: s.rnd(kind, n + (kind == 'mix'))
    def amt():
        while True:
            v = 5 * s.r.randint(6, 19) if kind == 'dh' else 100 * s.r.randint(11, 70) if kind == 'qr' else 100 * s.r.choice([5, 11, 6, 15, 20]) + s.r.choice([25, 50, 10, 35, 15])
            if v not in s.seen and len(make(v)) <= 5: s.seen.add(v); return v
    def pair():
        while True:
            a, b = rn(2), rn(3)
            off = sum(x not in {c // 100 if c >= 100 else c for c in a + b} for v in (sum(a), sum(b)) for x in (v // 100, v % 100))  # the Steps need 2 of the 4 numbers to be on the card
            if sum(a) != sum(b) and len(a) != len(b) and not (kind == 'mix' and off > 2): return (a, b) if s.r.random() < .5 else (b, a)
            s.seen -= {sum(a), sum(b)}
    big, sm_ = {'dh': ([50, 10], [10, 10, 5, 5]), 'qr': ([5000, 500], [1000, 1000, 500, 100]), 'mix': ([5000, 25], [500, 500, 50, 5]) if two else ([1000, 50], [500, 100, 25, 10])}[kind]; d = {'dh': 10, 'qr': 1000, 'mix': 500}[kind]
    def dm():
        while True:
            L = rn(3)
            if sum(L) % 100 + d % 100 < 100 and sum(L) // 100 + d // 100 < 100 and (sum(L) + d) not in s.seen: return s.drawmore(L, d)
            s.seen.discard(sum(L))
    def fx():
        L = rn(3); w = sum(L)
        while True:
            v = amt()
            if v != w: return s.fix(L, v)
    return lesson(slug, [(f'Count {"notes and coins" if kind == "mix" else "coins" if kind == "dh" else "notes"}', s.chCount(A[0]), [s.count(rn(3), 1), s.count(rn(3))], [s.count(rn(4)), s.count(rn(5)), s.draw(amt()), s.draw(amt())]), ('Who has more?', s.chMore(sm_, big), [s.more(*pair(), 1), s.more(*pair())], [s.more(*pair()), s.more(*pair()), dm(), dm()]),
        ('Is it right?', s.chRight(A[1]), [s.right(rn(3), False, 1), s.right(rn(3), True)], [s.right(rn(4), True), s.right(rn(4), False), fx(), fx()])], [s.count(rn(4)), s.draw(amt())], I)
def choosing(slug, I):
    s = Mn(slug); return lesson(slug, [('Choose coins and notes', s.chChoose([25, 10, 50, 1], 2), [s.choose([10, 5, 50, 25], 2, 1), s.choose([500, 100, 1000, 5000], 2)], [s.choose([25, 10, 5, 50, 1], 3), s.choose([1000, 500, 100, 5000, 5000], 3), s.draw(45), s.draw(2100)]),
        ('Which set?', s.chSets([[25, 25], [50, 10], [10, 10, 10]], 60), [s.sets([[10, 10], [25, 5], [10, 5]], 30, 1), s.sets([[500, 100], [500, 500], [1000, 100]], 1000)], [s.sets([[50, 25], [25, 25, 10], [50, 10, 5]], 65), s.sets([[1000, 500], [1000, 1000, 500], [1000, 100, 100]], 1200), s.exact([50, 5]), s.exact([1000, 500, 100, 100])]),
        ('Is it right?', s.chRight([10, 10, 5]), [s.right([10, 5, 5], False, 1), s.right([25, 10], True)], [s.right([50, 25, 1], True), s.right([1000, 500, 500], False), s.fix([25, 25, 10], 75), s.fix([500, 100, 100], 1100)])], [s.choose([50, 10, 1, 25], 3), s.draw(70)], I)

def lessons():
    I = index(); L = {}
    for g, k in (('g1-count-money-pence-us-dollars-cents', 'dh'), ('g1-count-money-pounds-notes-and-coins-us-dollars-cents', 'qr'), ('g1-count-money-pounds-and-pence', 'mix'), ('g1-count-money-notes-and-coins-us-dollars-cents', 'mix')): L[g] = counting(g, I[g], k, 'notes-and-coins-us' in g and k == 'mix')
    for g, f in (('k-count-in-coins', kcount), ('g1-choose-notes-and-coins', choosing)): L[g] = f(g, I[g])
    L['k-recognise-coins'] = know('k-recognise-coins', I['k-recognise-coins'], (1, 5, 10, 25, 50)); g = 'k-recognise-notes-us-dollars-cents'; L[g] = know(g, I[g], (100, 500, 1000, 5000, 10000)); return L

# ---- the skill pages (skill.py): new problems for each type
def skill_more():
    O = {}; s = Mn('k-count-in-coins skill')
    O['k-count-in-coins'] = [[s.many(10, 4), s.many(5, 5), s.many(1, 8), s.many(10, 8), s.many(5, 2), s.many(5, 6, draw=True), s.many(10, 5, draw=True)], [s.need(10, 3, 'A balloon'), s.need(5, 3, 'An eraser'), s.need(10, 6, 'A small ball', 1), s.need(5, 4, 'A sticker', 2), s.need(5, 6, 'A pencil', 1), s.need(10, 2, 'A card', draw=True)], []]
    s = Mn('g1-choose skill')
    O['g1-choose-notes-and-coins'] = [[], [s.sets([[25, 10], [10, 10, 5], [25, 25]], 25), s.sets([[50, 10], [25, 25, 25], [50, 25, 5]], 80), s.sets([[1000, 100], [500, 500, 100], [500, 500, 500]], 1500), s.sets([[500, 100, 100], [500, 100], [1000]], 600), s.exact([25, 10]), s.exact([500, 100, 100]), s.exact([50, 10, 5])], []]
    for g, F in (('k-recognise-coins', (1, 5, 10, 25, 50)), ('k-recognise-notes-us-dollars-cents', (100, 500, 1000, 5000, 10000))):
        s = Mn(g + ' skill'); a, b, c, d, e = F
        O[g] = [[s.find([b, d, a], 0), s.find([e, c, b], 0), s.find([d, a, b, c], 0), s.find([a, e, d, b], 1), s.draw1(c), s.draw1(a)], [s.howm([b, a, b, b], b), s.howm([d, c, d, a, d], d), s.howm([a, e, c, a, b, a], a), s.howm([c, b, c, c, e, c], c), s.draw1(d, 3), s.draw1(a, 4)], [s.most([b, c]), s.most([a, e, b]), s.most([d, a, c]), s.most([c, d, b], least=True), s.most([e, a, d], least=True)]]
    return O
