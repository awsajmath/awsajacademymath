"""Mastery Practice, Grades 3 and 4 number and measures (gc_*.py): what those files share.
A kind of problem = a class (like decops.K): text, how, say, cv, tools, figs, cards, wrong. fill(v) says the whole sentence with v as
the answer; Mk picks the numbers by the lesson's name and makes the types."""
import random, re
from draw import *
from content import P, M
from column import WHO, index, two
from decimals import summed
from decops import K as K0, lines, rect, top, two_bar, equal_bar, hops, fig

PN = ['ones', 'tens', 'hundreds', 'thousands', 'ten thousands', 'hundred thousands', 'millions']
SH = ['O', 'T', 'H', 'Th', 'TTh', 'HTh', 'M']
def c(n): return f'{n:,}' if n >= 0 else f'{M}{-n:,}'
def pn(e, d=2): return PN[e] if d != 1 else PN[e][:-1]
def cap(s): return s[0].upper() + s[1:]
def digs(n): s = str(n); return [(len(s) - 1 - i, int(x)) for i, x in enumerate(s)]       # [(place, digit)] from the left
def cols_(n): return [SH[e] for e in range(len(str(n)) - 1, -1, -1)]
def pv(n): return dict(k='pvchart', cols=cols_(n), digits=n)
def pw(whole, parts, ans): return dict(k='partwhole', whole=whole, parts=parts, answer=ans)
def nl(a, b, step, **k): return dict(k='numberline', **{'from': a}, to=b, step=step, **k)
def col(o, a, b): return dict(k='column', op=o, a=a, b=b, mode='steps')
def bar(o, a, b): return dict(k='barmodel', mode='partwhole', whole='?', parts=[a, b], answer=a + b) if o == '+' else dict(k='barmodel', mode='partwhole', whole=a, parts=[b, '?'], answer=a - b)
def nice(a, b):
    """from, to, step of a number line that holds a and b"""
    lo, hi = min(a, b), max(a, b); st = 1
    while (hi - lo) / st > 12: st *= 10 if str(st)[0] == '5' and (hi - lo) / st > 60 else (5 if str(st)[0] == '1' else 2)
    return lo // st * st, -(-hi // st) * st, st
def jump(o, a, b): r = a + b if o == '+' else a - b; f, t, st = nice(a, r); return nl(f, t, st, labels='ends', jumps=[[a, r, (o if o == '+' else M) + c(b)]])
def arith(o, a, b, more=()): return [bar(o, a, b), col(o, a, b), *more]
def row(n, y, h=36, C={}, hi=(), t=None, blank=(), names=True, x=None):
    """the digits of n in their places, the names over them"""
    t = max(t or 0, len(str(n)) - 1); w = min(44, 206 / (t + 1)); x0 = 110 - w * (t + 1) / 2; D = dict(digs(n)); o = ''
    for e in range(t, -1, -1):
        X = x0 + (t - e) * w
        if e in hi: o += hl(X + 1, y + 1, w - 2, h - 2)
        if names: o += tx(X + w / 2, y - 6, SH[e], 14 if w > 30 else 12, '#333')
        o += f'<rect x="{X:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="none" stroke="#444" stroke-width="1.6"/>'
        if e in D and e not in blank: o += tx(round(X + w / 2, 1), y + h * .76, D[e], round(min(h * .72, w * .8), 1), C.get(e, '#111'))
    return o
def big(s, y=76, z=38, col_='#111', lit=False): k = min(z, 208 / max(1, len(s)) / .56); w = min(218, len(s) * k * .58 + 14); return (hl(110 - w / 2, y - k * .9, w, k * 1.26) if lit else '') + tx(110, y, s, round(k, 1), col_)


def roomy(h):
    """a long name and a long example do not fit on one line of the chart: the example goes under the name"""
    n = len(re.sub(r'<[^>]+>', '', h.split('</small>')[1].split('<div class="ms-dg">')[0]).replace('Example ', '')); return h.replace('ms-chart in"', 'ms-chart"', 1) if n > 44 else h


