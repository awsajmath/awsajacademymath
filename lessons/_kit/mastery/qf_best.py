"""Mastery Practice: the better unit and the best estimate (inches or feet, cm or m, g or kg, mL or L, seconds, minutes or hours).
2 problems circle a card, 2 match things to their sizes with lines (the student draws the lines)."""
from qf_base import *

# unit words: (the unit, a thing that is 1 of it, small or big), then things with a true size
U = {
    'inches': dict(q='About how long is {a}?', small=('inches', '1 inch is about 2 fingers wide.', 'short'), big=('feet', '1 foot is about as long as a big shoe.', 'long'), k='ruler', nm='Inches or feet?',
        S=[('a pencil', 7), ('an eraser', 2), ('a spoon', 6), ('a crayon', 3), ('a toothbrush', 8), ('a key', 2), ('a paper clip', 1)], B=[('a door', 7), ('a bed', 6), ('a classroom', 30), ('a car', 15), ('a school bus', 40), ('a rug', 9)]),
    'cm': dict(q='About how long is {a}?', small=('cm', '1 cm is about 1 finger wide.', 'short'), big=('m', '1 m is about 1 big step.', 'long'), k='ruler', nm='cm or m?',
        S=[('a pencil', 17), ('an eraser', 4), ('a spoon', 15), ('a crayon', 8), ('a key', 5), ('a toothbrush', 18), ('a book', 30)], B=[('a car', 4), ('a bus', 12), ('a classroom', 9), ('a bed', 2), ('a swimming pool', 25), ('a playground', 50)]),
    'g': dict(q='About how heavy is {a}?', small=('g', '1 g is about 1 paper clip.', 'light'), big=('kg', '1 kg is about 1 big bag of sugar.', 'heavy'), k='scale', nm='g or kg?',
        S=[('an apple', 150), ('a pencil', 5), ('an egg', 60), ('a spoon', 40), ('a key', 10), ('a banana', 120), ('a tennis ball', 58)], B=[('a cat', 4), ('a bike', 12), ('a chair', 5), ('a melon', 3), ('a big bag of rice', 10), ('a child', 25)]),
    'mL': dict(q='About how much does {a} hold?', small=('mL', '1 mL is about 20 drops.', 'small'), big=('L', '1 L is about 1 big water bottle.', 'big'), k='jug', nm='mL or L?',
        S=[('a spoon', 5), ('a glass', 250), ('a mug', 300), ('a juice can', 330), ('a medicine cup', 20), ('a tea cup', 150)], B=[('a bucket', 10), ('a bath', 150), ('a fish tank', 60), ('a kitchen sink', 15), ('a big pot', 5), ('a water tank', 1000)]),
}
def cards(o, on=None, y=20, z=22):
    n = len(o); w = min(200 / n, 190); s = ''
    for i, t in enumerate(o):
        x = 110 + (i - (n - 1) / 2) * w; zz = min(z, (w - 20) / len(t) / .54); s += rect_(x - w / 2 + 5, y, w - 10, 46, r=8) + tx(round(x, 1), round(y + 23 + zz * .36, 1), t, round(zz, 1))
        if i == on: s += f'<ellipse cx="{f1(x)}" cy="{y + 23}" rx="{f1(w / 2 - 1)}" ry="29" fill="none" stroke="{RE}" stroke-width="3.5"/>'
    return svg(y + 66, s)
def match(L, R_, lines=(), H=130):
    n = len(L); g = H / n; s = ''; xl, xr = 100, 134
    for i, (t, u) in enumerate(zip(L, R_)):
        c = g * (i + .5)
        for x, w, q in ((2, 96, t), (136, 82, u)): z = min(17, (w - 8) / len(q) / .53); s += rect_(x, c - 16, w, 32, r=6, k=1.8) + tx(x + w / 2, round(c + z * .36, 1), q, round(z, 1))
        s += f'<circle cx="{xl + 4}" cy="{f1(c)}" r="3.5" fill="#111"/><circle cx="{xr - 4}" cy="{f1(c)}" r="3.5" fill="#111"/>'
    for i, j in lines: s += ln(xl + 4, g * (i + .5), xr - 4, g * (j + .5), RE, 3)
    return svg(H, s)
def lineup(k, pts, steps, ans, h, show=None):
    """the tool's own line with small things on the left and big things on the right"""
    n = len(pts); L = [[i + 1, p[0], p[1], 'oygap'[i % 5]] + ([i % 2] if n > 3 else []) for i, p in enumerate(pts)]
    return dict(k=k, task=dict(t='line', a=0, b=n + 1, tick=1e9, pts=L, hops=[], steps=steps, ans=[ans], h=h, show=show or ans))
bare = lambda t: t.split(' ', 1)[1]

