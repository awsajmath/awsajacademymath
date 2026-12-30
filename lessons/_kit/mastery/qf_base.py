"""Mastery Practice, measuring (length, mass, capacity, time): the drawings and the kinds of problems that every tool of measure shares.
A device (Dev) = one thing to read and draw on: a ruler, a row of cubes, a scale, a jug, a clock. The kinds (read, change, compare, right)
make a type of problem from a device: 2 "Finish it", then 2 plain pictures to read and 2 to draw (Tim, 24 Dec: two of each)."""
import math, random, re
from draw import *
from content import P
from column import WHO, index
from pics import art, side

GY, WA, W5 = '#777', '#D5D5D5', '#A9D3F5'       # water: gray in a question, blue with colors
co = lambda n: f'{n:,}'
f1 = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
pl = lambda n, w: f'{co(n)} {w}' + ('' if n == 1 else 's')
cap = lambda s: s[0].upper() + s[1:]
rect_ = lambda x, y, w, h, f='#fff', s='#222', k=2, r=0: f'<rect x="{f1(x)}" y="{f1(y)}" width="{f1(w)}" height="{f1(h)}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{k}"/>' if w > 0 and h > 0 else ''
ln = lambda x1, y1, x2, y2, c='#222', k=2, e='': f'<path d="M{f1(x1)} {f1(y1)}L{f1(x2)} {f1(y2)}" stroke="{c}" stroke-width="{k}" {e}/>'
def big(t, z=34, y=56, c='#111'):
    """a big answer in yellow"""
    z = min(z, 186 / len(t) / .56); return hl(110 - len(t) * z * .29 - 8, y, len(t) * z * .58 + 16, z * 1.5) + tx(110, y + z * 1.08, t, round(z, 1), c)
def make(q, how, ans, tools, say, cv, done=0, a='', key='', short='', fig=None, tall=False, sum=None):
    p = P(q, how, ans, tools, say, cv, q=True, done=done); art(p, a, key, short or (ans if key else ''), tall); p['fig'] = fig or [a, key]
    if sum: p['sum'] = list(sum)
    return p
def pair(a, b): return a.replace('<svg', '<svg', 1) and side(a, b)

def nline(a, b, tick, pts, hops, steps, ans, h='', show='', k='numberline', rows=None, **base):
    """a number line with its own steps. pts = [number, words, small words, color]; hops = [from, to, words, color]; steps = [(what to say, points shown, hops shown)],
    the last one also has (why, echo). [o:...] orange, [g:...] green, [y:...] yellow, [a:...] the answer"""
    S = [dict(say=x[0], p=x[1], j=x[2], **(dict(why=x[3], echo=x[4]) if len(x) > 3 else {})) for x in steps]
    b0 = {'from': a, 'to': b, 'step': tick if tick < 1e8 else 1} if k == 'numberline' else {}
    return dict(k=k, **{**b0, **base}, task=dict(t='line', a=a, b=b, tick=tick, pts=[list(p) for p in pts], hops=[list(x) for x in hops], steps=S, ans=[ans], h=h or 'Answer:', show=show or ans, **(dict(ns=rows) if rows else {})))
def vf(t): return t.replace(' 1/2', '½').replace(' 1/4', '¼').replace(' 3/4', '¾').replace('1/2', '½').replace('1/4', '¼').replace('3/4', '¾')

# ------------------------------------------------------------------ things that are measured
def thing(k, x, y, w, h=20, col=False, tall=False):
    """a thing w long that starts at x; its real start and end are at x and x + w"""
    c = {'pencil': '#FFE08A', 'crayon': B5, 'line': OR}.get(k, O5) if col else '#fff'; m = y + h / 2
    if k == 'line': return ln(x, m, x + w, m, OR if col else '#111', 5) + ln(x, m - 7, x, m + 7, OR if col else '#111', 2.5) + ln(x + w, m - 7, x + w, m + 7, OR if col else '#111', 2.5)
    if k == 'pencil': t = min(14, w * .3); return f'<path d="M{f1(x)} {f1(y + 2)}H{f1(x + w - t)}L{f1(x + w)} {f1(m)}L{f1(x + w - t)} {f1(y + h - 2)}H{f1(x)}z" fill="{c}" stroke="#222" stroke-width="2" stroke-linejoin="round"/>' + ln(x + min(7, w * .15), y + 2, x + min(7, w * .15), y + h - 2, '#222', 1.6) + ln(x + w - t, y + 2, x + w - t, y + h - 2, '#222', 1.6)
    if k == 'crayon': t = min(12, w * .25); return f'<path d="M{f1(x)} {f1(y + 2)}H{f1(x + w - t)}L{f1(x + w)} {f1(m - 4)}V{f1(m + 4)}L{f1(x + w - t)} {f1(y + h - 2)}H{f1(x)}z" fill="{c}" stroke="#222" stroke-width="2" stroke-linejoin="round"/>'
    if k == 'ribbon': return rect_(x + 1, y + 3, w - 2, h - 6, c) + ''.join(ln(x + 1 + (i + 1) * w / 5, y + 3, x + 1 + (i + 1) * w / 5 - 4, y + h - 3, '#222', 1) for i in range(4))
    return rect_(x + 1, y + 2, w - 2, h - 4, c, r=h * .35 if k in ('stick', 'marker', 'straw') else 3)