class K(K0):
    q = True; fix = 'Use the steps again.'
    def fill(s, v): return f'{s.e} = {v}'
    def fin(s): return s.fill(s.a)
    def show(s): return s.e
    def key(s): return s.e
    def sq(s): return f'{s.e} = ?'
    def sa(s): return s.a                                  # the answer of the bare sum
    def text(s): return f'{s.e} ='
    def right_(s): return s.fin()                          # "No. ..." says this
    def solve(s): return f'Solve it yourself: {s.fill("[[" + s.a + "]]")}'
    def drawn(s): return s.cards()[0][0][2]              # the picture of card 1, with this problem's numbers: the ticked step of the first Finish it


def end(s, a, b):
    """the last line of what students say, the answer in a box"""
    t = s.fin(); return (t[:-len(s.a)] + '[' + s.a + ']' if t.endswith(s.a) else t.replace(s.a, '[' + s.a + ']', 1) if s.a in t else t) + '.'
def prob(s, done=0, pic=False):
    p = P(s.text(), s.how(), s.a, s.tools(), (s.say(), end(s, 0, 0)), s.cv(), q=s.q, done=done, pic=svg(140, s.drawn()) if pic and done and s.drawn() else '')
    if done and getattr(s, 'mk', None): p['prompt'] = s.mk
    if getattr(s, 'sy2', None): p['say'] = s.sy2
    return fig(summed(p, s.sq(), s.sa(), s.fin() + '.'), *s.figs())
def right(s, who, ok, done=0):
    w, why = s.wrong(); assert w and w != s.a, (s.e, w); y = 'My answer is the same.' if ok else f'{who} {why}.'
    p = P(f'{who} says {s.fill(s.a if ok else w)}. Is {who} right?', [s.solve(s.a if ok else w) if callable(s.__dict__.get('sv')) else s.solve(), getattr(s, 'cmp_', 'Compare') + ': [[' + ('match' if ok else 'do not match') + ']]', f'Say why: [[w|{y}]]'], f'Yes. {s.right_()}.' if ok else f'No. {s.right_()}. {y}',
          s.tools(), (s.swhy, f'{end(s, 0, 0)} / {who} is [{"right" if ok else "not right"}].'), s.cv(), q=True, done=done)
    return fig(summed(p, s.sq(), s.sa(), f'So {s.fin()}. {who} is {"right" if ok else "not right"}.'), *s.figs())
def chA(s): cs, bad, sy = s.cards(); return chart(s.title, s.show(), [(t, w, svg(140, v)) for t, w, v in cs], bad, sy)
def chR(s, name='Is it right?'):
    w, why = s.wrong(); t = s.right_(); z = min(25, 118 / max(len(w), len(s.a)) / .56); W = lambda y, v, k: hl(64, y - 26, 122, 36) + tx(125, y, v, round(z, 1), k)
    T_ = [f'No. {t}.'] if len(t) < 23 else two('No.', t + '.') if len(t) > 23 else ['No.', t + '.']; L = T_ + two('', f'Omar {why}.')[1:]; g = 104 / (len(L) + .4)
    say = svg(130, '<rect x="4" y="10" width="212" height="112" rx="8" fill="#FFF8DC" stroke="#999"/>' + ''.join(tx(110, round(14 + g * (i + .8), 1), x, round(min(16.5, 204 / len(x) / .5), 1), '#0D47A1') for i, x in enumerate(L)))
    cs = [('Solve it yourself', 'Use the steps. Do not look at Omar’s answer first.', svg(140, s.figs()[1])), ('Compare', 'Look at the 2 answers. The {y:answers} do not match.', svg(140, tx(32, 52, 'Omar', 17) + W(52, w, RE) + tx(32, 110, 'Me', 17) + W(110, s.a, BL) + tx(202, 86, '✗', 28, RE))), ('Say why', f'Find the step that went wrong. {{r:Omar {why}.}} {s.fix}', say)]
    for i, x in getattr(s, 'R3', {}).items(): cs[i] = (*x[:2], x[2] or cs[i][2])                      # other cards for this kind
    return chart(name, f'Omar says {s.fill(w)}.', cs, 'Do not only write “no”. Show the right answer and say why.', f'“Omar is not right. Omar {why}.”')


