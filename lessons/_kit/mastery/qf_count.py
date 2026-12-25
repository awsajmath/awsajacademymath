"""Mastery Practice, Kindergarten and Grade 1: measure by counting (cubes, clips, meter sticks, cups, cubes on a balance), then compare 2 and put 3 in order."""
from qf_base import *
from qf_best import unitT
from qf_base import Dial, Jug

us = lambda n: 'pitcher' if n == 'jug' else n      # the word; the drawing keeps its code name
cnt = lambda n: ', '.join(map(str, range(1, n + 1))) if n < 7 else f'1, 2, 3 ... {n}'
def cup(x, y, w=18, h=20, full=True, col=False): return (f'<path d="M{f1(x + 2)} {f1(y + 5)}h{f1(w - 4)}l-2 {f1(h - 6)}h{f1(8 - w)}z" fill="{W5 if col else WA}"/>' if full else '') + f'<path d="M{f1(x)} {f1(y)}l3 {h}h{f1(w - 6)}l3 -{h}" fill="none" stroke="#222" stroke-width="1.9" stroke-linejoin="round"/>'
def vessel(k, cx, base, s=1, lev=0, col=False):
    """a container that stands on y = base; lev = how full (0 to 1)"""
    w, h, t = dict(glass=(40, 62, 6), jug=(54, 70, 0), bottle=(36, 88, 0), bucket=(72, 66, -8), pot=(84, 48, 0), cup=(34, 34, 4), bowl=(76, 34, -14))[k]; w, h, t = w * s, h * s, t * s; f = W5 if col else WA
    # t: how much wider the top is on each side (glass) or narrower the bottom (bucket, bowl)
    g = abs(t); a, b = w / 2, w / 2 - g; y = lambda q: base - h * q; r = lambda q: b + (a - b) * q; o = ''
    if lev: o += f'<path d="M{f1(cx - b)} {f1(base)}L{f1(cx - r(lev))} {f1(y(lev))}H{f1(cx + r(lev))}L{f1(cx + b)} {f1(base)}z" fill="{f}"/>' + ln(cx - r(lev), y(lev), cx + r(lev), y(lev), BL if col else '#111', 2)
    if k == 'bottle': o += f'<path d="M{f1(cx - w * .22)} {f1(y(1.12))}V{f1(y(.98))}Q{f1(cx - a)} {f1(y(.92))} {f1(cx - a)} {f1(y(.8))}V{f1(base)}H{f1(cx + a)}V{f1(y(.8))}Q{f1(cx + a)} {f1(y(.92))} {f1(cx + w * .22)} {f1(y(.98))}V{f1(y(1.12))}z" fill="none" stroke="#222" stroke-width="2.6" stroke-linejoin="round"/>'
    else: o += f'<path d="M{f1(cx - a)} {f1(y(1))}L{f1(cx - b)} {f1(base)}H{f1(cx + b)}L{f1(cx + a)} {f1(y(1))}" fill="none" stroke="#222" stroke-width="2.8" stroke-linejoin="round"/>'
    if k in ('jug', 'cup'): o += f'<path d="M{f1(cx + a)} {f1(y(.8))}h{f1(8 * s)}q{f1(6 * s)} 0 {f1(6 * s)} {f1(6 * s)}v{f1(h * .3)}q0 {f1(6 * s)} {f1(-6 * s)} {f1(6 * s)}h{f1(-8 * s if t == 0 else -10 * s)}" fill="none" stroke="#222" stroke-width="2.4"/>'
    if k == 'bucket': o += f'<path d="M{f1(cx - a)} {f1(y(1))}Q{f1(cx)} {f1(max(y(1.5), 6 - y(1)))} {f1(cx + a)} {f1(y(1))}" fill="none" stroke="#222" stroke-width="2"/>'
    if k == 'pot': o += ln(cx - a - 10, y(.8), cx - a, y(.8), '#222', 4) + ln(cx + a, y(.8), cx + a + 10, y(.8), '#222', 4)
    return o
# simple outline things for the scale; each stands on y = base, about 34 wide
def icon(k, cx, base, s=1, col=False):
    F = lambda c: c if col else '#fff'; p = lambda d, c='#fff', w=2: f'<path d="{d}" fill="{c}" stroke="#222" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" transform="translate({f1(cx)} {f1(base)}) scale({s})"/>'
    return {'apple': p('M0 -24C-8 -30 -17 -24 -16 -13C-15 -4 -8 0 0 -2C8 0 15 -4 16 -13C17 -24 8 -30 0 -24M0 -24Q1 -31 6 -34', F('#F28B82')), 'ball': p('M-15 -15a15 15 0 1 0 30 0a15 15 0 1 0 -30 0M-14 -20Q0 -12 14 -20M-14 -10Q0 -18 14 -10', F('#FFD18A')),
            'book': p('M-18 0V-26H18V0zM-12 -26V0M-5 -19H12M-5 -13H8', F('#A9D3F5')), 'pencil': p('M-20 -8H12L20 -4L12 0H-20zM12 -8V0M-15 -8V0', F('#FFE08A')), 'cup': p('M-12 -22L-9 0H9L12 -22zM11 -18q9 0 7 8q-2 5 -9 4', F('#CDEEDB')),
            'feather': p('M-18 -2Q-10 -16 16 -18Q8 -4 -12 -4zM-18 -2L8 -14', F('#EEE')), 'key': p('M-18 -7a7 7 0 1 0 14 0a7 7 0 1 0 -14 0M-4 -7H18V0M11 -7V-1', F('#FFE08A')), 'brick': p('M-20 0V-18H20V0zM-6 0V-9M8 -9V-18M-20 -9H20', F('#F2A45C')),
            'melon': p('M-20 -14a20 14 0 1 0 40 0a20 14 0 1 0 -40 0M0 -28Q-9 -14 0 0M0 -28Q9 -14 0 0M-12 -25Q-18 -14 -12 -3M12 -25Q18 -14 12 -3', F('#9CD6A4')), 'spoon': p('M-20 -6a8 5 0 1 0 16 0a8 5 0 1 0 -16 0M-4 -6H20', F('#DDD'), 2.4), 'bag': p('M-16 0V-24H16V0zM-7 -24Q0 -40 7 -24', F('#E6D9FB')),
            'can': p('M-11 -26V-2Q0 3 11 -2V-26Q0 -21 -11 -26Q0 -31 11 -26', F('#F8CFCA')), 'clip': p('M-12 -4H10q5 -3 0 -7H-9q-4 2 0 4H8', 'none', 2)}[k]