def ruler(u='cm', L=10, objs=(), sub=1, col=False, lit=(), hops=None, labs=True, H=None, dots=()):
    """an evenly marked ruler. objs = (start, end, kind, name) from the ruler up. sub = small spaces in each 1 (10: mm; 2, 4: parts of an inch).
    lit = numbers in yellow; hops = (from, to, words) under the ruler"""
    n = len(objs); up = 34 * max(n, 1) + 8; H = H or up + 46 + (30 if hops else 0); y = up; nm_ = any(q[3] for q in objs); s = (178 if nm_ else 196) / (L + .5); x0 = (30 if nm_ else 12) + s * .25 - 3; at = lambda v: x0 + v * s
    o = rect_(23 if nm_ else 5, y, 192 if nm_ else 210, 38, '#FFF6D6' if col else '#fff', r=2)
    for i in range(int(L * sub) + 1):
        v = i / sub; h = 15 if i % sub == 0 else 11 if sub in (4, 10) and i % (sub / 2) == 0 or sub == 2 else 7; o += ln(at(v), y, at(v), y + h, '#222', 1.6 if i % sub == 0 else 1 if sub != 10 else .8)
    z = 14 if L < 11 else 12.5
    for v in range(int(L) + 1):
        if v in lit: o += f'<circle cx="{f1(at(v))}" cy="{y + 25}" r="{min(9.5, s * .5):.1f}" fill="{YE}"/>'
        o += tx(round(at(v), 1), y + 30, str(v), z if v < 10 or L < 11 else 10.5)
    if not any(b > L - 1 for _, b, *_ in objs[-1:]): o += tx(214, y - 3, u, 11, '#555', 'end', 400)
    elif not hops: H += 6; o += tx(214, y + 49, u, 11, '#555', 'end', 400)      # a thing goes over the place of the unit: the unit is under the ruler
    for i, (a, b, k, nm) in enumerate(objs):
        yy = y - 30 - 34 * (n - 1 - i); o += thing(k, at(a), yy, (b - a) * s, 22, col)
        if nm: o += tx(14, yy + 17, nm, 17, GR if nm == '✓' else RE if nm == '✗' else '#111')
        if col and labs: o += ''.join(ln(at(v), yy + 20, at(v), y, RE, 1.4, 'stroke-dasharray="3 3"') for v in (a, b))
    for a, b, t in hops or (): o += f'<path d="M{f1(at(a))} {y + 42}v8H{f1(at(b))}v-8" fill="none" stroke="{RE}" stroke-width="2"/>' + tx(round(min(max((at(a) + at(b)) / 2, len(t) * 4 + 6), 214 - len(t) * 4), 1), y + 67, vf(t), 15, RE)
    for v in dots: o += f'<circle cx="{f1(at(v))}" cy="{y - 18}" r="4" fill="#111"/>'
    return svg(H, o)

def cubes(n, objs=(), u=None, col=False, nums=False, on=None, clip=False, L=10):
    """a row of n equal cubes under a thing: objs = (length in cubes, kind, name); on = cubes in color"""
    s = u or min(26, 204 / max(n, L)); w = s * n; x = (220 - s * max(n, L)) / 2; y = 32 * len(objs) + 4; o = ''
    for i, (l, k, nm) in enumerate(objs): o += thing(k, x, 32 * i + 2, l * s, 24, col) + (tx(round(x + l * s + 8, 1), 32 * i + 20, nm, 17, '#111', 'start') if nm else '')
    for i in range(n):
        o += (f'<rect x="{f1(x + i * s + 1)}" y="{y + 5}" width="{f1(s - 2)}" height="{f1(s * .45)}" rx="{f1(s * .22)}" fill="none" stroke="{OR if col else "#222"}" stroke-width="2"/><path d="M{f1(x + i * s + s * .22)} {f1(y + 5 + s * .22)}H{f1(x + i * s + s * .8)}" stroke="{OR if col else "#222"}" stroke-width="1.6"/>' if clip else
              rect_(x + i * s, y, s, s, B5 if col and (on is None or i < on) else '#fff', k=1.8))
        if nums and i < (on or n): o += tx(round(x + i * s + s / 2, 1), round(y + s * (.72 if not clip else 1.1), 1), str(i + 1), round(s * .55, 1))
    return svg(round(y + s + 5), o)

def towers(L, col=False, nums=False, H=130, names='AB', kind='box', slots=0, u=None):
    """things that stand on the ground, each beside its own cubes; L = heights in cubes (None: nothing drawn); slots = empty cubes to color"""
    n = len(L); m = max([l or 0 for l in L] + [slots, 1]); s = u or min(20, (H - 24) / m); base = H - 20; o = ln(8, base, 212, base, '#222', 2.5); st = 200 / n
    for i, l in enumerate(L):
        cx = 10 + st * (i + .5); k = l or 0
        if slots: o += ''.join(rect_(cx - s / 2, base - (j + 1) * s, s, s, B5 if col and j < k else '#fff', k=1.8) for j in range(slots))
        elif kind: o += rect_(cx - 24, base - k * s, 20, k * s, O5 if col else '#fff', r=2) + ''.join(rect_(cx + 2, base - (j + 1) * s, s, s, B5 if col else '#fff', k=1.6) + (tx(round(cx + 2 + s / 2, 1), round(base - j * s - s * .26, 1), str(j + 1), round(min(13, s * .66), 1)) if nums else '') for j in range(k))
        if n > 1: o += tx(round(cx, 1), H - 3, names[i], 16)
    return svg(H, o)

# ------------------------------------------------------------------ a kind of problem from a device
def two_l(t, x, y, z, c):
    """words in a yellow box: 2 lines when they are long"""
    W = t.split(' ')
    if z > 13 or len(W) < 3: return tx(x, y, t, round(z, 1), c)
    k = (len(W) + 1) // 2; return tx(x, y - 11, ' '.join(W[:k]), 14.5, c) + tx(x, y + 5, ' '.join(W[k:]), 14.5, c)