class Mk:
    """picks the problems of one lesson: no two the same"""
    def __init__(s, slug): s.slug = slug; s.r = random.Random(slug); s.R = s.r.randrange; s.seen = set(); s.who = [w for w in WHO if w != 'Omar']; s.r.shuffle(s.who); s.oks = [False, True] + s.r.sample([False, True, True, False], 4)
    def pick(s, make, f=None):
        for _ in range(60000):
            x = make()
            if x is None or not x.ok() or x.key() in s.seen or f and not f(x): continue
            s.seen.add(x.key()); return x
        raise SystemExit(f'no numbers for {s.slug}')
    def T(s, name, ch, fin, own): return dict(name=name, chart=ch, finish=[fin(0), fin(1)], own=[own(i) for i in range(4)])
    def three(s, mk, ch=None, f=None, name=None, pic=True):
        """mk = a maker, or a list of 6 (it gets harder); ch = what the chart's numbers must be like"""
        L = mk if isinstance(mk, (list, tuple)) else [mk] * 6; x = s.pick(L[0], ch); t = dict(name=name or x.title, chart=chA(x))
        return dict(t, finish=[prob(s.pick(L[i], f), 1 - i, pic) for i in range(2)], own=[prob(s.pick(L[i], f)) for i in range(2, 6)])
    def rt(s, mk, ch=None, f=None):
        L = mk if isinstance(mk, (list, tuple)) else [mk] * 6; g = lambda x: (lambda w: w and w != x.a and w != '0')(x.wrong()[0]) and (not f or f(x))
        return s.T('Is it right?', chR(s.pick(L[0], lambda x: g(x) and (not ch or ch(x)))), lambda i: right(s.pick(L[i], g), s.who[i], s.oks[i], 1 - i), lambda i: right(s.pick(L[i + 2], g), s.who[i + 2], s.oks[i + 2]))
    def out(s, types, ex):
        for t in types: t['chart'] = roomy(t['chart'])
        i = index()[s.slug]; return dict(grade=s.slug[1], cls='g' + s.slug[1], std=i['ccss'].replace(', ', ' · '), title=i['title'], types=types, exit=ex)


class G(K):
    """a kind of problem written as data: title, e, a, t (the words, with color marks), h (steps), T (tools), f (pictures before and after),
    C (3 cards), bad, si (say it), y (say), v (hands on, draw), w (a wrong answer, why), Q (the bare sum), A (its answer), F (the last line)"""
    def __init__(s, **k):
        s.__dict__.update(k); t = k.get('t'); s.mk = t if t and '{' in t else None
        if k.get('u'): s.sy2 = (s.y, f'{s.F}'.replace(s.A, f'[{s.A}]') + f'. / The answer is [{s.a}].') if s.F.endswith(s.A) else (s.y, f'{s.F}. / The answer is [{s.a}].')
    def ok(s): return True
    def key(s): return s.__dict__.get('k', s.e)
    def text(s): return plain(s.t) if 't' in s.__dict__ else f'{s.e} ='
    def show(s): return s.__dict__.get('S') or s.__dict__.get('t') or s.e
    def fill(s, v): return s.V(v) if 'V' in s.__dict__ else f'{s.e} = {v}'
    def fin(s): return s.__dict__.get('F') or s.fill(s.a)
    def right_(s): return s.__dict__.get('Z') or s.fill(s.a)
    def solve(s, v=None): return s.sv(v) if 'sv' in s.__dict__ else K.solve(s)
    def how(s): return s.h
    def say(s): return s.y
    def cv(s): return s.v
    def tools(s): return s.T
    def figs(s): return s.f
    def cards(s): return s.C, s.bad, s.si
    def wrong(s): return s.w
    def sq(s): return s.__dict__.get('Q') or f'{s.e} = ?'
    def sa(s): return s.__dict__.get('A') or s.a
def plain(t): return re.sub(r'\{[boyrg]:([^{}]*)\}', r'\1', t)