def balance(L=None, R=None, tilt=0, col=False, win=None, beam=True, cap_=()):
    """tilt: -1 left side down, 0 level, 1 right side down. L, R = a thing (word), a number of cubes, or None"""
    a = tilt * .16; arm = 62; X = (110 - arm, 110 + arm); Y = (48 - arm * math.sin(a), 48 + arm * math.sin(a)); o = f'<path d="M100 132L110 48L120 132z" fill="#E8E8E8" stroke="#222" stroke-width="2"/>' + rect_(84, 130, 52, 8, '#222')
    if not beam: return svg(146, o + f'<circle cx="110" cy="48" r="4" fill="#111"/>')
    o += ln(X[0], Y[0], X[1], Y[1], '#222', 5, 'stroke-linecap="round"') + '<circle cx="110" cy="48" r="4" fill="#111"/>'
    for i, k in enumerate((L, R)):
        x, y = X[i], Y[i] + 58; o += ln(x, Y[i], x - 34, y, '#777', 1.5) + ln(x, Y[i], x + 34, y, '#777', 1.5) + f'<path d="M{f1(x - 40)} {f1(y)}H{f1(x + 40)}q-6 11 -40 11t-40 -11z" fill="{LB if win == i and col else "#fff"}" stroke="#222" stroke-width="2.2"/>'
        if isinstance(k, int): o += ''.join(rect_(x + (j % 5 - min(4, k - 1 - j // 5 * 5) / 2) * 12 - 6 if k > 5 else x + (j - (k - 1) / 2) * 12 - 6, y - 12 * (j // 5 + 1) - 1, 12, 12, B5 if col else '#fff', k=1.6) for j in range(k))
        elif k and k.startswith('?'): o += rect_(x - 24, y - 30, 48, 26, '#fff', '#888', 1.5, 4)
        elif k and len(k) == 1: o += rect_(x - 15, y - 29, 30, 28, O5 if col else '#fff') + tx(round(x, 1), round(y - 9, 1), k, 18)
        elif k: o += icon(k, x, y - 1, 1, col)
    return svg(146, o)

# ------------------------------------------------------------------ count to measure
class Count(Dev):
    """how: cube, clip, stick (1 m), tall, cups, mass"""
    def __init__(s, how, kinds, unit=None, top=10): s.t, s.kinds, s.top = how, kinds, top; s.unit = unit or dict(cube='cube', clip='paper clip', tall='cube', cups='cup', mass='cube', stick='m')[how]; s.big = how in ('tall', 'mass')
    def n(s, v): return s.kinds[(v * 5 + v // 3) % len(s.kinds)]
    @property
    def ref(s): return 'The capacity' if s.t == 'cups' else 'The mass' if s.t == 'mass' else 'The height' if s.t == 'tall' else 'The length'
    def say(s, v): return f'{v} m' if s.unit == 'm' else pl(v, s.unit)
    def ask(s, v):
        n = us(s.n(v)); return {'cups': f'How many cups fill the {n}?', 'mass': f'How many cubes balance the {n}?', 'tall': f'How many cubes tall is the {n}?', 'stick': f'How many meters long is the {n}?', 'clip': f'How many paper clips long is the {n}?'}.get(s.t, f'How many cubes long is the {n}?')
    def askd(s, v):
        n = us(s.n(v)); return {'cups': f'{v} cups fill the {n}. Color the cups.', 'mass': f'The mass of the {n} is {pl(v, "cube")}. Draw the cubes.', 'tall': f'Color a tower that is {pl(v, "cube")} tall.', 'stick': f'Draw a line {v} m long. Each stick is 1 m.'}.get(s.t, f'Draw a line {s.say(v)} long.')
    def pic(s, v, col=False, hint=False, k=None):
        n = k or s.n(v)
        if s.t in ('cube', 'clip', 'stick'):
            if s.t == 'stick': return sticks(v, n, col, s.top, hint)
            return cubes(v, [(v, n if n in ('pencil', 'crayon', 'line', 'ribbon') else 'stick', '')], col=col, nums=hint, clip=s.t == 'clip', L=s.top, u=None if s.t == 'cube' else 204 / s.top)
        if s.t == 'tall': return towers([v], col, hint, 150) if k != 'slots' else towers([v], col, slots=s.top, H=150)
        if s.t == 'cups': return cupsP(n, v, col, hint)
        return balance(n, v, 0, col)
    def blank(s, v=5):
        if s.t in ('cube', 'clip'): return svg(75, '<circle cx="8" cy="20" r="4" fill="#111"/>' + re.sub(r'</?svg[^>]*>', '', cubes(s.top, [], clip=s.t == 'clip', L=s.top)).join(['<g transform="translate(0 34)">', '</g>']))
        if s.t == 'stick': return sticks(0, 'line', False, s.top)
        if s.t == 'tall': return towers([0], slots=s.top, H=150)
        if s.t == 'cups': return cupsP(s.n(v), 0, False, slots=s.top)
        return balance(s.n(v), None, 0)
    def key(s, v): return s.pic(v, True)
    def draw(s, v, done=0):
        p = super().draw(v, done); b = s.blank(v); k = s.keyd(v); p['art'] = b; p['key'] = k; p['fig'] = [b, k]; return p
    def keyd(s, v): return cubes(s.top, [(v, 'line', '')], col=True, on=v, nums=True, clip=s.t == 'clip', L=s.top) if s.t in ('cube', 'clip') else sticks(v, 'line', True, s.top, True) if s.t == 'stick' else towers([v], True, slots=s.top, H=150) if s.t == 'tall' else cupsP(s.n(v), v, True, slots=s.top) if s.t == 'cups' else balance(s.n(v), v, 0, True)
    self_ = 'Count it yourself'
    def beside(s, v): return us(s.n(v))
    def how(s, v): return [{'cups': 'Is it full? [[Yes]]', 'mass': 'Is it level? [[Yes]]'}.get(s.t, 'Start together? [[Yes]]'), f'Count the {s.w1()}s: [[{cnt(v)}]]', f'Write the number: [[{s.say(v)}]]']
    def right(s, v, who, ok, done=0):
        p = super().right(v, who, ok, done)
        if done: p['art'] = s.pic(v, False, True)
        return p
    def howd(s, v): return [f'Count to {v}: [[{cnt(v)}]]', {'cups': 'Color', 'tall': 'Color', 'mass': 'Draw'}.get(s.t, 'Draw the line above') + f' [[{s.say(v)}]]']
    def first(s, v): return f'I touch each {s.w1()} and count. / {cnt(v)}.'
    def firstd(s, v): return f'I count to {v}. / {cnt(v)}.'
    def w1(s): return 'stick' if s.t == 'stick' else 'clip' if s.t == 'clip' else s.unit
    def nl(s, v, A=None, h='How many:'): A = A or s.say(v); return nline(0, max(10, v), 1, [[0, '0', None, 'y'], [v, str(v), None, 'g']], [[0, v, A, 'o']], [(f'Start at [y:0].', 1, 0), (f'Count each {s.w1()}: [o:{cnt(v)}].', 2, 1), (f'It is [a:{A}].', 2, 1, 'The last number tells how many.', f'There are *{A}*.')], A, h)
    def tools(s, v): return [s.nl(v)]
    def cv(s, v): return ({'cups': ['Take a cup and a container.', f'Pour in 1 cup at a time. Count: {cnt(v)}.', 'Stop when it is full.'], 'mass': ['Put the thing on a balance.', f'Put on 1 cube at a time. Count: {cnt(v)}.', 'Stop when it is level.']}.get(s.t, ['Take the real things.', f'Put them in a row with no gaps. Count: {cnt(v)}.', 'Say the last number.']), [f'Point to each {s.w1()}.', f'Count: {cnt(v)}.', f'Write {v}.'])
    def wrong(s, v): return (s.say(v + 1), f'WHO counted 1 {s.w1()} two times.') if v % 2 and v < s.top else (s.say(v - 1), f'WHO missed 1 {s.w1()}.') if v > 2 else None
    def good(s, v): return f'I also count {v}.'
    def claim(s, v, who, said): n = us(s.n(v)); return f'{who} says ' + {'cups': f'{said} fill the {n}', 'mass': f'{said} balance the {n}', 'tall': f'the {n} is {said} tall'}.get(s.t, f'the {n} is {said} long') + f'. Is {who} right?'
    def fix(s, v, who, done=0):
        w = v + 1 if v < s.top and v % 2 or v < 3 else v - 1; n = s.n(v); p = s.draw(v, done); t = s.t
        q = {'cups': f'{v} cups fill the {us(n)}. {who} colors {w}. Color the right cups.', 'mass': f'The mass of the {n} is {pl(v, "cube")}. {who} draws {w}. Draw the right cubes.', 'tall': f'{who} wants a tower {pl(v, "cube")} tall. This tower is wrong. Color the right tower.'}.get(t, f'{who} wants a line {s.say(v)} long. This line is wrong. Draw the right line.')
        p['prompt'] = q
        if t == 'tall': p['art'] = towers([w, None], slots=s.top, H=150, names=('wrong', 'right')); p['art'] = twoT(w, None, s.top); p['key'] = twoT(w, v, s.top, True)
        elif t == 'cups': p['art'] = cupsP(n, w, False, slots=s.top, row2=True); p['key'] = cupsP(n, w, True, slots=s.top, row2=v)
        elif t == 'mass': p['art'] = balance(n, None, 0)
        elif t == 'stick': p['art'] = sticks(w, 'line', False, s.top, all_=True); 
        else: p['art'] = cubes(s.top, [(w, 'line', ''), (0, 'none', '')], clip=t == 'clip', L=s.top); p['key'] = cubes(s.top, [(w, 'line', ''), (v, 'line', '')], col=True, on=v, clip=t == 'clip', L=s.top)
        p['fig'] = [p['art'], p['key']]; return p
    def whypic(s, v): return s.pic(v, True, True)
    def chart(s, v):
        A = s.say(v); n = s.n(v); w = s.w1(); T0 = {'cups': ('Is it full?', f'Fill the {us(n)} with {{b:cups}} of water. Stop when it is {{b:full}}.'), 'mass': ('Is it level?', f'Put {{b:cubes}} on until the 2 sides are {{y:level}}.'), 'tall': ('Start together?', f'Yes. Both start at the {{b:ground}}. There are {{b:no gaps}}.')}.get(s.t, ('Start together?', f'Yes. The {w}s and the {s.beside(v)} {{b:start together}}. There are no gaps.'))
        c = [(*T0, s.pic(v, True)), (f'Count the {w}s', f'Touch each one. Count: {{o:{cnt(v)}}}.', s.pic(v, True, True)), ('Write the number', f'The last number is {{y:{v}}}. It is {{y:{A}}}. {{g:✓}}', svg(130, big(A, 34, 44)))]
        return chart({'cups': 'Count the cups', 'mass': 'Count the cubes on the scale', 'tall': 'How tall is it?', 'stick': 'Count the meter sticks'}.get(s.t, 'How long is it?'), s.ask(v), c, f'Count each {w} 1 time only.' if s.t in ('cups', 'mass') else f'The {w}s must touch. A gap makes the answer wrong.', f'“{cnt(v)}. It is {A}.”')
def twoT(w, v, top, col=False):
    u = 11.5; o = ln(8, 128, 212, 128, '#222', 2.5)
    for cx, k, nm in ((60, w, 'wrong'), (160, v, 'right')): o += ''.join(rect_(cx - 8, 128 - (j + 1) * u, 16, u, (B5 if col else '#999') if j < (k or 0) else '#fff', k=1.5) for j in range(top)) + tx(cx, 145, nm, 15, '#111', 'middle', 400)
    return svg(150, o)
def sticks(v, n, col=False, top=6, nums=False, all_=False):
    s = 204 / top; o = ''; m = v if n != 'line' and v else top
    if v: o += thing('line' if n == 'line' else 'x', 8, 4, v * s, 26, col)
    else: o += '<circle cx="8" cy="18" r="4" fill="#111"/>'
    for i in range(m): x = 8 + i * s; o += rect_(x, 38, s, 20, (B5 if i < v else '#fff') if col else '#fff', k=1.8) + tx(round(x + s / 2, 1), 53, '1 m', 13) + (tx(round(x + s / 2, 1), 76, str(i + 1), 16, OR) if nums and i < v else '')
    return svg(82 if nums else 64, o)
def cupsP(n, v, col=False, nums=False, slots=0, row2=None):
    H = 130; o = vessel(n, 46, 116, .92, 0 if slots and not col else .9 if v else 0, col); m = slots or v; per = 5
    if row2 is not None:
        o = vessel(n, 34, 110, .72)
        for r, (k, nm) in enumerate(((v, 'wrong'), (row2 if row2 is not True else 0, 'right'))):
            for i in range(slots): o += cup(84 + (i % 5) * 26, 4 + r * 66 + (i // 5) * 26, 18, 20, i < k, col)
        return svg(H, o + tx(80, 62, 'wrong', 12, '#555', 'end', 400) * 0)
    for i in range(m): x, y = 96 + (i % per) * 24, (18 if m > 5 else 46) + (i // per) * 44; o += cup(x, y, 20, 24, i < v, col) + (tx(x + 10, y + 38, str(i + 1), 13, OR) if nums else '')
    return svg(H, o)

# ------------------------------------------------------------------ 2 of them: which one, how many more, draw the other
W_ = dict(cube=('longer', 'shorter'), clip=('longer', 'shorter'), stick=('longer', 'shorter'), tall=('taller', 'shorter'), cups=('more', 'less'), mass=('heavier', 'lighter'))
def two(t, a, b, col=False, B=True, nums=False, top=10):
    if t in ('cube', 'clip'):
        u = 18.5; o = ''
        for i, (v, nm) in enumerate(((a, 'A'), (b if B else 0, 'B'))):
            y = 4 + i * 60; o += tx(11, y + 19, nm, 18)
            if v: o += thing('ribbon', 26, y, v * u, 22, col)
            for j in range(v or 0): o += rect_(26 + j * u, y + 26, u, u, (B5, O5)[i] if col else '#fff', k=1.6) + (tx(round(26 + (j + .5) * u, 1), y + 40, str(j + 1), 12) if nums in (True, nm) else '')
            if not v: o += ''.join(rect_(26 + j * u, y + 26, u, u, '#fff', '#999', 1.2) for j in range(top))
        return svg(116, o)
    if t == 'tall': return towers([a, b if B else None], col, nums is True, 150, u=12 if top > 9 else 14) if B else towers([a, None], col, nums is True, 150, u=12 if top > 9 else 14)
    if t == 'cups':
        o = ''
        for i, (v, nm) in enumerate(((a, 'A'), (b if B else 0, 'B'))):
            y = 2 + i * 68; o += tx(10, y + 36, nm, 18) + vessel(('jug', 'bottle')[i], 48, y + 60, .62 if i else .74, .85 if v and col else 0, col)
            for j in range(v or 0): o += cup(84 + (j % 5) * 27, y + 6 + (j // 5) * 30, 20, 24, True, col)
        return svg(136, o)
    o = ''                          # mass: 2 low balances, 1 above the other, each level
    for i, (v, nm) in enumerate(((a, 'A'), (b if B else 0, 'B'))):
        y = 38 + i * 68; o += f'<path d="M100 {y + 20}L110 {y + 3}L120 {y + 20}z" fill="#ddd" stroke="#222" stroke-width="2"/>' + ln(14, y + 2, 206, y + 2, '#222', 5, 'stroke-linecap="round"') + rect_(34, y - 31, 32, 30, O5 if col else '#fff') + tx(50, y - 9, nm, 18)
        for j in range(v or 0): x = 120 + (j % 5) * 15; o += rect_(x, y - 1 - 15 * (j // 5 + 1), 15, 15, B5 if col else '#fff', k=1.7) + (tx(x + 7.5, y - 4 - 15 * (j // 5), str(j + 1), 10) if nums in (True, nm) else '')
    return svg(130, o)
def cmpT(t, r, vals, which=True, name=None, top=10, unit=None):
    U = set(); q = []; more, less = W_[t]; un = lambda n: f'{n} m' if t == 'stick' else pl(n, unit or dict(cups='cup', clip='paper clip').get(t, 'cube')); ph = lambda v: un(v)
    while len(q) < 9:
        a, b = r.sample(vals, 2)
        if (min(a, b), max(a, b)) in U or abs(a - b) in (a, b): continue
        U.add((min(a, b), max(a, b))); q.append((a, b))
    hv = 'holds' if t == 'cups' else 'is'
    cv = lambda a, b: (['Put the 2 side by side.', 'Match them 1 by 1.', 'Look for the extra ones.'], [f'Count A: {a}.', f'Count B: {b}.', 'Find the bigger number.'])
    def nl(a, b, A, h): m, n = max(a, b), min(a, b); x, y = ('A', 'B') if a > b else ('B', 'A'); return nline(0, 10 if m <= 10 else m, 1, [[n, str(n), y, 'y'], [m, str(m), x, 'g']], [[n, m, f'{m - n} more', 'o']], [(f'{y} is [y:{ph(n)}].', 1, 0), (f'{x} is [g:{ph(m)}]. It is farther on the line.', 2, 0), (f'The answer is [a:{A}].', 2, 1, f'{m} is more than {n}.', f'*{A}*.')], A, h)
    def wh(a, b, w, done=0):
        x = ('A' if a > b else 'B') if w == more else ('A' if a < b else 'B'); A = f'{x} {hv} {w}'
        return make({'cups': f'Which holds {w}, A or B?'}.get(t, f'Which is {w}, A or B?'), [f'Count A: [[{ph(a)}]]', f'Count B: [[{ph(b)}]]', f'Compare: [[{x}]] {hv} {w}'], A, [nl(a, b, A, cap(w) + ':')], (f'I count A. I count B. / I compare {a} and {b}.', f'[{A}].'), cv(a, b), done, two(t, a, b, top=top), two(t, a, b, True, nums=True, top=top), A, [two(t, a, b, top=top), two(t, a, b, True, nums=True, top=top)], t == 'tall') | (dict(art=two(t, a, b, nums='A', top=top)) if done else {})
    def hm(a, b, done=0):
        m, n = max(a, b), min(a, b); x, y = ('A', 'B') if a > b else ('B', 'A'); A = un(m - n); q_ = f'How many more cups does {x} hold than {y}?' if t == 'cups' else f'How many cubes {more} is {x} than {y}?' if t != 'stick' else f'How much longer is {x} than {y}?'
        return make(q_, [f'Count A: [[{ph(a)}]]', f'Count B: [[{ph(b)}]]', f'Subtract: {m} − {n} = [[{A}]]'], A, [nl(a, b, A, 'How many more:')], (f'I count A. I count B. / I find the extra ones.', f'{m} − {n} = {m - n}. It is [{A}].'), cv(a, b), done, two(t, a, b, top=top), two(t, a, b, True, nums=True, top=top), A, [two(t, a, b, top=top), two(t, a, b, True, nums=True, top=top)], t == 'tall') | (dict(art=two(t, a, b, nums='A', top=top)) if done else {})
    def dr(a, b, done=0):
        d = b - a; w = more if d > 0 else less; A = ph(b); D = un(abs(d)); q_ = f'B holds {D} {w} than A. Draw the cups for B.'.replace(f'{D} {w}', f'{abs(d)} {"more" if d > 0 else "fewer"} cup' + ('s' if abs(d) > 1 else '')) if t == 'cups' else f'B is {D} {w} than A. Draw ' + {'mass': 'the cubes for B.', 'tall': 'B.'}.get(t, 'B.')
        return make(q_, [f'A is [[{ph(a)}]]', f'{"Add" if d > 0 else "Subtract"}: {a} {"+" if d > 0 else "−"} {abs(d)} = [[{b}]]', f'Draw B: [[{A}]]'], A, [nl(a, b, A, 'B:')], (f'I count A. / I go {"on" if d > 0 else "back"} {abs(d)}.', f'B is [{A}].'), cv(a, b), done, two(t, a, b, B=False, top=top), two(t, a, b, True, nums=True, top=top), A, [two(t, a, b, B=False, top=top), two(t, a, b, True, nums=True, top=top)], t == 'tall')
    a, b = q[0]; m, n = max(a, b), min(a, b); x, y = ('A', 'B') if a > b else ('B', 'A')
    ch = chart(name or ('Which one ' + ('holds more?' if t == 'cups' else f'is {more}?')), (f'Which holds more, A or B?' if t == 'cups' else f'Which is {more}, A or B?') if which else (f'How many more cups does {x} hold than {y}?' if t == 'cups' else f'How many cubes {more} is {x} than {y}?'),
        [('Count A', f'A is {{b:{ph(a)}}}.', two(t, a, b, True, nums='A', top=top)), ('Count B', f'B is {{o:{ph(b)}}}.', two(t, a, b, True, nums='B', top=top)), ('Compare' if which else 'Subtract', f'{m} is more than {n}. {{y:{x} {hv} {more}}}. {{g:✓}}' if which else f'{m} − {n} = {{y:{m - n}}}. {x} {hv} {{y:{un(m - n) if t != "cups" else str(m - n)}}} {more}. {{g:✓}}', svg(130, tx(110, 50, f'{m} > {n}' if which else f'{m} − {n}', 32) + big(f'{x}' if which else f'= {m - n}', 34, 66)))],
        {'cups': 'A tall container does not always hold more. Count the cups.', 'mass': 'A big thing is not always heavier. Count the cubes.', 'tall': 'Both must start at the ground.'}.get(t, 'Both must start at the same place.'), f'“{x} is {ph(m)}. {y} is {ph(n)}. {x} {hv} {more}.”')
    f = (lambda i, w, d=0: wh(*q[i], w, d)) if which else (lambda i, w, d=0: hm(*q[i], d))
    return typ(name or 'Compare 2', ch, [f(1, more, 1), f(2, less), f(3, less), f(4, more), dr(*q[5]), dr(*q[6])], [f(7, more), dr(*q[8])])

# ------------------------------------------------------------------ 3 of them in order
def parcels(L, col, ix, blank, nm, say, t):
    C = (LB, '#FBD9B8', '#CDEEDB'); o = ''
    for p, i in enumerate(ix):
        x = 4 + p * 72; o += rect_(x, 24, 66, 46, '#fff' if blank or not col else C[i], k=2.2, r=3)
        if t == 'mass': o += f'<path d="M{x + 22} 24q11 -20 22 0" fill="none" stroke="#222" stroke-width="2.2"/>'
        else: o += f'<path d="M{x + 22} 24v-10h22v10" fill="none" stroke="#222" stroke-width="2.2"/>'
        if not blank: w = say(L[i]); o += tx(x + 33, 52, w, min(17, round(60 / len(w) / .6, 1))) + tx(x + 33, 90, nm[i], 18)
        else: o += ln(x + 16, 92, x + 50, 92, '#222', 1.6)
    return svg(98, o)
def ordT(t, r, vals, name='Put 3 in order', un='cube'):
    more, less = W_[t]; sup = dict(longer='longest', shorter='shortest', taller='tallest', heavier='heaviest', lighter='lightest', more='most', less='least'); seen = set(); done_ = {}; say = lambda v: pl(v, un) if un not in ('cm', 'm', 'g', 'kg', 'mL', 'L') else f'{co(v)} {un}'
    def tr():
        while True:
            L = tuple(r.sample(vals, 3)); k = tuple(sorted(L))
            z = tuple(sorted(range(3), key=lambda i: L[i])); m = min((done_.get(q, 0) for q in ((0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1))))
            if k in seen or list(L) in (sorted(L), sorted(L)[::-1]) or done_.get(z, 0) > m: continue
            done_[z] = done_.get(z, 0) + 1
            seen.add(k); return L
    H3 = 150 if t == 'tall' else 128; mx_ = max(vals); step = 178 / mx_
    def pic(L, col=False, order=None, blank=False, nm='ABC', slots=False):
        o = ''; ix = order or range(3); C = (B5, O5, '#8FCB95')
        if t in ('mass', 'cups'): return parcels(L, col, ix, blank, nm, say, t)
        for p, i in enumerate(ix):
            v = L[i] if not blank else 0
            if t == 'tall':
                x = 44 + p * 66; h = 112 / mx_; o += (rect_(x - 14, 126 - v * h, 28, v * h, C[i] if col else '#fff', r=2) if v else '') + tx(x, 145, nm[i] if not blank else '', 18) + (tx(x, round(120 - v * h, 1), str(L[i]), 15) if v and un else '')
            else: y = 6 + p * 41; o += tx(12, y + 20, nm[i] if not blank else '', 18) + (rect_(28, y, v * step, 28, C[i] if col else '#fff', r=2) if v else '') + (tx(round(28 + v * step / 2, 1), y + 20, say(L[i]), min(15, v * step / len(say(L[i])) / .56)) if v and un else '')
        if t == 'tall': o += ln(10, 126, 210, 126, '#222', 2.5)
        elif blank: o += ln(28, 0, 28, 124, '#222', 2.5)
        return svg(H3, o)
    def one(first, done=0, draw=False):
        L = tr(); O = sorted(range(3), key=lambda i: L[i], reverse=first == more); A = ', '.join('ABC'[i] for i in O); s1, s3 = sup[first], sup[less if first == more else more]
        q = (f'A is {say(L[0])}. B is {say(L[1])}. C is {say(L[2])}. ' + ('Find the order of A, B and C. Write the name and the number of each one.' if t in ('mass', 'cups') else 'Draw them in order.') + f' Start with the {s1}.' if draw else f'Find the order of A, B and C. Start with the {s1}.')
        P_ = sorted(range(3), key=lambda i: L[i]); tl = nline(0, max(L) + 1 if max(L) < 21 else (max(L) // 10 + 1) * 10, 1 if max(L) < 21 else 10, [[L[i], str(L[i]), 'ABC'[i], 'yog'[k]] for k, i in enumerate(P_)], [], [(f'The smallest number is [y:{L[P_[0]]}]. It is {"ABC"[P_[0]]}.', 1, 0), (f'Then [o:{L[P_[1]]}]. Then [g:{L[P_[2]]}].', 3, 0), (f'Start with the {s1}: [a:{A}].', 3, 0, f'The {s1} is first. The {s3} is last.', f'The order is *{A}*.')], A, 'In order:')
        k = pic(L, True, O if draw else None)
        return make(q, [f'The first: [[{"ABC"[O[0]]}]], the {s1}', f'The last: [[{"ABC"[O[2]]}]], the {s3}', ('Draw' if draw and t not in ('mass', 'cups') else 'Write') + f' the order: [[{A}]]'], A, [tl], (f'I look for the {s1}. / Then I look for the {s3}.', f'The order is [{A}].'), ((['Write each number on a card.', 'Put the 3 cards in order.', f'Start with the {s1}.'] if t in ('mass', 'cups') else ['Cut 3 strips of paper.', 'Start them at the same line.', f'Find the {s1} first.']), ['Look at all 3.', f'Point to the {s1}. Then to the {s3}.', 'The other one goes in the middle.']), done, pic(L, blank=True) if draw else pic(L), k, A, [pic(L), pic(L, True, O)], t == 'tall')
    L = tr(); O = sorted(range(3), key=lambda i: L[i]); A = ', '.join('ABC'[i] for i in O); s1, s3 = sup[less], sup[more]
    ch = chart(name, f'Find the order of A, B and C. Start with the {s1}.', [('The first', f'{{b:{"ABC"[O[0]]}}} is the {s1}. It goes first.', pic(L, True)), ('The last', f'{{o:{"ABC"[O[2]]}}} is the {s3}. It goes last.', pic(L, True)), ('Write the order', f'{"ABC"[O[1]]} goes in the middle. The order is {{y:{A}}}. {{g:✓}}', pic(L, True, O))], f'Read the question again. Do you start with the {s1} or with the {s3}?', f'“{"ABC"[O[0]]} is the {s1}. {"ABC"[O[2]]} is the {s3}.”')
    return typ('Put 3 in order', ch, [one(less, 1), one(more), one(more), one(less), one(less, draw=True), one(more, draw=True)], [one(less), one(more, draw=True)])

# ------------------------------------------------------------------ how full
LV = {'empty': 0, 'nearly empty': .13, 'half full': .5, 'nearly full': .86, 'full': 1}
def lv(L, col=False, names='ABC', k='glass', win=None):
    n = len(L); o = ''; g = 200 / n
    for i, q in enumerate(L):
        cx = 10 + g * (i + .5); o += vessel(k, cx, 118, 1.5 if n < 3 else 1.3, {'full': .97}.get(q, LV.get(q, 0)) if isinstance(q, str) else q or 0, col) + (tx(round(cx, 1), 143, names[i], 18) if n > 1 else '')
    return svg(150 if n > 1 else 126, o)
class Level(Dev):
    big = True; ref = 'The glass'; self_ = 'Look at it yourself'
    def __init__(s, words): s.W = words
    def say(s, v): return s.W[v[0]]
    def k(s, v): return ('glass', 'jug', 'bucket')[v[1]]
    def ask(s, v): return f'How full is the {us(s.k(v))}? Write 1: ' + ', '.join(s.W) + '.'
    def askd(s, v): w = s.say(v); return f'Draw the water. The {us(s.k(v))} is {w}.' if w != 'empty' else f'Draw an empty {us(s.k(v))}. Is there water in it?'
    def pic(s, v, col=False, hint=False):
        p = lv([s.say(v)], col, k=s.k(v))
        return p
    def draw(s, v, done=0): p = super().draw(v, done); p['art'] = lv([0], k=s.k(v)); p['fig'] = [p['art'], s.pic(v, True)]; return p
    def blank(s): return lv([0])
    def how(s, v): w = s.say(v); return [f'The 2 ends: full, [[empty]]', f'Look at the water: [[{s.wh(w)}]]', f'Write the word: [[{w}]]']
    def wh(s, w): return {'full': 'at the top', 'empty': 'not there', 'nearly full': 'close to the top', 'nearly empty': 'close to the bottom', 'half full': 'in the middle'}[w]
    def howd(s, v): w = s.say(v); return [f'The water line goes [[{s.wh(w)}]]', f'Color the water. It is [[{w}]]']
    def first(s, v): return 'I look at the top of the water. / ' + ('There is no water.' if s.say(v) == 'empty' else f'It is {s.wh(s.say(v))}.')
    def firstd(s, v): return f'I think about the word {s.say(v)}. / I draw the line {s.wh(s.say(v))}.'
    def tools(s, v):
        w = s.say(v); x = LV[w] * 10; return [nline(0, 10, 5, [[0, 'empty', None, 'y'], [10, 'full', None, 'y'], [x, '', None, 'g']] if w in ('full', 'empty') else [[0, 'empty', None, 'y'], [10, 'full', None, 'y'], [x, w, None, 'g', 1]], [], [('The bottom is [y:empty]. The top is [y:full].', 2, 0), (f'The water is [o:{s.wh(w)}].', 3, 0) if w != 'empty' else ('There is [o:no water].', 3, 0), (f'It is [a:{w}].', 3, 0, 'We look at the top of the water.', f'The word is *{w}*.')], w, 'How full:')]
    def cv(s, v): return (['Pour water into a real glass.', 'Stop and look at the top of the water.', f'Say: {s.say(v)}.'], ['Point to the top of the glass. That is full.', 'Point to the bottom. That is empty.', f'Find the water: {s.say(v)}.'])
    def wrong(s, v):
        i = v[0]; j = {'full': 'nearly full', 'nearly full': 'full', 'nearly empty': 'empty', 'empty': 'nearly empty', 'half full': 'full'}[s.W[i]]
        return j, {'full': 'WHO is close, but no more water fits.', 'nearly full': 'There is still a little space at the top.', 'nearly empty': 'There is still a little water.', 'empty': 'There is no water at all.', 'half full': 'The water is only in the middle.'}[s.W[i]]
    def claim(s, v, who, said): return f'{who} says the {us(s.k(v))} is {said}. Is {who} right?'
    def right(s, v, *a, **k): s.ref = f'The {us(s.k(v))}'; return super().right(v, *a, **k)
    def good(s, v): return f'I also say {s.say(v)}.'
    def fix(s, v, who, done=0):
        w = s.wrong(v)[0]; p = s.draw(v, done); p['prompt'] = f'{who} wants a {us(s.k(v))} that is {s.say(v)}. Glass A is wrong. Draw the water in B.'.replace('Glass A', f'{cap(us(s.k(v)))} A'); p['art'] = lv([w, 0], k=s.k(v)); p['key'] = lv([w, s.say(v)], True, k=s.k(v)); p['fig'] = [p['art'], p['key']]; return p
    def whypic(s, v): return s.pic(v, True)
    def chart(s, v):
        w = s.say(v); return chart('How full is it?', f'How full is the {us(s.k(v))}?', [('The 2 ends', '{b:Full}: no more water fits. {o:Empty}: no water.', lv(['full', 'empty'], True, names=('full', 'empty'))), ('Look at the water', f'The top of the water is {{y:{s.wh(w)}}}.', s.pic(v, True)), ('Write the word', f'The {us(s.k(v))} is {{y:{w}}}. {{g:✓}}', svg(130, big(w, 32, 44)))], 'Look at the water, not at the size of the glass.', f'“The water is {s.wh(w)}. It is {w}.”')

def moreT(r, three=False):
    """2 or 3 glasses of the same size: which has more"""
    V = [.12, .3, .45, .6, .75, .95]; n = 3 if three else 2; seen = set(); nm = 'ABC'[:n]
    def pick():
        while True:
            L = tuple(r.sample(V, n)); 
            if tuple(sorted(L)) + (n,) not in seen or len(seen) > 13: seen.add(tuple(sorted(L)) + (n,)); return L
    def tl(L, A, w): O = sorted(range(n), key=lambda i: L[i]); return nline(0, 10, 10, [[L[i] * 10, nm[i], None, 'yog'[k]] for k, i in enumerate(O)], [], [(f'The bottom is empty. The top is full. The lowest water is in [y:{nm[O[0]]}].', 1, 0), (f'The highest water is in [g:{nm[O[-1]]}].', n, 0), (f'The answer is [a:{A}].', n, 0, 'The glasses are the same size. Higher water means more water.', f'*{A}* has {w} water.')], A, cap(w) + ':')
    cv = (['Fill 2 glasses of the same size.', 'Put them side by side.', 'Look at the tops of the water.'], ['Look at the water in each glass.', 'Find the highest water. That is more.', 'Find the lowest water. That is less.'])
    def wh(w, done=0):
        L = pick(); hi = w in ('more', 'the most'); i = (max if hi else min)(range(n), key=lambda i: L[i]); A = nm[i]; p, k = lv(L), lv(L, True)
        return make(f'Which glass has {w} water?', ['Same size? [[Yes]]', f'Look at the water: the {"highest" if hi else "lowest"} is in [[{A}]]', f'Write the letter: [[{A}]]'], f'Glass {A}', [tl(L, A, w)], ('The glasses are the same size. / I look at the water.', f'Glass [{A}] has {w} water.'), cv, done, p, k, A, [p, k], True)
    def dr(w, done=0):
        L = list(pick()); hi = w == 'more'
        while not (.3 <= L[0] <= .75): L = list(pick())
        x = L[0] + .22 if hi else L[0] - .2; p, k = lv([L[0], 0]), lv([L[0], x], True); A = 'higher' if hi else 'lower'
        return make(f'Draw water in B. B has {w} water than A.', [f'Look at the water in [[A]]', f'{cap(w)} water means the line is [[{A}]]', f'Draw the line in B [[{A}]] than in A'], f'Any water line that is {A} than in A is right.', [tl([L[0], x] + ([0] if three else []) if not three else [L[0], x, .02], A, w) if False else nline(0, 10, 10, [[L[0] * 10, 'A', None, 'y'], [x * 10, 'B', None, 'g']], [], [('The water in A is here: [y:A].', 1, 0), (f'{cap(w)} water means [o:{A}].', 1, 0), (f'Draw the line in B [a:{A}] than in A. This is 1 way.', 2, 0, 'The glasses are the same size.', f'B has *{w}* water.')], A, 'The line in B is:')], (f'I look at A. / {cap(w)} means {A}.', f'I draw the line [{A}] than in A.'), cv, done, p, k, A, [p, k], True)
    L = pick(); O = sorted(range(n), key=lambda i: L[i]); a, b = ('the least', 'the most') if three else ('less', 'more'); w4 = [b, a, b, a]
    ch = chart('More or less?' if not three else 'Find the most and the least', f'Which glass has {b} water?', [('Same size?', 'Yes. The glasses are the {b:same size}.', lv(L, True)), ('Look at the water', f'The highest water is in {{o:{nm[O[-1]]}}}. The lowest is in {{o:{nm[O[0]]}}}.', lv(L, True)), ('Write the letter', f'Glass {{y:{nm[O[-1]]}}} has {{y:{b}}} water. {{g:✓}}', svg(130, big(nm[O[-1]], 40, 36)))], f'“{cap(b)}” is the highest water. “{cap(a)}” is the lowest water.', f'“The water in {nm[O[-1]]} is higher. {nm[O[-1]]} has {b}.”')
    return typ('Which has more?', ch, [wh(b, 1), wh(a), wh(a), wh(b), dr('more'), dr('less')], [wh(b), dr('less')])

K_ = ('pencil', 'crayon', 'ribbon')
L_ = {
    'k-measure-length-using-objects': lambda r, w: [readT(Count('cube', K_ + ('straw',)), supply(r, range(2, 11)), 'Count the cubes'), readT(Count('clip', K_ + ('straw',), top=6), supply(r, [2, 3, 4, 5, 6, 1, 7, 8, 9][:5] * 2), 'Count the paper clips') if 0 else cmpT('cube', r, range(2, 10)), rightT(Count('cube', K_), supply(r, range(3, 10)), w, r)],
    'g1-measure-in-centimetres': lambda r, w: [readT(Count('cube', K_ + ('straw',)), supply(r, range(2, 11)), 'Count the cubes'), readT(Count('tall', ('box', 'can', 'plant', 'bottle')), supply(r, range(2, 11)), 'How tall is it?'), cmpT('cube', r, range(2, 11), False, 'How many cubes longer?')],
    'g1-measure-in-metres': lambda r, w: [readT(Count('stick', ('rug', 'table', 'wall', 'bench', 'whiteboard'), top=7), supply(r, range(1, 8)), 'Count the meter sticks'), rightT(Count('stick', ('rug', 'shelf', 'wall', 'bench'), top=7), supply(r, range(2, 8)), w, r), unitT('cm', r)],
    'k-measure-mass': lambda r, w: [readT(Count('mass', ('book', 'apple', 'ball', 'cup', 'bag')), supply(r, range(2, 11)), 'Count the cubes'), cmpT('mass', r, range(2, 10)), rightT(Count('mass', ('book', 'apple', 'ball', 'cup')), supply(r, range(3, 10)), w, r)],
    'k-compare-mass': lambda r, w: [cmpT('mass', r, range(2, 11)), cmpT('mass', r, range(2, 11), False, 'How many cubes heavier?'), rightT(Count('mass', ('book', 'can', 'ball', 'bag')), supply(r, range(3, 10)), w, r)],
    'k-measure-capacity': lambda r, w: [readT(Count('cups', ('jug', 'bottle', 'bucket', 'pot')), supply(r, range(2, 11)), 'Count the cups'), cmpT('cups', r, range(2, 10)), rightT(Count('cups', ('jug', 'bottle', 'bucket')), supply(r, range(3, 10)), w, r)],
    'k-compare-capacity': lambda r, w: [cmpT('cups', r, range(2, 11)), cmpT('cups', r, range(2, 11), False, 'How many more cups?'), moreT(r)],
    'k-full-and-empty': lambda r, w: [readT(Level(['empty', 'nearly empty', 'nearly full', 'full']), supply(r, [(i, j) for i in (1, 2, 3) for j in range(3)]), 'How full is it?'), moreT(r), rightT(Level(['empty', 'nearly empty', 'nearly full', 'full']), supply(r, [(i, j) for i in (1, 2, 3) for j in range(3)]), w, r)],
    'g1-compare-volume-and-capacity': lambda r, w: [readT(Level(['nearly empty', 'half full', 'nearly full', 'full']), supply(r, [(i, j) for i in range(4) for j in range(3)]), 'How full is it?'), moreT(r, True), cmpT('cups', r, range(2, 11), False, 'How many more cups?')],
    'g1-compare-lengths-and-heights': lambda r, w: [cmpT('cube', r, range(2, 11)), cmpT('tall', r, range(2, 11), False, 'How many cubes taller?'), ordT('cube', r, range(4, 13), un='cube')],
    'g1-compare-mass': lambda r, w: [cmpT('mass', r, range(2, 11)), cmpT('mass', r, range(2, 11), False, 'How many cubes heavier?'), ordT('mass', r, range(4, 13), un='cube')],
    'g1-measure-in-grams': lambda r, w: [readT(Dial(100, 10, 'g', 1, things=('key', 'egg', 'pencil', 'spoon', 'eraser')), supply(r, range(10, 100, 10)), 'Read the scale'), readT(Dial(50, 10, 'g', 10, things=('key', 'egg', 'pencil', 'spoon', 'eraser')), supply(r, [v for v in range(11, 50) if v % 10]), 'Read the small spaces'), rightT(Dial(100, 10, 'g', 2, things=('key', 'egg', 'spoon')), supply(r, range(15, 96, 10)), w, r)],
    'g1-measure-in-kilograms': lambda r, w: [readT(Dial(10, 1, 'kg', 1, things=('bag', 'box', 'chair', 'melon')), supply(r, range(1, 10)), 'Read the scale'), readT(Dial(20, 5, 'kg', 5), supply(r, [v for v in range(1, 20) if v % 5]), 'Read the small spaces'), changeT(Dial(20, 5, 'kg', 5), r, w, range(1, 20), [2, 3, 4, 5])],
    'g1-measure-in-litres': lambda r, w: [readT(Jug(10, 1, 'L', lab=2), supply(r, range(1, 11)), 'Read the pitcher'), readT(Jug(20, 2, 'L', lab=4), supply(r, range(2, 21, 2)), 'Each line is 2 L'), changeT(Jug(10, 1, 'L', lab=2), r, w, range(1, 11), [1, 2, 3, 4])],
    'g1-measure-in-millilitres': lambda r, w: [readT(Jug(100, 10, 'mL', lab=20), supply(r, range(10, 101, 10)), 'Read the beaker'), readT(Jug(100, 20, 'mL', 4), supply(r, [v for v in range(5, 100, 5) if v % 20]), 'Read the small lines'), diffT(Jug(100, 10, 'mL', lab=20), r, range(10, 101, 10))],
}
def lessons():
    I = index(); O = {}
    for g, f in L_.items(): r = random.Random(g); O[g] = lesson(g, I[g], f(r, names(r)))
    return O