class Dev:
    """what a device gives: say(v), q (read it), qd(v) (draw it), pic(v, col), blank(), how(v), howd(v), tools(v), toold(v), cv(v), chart(v), wrong(v)"""
    big = False; ref = 'It'
    def toold(s, v): return s.tools(v)
    def cvd(s, v): return s.cv(v)
    def figs(s, v): return [s.pic(v, True), s.pic(v, True, True)]
    def figd(s, v): return [s.blank(), s.pic(v, True, True)]
    def key(s, v): return s.pic(v, True)
    def said(s, v): return (s.first(v), f'{s.ref} is [{s.say(v)}].')
    def saidd(s, v): return (s.firstd(v), f'My picture shows [{s.say(v)}].')
    def full(s, v): return s.say(v)
    def fulld(s, v): return s.say(v)
    def read(s, v, done=0): return make(s.ask(v), s.how(v), s.full(v), s.tools(v), s.said(v), s.cv(v), done, s.pic(v), s.key(v), s.say(v), s.figs(v), s.big)
    def draw(s, v, done=0): return make(s.askd(v), s.howd(v), s.fulld(v), s.toold(v), s.saidd(v), s.cvd(v), done, s.blank(), s.key(v), s.say(v), s.figd(v), s.big)
    def right(s, v, who, ok, done=0):
        w, why = s.wrong(v); a = s.say(v); said = s.say(v) if ok else w; y = s.good(v) if ok else why
        return make(s.claim(v, who, said), [f'{s.self_}: [[{a}]]', f'Compare: {said} and [[{a}]]', f'Is {who} right? [[' + ('Yes' if ok else 'No') + ']]'], f'{"Yes" if ok else "No"}. {s.ref} is {a}. {y}', s.tools(v),
                    (f'I read it myself. / Then I compare.', f'It is [{a}]. / {who} is [{"right" if ok else "not right"}].'), s.cv(v), done, s.pic(v), s.key(v), a, s.figs(v), s.big)
    self_ = 'Read it yourself'
    def good(s, v): return f'I also get {s.say(v)}.'
    def claim(s, v, who, said): return f'{who} says {s.ref[0].lower() + s.ref[1:]} is {said}. Is {who} right?'
    def fix(s, v, who, done=0):
        w = s.bad(v); return make(s.askf(v, who), s.howd(v), s.fulld(v), s.toold(v), s.saidd(v), s.cvd(v), done, s.wpic(w, v), s.key(v), s.say(v), [s.wpic(w, v), s.pic(v, True, True)], s.big)
    def chR(s, v):
        w, why = s.wrong(v); a = s.say(v); z = lambda t: min(24, 108 / len(t) / .57); w_, a_ = vf(w), vf(a); dt = lambda t: t if t.endswith('.') else t + '.'
        cmp = tx(30, 48, 'Omar', 17) + hl(60, 24, 118, 34) + two_l(w_, 119, 49, z(w_), RE) + tx(30, 112, 'Me', 17) + hl(60, 88, 118, 34) + two_l(a_, 119, 113, z(a_), BL) + tx(198, 86, '✗', 34, RE)
        return chart('Is it right?', s.claim(v, 'Omar', w).split('. Is')[0] + '.', [(s.self_, 'Use the steps. Do not look at Omar’s answer first.', s.pic(v, True)), ('Compare', 'Look at the 2 {y:answers}. They do not match.', svg(150, cmp)), ('Is Omar right?', f'No. {{r:{why.replace("WHO", "Omar")}}}', s.whypic(v))], 'Read it first. Then say yes or no.', f'“It is {dt(a)} Omar is not right.”')
    def whypic(s, v): return svg(130, tx(110, 46, 'No.', 30, RE) + big(s.say(v), 26, 70))

def supply(r, L):
    """values one after the other, none twice until all are used"""
    B = []
    def nx(ok=lambda v: True):
        for _ in range(9):
            for i, v in enumerate(B):
                if ok(v): return B.pop(i)
            C = list(L); r.shuffle(C); B.extend(c for c in C if c not in B)
        raise ValueError('no value')
    return nx
def typ(name, ch, L, ex=()): return dict(name=name, chart=ch, finish=L[:2], own=L[2:6], ex=list(ex))
def readT(d, nx, name):
    """the 2 Finish it problems are read the same way as the chart's: between 2 numbers if the lesson has that, or on a number"""
    k = getattr(d, 'on', None); c = nx()
    if k and k(c):
        try: c = nx(lambda v: not k(v))
        except ValueError: pass
    ok = (lambda v: k(v) == k(c)) if k else (lambda v: True)
    return typ(name, d.chart(c), [d.read(nx(ok), 1), d.read(nx(ok)), d.read(nx()), d.read(nx()), d.draw(nx()), d.draw(nx())], [d.read(nx()), d.draw(nx())])
def rightT(d, nx, who, r):
    ok = lambda v: d.wrong(v) is not None; w = lambda: who.pop(); c = nx(ok)
    def rt(v, o, done=0):
        a = w(); p = d.right(v, a, o, done); f = lambda t: t.replace('WHO', a); p['ans'] = f(p['ans']); p['how'] = [f(h) for h in p['how']]; return p
    y = [True, False]; r.shuffle(y); return typ('Is it right?', d.chR(c), [rt(nx(ok), False, 1), rt(nx(ok), True), rt(nx(ok), y[0]), rt(nx(ok), y[1]), d.fix(nx(ok), w()), d.fix(nx(ok), w())])

ASK = [(re.compile(a), b) for a, b in [
    (r'Draw the hands\. Circle a\.m\. or p\.m\.', 'Circle a.m. or p.m. Draw the hands.'),
    (r'It is wrong\. Write it right on the clock\. Circle a\.m\. or p\.m\.', 'It is wrong. Write it right on the clock. Then circle a.m. or p.m.'),
    (r'Write it with a\.m\. or p\.m\.', 'Write the 12-hour time.'),
    (r'How many (cubes|meters|paper clips) (long|tall) is the ([a-z ]+)\?', r'Find how many \1 \2 the \3 is.'),
    (r'How many cubes (\w+) is (\w+) than (\w+)\?', r'Find how many cubes \1 \2 is than \3.'),
    (r'How many more cups does (\w+) hold than (\w+)\?', r'Find how many more cups \1 holds than \2.'),
    (r'How much (longer|heavier) is ((?:line )?\w+) than ((?:line )?\w+)\?', r'Find how much \1 \2 is than \3.'),
    (r'About how (long|heavy) is ([^?]+)\?', r'Find about how \1 \2 is.'),
    (r'About how much does ([^?]+) hold\?( Circle\.)?', r'Circle the best capacity for \1.'),
    (r'How full is the ([a-z]+)\?', r'Find how full the \1 is.'),
    (r'What is the mass now\?', 'Find the mass now.'),
    (r'When do we ([^?]+)\? Circle 1\.', r'Circle the time when we \1.'),
    (r'When does it end\?', 'Find the time when it ends.'),
    (r'How many hours is it\?', 'Find how many hours it takes.'),
    (r'How many (meters|grams|milliliters|centimeters) is this\?', r'Write this length in \1.'),
    (r'How many (days|hours|months|weeks|minutes) is this\?', r'Write this time in \1.'),
    (r'How far is the (\w+) from home\?', r'Find the distance from home to the \1.'),
    (r'How long is the (\w+)\? (Write \w+ and \w+\.)', r'Find the length of the \1. \2'),
    (r'How long is the (\w+) (in \w+|to the nearest \w+)\?', r'Find the length of the \1 \2.'),
    (r'How long and how wide is the rectangle\?', 'Find the length and the width of the rectangle.'),
    (r'How long is line B\?', 'Write how long line B is.'),
    (r'About how much water is in it\?', 'Find about how much water is in it.'),
    (r'About how many glasses can you fill from the full (\w+)\?', r'Find about how many glasses the full \1 fills.'),
    (r'How much water is in the pitcher now\?', 'Find how much water is in the pitcher now.'),
    (r'How much more water is in (\w) than in (\w)\?', r'Find how much more water is in \1 than in \2.'),
    (r'What day (is|was) (tomorrow|yesterday)\?', r'Which day \1 \2?'),
    (r'What day of the week is the gray date\?', 'Find the day of the week for the gray date.'),
    (r'What day is it\?', 'Find the day of the week.'),
    (r'What time is the arrow at\?', 'Find the time at the arrow.'),
    (r'What time is it\?', 'Find the time.')]]