# ------------------------------------------------------------------ pictures with big numbers
def fit(t, w, z=19): return round(max(8, min(z, w / max(1, len(str(t))) / .56)), 1)
def barn(ps, whole, q=None, y=54, C=(LB, LO, '#F9CFCB'), K_=(BL, OR, RE), h=38, names=None, wc='#111'):
    """a bar with parts of any size; q = the number of the part that is not known, or 'w'"""
    v = [max(float(p), float(sum(ps)) * (.3 if len(ps) < 3 else .26)) for p in ps]; k = 200 / sum(v); x = 10; o = ''
    for i, p in enumerate(ps):
        w = v[i] * k; t = '?' if q == i else c(p); o += rect(x, w, y, h, YE if q == i else C[i % 3], t, '#111' if q == i else K_[i % 3], 19 if q == i else fit(t, w - 6))
        if names: o += tx(round(x + w / 2, 1), y + h + 18, names[i], fit(names[i], w + 4, 14), '#333')
        x += w
    return o + top(10, 210, y - 6, '?' if q == 'w' else c(whole), c=wc, q=q == 'w')
def relab(s, old, new, w=52):
    """other words on a part of a bar, small enough to fit"""
    return re.sub(r'font-size="[\d.]+"([^>]*)>' + re.escape(old) + '<', lambda m: f'font-size="{fit(new, w)}"{m[1]}>{new}<', s, count=1)
def bar2(A, B, y=16, q=None, na='', nb='', d=True):
    """2 bars, one under the other: the longer one, the shorter one and the difference (q: '?')"""
    x0 = 10 if not na else 12 + 8.2 * max(len(na), len(nb)); W = 210 - x0; hi = max(A, B); o = ''; k = lambda v: max(.38 * W, min(.74 * W, W * float(v) / float(hi))) if v != hi else W
    for i, (v, nm, f_, cl) in enumerate(((A, na, LB, BL), (B, nb, LO, OR))):
        Y = y + i * 46; w = k(v); o += (tx(x0 - 5, Y + 24, nm, 14, '#333', 'end') if nm else '') + rect(x0, w, Y, 36, f_, c(v), cl, fit(c(v), w - 6))
        if v != hi and d: t = '?' if q else c(hi - v); o += f'<rect x="{x0 + w:.1f}" y="{Y}" width="{W - w:.1f}" height="36" fill="{YE}" stroke="#222" stroke-dasharray="5 4"/>' + tx(round(x0 + w + (W - w) / 2, 1), Y + 24, t, fit(t, W - w - 4))
    return o
def eqb(k, each, whole, q=None, y=54, h=38, lab=None):
    """k equal parts"""
    w = 200 / k; t = '?' if q == 'e' else c(each); z = fit(t, w - 7)
    return ''.join(rect(10 + i * w, w, y, h, YE if q == 'e' else LB, t if len(t) * z * .54 < w + 1 else '', '#111' if q == 'e' else BL, z) for i in range(k)) + top(10, 210, y - 6, '?' if q == 'w' else c(whole), q=q == 'w') + tx(110, y + h + 22, lab or f'{k} equal parts', 16, OR)
def ec(y, *w, z=25, W=204):
    """one line of text with a color for each part: (text, color[, yellow])"""
    L_ = lambda t: len(t) - .5 * t.count(' '); n = sum(L_(x[0]) for x in w); k = min(z, W / n / .56); x = 110 - n * k * .28; o = ''
    for t, cl, *h in w:
        u = L_(t) * k * .56; g = (L_(t) - L_(t.rstrip())) * k * .56
        if h: o += hl(round(x - 2, 1), round(y - k * .95, 1), round(u - g + 4, 1), round(k * 1.28, 1))
        if t.strip(): o += tx(round(x + (u - g + (L_(t) - L_(t.lstrip())) * k * .56) / 2, 1), y, t.strip().replace('<', '&lt;'), round(k, 1), cl)
        x += u
    return o
def L3(*r): return lines(*[(x if isinstance(x, tuple) else (x, '#111')) for x in r], z=26, y={1: 80, 2: 56, 3: 40}[len(r)], g={1: 0, 2: 50, 3: 40}[len(r)])


def lessons(): return {}
