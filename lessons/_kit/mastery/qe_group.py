"""Mastery Practice: a half, a third, a fourth, three fourths of a group, and the whole when we know a part (Kindergarten, Grade 1, Grade 4).
N = the whole, n = how many equal groups, k = how many of them, e = in each group. On each back page 2 plain pictures are read and the
student draws 2 (shares counters on plates, cuts a bar)."""
from qe_kit import *

M_ = '−'
def grid_(c, w, h):
    """the best rows for c counters in a w by h box: (columns, radius)"""
    return max(((k, min(w / k, h / -(-c // k)) / 2 * .86) for k in range(1, c + 1)), key=lambda z: (min(z[1], 12), -abs(z[0] - 5) if c > 5 else 0))
def dots(c, x, y, w, h, fill='#fff', r=None, cx=None):
    if not c: return ''
    k, R = grid_(c, w, h); R = min(R, 12); r = r or R; k = cx or k; s = r / .86 * 2; rows = -(-c // k); o = ''
    for i in range(c):
        j = i // k; m = min(k, c - j * k); f = fill if isinstance(fill, str) else fill[i]
        o += f'<circle cx="{x + w / 2 + (i % k - (m - 1) / 2) * s:.1f}" cy="{y + h / 2 + (j - (rows - 1) / 2) * s:.1f}" r="{r:.1f}" fill="{f}" stroke="#222" stroke-width="1.7"/>'
    return o
def plates(C, H=130, cols=None, ring=(), lab=None, W=220):
    """one plate for each number in C (None = empty, to draw on)"""
    n = len(C); per = n if n < 4 else -(-n // 2); rows = -(-n // per); g = 8; w = (W - g * (per + 1)) / per if n > 1 else 120; h = (H - g * (rows + 1)) / rows; o = ''; r = min([grid_(c, w - 14, h - (28 if lab else 12))[1] for c in C if c] + [12])
    for i, c in enumerate(C):
        x = (W - w) / 2 if n == 1 else g + (i % per) * (w + g); y = g + (i // per) * (h + g)
        o += f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{min(w, h) * .28:.1f}" fill="{"#FFF7D1" if i in ring else "#fff"}" stroke="{GR if i in ring else "#222"}" stroke-width="{3.4 if i in ring else 2.2}"/>'
        if c: o += dots(c, x + 5, y + 4, w - 10, h - (24 if lab else 8), (cols or ['#fff'] * n)[i], r)
        if lab: o += tx(x + w / 2, y + h - 6, lab[i], 17)
    return svg(H, o, W)
def heap(N, H=130, cols='#fff', W=220, p=0):
    """all the counters in rows of 5 (never in the groups we ask for); more than 20: rows of 10"""
    p = p or (10 if N > 25 else 5); rows = -(-N // p); s = min(W / p, (H - 8) / rows, 29); r = s * .42; o = ''; x0 = (W - s * min(p, N)) / 2
    for i in range(N): f = cols if isinstance(cols, str) else cols[i]; o += f'<circle cx="{x0 + (i % p + .5) * s:.1f}" cy="{(H - rows * s) / 2 + (i // p + .5) * s:.1f}" r="{r:.1f}" fill="{f}" stroke="#222" stroke-width="1.8"/>'
    return svg(H, o, W)
def bar(n, k=0, y=44, h=42, lab=None, c=GY, top_='', bot='', cut=True, H=130, tc='#111', bc='#111', q=()):
    """the whole as a bar in n parts, k of them shaded; top_ over all of it, bot under the shaded part"""
    w = 200 / n; o = f'<rect x="10" y="{y}" width="200" height="{h}" fill="#fff" stroke="#222" stroke-width="2.2"/>'
    if cut:
        for i in range(n):
            o += f'<rect x="{10 + i * w:.2f}" y="{y}" width="{w:.2f}" height="{h}" fill="{c if i < k else "#fff"}" stroke="#222" stroke-width="2"/>'
            if lab: o += tx(10 + (i + .5) * w, y + h / 2 + 7, lab, min(20, w / len(str(lab)) / .62))
    br = lambda x1, x2, Y, d: f'<path d="M{x1:.1f} {Y}v{d}H{x2:.1f}v{-d}" fill="none" stroke="#222" stroke-width="1.8"/>'
    if top_: o += br(11, 209, y - 4, -8) + tx(110, y - 17, top_, 18, tc)
    if bot: x2 = 10 + k * w; o += br(11, x2 - 1, y + h + 4, 8); z = len(bot) * 9.6; o += tx(max(10 + z / 2, 10 + k * w / 2), y + h + 32, bot, 18, bc)
    return svg(H, o)

def desk(N, n, on):
    """Work here: the counters at the top, and under them the n empty plates (the ticked step) or room to draw them"""
    return svg(158, put_(heap(N, 60, p=8 if N % 10 == 0 and N > 10 else 10), 0, 0) + (put_(plates([None] * n, 96), 0, 62) if on else ''))
def first(e, n, H=130):
    """1 group is drawn, with room for the others"""
    a = plates([e] + [None] * (n - 1), H).split('<rect '); return a[0] + '<rect ' + a[1] + ('' if a[1].endswith('</svg>') else '</svg>')

class G:
    def __init__(s, slug, n, k, Ns, bars=False):
        s.slug, s.n, s.k, s.Ns, s.bars = slug, n, k, Ns, bars; s.K = slug[0] == 'k'; s.r = random.Random(slug); s.used = {}; s.who = [w for w in WHO if w != 'Omar']; s.r.shuffle(s.who); s.st = 0
        s.a = 'half' if n == 2 else 'a ' + ONE[n] if k == 1 else fw(k, n); s.F = s.a if s.K else f'{k}/{n}'
    def num(s, kind, lo=0, hi=999):
        """the next number for this kind of question: small ones first"""
        L = s.used.setdefault(kind, [])
        if not [x for x in L if lo <= x <= hi]: S_ = s.Ns[:]; s.r.shuffle(S_); L[:] = sorted(S_[:7]) + S_[7:]
        x = next(x for x in L if lo <= x <= hi); L.remove(x); return x
    def w(s):
        if not s.who: s.who = [w for w in WHO if w != 'Omar']; s.r.shuffle(s.who)
        return s.who.pop()
    def of(s, N): return f'{cap(s.a) if s.K else s.F} of {N}'
    def fill(s, e, m=None): m = s.k if m is None else m; return [O5 if i < m else '#fff' for i in range(s.n)]
    def pics(s, N): e = N // s.n; return plates([e] * s.n, cols=s.fill(e), ring=range(s.k), lab=[str(e)] * s.n)
    def T(s, N, left=None):
        e, n, k = N // s.n, s.n, s.k; v = e * k; q = f'{cap(s.a)} of {N}'
        t = [dict(k='equalgroups', groups=n, each='?', total=N, item='counters')] if k == 1 else [dict(k='sharemat', total=N, groups=n, mode='share')]
        return t + [tab(['Look at', 'How many'], [['In all', f'{N}@0'], ['Equal groups', f'{n}@1'], ['In each group', f'{e}@2']] + [[q, f'{v}@3']], [f'We have {{{N}}} in all.', f'{cap(many(n))} are {n} equal groups. Make |{n} groups|.', f'Share 1 at a time. Each group has ~{e}~.', (f'{q} is [{v}]' if k == 1 else f'Count {k} groups: {" + ".join([str(e)] * k)} = [{v}]') + f'. // The groups are equal. // {q} is *{v}*.'], [q + ':', str(v)], v, hl=[0, 1, 2, 3])]
    def sm(s, N): return [f'{s.k}/{s.n} of {N} =', str(N // s.n * s.k), '']
    def cv(s, N): e = N // s.n; return ([f'Take {N} counters and {s.n} plates.', 'Put 1 on each plate. Go on until no counters are left.', f'Count the counters on {pl(s.k, "plate")}.'], [f'Draw {s.n} circles.', f'Draw {N} dots. Put 1 in each circle, again and again.', f'Count the dots in {pl(s.k, "circle")}.'])
    def H(s, N, u=''): e = N // s.n; return [f'Draw the plates: [[{s.n}]]', f'Share: [[{e}]] each', f'Count {pl(s.k, "group")}: ' + (f'{" + ".join([str(e)] * s.k)} = ' if s.k > 1 else '') + f'[[{e * s.k}]]{" " + u if u and not s.K else ""}']
    def sy(s, N, u=''): return (f'{cap(s.a)} means {s.k} of {s.n} equal groups. / I share {N}.', f'{cap(s.a)} of {N} is [{N // s.n * s.k}].' + (f' / [{N // s.n * s.k}] {u}.' if u else ''))
    def find(s, N, done=0, draw=False):
        v = N // s.n * s.k; e = N // s.n
        q = f'Draw {N} counters on the {s.n} plates. Put the same on each plate. Find {s.F} of {N}.' if draw else f'Find {s.F} of {N}.'
        A = f'{v}. Each plate has {e}.' if draw else str(v); emp = plates([None] * s.n)
        return mk(q, s.H(N), A, v, s.T(N), s.sy(N), s.cv(N), emp if draw else heap(N), s.pics(N), (emp if draw else heap(N, 150), s.pics(N)), done, sm=s.sm(N)) | dict(w=None if draw else (desk(N, s.n, 0), desk(N, s.n, 1)))
    ST = [('{A} has {N} dates. {A} eats {f} of them. How many dates does {A} eat?', 'dates'), ('There are {N} children in a room. {F} of them are girls. How many girls are there?', 'girls'), ('{A} has {N} stickers. {A} gives away {f} of them. How many stickers does {A} give?', 'stickers'),
          ('There are {N} apples in a box. {F} of them are red. How many apples are red?', 'red apples'), ('{A} has {N} toy cars. {F} of them are blue. How many cars are blue?', 'blue cars'), ('A shop has {N} balls. The shop sells {f} of them. How many balls does the shop sell?', 'balls'), ('There are {N} birds in a tree. {F} of them fly away. How many birds fly away?', 'birds')]
    def story(s, N, done=0, draw=False):
        t, u = s.ST[s.st % 7]; s.st += 1; f = s.F; v = N // s.n * s.k; A = s.w() if '{A}' in t else ''; u1 = u if v != 1 else {'dates': 'date', 'girls': 'girl', 'stickers': 'sticker', 'red apples': 'red apple', 'blue cars': 'blue car', 'balls': 'ball', 'birds': 'bird'}[u]
        if s.K: t = t.replace(' in a room', '').replace('{A} eats {f} of them', '{A} eats {f}')
        q = t.format(A=A, N=N, f=f, F=cap(f)) + (' Draw it.' if draw else ''); a = heap(N) if not draw else ''
        return mk(q, s.H(N, u1), f'{v} {u1}', v, s.T(N), s.sy(N, u1), s.cv(N), a, s.pics(N), (heap(N, 150), s.pics(N)), done, sm=s.sm(N), big=not s.K) | dict(w=None if draw else (desk(N, s.n, 0), desk(N, s.n, 1)))
    # ---- the whole from a part
    def Tw(s, N):
        e, n, k = N // s.n, s.n, s.k; v = e * k; F_ = f'{k}/{n}'
        return [dict(k='fracamount', total='?', num=k, den=n, answer=N, unknown='whole'), dict(k='barmodel', mode='equal', groups=n, each=e, total='?', answer=N) if k == 1 or N > 40 else dict(k='equalgroups', groups=n, each=e, total='?', item='counters'),
                tab(['Look at', 'How many'], [[('1 group' if not s.bars else 'We know: ' + pl(k, 'part')), f'{v}@0']] + ([['1 part', f'{e}@1']] if k > 1 else []) + [['Equal ' + ('parts' if s.bars else 'groups') + ' in all', f'{n}@{2 if k > 1 else 1}'], ['The whole', f'{N}@{3 if k > 1 else 2}']],
                    [f'{cap(s.a)} is {{{v}}}.'] + ([f'{k} parts are {v}. 1 part is |{v} ÷ {k} = {e}|.'] if k > 1 else []) + [f'The whole has ~{n}~ equal {"parts" if s.bars else "groups"}.', (f'{n} × {e}' if s.bars or n * e > 24 else ' + '.join([str(e)] * n)) + f' = [{N}]. // All the {"parts" if s.bars else "groups"} together make the whole. // The whole is *{N}*.'], ['The whole:', str(N)], N, hl=list(range(4 if k > 1 else 3)))]
    def smw(s, N): return [f'{s.k}/{s.n} of a number is {N // s.n * s.k}. Find the number.', str(N), '']
    def Hw(s, N, u='', b=False):
        e = N // s.n; z = f' {u}' if u else ''
        add = f'{s.n} × {e}' if s.bars else ' + '.join([str(e)] * s.n)
        if s.bars or b: return [f'Count the parts: [[{s.n}]]', 'Find 1 part: ' + (f'{e * s.k} ÷ {s.k} = ' if s.k > 1 else '') + f'[[{e}]]', f'Find the whole: {add} = [[{N}]]{z if s.bars else ""}']
        return [f'Look at 1 group: [[{e}]]', f'Draw the groups: [[{s.n}]]', f'Count all: {"" if s.K else add + " = "}[[{N}]]{z}']
    def syw(s, N, u=''): e = N // s.n; return ((f'{s.k} parts are {e * s.k}, / so 1 part is {e}.' if s.k > 1 else f'1 {"part" if s.bars else "group"} is {e}. / There are {s.n} equal {"parts" if s.bars else "groups"}.'), f'The whole is [{N}]{" " + u if u else ""}.')
    def cvw(s, N): e = N // s.n; return ([f'Take {s.n} plates.' , f'Put {e} counters on each plate.', 'Count all the counters.'], [f'Draw a bar with {s.n} equal parts.', f'Write {e} in each part.', 'Add all the parts.'])
    def keyw(s, N, u=''):
        e = N // s.n; return bar(s.n, s.k, lab=str(e), c='#FFC98A', top_=f'{N}{u}', tc=BL, bot=f'{e * s.k}{u}', bc=OR) if s.bars or u else plates([e] * s.n, cols=s.fill(e), ring=range(s.k), lab=[str(e)] * s.n)
    def whole(s, N, done=0, draw=False):
        e = N // s.n; v = e * s.k; z = s.bars
        if draw: q = f'{cap(s.a) if s.K else s.F} of a number is {v}. ' + (f'Cut the bar and find the number.' if z else f'Draw all the groups and find the number.'); a = bar(s.n, cut=False, y=48) if z else plates([None] * s.n)
        elif z: q = f'{s.F} of a number is {v}. Find the number.'; a = bar(s.n, s.k, bot=str(v), top_='?')
        else: q = f'This is {s.F} of the counters. How many are in the whole group?'; a = plates([v])
        A = str(N) if not draw else f'{N}. ' + (f'Each part is {e}.' if z else f'Draw {s.n} groups of {e}.'); f0 = a if z or draw else plates([v] + [None] * (s.n - 1))
        return mk(q, s.Hw(N), A, N, s.Tw(N), s.syw(N), s.cvw(N), a, s.keyw(N), (f0, s.keyw(N)), done, sm=s.smw(N)) | dict(w=None if z or draw else (first(v, s.n), first(v, s.n)))
    SW = [('{A} puts {v} dates in a bag. This is {f} of the dates. How many dates are there in all?', 'dates'), ('{A} has a ribbon. {F} of the ribbon is {v} cm long. How long is the ribbon?', 'cm'), ('{v} children in a class have a hat. This is {f} of the class. How many children are in the class?', 'children'),
          ('{A} walks {v} m. This is {f} of the path. How long is the path?', 'm'), ('{A} has read {v} pages. This is {f} of the book. How many pages in all?', 'pages'), ('{A} spends QR {v}. This is {f} of the money. How much money did {A} have at first?', 'QR'), ('{v} cars in a parking lot are white. This is {f} of the cars. How many cars are there?', 'cars')]
    def storyw(s, N, done=0, draw=False):
        t, u = s.SW[s.st % 7]; s.st += 1; e = N // s.n; v = e * s.k; q = t.format(A=s.w() if '{A}' in t else '', v=v, f=s.F, F=s.F) + (' Draw a bar.' if draw else '')
        un = '' if u in ('dates', 'children', 'pages', 'cars', 'QR') else ' ' + u; money = u == 'QR'; A = f'QR {N}' if money else f'{N} {u}'; k_ = bar(s.n, s.k, lab=str(e), c='#FFC98A', top_=A if money else f'{N}{un}', tc=BL, bot=f'QR {v}' if money else f'{v}{un}', bc=OR); a = bar(s.n, s.k, bot=f'QR {v}' if money else f'{v}{un}', top_='?') if not draw else bar(s.n, cut=False, y=48)
        return mk(q, s.Hw(N, '' if money else u, True) if not money else [h.replace('= [[', '= QR [[') if 'whole' in h else h for h in s.Hw(N, '', True)], A, N, s.Tw(N), s.syw(N, '' if money else u), s.cvw(N), a, k_, (a, k_), done, sm=s.smw(N))
    # ---- is it right?
    def wrong(s, N):
        """a real mistake: (what is said, why)"""
        e, n = N // s.n, s.n
        if s.k > 1: return e, f'found only 1 {ONE[n]}'
        L = [(N // m, f'made {m} groups, not {n}') for m in (2, 4, 3) if m != n and N % m == 0 and N // m != e] + ([(n, 'wrote how many groups there are')] if n != e else []) + [(e + 1, 'did not make equal groups')]
        s.wi = getattr(s, 'wi', -1) + 1; return L[s.wi % len(L)]
    def right(s, N, ok, done=0):
        who = s.w(); v = N // s.n * s.k; w, why = s.wrong(N); y = f'{cap(s.a) if s.K else cap(s.a)} of {N} is {v}.' + ('' if ok else f' {who} {why}.')
        q = f'{who} says, “{cap(s.F)} of {N} is {v if ok else w}.” Is {who} right?'
        return mk(q, [f'Do it yourself: {pl(s.k, "group")} of the {s.n} {"has" if s.k == 1 else "have"} [[{v}]]', f'Compare: {v if ok else w} and [[{v}]]', f'Is {who} right? [[{yn(ok)}]]'], f'{yn(ok)}. {y}', v, s.T(N), (f'I find {s.a} of {N} myself. / Then I compare.', f'{cap(s.a)} of {N} is [{v}]. / {who} is [{"right" if ok else "not right"}].'), s.cv(N), heap(N), s.pics(N), (heap(N, 150), s.pics(N)), done, sm=s.sm(N)) | dict(w=(desk(N, s.n, 0), s.pics(N)))
    def fix(s, N):
        who = s.w(); v = N // s.n * s.k; w, why = s.wrong(N); emp = plates([None] * s.n)
        return mk(f'{who} says, “{cap(s.F)} of {N} is {w}.” This is not right. Draw it and find the right answer.', s.H(N), f'{v}. {who} {why}.', v, s.T(N), s.sy(N), s.cv(N), emp, s.pics(N), (emp, s.pics(N)), sm=s.sm(N), big=False)
    def wrongw(s, N):
        e, n, v = N // s.n, s.n, N // s.n * s.k
        if s.k > 1: return (v * n, f'did not find 1 part first') if s.r.random() < .5 or v % n else (v // n * s.k, f'found {s.F} of {v}')
        return (v // n, f'made the number smaller') if v % n == 0 and v != n else (v + n, f'added {n}. There are {n} {"parts" if s.bars else "groups"} of {v}')
    def rightw(s, N, ok, done=0):
        who = s.w(); e = N // s.n; v = e * s.k; w, why = s.wrongw(N); a = bar(s.n, s.k, bot=str(v), top_='?') if s.bars else plates([v])
        return mk(f'{s.F} of a number is {v}. {who} says the number is {N if ok else w}. Is {who} right?', ['Do it yourself: ' + (f'{v} ÷ {s.k} = [[{e}]], ' if s.k > 1 else '') + (f'{s.n} × {e}' if s.bars else ' + '.join([str(e)] * s.n)) + f' = [[{N}]]', f'Compare: {N if ok else w} and [[{N}]]', f'Is {who} right? [[{yn(ok)}]]'], f'{yn(ok)}. The number is {N}.' + ('' if ok else f' {who} {why}.'), N, s.Tw(N), (s.syw(N)[0], f'The whole is [{N}]. / {who} is [{"right" if ok else "not right"}].'), s.cvw(N), a, s.keyw(N), (a, s.keyw(N)), done, sm=s.smw(N)) | dict(w=(None if s.bars else first(v, s.n), s.keyw(N)))
    def fixw(s, N):
        who = s.w(); v = N // s.n * s.k; w, why = s.wrongw(N); a = bar(s.n, cut=False, y=48) if s.bars else plates([None] * s.n)
        return mk(f'{s.F} of a number is {v}. {who} says the number is {w}. This is not right. Draw it and find the number.', s.Hw(N), f'{N}. {who} {why}.', N, s.Tw(N), s.syw(N), s.cvw(N), a, s.keyw(N), (a, s.keyw(N)), sm=s.smw(N), big=False)
    # ---- recognize: do the groups show halves?
    def shows(s, C, done=0, say=False, eq=False):
        n = len(C); same = len(set(C)) == 1; ok = same and (eq or n == s.n); N = sum(C); who = s.w() if say else ''; h = many(s.n) if not eq else 'equal groups'
        why = f'There are {n} equal groups of {C[0]}.' if same else f'The groups are not equal: {ands([str(c) for c in C])}.'
        q = (f'{who} says, “Each plate has {s.a} of the counters.” Is {who} right?' if not eq else f'{who} says, “The groups are equal.” Is {who} right?') if say else (f'Do the plates show {h}? Write yes or no.' if not eq else 'Are the groups equal? Write yes or no.'); sh = yn(ok)
        cc = [B5 if same else O5 if c == max(C) else '#9BD0A0' for c in C]; k_ = plates(C, cols=cc, lab=[str(c) for c in C])
        t = [tab(['Plate', 'Counters'], [[str(i + 1), f'{c}@1'] for i, c in enumerate(C)] + [['Equal?', f'{yn(same).lower()}@2']], ['Look at the {plates}. Count the counters on each one.', f'The plates have |{ands([str(c) for c in C])}|.', f'Are they the same? ~{yn(same)}~.', f'{why} The answer is [{sh}]. // ' + (f'{cap(h)} are {s.n} equal groups.' if not eq else 'Equal groups have the same number.') + f' // {n} groups. *{"Equal" if same else "Not equal"}*.'], [f'{cap(h)}?', sh], sh, hl=[-1, list(range(n)), n, n]),
             dict(k='sorter', items=[f'{c}' for c in C], groups=['the same', 'not the same'], work=dict(do='boxes', items=[[f'word {c}', 0 if same or c == C[0] else 1, f'Plate {i + 1} has {c}'] for i, c in enumerate(C)], boxes=[f'{C[0]} counters', 'not ' + str(C[0])], ask='[Equal groups] have the same number. Count each plate.', fin=f'The answer is [{sh}].', why=why, echo=(f'{cap(h)} are <b>{s.n}</b> equal groups.' if not eq else f'<b>{"Equal" if same else "Not equal"}</b> groups.'), eq=[f'{cap(h)}?', sh], hot=0 if same else 1, ans=sh))]
        g_ = ands([str(c) for c in C]) if n < 4 else ', '.join(str(c) for c in C); H = [f'Count each: [[{g_}]]', f'Are they equal? [[{yn(same)}]]', f'Is {who} right? [[{sh}]]'] if say else [f'Count the groups: [[{n}]]', f'Count each group: [[{g_}]]', f'Write yes or no: [[{sh}]]']
        return mk(q, H, f'{sh}. {why}', sh, t, ('I count each group. / Are they equal?', f'[{sh}]. / {why}'), ([f'Take {n} plates and {N} counters.', 'Put the counters on the plates as in the picture.', 'Are the groups the same?'], [f'Draw the {n} groups.', 'Write the number under each group.', 'Are the numbers the same?']), plates(C), k_, (plates(C), k_), done) | dict(w=(None, plates(C, lab=[str(c) for c in C] if say else [str(i + 1) for i in range(n)])))
    def make(s, N, n=None, done=0):
        """draw equal groups"""
        n = n or s.n; e = N // n; emp = plates([None] * n); k_ = plates([e] * n, cols=[B5] * n, lab=[str(e)] * n)
        q = f'Draw {N} counters. Make {n} equal groups.' + ('' if s.n != n or not s.n else ''); g = f'There are {n} equal groups. Each group has [{e}].'
        t = [dict(k='equalgroups', groups=n, each='?', total=N, item='counters'), tab(['Look at', 'How many'], [['In all', f'{N}@0'], ['Groups', f'{n}@1'], ['In each group', f'{e}@2']], [f'We have {{{N}}} counters.', f'Make |{n} groups|. Put 1 in each group, again and again.', f'Each group has [{e}]. // The groups have the same number. // *{n}* equal groups of {e}.'], ['In each group:', str(e)], e, hl=[0, 1, 2])]
        return mk(q, [f'Make [[{n}]] groups', f'Put [[{e}]] in each group'], f'{n} groups with {e} in each group.', e, t, (f'I share {N} counters. / I put 1 in each group, again and again.', g), ([f'Take {N} counters and {n} plates.', 'Put 1 on each plate. Go on until no counters are left.', 'Are the groups the same?'], [f'Draw {n} circles.', f'Share {N} dots.', 'Count each circle.']), emp, k_, (emp, k_), done, sm=[f'{N} ÷ {n} =', str(e), ''])
    def refix(s, C):
        """not equal: draw them equal"""
        n, N = s.n, sum(C); e = N // n; emp = plates([None] * n, 112); two_ = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 130" aria-hidden="true">'
        p = s.make(N); a = plates(C); p['prompt'] = f'The groups are not equal. Draw the same {N} counters in {n} equal groups.'; strip = lambda v: re.sub(r'^<svg[^>]*>|</svg>$', '', v); pairs = lambda r: svg(172, tx(4, 44, 'now', 15, a='start') + '<g transform="translate(52 0)">' + strip(plates(C, 76, W=166)) + '</g>' + tx(4, 134, 'equal', 15, a='start') + '<g transform="translate(52 84)">' + strip(r) + '</g>')
        p['art'] = pairs(plates([None] * n, 88, W=166)); p['key'] = plates([e] * n, cols=[B5] * n, lab=[str(e)] * n); p['fig'] = [p['art'], pairs(plates([e] * n, 88, cols=[B5] * n, W=166))]; return p
    def each(s, N, done=0):
        """a picture of n equal groups: a fourth of N is"""
        e = N // s.n; C = [e] * s.n; k_ = s.pics(N); t = s.T(N)
        return mk(f'Complete. {s.of(N)} is ___.', [f'Count the groups: [[{s.n}]]', f'Count 1 group: [[{e}]]', f'Write: {s.a} of {N} is [[{e}]]'], e, e, t, (f'There are {s.n} equal groups. / I count 1 group.', f'{s.of(N)} is [{e}].'), s.cv(N), plates(C), k_, (plates(C), k_), done, sm=s.sm(N)) | dict(w=(None, plates(C, lab=[str(i + 1) for i in range(s.n)])))
    def colr(s, N):
        e = N // s.n * s.k; c = heap(N, cols=[O5 if i < e else '#fff' for i in range(N)])
        return mk(f'Color {s.F} of the {N} counters.', s.H(N)[:-1] + [f'Color [[{e}]] counters'], f'Color {e} counters.', e, s.T(N), s.sy(N), s.cv(N), heap(N), c, (heap(N, 150), s.pics(N)), sm=s.sm(N))
    # ---- the charts
    def P3(s, C, **k): return plates(C, 118, **k)
    def chFind(s, N, title=None, ex=None, u=''):
        n, k = s.n, s.k; e = N // n; v = e * k; h = cap(s.a)
        return chart(title or f'Find {s.a}', ex or f'Find {s.F} of {{b:{N}}}.', [('Draw the plates', f'{cap(many(n))} are {{o:{n} equal groups}}. Draw {n} plates.', s.P3([None] * n)), ('Share', f'Put 1 on each plate until all {{b:{N}}} are shared.', s.P3([e] * n, cols=[B5] * n)),
            ((f'Count {pl(k, "group")}'), (f'1 group has {{y:{e}}}. {h} of {N} is {{y:{e}}}{" " + u if u else ""}. {{g:✓}}' if k == 1 else f'{" + ".join([str(e)] * k)} = {{y:{v}}}. {h} of {N} is {{y:{v}}}{" " + u if u else ""}. {{g:✓}}'), s.P3([e] * n, cols=s.fill(e), ring=range(k), lab=[str(e)] * n))],
            f'Do not say {n}. {n} is how many <b>groups</b>. Count what is <b>in</b> {"1 group" if k == 1 else f"{k} groups"}.' if n != v else f'{"Both" if n == 2 else f"All {n}"} groups must have the <b>same</b> number.', f'“{h} of {N} is {v}.”')
    def chEach(s, N):
        n = s.n; e = N // n; h = cap(s.a)
        return chart(f'Find {s.a}', f'What is {s.a} of {{b:{N}}}?', [('Count the groups', f'There are {{b:{n} equal groups}}. They are {many(n)}.', s.P3([e] * n, lab=[str(j + 1) for j in range(n)])), ('Count 1 group', f'1 group has {{o:{e}}}.', s.P3([e] * n, cols=s.fill(e), ring=[0], lab=[str(e)] + [''] * (n - 1))),
            ('Write', f'{h} of {{b:{N}}} is {{y:{e}}}. {{g:✓}}', svg(118, tx(110, 48, f'{h} of {N}', 26) + hl(62, 62, 96, 44) + tx(110, 94, f'is {e}', 28)))], f'Do not count all the counters. {h} is only <b>1 group</b>.', f'“{h} of {N} is {e}.”')
    def chWhole(s, N, title='Find the whole', ex=None, u='', z=None):
        n, k = s.n, s.k; e = N // n; v = e * k; z = s.bars if z is None else z; A = f'{N} {u}'.strip()
        if z:
            return chart(title, ex or f'{cap(s.F)} is {{b:{v}}}. {{y:What is 1 whole?}}', [('Count the parts', f'{n} equal parts. {{b:{pl(k, "part")}}} {"is" if k == 1 else "are"} {{b:{v}}}.', bar(n, k, c=LB, bot=str(v), bc=BL, H=126)), ('Find 1 part', (f'{{b:{v}}} ÷ {k} = {{o:{e}}}. Each part is {{o:{e}}}.' if k > 1 else f'1 part is {{o:{e}}}. Each part is the same.'), bar(n, k, c=LB, lab=str(e), H=126, bot=f'{v} ÷ {k} = {e}' if k > 1 else '', bc=OR)), ('Find the whole', (f'{n} × {{o:{e}}}' if s.bars else ' + '.join([str(e)] * n)) + f' = {{y:{N}}}. {{g:✓}}', bar(n, k, c=LB, lab=str(e), top_=A, H=126, tc=GR))],
                (f'{v} is {k} parts, <b>not</b> 1 part. Find 1 part first.' if k > 1 else f'The whole is <b>bigger</b> than {v}. Do not divide {v}.'), f'“1 part is {e}. {n} parts are {A}.”')
        return chart(title, ex or f'{cap(s.F)} is {{b:{v}}}. {{y:What is 1 whole?}}', [('Look at 1 group', f'1 group has {{b:{e}}}.', s.P3([e], cols=[B5])), ('Draw the groups', f'{cap(many(n))}: {{o:{n} equal groups}}. Each group has {{b:{e}}}.', s.P3([e] * n, cols=[B5] + [O5] * (n - 1))), ('Count all', f'{" + ".join([str(e)] * n)} = {{y:{N}}}. {{g:✓}}', s.P3([e] * n, cols=[B5] + [O5] * (n - 1), lab=[str(e)] * n, ring=range(n)))],
            f'{e} is only 1 group. The whole is <b>bigger</b> than {e}.', f'“1 group is {e}. The whole is {A}.”')
    def chRight(s, N, wh=False):
        n, k = s.n, s.k; e = N // n; v = e * k; w, why = (s.wrongw if wh else s.wrong)(N); R_ = N if wh else v
        no = svg(118, tx(30, 40, 'Omar', 17) + hl(76, 16, 90, 36) + tx(121, 43, w, 26, RE) + tx(30, 96, 'Me', 17) + hl(76, 72, 90, 36) + tx(121, 99, R_, 26, BL) + tx(192, 72, '✗', 34, RE)); p = (bar(n, k, c=LB, lab=str(e), top_='?', bot=str(v), H=126) if s.bars else s.P3([e] * n, cols=[B5] + [O5] * (n - 1) if wh else s.fill(e), ring=() if wh else range(k)))
        return chart('Is it right?', f'{s.F} of a number is {v}. Omar says the number is {w}.' if wh else f'Omar says, “{cap(s.F)} of {N} is {w}.”', [('Do it yourself', ((f'{v} ÷ {k} = {{b:{e}}}. ' if k > 1 else f'1 {"part" if s.bars else "group"} is {{b:{e}}}. ') + (f'{n} × {e} = {{y:{N}}}.' if s.bars else f'{" + ".join([str(e)] * n)} = {{y:{N}}}.')) if wh else f'Share {{b:{N}}} in {{o:{n}}} equal groups. ' + (f'1 group has {{y:{e}}}.' if k == 1 else f'{k} groups have {{y:{v}}}.'), p), ('Compare', 'Look at the 2 {y:numbers}. They do not match.', no), ('Is Omar right?', f'No. {{r:Omar {why}.}}', svg(118, tx(110, 46, 'No.', 30, RE) + hl(50, 62, 120, 42) + tx(110, 93, f'It is {R_}', 25)))],
            'Find your own answer first. Then say yes or no.', f'“No. ' + (f'The number is {N}.”' if wh else f'{cap(s.a)} of {N} is {v}.”'))
    def chShow(s, e, bad, eq=False, n=None):
        n = n or s.n; C = [e] * n; h = many(n) if not eq else 'equal groups'; i = next(j for j, c in enumerate(bad) if c != bad[0])
        return chart('Find ' + h, f'Do the plates show {h}?' if not eq else 'Are the groups equal?', [('Count the groups', f'There are {{b:{n} groups}}.', s.P3([e] * n, lab=[str(j + 1) for j in range(n)])), ('Count each group', f'Each group has {{o:{e}}}.', s.P3(C, cols=[O5] * n, lab=[str(e)] * n)), ('Write yes or no', f'{n} groups, the same number: {{y:yes}}. {{g:✓}}', svg(118, hl(62, 24, 96, 46) + tx(110, 58, 'Yes', 32) + tx(110, 100, h, 22, GR)))],
            f'{ands([str(c) for c in bad])} are <b>not</b> the same, so they are not {h}.', f'“There are {n} equal groups. Each group has {e}.”')
def sub(v, y, t):
    """a picture inside another one, half as big, with a name"""
    b = re.sub(r'^<svg[^>]*>|</svg>$', '', v); x = 4 if t == 'now' else 114; return f'<g transform="translate({x} 6) scale(.46)">{b}</g>' + tx(x + 50, 74, t, 15)

def uneven(s, N, n):
    """n numbers that make N, not equal (but close)"""
    e = N // n; C = [e] * n; i, j = s.r.sample(range(n), 2); C[i] += 1; C[j] -= 1
    return C if min(C) > 0 else [c + (1 if q == i else 0) for q, c in enumerate([e] * n)]

def lessons():
    I = index(); L = {}
    def put(slug, types, ex): L[slug] = lesson(slug, types, ex, I[slug])
    for slug, n, k, Ns in (('k-find-a-half-of-a-quantity', 2, 1, range(4, 21, 2)), ('k-find-a-quarter-of-a-quantity', 4, 1, range(4, 25, 4)), ('g1-find-a-half', 2, 1, range(6, 25, 2)), ('g1-find-a-quarter', 4, 1, range(8, 33, 4)), ('g1-find-a-third', 3, 1, range(6, 28, 3)), ('g1-find-three-quarters', 4, 3, range(4, 33, 4))):
        s = G(slug, n, k, list(Ns)); d = [s.num('d', 8) for _ in range(3)]; ty = [(f'Find {s.a}', s.chFind(s.num('a')), [s.find(s.num('a'), 1), s.find(s.num('a'))], [s.find(s.num('a')), s.find(s.num('a')), s.find(d[0], draw=True), s.find(d[1], draw=True)])]
        c = s.num('b', 8, 16); ty.append(('Solve a story', s.chFind(c, 'Solve a story', f'Reem has {{b:{c}}} dates and eats {{o:{s.F}}} of them. {{y:How many does Reem eat?}}', 'dates'), [s.story(s.num('b'), 1), s.story(s.num('b'))], [s.story(s.num('b')), s.story(s.num('b')), s.story(s.num('b2', 8), draw=True), s.story(s.num('b2', 8), draw=True)]))
        if s.K:
            W = [x for x in s.Ns if x < 21]; s.Ns = W; ty.append(('Find the whole', s.chWhole(s.num('c', 0, 16), ex=None), [s.whole(s.num('c'), 1), s.whole(s.num('c'))], [s.whole(s.num('c')), s.whole(s.num('c')), s.whole(s.num('e', 8), draw=True), s.whole(s.num('e', 8), draw=True)]))
        else: ty.append(('Is it right?', s.chRight(s.num('c', 8, 24)), [s.right(s.num('c'), False, 1), s.right(s.num('c'), True)], [s.right(s.num('c'), True), s.right(s.num('c'), False), s.fix(s.num('e', 8)), s.fix(s.num('e', 8))]))
        ex = [s.find(s.num('a')), s.find(d[2], draw=True)]
        if s.K: ex[1].pop('big', None)      # 3 lines of words: a smaller picture
        put(slug, ty, ex)
    for slug, n, Ns in (('k-recognise-a-half-of-a-quantity', 2, range(4, 21, 2)), ('k-recognise-a-quarter-of-a-quantity', 4, range(4, 21, 4))):
        s = G(slug, n, 1, list(Ns)); eq_ = lambda kd: [s.num(kd, 4) // n] * n; bad = lambda kd: uneven(s, s.num(kd, 8), n); oth = 4 if n == 2 else 2
        off = lambda kd: [s.r.choice([2, 3, 4])] * (3 if n == 2 else 2)
        ty = [(f'Find {many(n)}', s.chShow(3, uneven(s, 12, n)), [s.shows(bad('a'), 1), s.shows(eq_('a'))], [s.shows(eq_('a')), s.shows(off('a')), s.make(s.num('m')), s.make(s.num('m'))]),
              (f'Find {s.a}', s.chEach(s.num('b', 8, 12)), [s.each(s.num('b'), 1), s.each(s.num('b'))], [s.each(s.num('b')), s.each(s.num('b')), s.colr(s.num('c')), s.colr(s.num('c'))])]
        x = uneven(s, 8, n); ty.append(('Is it right?', chShows(s, x), [s.shows(bad('d'), 1, True), s.shows(eq_('d'), 0, True)], [s.shows(eq_('d'), 0, True), s.shows(bad('d'), 0, True), s.refix(bad('f')), s.refix(bad('f'))]))
        put(slug, ty, [s.shows(bad('a')), s.make(s.num('m'))])
    # Grade 1: 1 half, 1 third, 1 fourth is known; Grade 4: any fraction
    s = G('g1-find-the-whole', 2, 1, []); kinds = [(2, 5), (3, 4), (4, 2), (2, 8), (3, 6), (4, 3), (2, 7), (3, 3), (4, 5), (2, 10), (3, 5), (4, 4), (2, 6), (3, 2), (4, 6), (2, 9), (3, 7), (2, 4), (3, 8), (2, 3), (4, 1)]; s.r.shuffle(kinds)
    put('g1-find-the-whole', *wholes(s, [(1, n, e) for n, e in kinds]))
    s = G('g4-find-the-whole', 2, 1, [], True); s.r = random.Random('g4-find-the-whole'); kinds = []
    for n, k in ((6, 1), (3, 2), (8, 1), (4, 3), (5, 2), (6, 5), (5, 1), (8, 3), (5, 3), (7, 2), (4, 1), (3, 2), (5, 4), (8, 5), (4, 3), (6, 1), (10, 3), (5, 2), (7, 1), (6, 5), (9, 2)):
        while True:
            e = s.r.randint(4, 12)
            if (k * e, k, n) not in [(b * c, b, a) for b, a, c in kinds] and k * e != n: break
        kinds.append((k, n, e))
    put('g4-find-the-whole', *wholes(s, kinds)); return L
def chShows(s, C):
    n, N = s.n, sum(C); e = N // n
    return chart('Is it right?', f'Omar says each plate has {s.a} of the counters.', [('Count each', f'The plates have {{b:{ands([str(c) for c in C])}}}.', s.P3(C, cols=[B5] * n, lab=[str(c) for c in C])), ('Are they equal?', 'The numbers are not the same. The groups are {r:not equal}.', svg(118, tx(110, 48, ' ≠ '.join(str(c) for c in C) if n == 2 else ', '.join(str(c) for c in C), 32, RE) + tx(110, 88, 'not equal', 24))), ('Is Omar right?', f'{{r:No.}} Equal groups of {N} have {{y:{e}}} on each plate.', s.P3([e] * n, cols=['#9BD0A0'] * n, lab=[str(e)] * n))],
        f'{n} groups are not always {many(n)}. They must be <b>equal</b>.', f'“No. The groups are not equal.”')
def wholes(s, Q):
    """the 3 types of a "find the whole" lesson; Q = (k, n, e) for each problem"""
    Q = [q for i in (0, 7, 14) for q in sorted(Q[i:i + 7], key=lambda q: q[1] * q[2])]; ev = [q for q in Q]
    def go(f, *a, **kw):
        k, n, e = ev.pop(0); s.k, s.n = k, n; s.a = 'half' if (n, k) == (2, 1) else 'a ' + ONE.get(n, '') if k == 1 else f'{k}/{n}'; s.F = f'{k}/{n}'; return f(n * e, *a, **kw)
    if s.bars: s_a = lambda: None; ONE.update({7: 'seventh', 9: 'ninth'})
    ty = [('Find the whole', go(s.chWhole), [go(s.whole, 1), go(s.whole)], [go(s.whole), go(s.whole), go(s.whole, draw=True), go(s.whole, draw=True)])]
    def st(N): v = N // s.n * s.k; return s.chWhole(N, 'Solve a story', f'Reem puts {{b:{v}}} dates in a bag. This is {{o:{s.F}}} of the dates. {{y:How many dates in all?}}', 'dates', z=True)
    ty.append(('Solve a story', go(st), [go(s.storyw, 1), go(s.storyw)], [go(s.storyw), go(s.storyw), go(s.storyw, draw=True), go(s.storyw, draw=True)]))
    # (the last type and the exit ticket take the numbers that are left; a small one makes a clear chart)
    ty.append(('Is it right?', go(s.chRight, True), [go(s.rightw, False, 1), go(s.rightw, True)], [go(s.rightw, True), go(s.rightw, False), None, None]))
    k = [(b, a, c + 1) for b, a, c in Q[1:5]]; ev.extend(k); ty[2][3][2:] = [go(s.fixw), go(s.fixw)]; return ty, [go(s.whole), go(s.whole, draw=True)]

# ---------------------------------------------------------------- the skill pages (skill.py): new problems for each type
def skill_more():
    O = {}; s = G('k-find-a-quarter skill', 4, 1, [4, 8, 12, 16, 20])
    O['k-find-a-quarter-of-a-quantity'] = [[s.find(N) for N in (8, 12, 4, 16, 20, 24)] + [s.find(N, draw=True) for N in (20, 4, 24)], [], [s.whole(N) for N in (8, 12, 20, 4, 16)] + [s.whole(N, draw=True) for N in (12, 8, 16)]]
    s = G('g1-find-a-quarter skill', 4, 1, [8, 12, 16, 20, 24, 28, 32]); O['g1-find-a-quarter'] = [[s.find(N) for N in (12, 20, 8, 24, 16, 28, 32)] + [s.find(N, draw=True) for N in (20, 24, 28)], [], []]
    s = G('k-recognise-a-quarter skill', 4, 1, [4, 8, 12, 16, 20]); O['k-recognise-a-quarter-of-a-quantity'] = [[], [s.each(N) for N in (8, 12, 4, 16, 20)] + [s.colr(N) for N in (12, 16, 20)], []]
    return O