def asks(p):
    """the question as a task, so that the goal line reads as a plain sentence: "Find how many cubes long the mat is." """
    q = p['prompt']
    if isinstance(p['how'][-1], str) and re.fullmatch(r'\[\[[A-Z]\]\] [a-z ]+', p['how'][-1]): p['how'][-1] = 'So ' + p['how'][-1]      # "So B is longer": the last step says the answer
    for a, b in ASK: q = a.sub(b, q)
    p['prompt'] = q; L = p['how']
    if re.search(r'(^|[.] )Find ((about )?how (much|many)|the time at)', q) and isinstance(L[-1], str): L[-1] = re.sub(r'^(Write|Circle): ', lambda m: f'So {m[1].lower()}: ', L[-1])      # one plain last line, no second "So ..."
def lesson(slug, info, types, exit=None):
    seen = set()
    for t in types:
        for p in t['finish'] + t['own'] + t['ex']:
            if id(p) not in seen: seen.add(id(p)); asks(p)
    for p in exit or []:
        if id(p) not in seen: seen.add(id(p)); asks(p)
    g = slug[0].upper() if slug[0] == 'k' else slug[1]; ex = exit or (types[0]['ex'][:1] + types[1]['ex'][1:2] if types[1]['ex'] else types[0]['ex'])
    qs = [(p['prompt'], p.get('art'), str(p['ans'])) for t in types for p in t['finish'] + t['own']] + [(p['prompt'], p.get('art'), str(p['ans'])) for p in ex]
    assert len(set(qs)) == len(qs) and len(ex) == 2, (slug, [q[0] for q in qs if qs.count(q) > 1])
    return dict(grade=g, cls='gk' if g == 'K' else 'g' + g, std=info['ccss'].replace(', ', ' · '), title=info['title'], types=[{k: v for k, v in t.items() if k != 'ex'} for t in types], exit=ex)
def names(r): w = WHO[1:]; r.shuffle(w); return w

def lessons(): return {}          # shared parts only