def unitT(u, r):
    D = U[u]; S, B = list(D['S']), list(D['B']); r.shuffle(S); r.shuffle(B); sm, bg = D['small'], D['big']; k = D['k']; one = lambda n, w: f'{co(n)} {w[:-2] if w == "inches" and n == 1 else w}'
    base = dict(inches=dict(unit='in', length=12, start=0, end=6), cm=dict(unit='cm', length=15, start=0, end=8), g=dict(mode='dial', value=5, max=10, step=1, unit='kg'), mL=dict(value=1, max=2, step=1, unit='L'))[u]
    cv = lambda: ([f'Show the class something that is 1 {"inch" if u == "inches" else sm[0]}. {sm[1]}', f'{bg[1]}', 'Think of the real thing. Pick the unit.'], ['Draw the thing small or big.', f'Small: {sm[0]}. Big: {bg[0]}.', 'Circle the size that makes sense.'])
    def tool(L, ans, h): return dict(lineup(k if k != 'ruler' else 'timeline', [(bare(t), a) for t, a in L], [dict(say=f'[o:{sm[0]}] {"is" if len(sm[0]) < 3 else "are"} for {sm[2]} things. {sm[1]}', p=0, j=0), dict(say=f'[g:{bg[0]}] {"is" if len(bg[0]) < 3 else "are"} for {bg[2]} things. {bg[1]}', p=0, j=0), dict(say=f'Think of the real size. [a:{ans}].', p=len(L), j=0, why='The number is not enough. We need the right unit.', echo='*Think* of the real thing.')], ans, h), **({} if k == 'ruler' else base))
    def cir(done=0):
        x = len(S) >= len(B) if abs(len(S) - len(B)) > 0 else r.random() < .5; t, n = (S if x else B).pop(); ok, no = one(n, sm[0] if x else bg[0]), one(n, bg[0] if x else sm[0]); o = [ok, no]; r.shuffle(o); w = sm if x else bg; q = D['q'].format(a=t)
        big_ = {'short': 'long', 'light': 'heavy', 'small': 'big'}[sm[2]]; pic, key = cards(o), cards(o, o.index(ok))
        return make(q + ' Circle.', [f'{cap(t)} is [[{w[2]}]]', f'For {w[2]} things we use [[{w[0]}]]', f'Circle: [[{ok}]]'], ok, [tool([(t, ok)], ok, cap(bare(t)) + ':')], (f'I think of a real {bare(t)}. / {w[1]}', f'{cap(t)} is about [{ok}].' if u != 'mL' else f'{cap(t)} holds about [{ok}].'), cv(), done, pic, key, ok, [pic, key])
    def mat(done=0):
        L = [S.pop() + (sm[0],), B.pop() + (bg[0],)]; z = S if len(S) >= len(B) else B; far = lambda p: all(max(p[1], q[1]) >= 2.5 * min(p[1], q[1]) for q in L if q[2] == (sm if z is S else bg)[0])
        if not any(map(far, z)): z = B if z is S else S
        i = next(i for i, p in enumerate(z) if far(p)); L.append(z.pop(i) + ((sm if z is S else bg)[0],)); T_ = [(t, one(n, w)) for t, n, w in L]; assert len({a for _, a in T_}) == 3
        r.shuffle(T_); o = T_[:]
        while [a for _, a in o] == [a for _, a in T_]: r.shuffle(o)
        left, right = [bare(t) for t, _ in T_], [a for _, a in o]; J = [(i, right.index(a)) for i, (_, a) in enumerate(T_)]; pic, key = match(left, right), match(left, right, J); A = ', '.join(f'{bare(t)}: {a}' for t, a in T_)
        rk = lambda z: (z[1].split(' ')[-1] != sm[0], int(z[1].split(' ')[0].replace(',', '')))
        return make(f'Draw a line from each thing to its {dict(inches="length", cm="length", g="mass", mL="capacity")[u]}.', [f'Find the {sm[2]} things. Use [[{sm[0]}]]', f'Find the {bg[2]} things. Use [[{bg[0]}]]', f'Check: [[{left[0]}: {T_[0][1]}]]'], A, [tool(sorted(T_, key=rk), A, 'Match:')], (f'I think of the real things. / {cap(sm[0])} for {sm[2]} things. {cap(bg[0])} for {bg[2]} things.' if len(sm[0]) > 2 else f'I think of the real things. / {sm[1]}', f'The {left[0]} goes with [{T_[0][1]}].'), cv(), done, pic, key, f'{left[0]}: {T_[0][1]}', [pic, key])
    t, n = S.pop(); t2, n2 = B.pop(); ok, no = one(n, sm[0]), one(n, bg[0]); big_ = bg[2]
    ch = chart(D['nm'], D['q'].format(a=t), [(f'{cap(sm[2])} things', f'For {sm[2]} things use {{b:{sm[0]}}}. {sm[1]}', svg(130, tx(110, 58, bare(t), 22) + big(ok, 26, 74, BL))), (f'{cap(bg[2])} things', f'For {bg[2]} things use {{o:{bg[0]}}}. {bg[1]}', svg(130, tx(110, 58, bare(t2), min(22, round(200 / len(bare(t2)) / .54, 1))) + big(one(n2, bg[0]), 26, 74, OR))), ('Pick the size', f'Think of a real {bare(t)}. It is {{b:{sm[2]}}}. {{y:{ok}}} {{g:✓}}', cards([ok, no], 0, 34))], f'The number is the same, but the unit is not. {cap(no)} is much too {dict(short="long", light="heavy", small="big")[sm[2]]} for {t}.', f'“{cap(t)} is {sm[2]}, so I use {sm[0]}.”')
    m2 = [mat(), mat()]          # first: they need sizes that are far apart
    return typ(D['nm'], ch, [cir(1), cir(), cir(), cir()] + m2, [])

def lessons(): return {}          # used by the other files