# ------------------------------------------------------------------ a scale with an arrow, and a jug
class Scale(Dev):
    """numbers from 0 to top, a number every step, mi small spaces in each step. Subclasses draw it. V = the values that a lesson uses."""
    big = True
    def __init__(s, top, step, un, mi=1, two=None, lab=None):
        s.top, s.step, s.un, s.mi, s.two, s.lab = top, step, un, mi, two, lab or step      # two = ('kg', 'g'): v in the small unit, 1,000 in the big one
    @property
    def sp(s): return s.step // s.mi if s.step % s.mi == 0 else s.step / s.mi
    def say(s, v):
        if s.two:
            a, b = divmod(v, 1000); return f'{a} {s.two[0]} {b} {s.two[1]}' if a and b else f'{a} {s.two[0]}' if a else f'{b} {s.two[1]}'
        return f'{co(v) if isinstance(v, int) else v} {s.un}'
    def nm(s, v): return (str(v // 1000) if s.two else co(v))
    def pic(s, v, col=False, hint=False): return svg(150, s.inner(v, col=col, hint=hint))
    def blank(s): return svg(150, s.inner(None))
    def two_(s, a, b, col=False, B=True): return svg(150, f'<g transform="translate(-54 0)">{s.inner(a, r=.69, col=col)}</g><g transform="translate(52 0)">{s.inner(b if B else None, r=.69, col=col)}</g>' + tx(56, 146, 'A', 18) + tx(162, 146, 'B', 18))
    def lohi(s, v): lo = int(v // s.step * s.step); return lo, lo + s.step
    def on(s, v): return v % s.step == 0
    def half(s, v): return s.mi == 1 and not s.on(v)
    def cnt(s, v):
        """count in steps up to v"""
        n = v // s.step; L = [s.nm(i * s.step) for i in range(1, n + 1)]; return ', '.join(L) if n < 5 else f'{L[0]}, {L[1]} ... {L[-1]}'
    def how(s, v):
        lo, hi = s.lohi(v); A = s.say(v)
        if s.half(v): return [f'Find the 2 numbers: {co(lo)} and [[{co(hi)}]]', f'Look at the middle: [[{co(v) if isinstance(v, int) else v}]]', f'Write the unit: [[{A}]]']
        if s.on(v): return ['Look at the numbers: ' + (f'each mark is [[{s.say(s.step)}]]' if s.lab != s.step else f'they go up by [[{s.nm(s.step)}]]'), f'Find the {s.eye2}: [[{s.nm(v)}]]', f'Write the unit: [[{A}]]']
        return [f'Number before: [[{s.nm(lo)}]]', f'1 small space: [[{s.small()}]]', f'Count on: [[{A}]]']
    def small(s): return f'{s.sp} {s.two[1] if s.two else s.un}'
    def howd(s, v):
        lo, hi = s.lohi(v); A = s.say(v)
        if s.half(v): return [f'Find {co(lo)} and [[{co(hi)}]]', f'{co(v) if isinstance(v, int) else v} is [[halfway]] between them', s.end(A)]
        if s.on(v): return [f'Find [[{s.nm(v)}]] on the {s.nam}', s.end(A)]
        return [f'Find [[{s.nm(lo)}]]', f'Go on [[{(v - lo) // s.sp}]] small space' + ('s' if (v - lo) // s.sp != 1 else ''), s.end(A)]
    def first(s, v): lo, hi = s.lohi(v); return f'I look at the {s.eye}. / It is at {s.nm(v)}.' if s.on(v) else f'I look at the {s.eye}. / It is between {s.nm(lo)} and {s.nm(hi)}.'
    def firstd(s, v): return f'I find {s.say(v)} on the {s.nam}. / I use the small spaces.' if not s.on(v) else f'I find {s.nm(v)} on the {s.nam}.'
    def nl(s, v, h='It shows:'):
        lo, hi = s.lohi(v); A = s.say(v); n = s.nm
        if s.on(v): return nline(0, s.top, s.step, [[0, '0', None, 'y'], [v, n(v), None, 'g']], [[0, v, A, 'o']], [(f'The {s.nam} starts at [y:0]. ' + (f'Each mark is [y:{s.say(s.step)}].' if s.lab != s.step else f'The numbers go up by [y:{s.say(s.step) if s.two else co(s.step)}].'), 1, 0), (f'Count up: [o:{s.cnt(v)}].', 2, 1), (f'It is [a:{A}].', 2, 1, 'We read the number and the unit.', f'It shows *{A}*.')], A, h)
        k = round((v - lo) / s.sp) if s.mi > 1 else 0; sp = s.sp if s.mi > 1 else s.step / 2
        return nline(lo, hi, sp, [[lo, n(lo), None, 'y'], [hi, n(hi), None, 'y'], [v, vf(A), None, 'g']], [[lo, v, 'halfway' if s.half(v) else f'{k} space{"s" if k > 1 else ""}', 'o']], [(f'It is between [y:{n(lo)}] and [y:{n(hi)}].', 2, 0), (f'It is [o:halfway].' if s.half(v) else f'There are {s.mi} small spaces. Each one is [o:{s.small()}].', 2, 0), (f'It is [a:{A}].', 3, 1, 'We look at the small spaces between the 2 numbers.', f'It shows *{A}*.')], A, h)
    def tools(s, v): return [s.nl(v)]
    # ---- more or less
    def sumn(s, v, d):
        u = v + d; w = lambda x: s.nm(x) if not s.two else str(x); return f'{co(v)} {"+" if d > 0 else "−"} {co(abs(d))} = '
    def change(s, v, d, who, done=0, draw=False):
        u = v + d; A = s.say(u); D = s.say(abs(d)); t = (s.more if d > 0 else s.less).format(who=who, d=D)
        # a jump past the next whole one: say it with the units
        sm = f'{s.say(v)} {"+" if d > 0 else "−"} {D} = '
        tl = nline(max(0, min(v, u) - s.step), min(s.top, max(v, u) + s.step), s.sp if s.mi > 1 else s.step, [[v, vf(s.say(v)), 'before', 'y'], [u, vf(A), 'now', 'g']], [[v, u, f'{"+" if d > 0 else "−"} {D}', 'o']], [(f'It shows [y:{s.say(v)}].', 1, 0), (f'{"More" if d > 0 else "Less"}: go {"on" if d > 0 else "back"} [o:{D}].', 2, 1), (f'{sm}[a:{A}].', 2, 1, f'{"More" if d > 0 else "Less"} means the number goes {"up" if d > 0 else "down"}.', f'Now it is *{A}*.')], A, 'Now:')
        return make(f'{t} {s.qnd if draw else s.qn}', [f'Read it first: [[{s.say(v)}]]', f'{"Add" if d > 0 else "Subtract"}: {sm}[[{A}]]', s.end(A) if draw else f'The new amount: [[{A}]]'], A, [tl], (f'It shows {s.say(v)}. / I {"add" if d > 0 else "take away"} {D}.', f'Now it is [{A}].'), s.cv(u), done, s.pic(v), s.pic(u, True), A, [s.pic(v, True), s.pic(u, True)], s.big)
    def chC(s, v, d):
        u = v + d; A = s.say(u); D = s.say(abs(d)); sm = f'{{b:{s.say(v)}}} {"+" if d > 0 else "−"} {{o:{D}}} = '
        return chart(f'{"More" if d > 0 else "Less"}: what now?', (s.more if d > 0 else s.less).format(who='Omar', d='{o:' + D + '}'), [('Read it first', f'It shows {{b:{s.say(v)}}}.', s.pic(v, True)), ('Add' if d > 0 else 'Subtract', f'{sm}{{y:{A}}}', svg(150, eqv(s, v, d))), ('The new amount', f'Now it shows {{y:{A}}}. {{g:✓}}', s.pic(u, True))], f'Do not stop at {D}. ' + (f'If Omar {s.lessw}, subtract.' if d > 0 else f'If Omar {s.morew}, add.'), f'“It was {s.say(v)}. Now it is {A}.”')
    # ---- 2 of them
    def nl2(s, a, b, A): m, n = max(a, b), min(a, b); x, y = ('A', 'B') if a > b else ('B', 'A'); return nline(max(0, n - s.step), min(s.top, m + s.step), s.sp if s.mi > 1 else s.step, [[n, vf(s.say(n)), y, 'y'], [m, vf(s.say(m)), x, 'g']], [[n, m, s.say(m - n), 'o']], [(f'{y} is at [y:{s.say(n)}].', 1, 0), (f'{x} is at [g:{s.say(m)}].', 2, 0), (f'From {s.say(n)} to {s.say(m)} is [o:{s.say(m - n)}]. The answer is [a:{A}].', 2, 1, 'The jump from one to the other is the difference.', f'The answer is *{A}*.')], A)
    def diff(s, a, b, done=0):
        m, n = max(a, b), min(a, b); x, y = ('A', 'B') if a > b else ('B', 'A'); A = s.say(m - n); return make(s.qdiff.format(x=x, y=y), [f'Read both: A [[{s.say(a)}]], B [[{s.say(b)}]]', f'Subtract: {s.say(m)} − {s.say(n)} = [[{A}]]', f'Write the answer: [[{A}]] {s.cmpw}'], f'{A} {s.cmpw}', [s.nl2(a, b, A)], ('I read both. / I take the small one from the big one.', f'{x} is [{A}] {s.cmpw}.' if s.nam == 'scale' else f'{x} has [{A}] {s.cmpw}.'), s.cv(m), done, s.two_(a, b), s.two_(a, b, True), A, [s.two_(a, b), s.two_(a, b, True)], s.big)
    def diffd(s, a, b, done=0):
        d = b - a; A = s.say(b); D = s.say(abs(d)); return make(s.qdiffd.format(d=D, w=(s.cmpw if d > 0 else s.cmpl)), [f'A shows [[{s.say(a)}]]', f'{"Add" if d > 0 else "Subtract"}: {s.say(a)} {"+" if d > 0 else "−"} {D} = [[{A}]]', s.end(A)], A, [s.nl2(a, b, A)], (f'I read A. / I go {"up" if d > 0 else "down"} {D}.', f'B shows [{A}].'), s.cv(b), done, s.two_(a, b, B=False), s.two_(a, b, True), A, [s.two_(a, b, B=False), s.two_(a, b, True)], s.big)
    def chD(s, a, b):
        m, n = max(a, b), min(a, b); x, y = ('A', 'B') if a > b else ('B', 'A'); A = s.say(m - n)
        return chart(s.nd, s.qdiff.format(x=x, y=y), [('Read both', f'A shows {{b:{s.say(a)}}}. B shows {{o:{s.say(b)}}}.', s.two_(a, b, True)), ('Subtract', f'Take the small number from the big one: {{y:{A}}}', svg(150, tx(110, 56, f'{s.say(m)} − {s.say(n)}', round(min(26, 200 / len(f"{s.say(m)} − {s.say(n)}") / .54), 1)) + big('= ' + A, 26, 76))), ('Write the answer', f'{x} is {{y:{A}}} {s.cmpw}. {{g:✓}}' if s.nam == 'scale' else f'{x} has {{y:{A}}} {s.cmpw}. {{g:✓}}', svg(150, tx(110, 60, x, 40, BL) + big(f'{A} {s.cmpw}', 24, 78)))], 'Read each one with its own numbers. Do not guess from the picture.', f'“{x} has {s.say(m)}. {y} has {s.say(n)}. The difference is {A}.”')
    # ---- is it right
    def wrong(s, v):
        lo, hi = s.lohi(v)
        if s.on(v): return (s.say(v + s.step), f'WHO read the next number.') if v + s.step <= s.top else None
        if s.half(v): return s.say(hi), f'WHO read {co(hi)}. It is only halfway to {co(hi)}.'
        k = round((v - lo) / s.sp); per = 10 if s.sp > 10 else 1; w = lo + k * per; un = s.two[1] if s.two else s.un
        return (s.say(w), f'WHO counted each space as {per} {un}. 1 space is {s.small()}.') if s.sp > 1 else (s.say(v + 1), 'WHO counted 1 space too many.')
    def good(s, v): return 'I read it the same way.'
    def bad(s, v): d = s.step if s.on(v) else s.sp * 2 if s.mi > 2 else s.step // 2 if s.mi == 2 else s.step / 2; return v + d if v + d <= s.top and (v // s.step) % 2 else v - d if v - d > 0 else v + d
    def wpic(s, w, v): return svg(150, f'<g transform="translate(-54 0)">{s.inner(w, r=.69)}</g><g transform="translate(52 0)">{s.inner(None, r=.69)}</g>' + tx(56, 147, 'wrong', 15, '#111', 'middle', 400) + tx(162, 147, 'right', 15, '#111', 'middle', 400))
    def whypic(s, v): return s.pic(v, True, True)
    # ---- how to read it
    def chart(s, v):
        lo, hi = s.lohi(v); A = s.say(v); e = s.eye
        if s.on(v): c = [('Look at the numbers', (f'Go up by {{y:{co(s.lab)}}}. Each mark is {{b:{s.say(s.step)}}}.' if s.lab != s.step else f'They start at 0 and go up by {{b:{s.say(s.step) if s.two else co(s.step)}}}.'), svg(150, s.inner(None, col=True, lit=[0, s.lab]))), (f'Find the {s.eye2}', f'The {{o:{e}}} is at {{o:{s.nm(v)}}}.', svg(150, s.inner(v, col=True, lit=[v]))), ('Write the unit', f'It is {{y:{A}}}. {{g:✓}}', svg(150, big(A, 34, 52)))]
        elif s.half(v): c = [('Find the 2 numbers', f'It is between {{b:{co(lo)}}} and {{b:{co(hi)}}}.', svg(150, s.inner(v, col=True, lit=[lo, hi]))), ('Look at the middle', f'The {{o:{e}}} is {{o:halfway}}.', svg(150, half_(co(lo), co(hi), co(v) if isinstance(v, int) else v))), ('Write the unit', f'It is {{y:{A}}}. {{g:✓}}', svg(150, big(A, 32, 52)))]
        else:
            k = round((v - lo) / s.sp); T_ = f'{co(s.step)} {s.un if not s.two else s.two[1]}'
            c = [('Number before', f'The {{o:{e}}} is past {{b:{s.nm(lo)}}}, not at {s.nm(hi)} yet.', svg(150, s.inner(v, col=True, lit=[lo]))), ('1 small space', f'{{b:{T_}}} has {s.mi} small spaces. Each one is {{o:{s.small()}}}.', svg(150, spaces(s.nm(lo), s.nm(hi), s.mi, k, s.sp))), ('Count on', f'{{b:{s.say(lo)}}} and {{o:{co((v - lo))} {s.two[1] if s.two else s.un}}}. It is {{y:{A}}}. {{g:✓}}' if lo else f'Count {k} spaces: {{y:{A}}}. {{g:✓}}', svg(150, big(A, 32, 52)))]
        bad = f'Do not read the next number. Look where the {e} really is.' if s.on(v) else f'It is past {s.nm(lo)}, but it is not {s.nm(hi)}. Look between the numbers.' if s.half(v) else f'1 small space is not always 1. Here it is {s.small()}.' if s.sp != 1 else 'Count the spaces, not the marks.'
        return chart(s.nr, s.ask(v), c, bad, f'“It is at {s.nm(v)}. It is {A}.”' if s.on(v) else f'“It is between {s.nm(lo)} and {s.nm(hi)}. It is {A}.”')
def eqv(s, v, d): A, B, C = s.say(v), s.say(abs(d)), s.say(v + d); t = f'{"+" if d > 0 else "−"} {B}'; return tx(110, 44, A, 24, BL) + tx(110, 78, t, 24, OR) + ln(40, 88, 180, 88) + big(C, 25, 98)
def half_(a, b, m): return ln(20, 90, 200, 90, '#111', 3) + ''.join(ln(x, 78, x, 102, '#111', 3) for x in (20, 200)) + tx(26, 124, a, 18) + tx(192, 124, b, 18) + ln(110, 70, 110, 104, OR, 4) + hl(74, 32, 72, 30) + tx(110, 54, m, 21, OR)
def spaces(a, b, n, k, sp):
    w = 180 / n; o = ln(20, 84, 200, 84, '#111', 3)
    for i in range(n + 1): x = 20 + i * w; o += ln(x, 70 if i % n == 0 else 76, x, 98 if i % n == 0 else 92, '#111', 2.4 if i % n == 0 else 1.6)
    for i in range(k): x = 20 + i * w; o += f'<path d="M{f1(x + 1)} 68Q{f1(x + w / 2)} 44 {f1(x + w - 1)} 68" fill="none" stroke="{OR}" stroke-width="2.4"/>'
    return o + tx(24, 122, a, 18) + tx(194, 122, b, 18) + tx(20, 36, f'1 space = {co(sp) if isinstance(sp, int) else sp}', 17, OR, 'start')

class Dial(Scale):
    """a round scale: 0 is at the bottom left, the numbers go around like a clock"""
    nam, eye, ref, cmpw, cmpl = 'scale', 'arrow', 'The mass', 'heavier', 'lighter'; eye2, morew, lessw = 'arrow', 'puts on more', 'takes some off'; nr = 'Read the scale'; nd = 'How much heavier?'
    more, less, qn, qnd = '{who} puts on {d} more.', '{who} takes off {d}.', 'What is the mass now?', 'Draw the new arrow.'; qdiff = 'How much heavier is {x} than {y}?'; qdiffd = 'B is {d} {w} than A. Draw the arrow on B.'
    def __init__(s, *a, things=('box', 'bag', 'book', 'package'), **k): super().__init__(*a, **k); s.things = things
    def ask(s, v): return f'What is the mass of the {s.things[int(v * 7 // max(1, s.sp)) % len(s.things)]}?'
    def askd(s, v): return f'Draw an arrow to show {s.say(v)}.'
    def askf(s, v, who): return f'{who} wants to show {s.say(v)}. The arrow is wrong. Draw it right on the second scale.'
    def end(s, A): return f'Draw the arrow at [[{A}]]'
    def ang(s, v): return math.radians(-140 + 280 * v / s.top)
    def inner(s, v, col=False, hint=False, r=1, lit=()):
        cx, cy, R = 110, 74 if r == 1 else 68, 70 * r; p = lambda d, a: (cx + d * math.sin(a), cy - d * math.cos(a)); n = s.top // s.step if s.top % s.step == 0 else int(s.top / s.step)
        o = f'<circle cx="{cx}" cy="{cy}" r="{f1(R)}" fill="{"#FFFDF4" if col else "#fff"}" stroke="#222" stroke-width="3"/>'
        if hint and v is not None:
            lo = 0 if s.on(v) else s.lohi(v)[0]; a, b = s.ang(lo), s.ang(v); q, w = p(R - 5, a), p(R - 5, b); o += f'<path d="M{f1(q[0])} {f1(q[1])}A{f1(R - 5)} {f1(R - 5)} 0 {1 if b - a > math.pi else 0} 1 {f1(w[0])} {f1(w[1])}" fill="none" stroke="{OR}" stroke-width="7" opacity=".55"/>'; lit = lit or ([v] if s.on(v) else list(s.lohi(v)))
        for i in range(n * s.mi + 1):
            a = s.ang(i * s.step / s.mi); j = i % s.mi == 0; q, w = p(R - 2, a), p(R - (10 if j else 6 if s.mi != 10 or i % 5 else 8), a); o += ln(*q, *w, '#222', 2.2 if j else 1.1)
        z = (14 if r == 1 else 12.5) if len(s.nm(s.top)) < 4 else 12 if r == 1 else 11
        for i in range(n + 1):
            x = i * s.step
            if (x % s.lab if s.lab != s.step else r < 1 and n > 6 and i % 2): continue
            t = s.nm(x); q = p(R - 13 - z * .35 - len(t) * z * .19 * abs(math.sin(s.ang(x))) , s.ang(x)); q = (q[0], q[1])
            if x in lit: o += hl(q[0] - len(t) * z * .29 - 4, q[1] - z * .62, len(t) * z * .58 + 8, z * 1.25)
            o += tx(round(q[0], 1), round(q[1] + z * .36, 1), t, z)
        o += tx(cx, round(cy + R * .84, 1), s.un if not s.two else s.two[0], 15 if r == 1 else 13, '#333')
        if v is not None:
            a = s.ang(v); tip = p(R * (.5 if len(s.nm(s.top)) < 4 else .42) if r == 1 else R * .42, a); tail = p(-R * .14, a); c = OR if col else '#111'; h1, h2 = p(R * .36 * (1 if r == 1 else .85), a - .17), p(R * .36 * (1 if r == 1 else .85), a + .17); o += ln(*tail, *tip, c, 4 if r == 1 else 3.4, 'stroke-linecap="round"') + f'<path d="M{f1(p(R * .58 if len(s.nm(s.top)) < 4 and r == 1 else R * .5, a)[0])} {f1(p(R * .58 if len(s.nm(s.top)) < 4 and r == 1 else R * .5, a)[1])}L{f1(h1[0])} {f1(h1[1])}L{f1(h2[0])} {f1(h2[1])}z" fill="{c}"/>'
        return o + f'<circle cx="{cx}" cy="{cy}" r="{f1(5 * r)}" fill="#111"/>'
    def tools(s, v):
        k = dict(k='scale', mode='dial', value=v if not s.two else v / 1000, max=s.top if not s.two else s.top / 1000, step=s.step if not s.two else s.step / 1000, minor=s.mi, unit=s.un if not s.two else s.two[0])
        return [k, s.nl(v, 'Mass:')]
    def toold(s, v): return s.tools(v)[1 if s.two and v % 1000 else 0:]
    def cv(s, v): return (['Put a real thing on a scale.', 'Watch the arrow turn.', f'Read it: {s.say(v)}.'], ['Look at the numbers around the scale.', 'Find where the arrow is.', f'Write {s.say(v)}.'])
    def right(s, v, who, ok, done=0): p = super().right(v, who, ok, done); p['tools'] = p['tools'][1:]; return p
    def fix(s, v, who, done=0): p = super().fix(v, who, done); p['tools'] = p['tools'][1:]; return p

class Jug(Scale):
    nam, eye, ref, cmpw, cmpl = 'pitcher', 'top of the water', 'The volume', 'more', 'less'; eye2, morew, lessw = 'water', 'pours in more', 'pours some out'; nr = 'Read the pitcher'; nd = 'How much more water?'
    more, less, qn, qnd = '{who} pours in {d} more.', '{who} pours out {d}.', 'How much water is in the pitcher now?', 'Draw the new water line.'; qdiff = 'How much more water is in {x} than in {y}?'; qdiffd = 'B has {d} {w} water than A. Draw the water in B.'
    def ask(s, v): return 'What is the volume of the water?'
    def askd(s, v): return f'Draw the water. The volume is {s.say(v)}.'
    def askf(s, v, who): return f'{who} wants {s.say(v)} of water. The first pitcher is wrong. Draw the water in the second pitcher.'
    def end(s, A): return f'Draw the water line at [[{A}]]'
    def inner(s, v, col=False, hint=False, r=1, lit=()):
        W, H = (82, 118) if r == 1 else (52, 106); x, y = 110 - W / 2 + (8 if r == 1 else 12), 12 if r == 1 else 10; b = y + H; h = lambda q: b - (H - 8) * q / s.top; o = ''; n = round(s.top / s.step)
        if v: o += f'<rect x="{f1(x)}" y="{f1(h(v))}" width="{W}" height="{f1(b - h(v))}" fill="{W5 if col else WA}"/>' + ln(x, h(v), x + W, h(v), BL if col else '#111', 2.6)
        if hint and v is not None: lit = lit or ([v] if s.on(v) else list(s.lohi(v)))
        for i in range(1, n * s.mi + 1):
            j = i % s.mi == 0; q = i * s.step / s.mi; o += ln(x, h(q), x + (20 if j else 11) * (1 if r == 1 else .8), h(q), '#222', 2 if j else 1.1)
        z = 14 if r == 1 else 12
        for i in range(1, n + 1):
            q = i * s.step; t = s.nm(q)
            if s.lab != s.step and q % s.lab: continue
            if s.two: t += ' ' + s.two[0]
            if q in lit: o += hl(x - 8 - len(t) * z * .58 - 3, h(q) - z * .62, len(t) * z * .58 + 6, z * 1.25)
            o += tx(round(x - 7, 1), round(h(q) + z * .36, 1), t, z, '#111', 'end')
        if hint and v is not None and not s.on(v): lo = s.lohi(v)[0]; o += ln(x + W * .62, h(lo), x + W * .62, h(v), OR, 5)
        o += f'<path d="M{f1(x - 1)} {y}V{f1(b - 6)}q0 6 6 6H{f1(x + W - 5)}q6 0 6 -6V{y}" fill="none" stroke="#222" stroke-width="3" stroke-linejoin="round"/>'
        if r == 1: o += f'<path d="M{f1(x + W + 1)} {y + 22}h14q10 0 10 10v34q0 10 -10 10h-14" fill="none" stroke="#222" stroke-width="3"/>'
        return o + (tx(round(x + W + 6, 1), y + 11, s.un, 14, '#333', 'start') if not s.two and r == 1 else tx(round(x - 7, 1), round(b + 3, 1), s.un, 13, '#333', 'end') if not s.two else '')
    def tools(s, v):
        j = dict(k='jug', value=v, max=s.top, step=s.sp if s.mi > 1 else s.step, unit=s.un); on = v % (s.sp if s.mi > 1 else s.step / 2) == 0
        return ([j] if on and s.nm(s.top) and not s.two else []) + [s.nl(v, 'Volume:')]
    def toold(s, v): return [s.nl(v, 'Volume:')]
    def cv(s, v): return (['Pour water into a real pitcher.', 'Put your eyes at the top of the water.', f'Read it: {s.say(v)}.'], ['Look at the numbers on the pitcher.', 'Find the top of the water.', f'Write {s.say(v)}.'])
    def right(s, v, who, ok, done=0): p = super().right(v, who, ok, done); p['tools'] = p['tools'][-1:]; return p

def changeT(d, r, w, vals, steps, name=None):
    """more or less: vals = where it can be; steps = how much more or less"""
    U = set(); q = []
    while len(q) < 9:
        v = r.choice(vals); k = r.choice(steps) * (1 if len(q) % 3 else -1 if len(q) else 1)
        if not 0 < v + k <= d.top or v + k == abs(k) * 0 or (v, k) in U or v == abs(k) or v + k not in vals: continue
        U.add((v, k)); q.append((v, k))
    f = lambda i, **k: d.change(*q[i], w[i % len(w)], **k)
    return typ(name or 'More or less', d.chC(*q[0]), [f(1, done=1), f(2), f(3), f(4), f(5, draw=True), f(6, draw=True)], [f(7), f(8, draw=True)])
def diffT(d, r, vals, name=None):
    U = set(); q = []
    while len(q) < 9:
        a, b = r.sample(vals, 2); k = (min(a, b), max(a, b))
        if k in U or abs(a - b) in (a, b) or abs(a - b) < d.sp: continue
        U.add(k); q.append((a, b))
    return typ(name or d.nd, d.chD(*q[0]), [d.diff(*q[1], 1), d.diff(*q[2]), d.diff(*q[3]), d.diff(*q[4]), d.diffd(*q[5]), d.diffd(*q[6])], [d.diff(*q[7]), d.diffd(*q[8])])
