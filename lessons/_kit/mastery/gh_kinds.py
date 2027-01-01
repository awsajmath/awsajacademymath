"""Mastery Practice: the kinds of problems for Kindergarten number lessons (gh_lessons.py says which lesson has which kinds).
A class = one kind: its text, steps, answer, tools, pictures and chart. Very few words, big numbers. Every number is worked out here."""
from draw import *
from content import P, M
from decimals import summed

W = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split()
def nth(n): return f'{n}' + {1: 'st', 2: 'nd', 3: 'rd'}.get(n, 'th')
def s_(n, w): return f'{n} {w}' if n == 1 or w.endswith('s') and False else f'{n} {w}s'
def seqt(L): return ', '.join(map(str, L))
Q = '#111'
def st2(st): return st[2] if st and len(st) > 2 else ''      # the name of a story type


# ------------------------------------------------------------------ pictures (220 wide, about 118 high)
def big(y, *items, z=40):
    """a number sentence in the middle: (text, color[, yellow])"""
    w = [len(str(i[0])) * z * .6 + z * .34 for i in items]; k = min(1, 212 / sum(w)); z *= k; x = 110 - sum(w) * k / 2; o = ''
    for i, v in zip(items, w):
        v *= k
        if len(i) > 2: o += hl(x + z * .06, y - z * .92, v - z * .12, z * 1.22)
        o += tx(x + v / 2, y, i[0], round(z, 1), i[1]); x += v
    return o
def eqn(y, a, s, b, c, lit='c', z=40): return big(y, (a, BL, 1) if lit == 'a' else (a, BL), (s, Q), (b, OR, 1) if lit == 'b' else (b, OR), ('=', Q), (c, Q, 1) if lit == 'c' else (c, Q), z=z)
def dots(a, b=0, y=60, num=lambda i: '', cross=0, off=(), W_=212):
    """a blue dots, then b orange ones; the last `cross` ones crossed out; off = not filled in"""
    n = a + b; s = min(35, W_ / max(n, 1)); r = min(14, s * .43); x0 = 110 - n * s / 2; o = ''
    for i in range(n):
        x = x0 + s * (i + .5); o += dot(x, y, '', '#fff' if i in off else B5 if i < a else O5, round(r, 1))
        if i >= n - cross: o += f'<path d="M{x - r:.1f} {y + r:.1f} L{x + r:.1f} {y - r:.1f}" stroke="{RE}" stroke-width="3.4"/>'
        if num(i): o += tx(x, y + r + 23, num(i), 20 if s > 24 else 17, BL if i < a else OR)
    return o
def pairs(a, b, link=True, na='', nb='', y=34, lit=True):
    """two rows, matched one to one; the extra ones in yellow"""
    n = max(a, b); na, nb = str(na), str(nb); k = 0 if not na else 24 if max(len(na), len(nb)) < 2 else 34; s = min(28, (210 - k) / n); r = min(12, s * .42); x0 = 6 + (k if na else (212 - n * s) / 2); o = ''
    if na: o += tx(4, y + 7, na, 21, BL, 'start') + tx(4, y + 57, nb, 21, OR, 'start')
    if lit and a != b: o += hl(x0 + min(a, b) * s, (y if a > b else y + 50) - r - 4, abs(a - b) * s + 1, 2 * r + 8)
    if link:
        for i in range(min(a, b)): o += f'<path d="M{x0 + s * (i + .5):.1f} {y}v50" stroke="#777" stroke-width="1.6"/>'
    for k, (c, col) in enumerate(((a, B5), (b, O5))): o += ''.join(dot(x0 + s * (i + .5), y + 50 * k, '', col, round(r, 1)) for i in range(c))
    return o
def span(*v):
    """a number line of 10 that shows these numbers"""
    a, b = min(v), max(v)
    if a >= 0 and b <= 10: return 0, 10
    if a >= 10 and b <= 20: return 10, 20
    lo = max(0, a - max(1, (10 - (b - a)) // 2)); return lo, lo + max(10, b - lo)
def line(v, hops=(), lit=(), q=(), step=1, y=74, lab='', rng=None, only=None):
    """a number line; hops = (from, to) in single jumps; lit = yellow numbers; q = shown as ?"""
    lo, hi = rng or span(*v); n = (hi - lo) // step; X = lambda k: 14 + 192 * (k - lo) / (hi - lo); z = 14 if hi < 11 else 12.5 if n > 9 and hi < 100 else 13 if n < 9 else 11.5
    o = f'<path d="M4 {y}H216" stroke="#222" stroke-width="2.2"/>'
    for i in range(n + 1):
        k = lo + i * step; o += f'<path d="M{X(k):.1f} {y - 6}v12" stroke="#222" stroke-width="2"/>'
        if k in lit: w = 20 if len(str(k)) > 1 else 17; o += hl(X(k) - w / 2, y + 9, w, 20)
        if only is None or k in only or k in lit: o += tx(round(X(k), 1), y + 24, '?' if k in q else k, z, BL if k == v[0] else Q)
    for a, b in hops:
        d = step if b > a else -step; t = a
        while t != b: o += arc(round(X(t), 1), round(X(t + d), 1), y - 8, True, '', OR if b > a else RE); t += d
    if lab: a, b = hops[0]; o += tx(round((X(a) + X(b)) / 2, 1), y - 34, lab, 20, OR if b > a else RE)
    return o
def at(k, *v): lo, hi = span(*v); return 14 + 192 * (k - lo) / (hi - lo)
def point(k, *v): x = at(k, *v); return line(v) + arr(x, 40, x, 64, BL)      # a finger on a number
def track(L, lit=(), q=(), hop=(), lab='', y=52, col=None, c=None):
    """boxes with numbers; lit / q / hop are positions in the row"""
    n = len(L); w = min(44, 212 / n); x0 = 110 - n * w / 2; h = min(42, w * 1.05); o = ''
    for i, v in enumerate(L):
        o += f'<rect x="{x0 + i * w:.1f}" y="{y}" width="{w:.1f}" height="{h:.1f}" fill="{YE if i in lit else "#fff"}" stroke="#222" stroke-width="1.8"/>'
        if v != '' and i not in q: o += tx(x0 + (i + .5) * w, y + h * .5 + 8, v, 24 if len(str(v)) < 3 else 19, (col or {}).get(i, Q))
    for a, b in hop: o += arc(round(x0 + (a + .5) * w, 1), round(x0 + (b + .5) * w, 1), y - 4, True, lab, c or (OR if b > a else RE))
    return o
def rods(t, o_=0, x=None, y=14, z=1.0, c=(B5, O5)):
    """tens as rods of 10, ones as squares"""
    u = 8.4 * z; g = 4 * z; w = t * (u + g) + (10 * z if t and o_ else 0) + -(-o_ // 5) * (u * 1.25 + 3 * z); x = 110 - w / 2 if x is None else x; o = ''
    for i in range(t):
        for k in range(10): o += f'<rect x="{x:.1f}" y="{y + k * u:.1f}" width="{u:.1f}" height="{u:.1f}" fill="{c[0]}" stroke="#222" stroke-width=".9"/>'
        x += u + g
    x += 10 * z if t else 0
    for i in range(o_): v = u * 1.25; o += f'<rect x="{x + (i // 5) * (v + 3 * z):.1f}" y="{y + 10 * u - (i % 5 + 1) * (v + 2.4 * z):.1f}" width="{v:.1f}" height="{v:.1f}" fill="{c[1]}" stroke="#222" stroke-width=".9"/>'
    return o
def frames(n, new=0, y=20, lit=False, cross=0):
    """n counters on 2 ten frames, then `new` orange ones"""
    c = [B5] * n + [O5] * new; c += ['y' if lit else None] * (20 - len(c)); o = frame(3, y, c[:10], 21) + frame(112, y, c[10:], 21)
    for i in range(n - cross, n):
        k = i % 10; x = (3 if i < 10 else 112) + (k % 5 + .5) * 21; v = y + (k // 5 + .5) * 21; o += f'<path d="M{x - 8} {v + 8}L{x + 8} {v - 8}" stroke="{RE}" stroke-width="3"/>'
    return o
def groups(g, e, y=8, cnt=False, lit=False, sizes=None, h=70):
    """g rings with e counters in each; cnt = the running total under each ring"""
    S = sizes or [e] * g; g = len(S); w = min(66, 214 / g); x0 = 110 - g * w / 2; o = ''; t = 0
    for i, k in enumerate(S):
        cx = x0 + (i + .5) * w; R = min(w / 2 - 2, h / 2); o += f'<ellipse cx="{cx:.1f}" cy="{y + h / 2}" rx="{R:.1f}" ry="{h / 2}" fill="{YE if lit is not False and i == lit else "#F4F8FD"}" stroke="#222" stroke-width="1.8"/>'; t += k
        if k > 6: o += tx(cx, y + h / 2 + 9, k, 25 if w > 40 else 20, BL)
        else:
            c = 1 if k == 1 else 2; r = min(7.5, R * .3); rr = -(-k // c)
            for j in range(k): last = j == k - 1 and k % 2 and c == 2; o += dot(cx + (0 if last or c == 1 else (-1 if j % 2 == 0 else 1) * (r + 1.5)), y + h / 2 + ((j // c) - (rr - 1) / 2) * (2 * r + 3), '', B5, round(r, 1))
        if cnt: o += tx(cx, y + h + 24, t, 21 if w > 30 else 17, OR if i < g - 1 else Q)
    return o
def cards(L, y=36, lit=(), cols=None, w=52, h=48):
    n = len(L); g = 16; w = min(w, (212 - g * (n - 1)) / n); x0 = 110 - (n * w + g * (n - 1)) / 2
    return ''.join(f'<rect x="{x0 + i * (w + g):.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="6" fill="{YE if i in lit else "#fff"}" stroke="#222" stroke-width="1.8"/>' + tx(x0 + i * (w + g) + w / 2, y + h / 2 + 10, v, 27 if len(str(v)) < 3 else 19, (cols or [Q] * n)[i]) for i, v in enumerate(L))
def stairs(L, y=84):
    n = len(L); m = max(L); o = ''
    for i, v in enumerate(L): h = 10 + 62 * v / m; o += f'<rect x="{26 + i * 60}" y="{y - h:.1f}" width="48" height="{h:.1f}" fill="{[B5, O5, "#8CCB86"][i]}" stroke="#222" stroke-width="1.6"/>' + tx(50 + i * 60, y + 25, v, 25)
    return o
def bd(w, a, b, lit='', y=30): return bond(110, y, w, a, b, d=46, r=21, z=23).replace(f'fill="{LB}"', f'fill="{YE if "a" in lit else LB}"', 1).replace(f'fill="{LO}"', f'fill="{YE if "b" in lit else LO}"', 1).replace('fill="#fff"', f'fill="{YE if "w" in lit else "#fff"}"', 1)
def words(*r, z=30, y=50, g=44): return ''.join((hl(110 - len(str(t[0])) * z * .29 - 7, y + i * g - z * .95, len(str(t[0])) * z * .58 + 14, z * 1.3) if len(t) > 2 else '') + tx(110, y + i * g, t[0], z, t[1]) for i, t in enumerate(r))


# ------------------------------------------------------------------ the tools' set-ups
def nl(a, b, *hops, step=1): return dict(k='numberline', **{'from': a}, to=b, step=step, jumps=[[x, y, (f'+{y - x}' if y > x else f'{M}{x - y}')] for x, y in hops])
def pw(w, p, a): return dict(k='partwhole', whole=w, parts=p, answer=a)
def tr(a, b, m, *hide): return dict(k='numbertrack', **{'from': a}, to=b, marker=m, hide=list(hide))
def tf(a, b=0, x=0): return dict(k='tenframe', count=a, **(dict(count2=b) if b else {}), **(dict(cross=x) if x else {}))
def ct(n): return dict(k='counters', n=n)
def cu(*t): return dict(k='cube', towers=list(t))


# ------------------------------------------------------------------ what every kind has
class K:
    q = None; unit = ''; title = ''; mix = False              # mix = a type with both ways: count on and count back
    def p1(s): return s.figs()[0]                             # the picture of step 1 (the chart's card 1), drawn in Work here when it is done
    def key(s): return s.text()
    def size(s): return 0
    def sum(s): return None
    def stmt(s, v): return s.eq(v)                            # the sentence that a student says, with the answer v
    def eq(s, v): return s.text().replace('___', str(v)) if '___' in s.text() else f'{s.text()} {v}'
    def full(s): return s.ans()
    def ans(s): return f'{s.a}'
    def cv(s): return (['Use counters.', 'Do each step.'], ['Draw a picture.', 'Do each step.'])
    def wrong(s): return None                                 # (a wrong answer, why)
    def ex(s): return s.text()


def prob(s, done=0, pic=False):
    a, b = s.figs(); p = P(s.text().replace(' is ___', ' is\u00a0___').replace('= ___', '=\u00a0___') if s.text().endswith('___') else s.text(), s.how(), s.full(), s.tools(), s.say(), s.cv(), q=s.q if s.q is not None else len(s.text()) > 34 or '___ ' in s.text() and len(s.text()) > 16, done=done, pic=svg(118, s.p1()) if pic else '')
    if s.sum(): summed(p, *s.sum())
    p['fig'] = [svg(118, a), svg(118, b)]; return p


class Right(K):
    """Ali says 4 + 3 = 6. Is Ali right?"""
    q = True; title = 'Is it right?'
    def __init__(s, k, who, ok): s.k, s.who, s.ok = k, who, ok; s.w, s.why = k.wrong(); assert str(s.w) != str(k.a), k.text(); s.a = 'Yes' if ok else 'No'
    def key(s): return s.k.key()
    def size(s): return s.k.size()
    def text(s): return f'{s.who} says {s.k.stmt(s.k.a if s.ok else s.w)}. Is {s.who} right?'
    def true(s): t = s.k.stmt(s.k.a); return t[0].upper() + t[1:]
    def how(s): return [f'Solve it: {s.k.stmt("[[" + str(s.k.a) + "]]").removesuffix(" each")}', f'Compare: same? [[{s.a}]]', f'Say Yes or No: [[{s.a}]]']
    def p1(s): return s.k.figs()[1]
    def full(s): return f'Yes. {s.true()}.' if s.ok else f'No. {s.true()}. {s.who} {s.why}.'
    def tools(s): return s.k.tools() if getattr(s.k, 'form', '') != 'sh' else [dict(k='equalgroups', groups=s.k.g, each=s.k.e, total=s.k.n), dict(k='array', rows=s.k.g, cols=s.k.e)]
    def sum(s): x = s.k.sum(); return [x[0] if x else s.k.text() + ' ?', x[1] if x else str(s.k.a), f'{s.a}. {s.true()}.']
    def say(s): return ('I solve it myself. / Then I compare.', f'{s.true().replace(str(s.k.a), "[" + str(s.k.a) + "]") if s.true().count(str(s.k.a)) == 1 else s.true()}. / {s.who} is [{"right" if s.ok else "not right"}].')
    def cv(s): return s.k.cv()
    def figs(s): return s.k.figs()
    def vs(s, z=24): return tx(6, 44, s.who, 17, Q, 'start') + hl(84, 18, 90, 36) + tx(129, 45, s.w, z, RE) + tx(6, 98, 'Me', 17, Q, 'start') + hl(84, 72, 90, 36) + tx(129, 99, s.k.a, z, BL) + tx(198, 76, '✗', 34, RE)
    def chart(s):
        z = 26 if max(len(str(s.w)), len(str(s.k.a))) < 5 else 19; t = s.true(); f = min(21, 200 / (len(t) * .54))
        return chart(s.title, f'{s.who} says {s.k.stmt(s.w)}.', [('Solve it', f'Solve it yourself first: {{y:{s.k.a}}}.', svg(118, s.p1())), ('Compare', f'{s.who} says {{r:{s.w}}}. I say {{b:{s.k.a}}}. They are {{y:not the same}}.', svg(118, s.vs(z))),
            ('Say Yes or No', f'{{r:No.}} {s.who} {s.why}.', svg(118, tx(110, 44, 'No.', 34, RE) + (tx(110, 92, t, round(f, 1), '#0D47A1') if f > 14 else ''.join(tx(110, 80 + 24 * i, ' '.join(p), 18, '#0D47A1') for i, p in enumerate((t.split()[:(len(t.split()) + 1) // 2], t.split()[(len(t.split()) + 1) // 2:]))))))], 'Solve first. Then say Yes or No.', f'“{t}. {s.who} is not right.”')


# ------------------------------------------------------------------ 1 more, 1 less, before, after, between
class Step(K):
    """1 more than 6 is ___ / What comes after 6? / 6 birds. 1 more bird comes. How many birds now?"""
    def __init__(s, n, d, form='is', st=None): s.n, s.d, s.form, s.st = n, d, form, st; s.a = n + d; s.w = 'more' if d > 0 else 'less'; s.q = form == 'st' or None; s.unit = st[1] if st else ''; s.title = {'is': f'Find 1 {s.w}', 'af': 'The number after' if d > 0 else 'The number before', 'st': '1 more in a story' if d > 0 else '1 less in a story', 'inv': f'Find the start'}[form]
    def key(s): return ('step', s.n, s.d)
    def size(s): return s.n // 20
    def text(s):
        if s.form == 'st': return s.st[0].format(n=s.n)
        return {'is': f'1 {s.w} than {s.n} is ___', 'af': f'What number comes just {"after" if s.d > 0 else "before"} {s.n}?', 'inv': f'1 {s.w} than ___ is {s.a}'}[s.form]
    def ans(s): return f'{s.n}' if s.form == 'inv' else f'{s.a} {s.unit}'.strip()
    def stmt(s, v): return f'1 {s.w} than {s.n} is {v}'
    def how(s):
        if s.form == 'inv': return [f'Find the end: {s.a}', f'Go the other way: 1 {"less" if s.d > 0 else "more"} is [[{s.n}]]', f'Check: 1 {s.w} than [[{s.n}]] is {s.a}']
        return [f'Find the number: {s.n}', f'Count {"on" if s.d > 0 else "back"} 1: [[{s.a}]]', 'Write it: ' + {'is': f'1 {s.w} than {s.n} is [[{s.a}]]', 'af': f'[[{s.a}]] comes just {"after" if s.d > 0 else "before"} {s.n}', 'st': f'[[{s.a}]] {s.unit}'}[s.form]]
    def p1(s): R = s.row(); i, j = R.index(s.n), R.index(s.a); i, j = (j, i) if s.form == 'inv' else (i, j); return track(R, q=(j,), col={i: BL}) + arr(110 + (i - 2) * 42.4, 116, 110 + (i - 2) * 42.4, 99, BL)
    def tools(s):
        lo, hi = span(s.n, s.a); lo = max(1, lo)
        if s.form == 'inv': return [pw(s.a, ['?', 1], s.n) if s.d > 0 else pw('?', [1, s.a], s.n), nl(*span(s.n, s.a), (s.n, s.a))]
        t = [tr(lo, hi, s.n, s.a) if min(s.n, s.a) >= lo else tf(s.n, 1) if s.d > 0 else tf(s.n, 0, 1), nl(*span(s.n, s.a), (s.n, s.a))]
        return t + ([tf(s.n, 1) if s.d > 0 else tf(s.n, 0, 1)] if s.n < 20 and s.n and t[0]['k'] != 'tenframe' else [])
    def sum(s):
        S = '+' if s.d > 0 else M
        if s.form == 'inv': return [f'? {S} 1 = {s.a}', f'{s.n}', f'1 {s.w} than {s.n} is {s.a}.']
        return [f'{s.n} {S} 1 = ?', f'{s.a}', {'is': s.stmt(s.a), 'af': f'{s.a} comes just {"after" if s.d > 0 else "before"} {s.n}', 'st': f'{s.a} {s.unit}'}[s.form] + '.']
    def say(s): return ({'is': f'1 {s.w} is the number / just {"after" if s.d > 0 else "before"}.', 'af': f'I count {"on" if s.d > 0 else "back"} 1.', 'st': f'1 {"more" if s.d > 0 else "less"}, / so I count {"on" if s.d > 0 else "back"} 1.', 'inv': f'I know the end. / I go {"back" if s.d > 0 else "on"} 1.'}[s.form], f'1 {s.w} than [{s.n}] is {s.a}.' if s.form == 'inv' else f'1 {s.w} than {s.n} is [{s.a}].' + (f' / [{s.a}] {s.unit}.' if s.unit else ''))
    def cv(s): return ([f'Make a tower of {s.n if s.n < 21 else "cubes"}{" cubes" if s.n < 21 else ""}.' if s.n < 21 else f'Make {s.n} with tens and ones.', 'Put on 1 more.' if s.d > 0 else 'Take 1 off.', 'Say the new number.'], [f'Find {s.n} on a number line.', f'Jump {"on" if s.d > 0 else "back"} 1.', 'Read the number.'])
    def row(s): a = min(s.n, s.a); lo = max(0, a - 1); return list(range(lo, lo + 5)) if a > 0 or s.d > 0 else [0, 1, 2, 3, 4]
    def figs(s):
        R = s.row(); i, j = R.index(s.n), R.index(s.a); S = '+1' if s.d > 0 else M + '1'
        if s.form == 'inv': return track(R, q=(i,), lit=(i,), col={j: BL}), track(R, lit=(i,), hop=((i, j),), lab=S, col={j: BL})
        return track(R, q=(j,), col={i: BL}), track(R, lit=(j,), hop=((i, j),), lab=S, col={i: BL})
    def chart(s):
        n, a, d = s.n, s.a, s.d; g, near = ('on', 'after') if d > 0 else ('back', 'before'); R = s.row(); i, j = R.index(n), R.index(a); S = '+1' if d > 0 else M + '1'
        if s.form == 'inv':
            return chart(s.title, f'1 {s.w} than {{y:?}} is {{b:{a}}}', [('Find the end', f'Put your finger on {{b:{a}}}.', svg(118, s.p1())), ('Go the other way', f'{{b:{a}}} is 1 {s.w}, so the start is 1 {"less" if d > 0 else "more"}: {{y:{n}}}.', svg(118, track(R, lit=(i,), hop=((j, i),), lab=M + '1' if d > 0 else '+1', col={j: BL}))),
                ('Check', f'1 {s.w} than {{y:{n}}} is {{b:{a}}}. {{g:✓}}', svg(118, track(R, lit=(i,), hop=((i, j),), lab=S, col={j: BL})))], f'{a} is the end, not the start.', f'“1 {s.w} than {n} is {a}.”')
        end = {'is': f'1 {s.w} than {{b:{n}}} is {{y:{a}}}.', 'af': f'{{y:{a}}} comes just {near} {{b:{n}}}.', 'st': f'Write {{y:{a}}}. Say {s.unit}.'}[s.form]
        w = words((n, BL), (a, Q, 1), z=36, y=42, g=52) if s.form != 'st' else words((f'{a} {s.unit}', Q, 1), z=26, y=66)
        if s.form != 'st': w = big(72, (n, BL), ('→' if 0 else ',', Q), (a, Q, 1), z=44) if d > 0 else big(72, (a, Q, 1), (',', Q), (n, BL), z=44)
        ex = {'is': f'1 {s.w} than {{b:{n}}}', 'af': f'What comes just {near} {{b:{n}}}?', 'st': s.st[0].format(n=f'{{b:{n}}}') if s.st else ''}[s.form]
        if s.mix:
            u, v = {'is': ('More', 'Less'), 'af': ('After', 'Before'), 'st': ('1 more', '1 goes')}[s.form]; k = R.index(n - 1) if n - 1 in R else i
            return chart(s.title, ex, [('Find the number', f'Put your finger on {{b:{n}}}.', svg(118, s.p1())), ('Count', f'{u}: count {{o:on 1}}. {v}: count {{r:back 1}}.', svg(118, track(R, lit=(j,), hop=((i, j),), lab='+1', col={i: BL}) + arc(round(110 + (i - 2) * 42.4, 1), round(110 + (k - 2) * 42.4, 1), 48, True, M + '1', RE))), ('Write it', end, svg(118, w))],
                         {'is': 'Read the word: more or less.', 'af': 'Read the word: after or before.', 'st': 'Read the story. Does 1 come, or does 1 go?'}[s.form], f'“1 {s.w} than {n} is {a}.”' if s.form != 'af' else f'“{a} comes just {near} {n}.”')
        return chart(s.title, ex, [('Find the number', f'Put your finger on {{b:{n}}}.', svg(118, s.p1())), (f'Count {g} 1', f'Jump {g} {{{"o" if d > 0 else "r"}:1}}. You land on {{y:{a}}}.', svg(118, track(R, lit=(j,), hop=((i, j),), lab=S, col={i: BL}))), ('Write it', end, svg(118, w))],
                     f'{"More" if d > 0 else "Less"} means count {g}. Do not count {"back" if d > 0 else "on"}.' if s.form != 'af' else f'{"After means count on" if d > 0 else "Before means count back"}. It is not {n - d}.', f'“1 {s.w} than {n} is {a}.”' if s.form != 'af' else f'“{a} comes just {near} {n}.”')
    def wrong(s): return s.n - s.d, f'counted {"back" if s.d > 0 else "on"}, not {"on" if s.d > 0 else "back"}'


class Between(K):
    """What number is between 13 and 15?"""
    title = 'The number between'
    def __init__(s, n): s.n = n; s.a = n + 1
    def key(s): return ('btw', s.n)
    def size(s): return s.n // 20
    def text(s): return f'What number is between {s.n} and {s.n + 2}?'
    def how(s): return [f'Find both numbers: {s.n} and {s.n + 2}', f'Look in the middle: [[{s.a}]]', f'Check: {s.n}, [[{s.a}]], {s.n + 2}']
    def tools(s): lo, hi = span(s.n, s.n + 2); return [tr(max(lo, 1), hi, s.n, s.a) if s.n else ct(2), nl(lo, hi, (s.n, s.a)), dict(k='numcards', **{'from': s.n}, to=s.n + 2)][0 if s.n else 1:]
    def sum(s): return [f'{s.n} + 1 = ?', f'{s.a}', f'{s.a} is between {s.n} and {s.n + 2}.']
    def say(s): return ('Between means in the middle.', f'[{s.a}] is between / {s.n} and {s.n + 2}.')
    def cv(s): return ([f'Put out number cards {s.n} and {s.n + 2}.', 'Leave a space in the middle.', 'Find the card that fits.'], [f'Find {s.n} and {s.n + 2} on a number line.', 'Look in the middle.', 'Write the number.'])
    def p1(s): return track([s.n, s.a, s.n + 2], q=(1,), col={0: BL, 2: OR})
    def figs(s): L = [s.n, s.a, s.n + 2]; return track(L, q=(1,), lit=(1,), col={0: BL, 2: OR}), track(L, lit=(1,), hop=((0, 1),), lab='+1', col={0: BL, 2: OR})
    def chart(s):
        n = s.n; L = [n, n + 1, n + 2]; C = {0: BL, 2: OR}
        return chart(s.title, f'What is between {{b:{n}}} and {{o:{n + 2}}}?', [('Find both numbers', f'Find {{b:{n}}} and {{o:{n + 2}}}.', svg(118, s.p1())), ('Look in the middle', f'Count on 1 from {{b:{n}}}: {{y:{n + 1}}}.', svg(118, track(L, lit=(1,), hop=((0, 1),), lab='+1', col=C))), ('Check', f'Count: {{b:{n}}}, {{y:{n + 1}}}, {{o:{n + 2}}}. {{g:✓}}', svg(118, big(72, (n, BL), (n + 1, Q, 1), (n + 2, OR), z=36)))], f'{n + 3} is after {n + 2}. It is not between.', f'“{n + 1} is between {n} and {n + 2}.”')


# ------------------------------------------------------------------ counting on and back, in 1s, 2s, 5s and 10s
class Seq(K):
    """Count on: 4, 5, 6, ___, ___   (gap = the places that are blank)"""
    def __init__(s, a, d, n=5, gap=(3, 4)): s.L = [a + i * d for i in range(n)]; s.d, s.gap = d, gap; s.u = abs(d); s.G = [s.L[i] for i in gap]; s.a = seqt(s.G); s.up = d > 0; s.q = False; s.title = (f'Count {"on" if s.up else "back"}' if s.u == 1 else f'Count {"" if s.up else "back "}by {s.u}s')
    def key(s): return ('seq', s.L[0], s.d, s.gap)
    def size(s): return max(s.L) + (0 if s.up else 1)
    def row(s, v=None): return ', '.join('___' if i in s.gap else str(x) for i, x in enumerate(s.L))
    def text(s): return f'{s.title}: {s.row()}'
    def ok(s): return min(s.L) >= 0
    def eq(s, v): return f'{s.title}: {seqt(s.L)}'
    def how(s):
        i = s.gap[0]; return [f'Say them: {seqt(x for k, x in enumerate(s.L) if k not in s.gap)}', f'Count {"on" if s.up else "back"} {s.u}: {s.L[i - 1]}, [[{s.L[i]}]]', f'Write them: [[{s.a}]]']
    def p1(s): return track(s.L, q=s.gap, col={k: BL for k in range(len(s.L)) if k not in s.gap})
    def tools(s):
        lo, hi = min(s.L), max(s.L); H = [(s.L[i - 1], s.L[i]) for i in s.gap]
        if s.u == 1 and not lo and not s.up: x, y = s.far(); return [nl(0, 10, (x, y)), tf(x, 0, x - y)]
        if s.u == 1: a, b = span(lo, hi); t = [tr(max(1, a), b, s.L[0], *s.G) if s.up else tr(b, max(1, a), s.L[0], *s.G)] if lo else []; t.append(nl(a, b, *H)); return t + ([dict(k='numcards', **{'from': lo}, to=hi)] if s.up and (lo, s.gap[0]) != (1, 2) else [])
        t = [nl(max(0, lo - s.u), hi + s.u, *H, step=s.u)] ; x, y = s.far(); return ([dict(k='countingstick', start=lo, step=s.u)] + t) if s.up else [nl(max(0, lo - s.u), hi + s.u, (x, y), step=s.u), tf(x, 0, x - y) if x < 21 else dict(k='base10', a=x, b=x - y, op=M)]
    def far(s): return s.L[s.gap[0] - 1], s.L[s.gap[-1]]            # from the number before the first blank to the last blank
    def sum(s): x, y = s.far(); return None if s.up or s.u == 1 and min(s.L) else [f'{x} {M} {x - y} = ?', f'{y}', f'{seqt(s.G)}.']
    def say(s): return (f'I count {"on" if s.up else "back"}{"" if s.u == 1 else f" by {s.u}s"}.', ', '.join(f'[{x}]' if i in s.gap else str(x) for i, x in enumerate(s.L)) + '.')
    def cv(s): return ([f'Put out number cards: {s.row().replace("___", "?")}.', 'Point and say each number.', 'Put in the missing cards.'], ['Draw a number track.', f'Jump {"on" if s.up else "back"} {s.u} each time.', 'Write the missing numbers.'])
    def lab(s): return ('+' if s.up else M) + str(s.u)
    def figs(s): return track(s.L, q=s.gap, lit=s.gap), track(s.L, lit=s.gap, hop=[(i - 1, i) for i in s.gap], lab=s.lab(), c=OR if s.up else RE)
    def chart(s):
        i, L = s.gap[0], s.L; g = 'on' if s.up else 'back'; W_ = 'more' if s.up else 'less'; c = 'o' if s.up else 'r'
        n = L[-1] + s.d; bad = (f'Do not miss a number. After {L[i - 1]} comes {L[i]}.' if s.up else f'Do not count on. Say {L[i - 1]}, then {L[i]}.') if s.u == 1 else f'Do not count {g} by 1s. Each number is {s.u} {W_}.'
        return chart(s.title, s.row().replace('___', '{y:?}'), [('Say them', 'Point and say each number you see.', svg(118, s.p1())), ('Count' if s.mix else f'Count {g} {s.u}', f'Each number is {{{c}:{s.u} {W_}}}.' if not s.mix else f'Going up? Count {{o:on {s.u}}}. Going down? Count {{r:back {s.u}}}.', svg(118, track(L, q=s.gap[1:], lit=s.gap[:1], hop=[(i - 1, i)], lab=s.lab(), c=OR if s.up else RE))), ('Write them', f'Write {{y:{s.a.replace(", ", "}, {y:")}}}. Say all the numbers. {{g:✓}}', svg(118, track(L, lit=s.gap, hop=[(k - 1, k) for k in range(1, len(L))], c=OR if s.up else RE)))], bad if not s.mix else 'Look first: do the numbers go up or down?', f'“{seqt(L)}.”')


class From(K):
    """Start at 4. Count on 3. Which number is last?"""
    def __init__(s, n, k): s.n, s.k = n, k; s.a = n + k; s.up = k > 0; s.title = 'Count on and stop' if s.up else 'Count back and stop'; s.u = abs(k)
    def key(s): return ('+', *sorted((s.n, s.k))) if s.up else ('-', s.n, s.u)
    def size(s): return s.u * 3 + s.n
    def C(s): return [s.n + (i + 1) * (1 if s.up else -1) for i in range(s.u)]
    def text(s): return f'Start at {s.n}. Count {"on" if s.up else "back"} {s.u}. Which number is last?'
    def ok(s): return s.a >= 0
    def how(s): return [f'Find the start: {s.n}', f'Count {"on" if s.up else "back"} {s.u}: [[{seqt(s.C())}]]', f'Write where you stop: [[{s.a}]]']
    def p1(s): return point(s.n, s.n, s.a)
    def tools(s): return [nl(*span(s.n, s.a), (s.n, s.a)), tf(s.n, s.u) if s.up else tf(s.n, 0, s.u), tr(1, 10, s.n) if s.a else ct(s.n)]
    def sum(s): return [f'{s.n} {"+" if s.up else M} {s.u} = ?', f'{s.a}', f'I stop at {s.a}.']
    def say(s): return (f'I start at {s.n}. / I count {"on" if s.up else "back"} {s.u}.', f'I stop at [{s.a}].')
    def cv(s): return ([f'Stand on {s.n} on a floor number line.', f'Step {"on" if s.up else "back"} {s.u}.', 'Read the number.'], [f'Circle {s.n} on a number line.', f'Draw {s.u} jumps{"" if s.up else " back"}.', 'Read the number.'])
    def figs(s): return line((s.n, s.a), lit=(s.n,)), line((s.n, s.a), hops=((s.n, s.a),), lit=(s.a,), lab=('+' if s.up else M) + str(s.u))
    def chart(s):
        g = 'on' if s.up else 'back'; c = 'o' if s.up else 'r'
        return chart(s.title, f'Start at {{b:{s.n}}}. Count {g} {{{c}:{s.u}}}.', [('Find the start', f'Put your finger on {{b:{s.n}}}.', svg(118, s.p1())), (f'Count {g} {s.u}', f'Make {{{c}:{s.u} jumps}}. Say {{{c}:{seqt(s.C())}}}.', svg(118, line((s.n, s.a), hops=((s.n, s.a),), lab=('+' if s.up else M) + str(s.u)))), ('Write where you stop', f'You stop at {{y:{s.a}}}.', svg(118, line((s.n, s.a), hops=((s.n, s.a),), lit=(s.a,))))], f'Do not count {s.n} as jump 1. The first jump lands on {s.C()[0]}.', f'“I start at {s.n}. I stop at {s.a}.”')


class Jumps(K):
    """How many jumps from 2 to 6?"""
    title = 'Count the jumps'
    def __init__(s, x, y): s.x, s.y = x, y; s.a = abs(x - y); s.d = 1 if y > x else -1; s.unit = 'jump' if s.a == 1 else 'jumps'
    def key(s): return ('j', s.x, s.y)
    def ok(s): return min(s.x, s.y) > 0
    def size(s): return s.a
    def text(s): return f'How many jumps from {s.x} to {s.y}?' if s.d > 0 else f'How many jumps back from {s.x} to {s.y}?'
    def ans(s): return f'{s.a} {s.unit}'
    def L(s): return [s.x + s.d * (i + 1) for i in range(s.a)]
    def how(s): return [f'Find both numbers: {s.x} and {s.y}', f'Draw the jumps: [[{seqt(s.L())}]]', f'Count the jumps: [[{s.a}]]']
    def tools(s): lo, hi = span(s.x, s.y); return [nl(lo, hi, (s.x, s.y)), tr(max(1, lo), hi, s.x)] if min(s.x, s.y) >= max(1, lo) else [nl(lo, hi, (s.x, s.y)), ct(max(s.x, s.y))]
    def sum(s): return [f'{max(s.x, s.y)} {M} {min(s.x, s.y)} = ?', f'{s.a}', f'{s.a} {s.unit}.']
    def say(s): return ('I count the jumps, / not the numbers.', f'There are [{s.a}] {s.unit}.')
    def cv(s): return ([f'Stand on {s.x} on a floor number line.', f'Jump to {s.y}.', 'Count each jump.'], [f'Circle {s.x} and {s.y} on a number line.', 'Draw the jumps.', 'Count the jumps.'])
    def figs(s): return line((s.x, s.y), lit=(s.x, s.y)), line((s.x, s.y), hops=((s.x, s.y),), lit=(s.x, s.y), lab=f'{s.a} {s.unit}')
    def chart(s): return chart(s.title, s.text().replace('from ', 'from {b:').replace(' to ', '} to {o:').replace('?', '}?'), [('Find both numbers', f'Find {{b:{s.x}}} and {{o:{s.y}}}.', svg(118, line((s.x, s.y), lit=(s.x, s.y)))), ('Draw the jumps', f'Jump from {{b:{s.x}}} to {{o:{s.y}}}.', svg(118, line((s.x, s.y), hops=((s.x, s.y),), lit=(s.x, s.y)))), ('Count the jumps', f'There are {{y:{s.a} {s.unit}}}.', svg(118, line((s.x, s.y), hops=((s.x, s.y),), lit=(s.x, s.y), lab=f'{s.a} {s.unit}')))], f'Count the jumps, not the numbers. It is not {s.a + 1}.', f'“{s.a} {s.unit} from {s.x} to {s.y}.”')


# ------------------------------------------------------------------ add and subtract
class Add(K):
    """4 + 3 =   or a story; way = dots, line or col (one number under the other)"""
    def __init__(s, a, b, st=None, way='dots'): s.x, s.y, s.st, s.way = a, b, st, way; s.a = a + b; s.q = True if st else None; s.unit = st[1] if st else ''; s.title = st2(st) if st else {'dots': 'Add 2 parts', 'line': 'Count on to add', 'col': 'Add in a column'}[way]
    def key(s): return ('+', *sorted((s.x, s.y)))
    def ok(s): return not s.st or min(s.x, s.y) > 1
    def size(s): return s.a + s.y / 2
    def text(s): return s.st[0].format(a=s.x, b=s.y) if s.st else f'{s.x} + {s.y} ='
    def stmt(s, v): return f'{s.x} + {s.y} = {v}'
    def ans(s): return f'{s.a} {s.unit}'.strip()
    def on(s): return seqt(s.x + i + 1 for i in range(s.y)) if s.y else str(s.x)
    def how(s):
        c = f'Count on: {s.x}, [[{s.on()}]]' if s.y else f'Count on 0: still [[{s.a}]]'; w = f'Write it: {s.x} + {s.y} = [[{s.a}]]' + (f' {s.unit}' if s.unit else '')
        if s.way == 'col': return [f'Write the numbers: {s.x}, then {s.y} under it', c, f'Write the answer: [[{s.a}]] under the line']
        return [f'Draw the parts: {s.x} and {s.y}', c, w] if s.way == 'dots' else [f'Find the start: {s.x}', f'Jump on {s.y}: [[{s.on()}]]' if s.y else f'Jump on 0: still [[{s.a}]]', w]
    def p1(s): return point(s.x, s.x, s.a) if s.way == 'line' else s.figs()[0]
    def tools(s):
        t = [tf(s.x, s.y), pw('?', [s.x, s.y], s.a), nl(*span(s.x, s.a), (s.x, s.a))]
        if s.way == 'col': return [dict(k='column', op='+', a=s.x, b=s.y, mode='steps')] + (t[:1] if s.x and s.y else [t[2]] if s.y else [pw('?', [s.x, 0], s.x)])
        return t if s.way == 'dots' else [t[2], t[0], t[1]]
    def sum(s): return [f'{s.x} + {s.y} = ?', f'{s.a}', f'{s.a} {s.unit}.' if s.unit else f'{s.x} + {s.y} = {s.a}.']
    def say(s): return (f'I start at {s.x}. / I count on {s.y}.', f'{s.x} + {s.y} = [{s.a}].' + (f' / [{s.a}] {s.unit}.' if s.unit else ''))
    def cv(s): return ([f'Put {s.x} blue counters.', f'Put {s.y} orange counters.', f'Count on from {s.x}.'], [f'Draw {s.x} dots. Draw {s.y} more.', f'Count on from {s.x}.']) if s.way != 'line' else ([f'Stand on {s.x} on a floor number line.', f'Step on {s.y}.', 'Read the number.'], [f'Circle {s.x} on a number line.', f'Draw {s.y} jumps.', 'Read the number.'])
    def col(s, r='', S='+', c=BL, d=OR, lit=False): return (hl(107, 77, 38, 33) if lit else '') + tx(126, 30, s.x, 32, c) + tx(126, 65, s.y, 32, d) + tx(88, 65, S, 30) + '<path d="M72 73H152" stroke="#111" stroke-width="3"/>' + (tx(126, 104, r, 32) if r != '' else '')
    def figs(s):
        if s.way == 'line': return line((s.x, s.a), lit=(s.x,)), line((s.x, s.a), hops=((s.x, s.a),) if s.y else (), lit=(s.a,), lab=f'+{s.y}' if s.y else '')
        if s.way == 'col': return s.col(), s.col(s.a, lit=True)
        if s.a > 10: return pairs(s.x, s.y, False, s.x, s.y, lit=False), pairs(s.x, s.y, False, s.x, s.y, lit=False, y=20) + tx(110, 112, f'{s.x} + {s.y} = {s.a}', 24)
        return dots(s.x, s.y), dots(s.x, s.y, 46, lambda i: '' if i < s.x - 1 else str(i + 1))
    def chart(s):
        x, y, a, u = s.x, s.y, s.a, s.unit; ex = s.st[0].format(a=f'{{b:{x}}}', b=f'{{o:{y}}}') if s.st else f'{x} + {y}'
        fin = ('Write it', f'{{b:{x}}} + {{o:{y}}} = {{y:{a}}}.' + (f' Say {u}.' if u else ''), svg(118, eqn(54 if u else 72, x, '+', y, a) + (tx(110, 102, f'{a} {u}', 24) if u else '')))
        if s.way == 'col': return chart(s.title, ex, [('Write the numbers', f'Write {{b:{x}}}. Write {{o:{y}}} under it.', svg(118, s.col())), ('Count on', f'Say {{b:{x}}}. Then count {{o:{s.on()}}}.', svg(118, dots(x, y, 46, lambda i: '' if i < x - 1 else str(i + 1)))), ('Write the answer', f'Write {{y:{a}}} under the line.', svg(118, s.col(a, lit=True)))], 'Look at the sign. + means add.', f'“{x} and {y} make {a}.”')
        if s.mix: b = x - y; return chart(s.title, ex, [('Find the start', f'Put your finger on {{b:{x}}}.', svg(118, s.p1())), ('Jump', f'More come? Jump {{o:on}}. Some go? Jump {{r:back}}.', svg(118, line((x, a), hops=((x, a),), lit=(a,), rng=span(b, a)) + line((x, a), hops=((x, b),), rng=span(b, a), only=()) + tx((at(x, b, a) + at(a, b, a)) / 2, 34, f'+{y}', 20, OR) + tx((at(x, b, a) + at(b, b, a)) / 2, 34, f'{M}{y}', 20, RE))), fin], 'Read the story. Do more come, or do some go?', f'“{x} + {y} = {a}.”')
        if s.way == 'line': return chart(s.title, ex, [('Find the start', f'Put your finger on {{b:{x}}}.', svg(118, s.p1())), (f'Jump on', f'Make {{o:{s_(y, "jump")}}}: {{o:{s.on()}}}.', svg(118, line((x, a), hops=((x, a),), lit=(a,), lab=f'+{y}'))), fin], f'Do not count {x} again. The first jump lands on {x + 1}.', f'“{x} + {y} = {a}.”')
        return chart(s.title, ex, [('Draw the parts', f'Draw {{b:{x} blue}} dots. Draw {{o:{y} orange}} dots.', svg(118, dots(x, y))), ('Count on', f'Say {{b:{x}}}. Then count {{o:{s.on()}}}.', svg(118, dots(x, y, 46, lambda i: '' if i < x - 1 else str(i + 1)))), fin], f'Say {x} one time. The next dot is {x + 1}.', f'“{x} and {y} make {a}.”' if not u else f'“{x} and {y} make {a} {u}.”')
    def wrong(s): return s.a - 1, f'counted {s.x} again'


class Sub(K):
    """8 − 3 =   or a story; way = cross, line or col; first = the answer comes first (___ = 8 − 3)"""
    def __init__(s, a, b, st=None, way='cross', first=False): s.x, s.y, s.st, s.way, s.first = a, b, st, way, first; s.a = a - b; s.q = True if st else None; s.unit = st[1] if st else ''; s.title = st2(st) if st else 'The answer comes first' if first else {'cross': 'Take away', 'line': 'Count back to subtract', 'col': 'Subtract in a column'}[way]
    def ok(s): return not s.st or s.y > 1 and s.a > 1
    def key(s): return ('-', s.x, s.y)
    def size(s): return s.x + s.y / 2
    def text(s): return s.st[0].format(a=s.x, b=s.y) if s.st else f'___ = {s.x} {M} {s.y}' if s.first else f'{s.x} {M} {s.y} ='
    def stmt(s, v): return f'{v} = {s.x} {M} {s.y}' if s.first else f'{s.x} {M} {s.y} = {v}'
    def ans(s): return f'{s.a} {s.unit}'.strip()
    def back(s): return seqt(s.x - i - 1 for i in range(s.y)) if s.y else str(s.x)
    def how(s):
        e = s.stmt(f'[[{s.a}]]') + (f' {s.unit}' if s.unit else '')
        if s.way == 'line': return [f'Find the start: {s.x}', f'Jump back {s.y}: [[{s.back()}]]', f'Write it: {e}']
        if s.way == 'col': return [f'Write the numbers: {s.x}, then {s.y} under it', f'Take away {s.y}. Count what is left: [[{s.a}]]', f'Write the answer: [[{s.a}]] under the line']
        return [f'Draw them all: {s.x} dots', f'Cross out {s.y}. Count what is left: [[{s.a}]]', f'Write it: {e}']
    def p1(s): return point(s.x, s.x, s.a) if s.way == 'line' else s.figs()[0]
    def tools(s):
        t = [ct(s.x), nl(*span(s.x, s.a), (s.x, s.a)), tf(s.x, 0, s.y)]
        if s.way == 'col': return [dict(k='column', op='-', a=s.x, b=s.y, mode='steps'), t[0]]
        return t if s.way == 'cross' else [t[1], t[2], t[0]]
    def sum(s): return [f'{s.x} {M} {s.y} = ?', f'{s.a}', f'{s.a} {s.unit}.' if s.unit else s.stmt(s.a) + '.']
    def say(s): return (f'I start at {s.x}. / I {"count back" if s.way == "line" else "take away"} {s.y}.', s.stmt(f'[{s.a}]') + '.' + (f' / [{s.a}] {s.unit}.' if s.unit else ''))
    def cv(s): return ([f'Put out {s.x} counters.', f'Take {s.y} away.', 'Count what is left.'], [f'Draw {s.x} dots.', f'Cross out {s.y}.', 'Count what is left.']) if s.way != 'line' else ([f'Stand on {s.x} on a floor number line.', f'Step back {s.y}.', 'Read the number.'], [f'Circle {s.x} on a number line.', f'Draw {s.y} jumps back.', 'Read the number.'])
    def figs(s):
        if s.way == 'line': return line((s.x, s.a), lit=(s.x,)), line((s.x, s.a), hops=((s.x, s.a),), lit=(s.a,), lab=M + str(s.y))
        if s.way == 'col': return Add.col(s, S=M), Add.col(s, s.a, S=M, lit=True)
        return dots(s.x), dots(s.x, 0, 46, lambda i: str(i + 1) if i < s.a else '', s.y)
    def chart(s):
        x, y, a, u = s.x, s.y, s.a, s.unit; ex = s.st[0].format(a=f'{{b:{x}}}', b=f'{{r:{y}}}') if s.st else s.text().replace('___', '{y:?}').rstrip('= ')
        e = big(54 if u else 72, (x, BL), (M, Q), (y, RE), ('=', Q), (a, Q, 1)) if not s.first else big(72, (a, Q, 1), ('=', Q), (x, BL), (M, Q), (y, RE))
        fin = ('Write it', (f'{{b:{x}}} {M} {{r:{y}}} = {{y:{a}}}.' if not s.first else f'{{y:{a}}} = {{b:{x}}} {M} {{r:{y}}}.') + (f' Say {u}.' if u else ''), svg(118, e + (tx(110, 102, f'{a} {u}', 24) if u else '')))
        if s.way == 'col': return chart(s.title, ex, [('Write the numbers', f'Write {{b:{x}}}. Write {{r:{y}}} under it.', svg(118, Add.col(s, S=M, d=RE))), ('Take away', f'Cross out {{r:{y}}}. Count what is left: {{y:{a}}}.', svg(118, dots(x, 0, 46, lambda i: str(i + 1) if i < a else '', y))), ('Write the answer', f'Write {{y:{a}}} under the line.', svg(118, Add.col(s, a, S=M, d=RE, lit=True)))], f'Look at the sign. {M} means take away.', f'“{x} take away {y} is {a}.”')
        if s.way == 'line': return chart(s.title, ex, [('Find the start', f'Put your finger on {{b:{x}}}.', svg(118, s.p1())), ('Jump back', f'Make {{r:{s_(y, "jump")} back}}: {{r:{s.back()}}}.', svg(118, line((x, a), hops=((x, a),), lit=(a,), lab=M + str(y)))), fin], f'Do not count {x} again. The first jump lands on {x - 1}.', f'“{x} {M} {y} = {a}.”')
        return chart(s.title, ex, [('Draw them all', f'Draw {{b:{x}}} dots.', svg(118, dots(x))), ('Cross out', f'Cross out {{r:{y}}}. Count what is left: {{y:{a}}}.', svg(118, dots(x, 0, 46, lambda i: str(i + 1) if i < a else '', y))), fin], f'Do not count the ones you crossed out.', f'“{x} take away {y} is {a}.”' if not u else f'“{x} take away {y} leaves {a} {u}.”')
    def wrong(s): return s.a + 1, f'counted {s.x} again' if s.way == 'line' else 'took away 1 too few'


class Teen(K):
    """13 + 5 = or 18 − 3 =; known = with the fact that helps: 3 + 5 = 8, so 13 + 5 = ___"""
    def __init__(s, a, b, o='+', known=False): s.x, s.y, s.o, s.known = a, b, o, known; k = 1 if o == '+' else -1; s.a = a + k * b; s.i = a - 10; s.j = s.i + k * b; s.S = '+' if o == '+' else M; s.title = 'Use a fact you know' if known else 'Add the ones' if k > 0 else 'Subtract the ones'
    def key(s): return (s.o, s.x, s.y)
    def ok(s): return 0 < s.i < 10 and 0 <= s.j < 10 and s.y
    def size(s): return s.x + s.y
    def fact(s, v=None): return f'{s.i} {s.S} {s.y} = {s.j if v is None else v}'
    def text(s): return f'{s.fact()}. So {s.x} {s.S} {s.y} = ___' if s.known else f'{s.x} {s.S} {s.y} ='
    def stmt(s, v): return f'{s.x} {s.S} {s.y} = {v}'
    def how(s): return [f'Split {s.x}: 10 and [[{s.i}]]', f'{"Add" if s.o == "+" else "Subtract"} the ones: {s.fact("[[" + str(s.j) + "]]")}', f'Add the ten: 10 + [[{s.j}]] = [[{s.a}]]']
    def p1(s): return bond(110, 30, s.x, 10, s.i, cw=BL, cb=BL, d=46, r=21, z=22).replace(LO, LB)
    def tools(s): return [tf(s.x, s.y) if s.o == '+' else tf(s.x, 0, s.y), nl(10, 20, (s.x, s.a)), dict(k='base10', a=s.x, b=s.y, op=s.o)]
    def sum(s): return [f'{s.x} {s.S} {s.y} = ?', f'{s.a}', f'{s.stmt(s.a)}.']
    def say(s): return (f'I know {s.fact()}. / The ten stays the same.', f'{s.x} {s.S} {s.y} = [{s.a}].')
    def cv(s): return ([f'Show {s.x} on 2 ten frames.', f'{"Put on" if s.o == "+" else "Take off"} {s.y}.', 'Say 10 and the ones.'], [f'Draw 1 ten and {s.i} ones.', f'{"Draw" if s.o == "+" else "Cross out"} {s.y} ones.', 'Count the ten and the ones.'])
    def figs(s): return frames(s.x), (frames(s.x, s.y) if s.o == '+' else frames(s.x, cross=s.y)) + tx(110, 100, f'10 and {s.j} is {s.a}', 22)
    def chart(s):
        c = 'o' if s.o == '+' else 'r'; C = OR if s.o == '+' else RE
        return chart(s.title, f'{s.x} {s.S} {s.y}' if not s.known else f'{s.fact()}. So {s.x} {s.S} {s.y} = {{y:?}}', [(f'Split {s.x}', f'{{b:{s.x}}} is 10 and {{b:{s.i}}}.', svg(118, s.p1())), (f'{"Add" if s.o == "+" else "Subtract"} the ones', f'{{b:{s.i}}} {s.S} {{{c}:{s.y}}} = {{y:{s.j}}}. The ten stays.', svg(118, frames(s.x, s.y if s.o == '+' else 0, y=8, cross=0 if s.o == '+' else s.y) + big(92, (s.i, BL), (s.S, Q), (s.y, C), ('=', Q), (s.j, Q, 1), z=28))), ('Add the ten', f'10 and {{y:{s.j}}} is {{y:{s.a}}}.', svg(118, big(72, (s.x, BL), (s.S, Q), (s.y, C), ('=', Q), (s.a, Q, 1), z=38)))], f'Do not forget the ten. The answer is not {s.j}.', f'“{s.fact()}, so {s.stmt(s.a)}.”')
    def wrong(s): return s.j, 'forgot the ten'


# ------------------------------------------------------------------ find the missing number
class Miss(K):
    """form: a+? = c, ?+b = c, c−? = a, ?−b = a, and (7 and ___ make 10), c= (9 = 6 + ___), part (the whole is 9), st (a story)"""
    def __init__(s, x, y, form='a+?', st=None): s.x, s.y, s.form, s.st = x, y, form, st; s.c = x + y; s.q = True if st else None; s.unit = st[1] if st else ''; s.a = s.c if form == '?-' else y; s.title = st2(st) if st else {'a+?': 'Find the missing part', '?+': 'Find the first number', 'c-?': 'How many were taken away?', '?-': 'Find the start', 'and': f'Make {s.c}', 'c=': 'The whole comes first', 'part': 'Find the other part'}[form]
    def ok(s): return not s.st or s.x > 1 and s.y > 1
    def key(s): return ('b', *sorted((s.x, s.y)))
    def size(s): return s.c + s.y / 2
    def text(s):
        if s.st: return s.st[0].format(c=s.c, a=s.x, b=s.y)
        return {'a+?': f'{s.x} + ___ = {s.c}', '?+': f'___ + {s.x} = {s.c}', 'c-?': f'{s.c} {M} ___ = {s.x}', '?-': f'___ {M} {s.x} = {s.y}', 'and': f'{s.x} and ___ make {s.c}', 'c=': f'{s.c} = {s.x} + ___', 'part': f'The whole is {s.c}. One part is {s.x}. What is the other part?'}[s.form]
    def eq(s, v): return s.text().replace('___', str(v)) if s.form not in ('part', 'st') else f'{s.x} + {v} = {s.c}'
    def ans(s): return f'{s.a} {s.unit}'.strip()
    def on(s): return seqt(range(s.x + 1, s.c + 1))
    def how(s):
        if s.form == '?-': return [f'Find the parts: {s.x} and {s.y}', f'Put them together: {s.x} + {s.y} = [[{s.c}]]', f'Check: [[{s.c}]] {M} {s.x} = {s.y}']
        if s.tf(): return [f'Find the whole: 10 boxes', f'Count the rest: [[{s.y}]] empty', f'Check: {s.x} + [[{s.y}]] = 10']
        e = {'c-?': f'{s.c} {M} [[{s.y}]] = {s.x}', '?+': f'[[{s.y}]] + {s.x} = {s.c}', 'c=': f'{s.c} = {s.x} + [[{s.y}]]', 'and': f'{s.x} and [[{s.y}]] make {s.c}'}.get(s.form, f'{s.x} + [[{s.y}]] = {s.c}')
        return [f'Find the whole: {s.c}', f'Count the rest: [[{s.y}]]', f'Check: {e}']
    def tf(s): return bool(s.st and 'ten frame' in s.st[0])
    def p1(s): return bd('?', s.x, s.y) if s.form == '?-' else s.fr(0) if s.tf() else bd(s.c, s.x, '?', 'b')
    def tools(s):
        z = nl(*span(s.x, s.c), (s.x, s.c)) if s.form != 'c-?' else nl(*span(s.x, s.c), (s.c, s.x)); f = tf(s.x, s.y) if s.form != 'c-?' else tf(s.c, 0, s.y)
        if s.form == '?-': return [pw('?', [s.x, s.y], s.c), tf(s.c, 0, s.x), ct(s.c)]
        if s.form == '?+': return [pw(s.c, ['?', s.x], s.y), nl(*span(s.y, s.c), (s.y, s.c))] + ([tf(s.y, s.x)] if s.c < 11 else [])
        return [pw(s.c, [s.x, '?'], s.y), f] + ([z] if s.form in ('a+?', 'c-?') else [ct(s.c)] if s.c < 11 else [])
    def sum(s):
        f = {'part': f'The other part is {s.a}', 'st': f'{s.a} {s.unit}', 'and': s.eq(s.a)}.get(s.form, s.eq(s.a)) + '.'
        t = {'?+': f'? + {s.x} = {s.c}', 'c-?': f'{s.c} {M} ? = {s.x}', '?-': f'? {M} {s.x} = {s.y}', 'part': f'{s.c} {M} {s.x} = ?', 'st': f'{s.c} {M} {s.x} = ?'}.get(s.form, f'{s.x} + ? = {s.c}')
        return [t, f'{s.a}', f]
    def say(s):
        if s.form == '?-': return ('I know both parts. / I put them together.', f'[{s.c}] {M} {s.x} = {s.y}.')
        return (f'The whole is {s.c}. / One part is {s.x}.', f'The other part is [{s.y}].' + (f' / [{s.y}] {s.unit}.' if s.unit else ''))
    def cv(s): return ([f'Put out {s.c} counters.', f'Move {s.x} to one side.', 'Count the rest.'], [f'Draw a part-whole model. The whole is {s.c}.', f'Write {s.x} in one part.', 'Find the other part.']) if s.form != '?-' else ([f'Put out {s.x} counters and {s.y} counters.', 'Push them together.', 'Count them all.'], [f'Draw a part-whole model. The parts are {s.x} and {s.y}.', 'Find the whole.'])
    def fr(s, lit): return ''.join([frame(35, 26, [B5] * s.x + (['y'] if lit else [None]) * s.y, 30)])
    def figs(s): return (s.fr(0), s.fr(1)) if s.st and 'ten frame' in s.st[0] else (bd('?', s.x, s.y, 'w'), bd(s.c, s.x, s.y, 'w')) if s.form == '?-' else (bd(s.c, s.x, '?', 'b'), bd(s.c, s.x, s.y, 'b') if s.c > 10 or s.form == 'part' else dots(s.x, s.y, 46, lambda i: str(i - s.x + 1) if i >= s.x else ''))
    def chart(s):
        x, y, c = s.x, s.y, s.c; ex = {'a+?': f'{{b:{x}}} + {{y:?}} = {c}', '?+': f'{{y:?}} + {{b:{x}}} = {c}', 'c-?': f'{c} {M} {{y:?}} = {{b:{x}}}', '?-': f'{{y:?}} {M} {{b:{x}}} = {{o:{y}}}', 'and': f'{{b:{x}}} and {{y:?}} make {c}', 'c=': f'{c} = {{b:{x}}} + {{y:?}}', 'part': f'The whole is {c}. One part is {{b:{x}}}.', 'st': s.st[0].format(c=c, a=f'{{b:{x}}}', b=y) if s.st else ''}[s.form]
        if s.form == '?-': return chart(s.title, ex, [('Find the parts', f'{{b:{x}}} was taken away. {{o:{y}}} is left. They are the parts.', svg(118, s.p1())), ('Put them together', f'{{b:{x}}} + {{o:{y}}} = {{y:{c}}}. This is the start.', svg(118, dots(x, y, 46, lambda i: '' if i < x - 1 else str(i + 1)) if c < 11 else frames(x, y, y=22))), ('Check', f'{{y:{c}}} {M} {{b:{x}}} = {{o:{y}}}. {{g:✓}}', svg(118, big(72, (c, Q, 1), (M, Q), (x, BL), ('=', Q), (y, OR))))], f'The start is the whole. It is more than {x} and more than {y}.', f'“{c} take away {x} is {y}.”')
        e = {'c-?': [(c, Q), (M, Q), (y, OR, 1), ('=', Q), (x, BL)], '?+': [(y, OR, 1), ('+', Q), (x, BL), ('=', Q), (c, Q)], 'c=': [(c, Q), ('=', Q), (x, BL), ('+', Q), (y, OR, 1)]}.get(s.form, [(x, BL), ('+', Q), (y, OR, 1), ('=', Q), (c, Q)])
        tf_ = bool(s.st and 'ten frame' in s.st[0]); two = s.fr(1) if tf_ else dots(x, y, 46, lambda i: str(i - x + 1) if i >= x else '') if c < 11 else frames(x, y, y=22)
        w = {'c-?': f'{c} {M} {{y:{y}}} = {{b:{x}}}.', '?+': f'{{y:{y}}} + {{b:{x}}} = {c}.', 'c=': f'{c} = {{b:{x}}} + {{y:{y}}}.'}.get(s.form, f'{{b:{x}}} + {{y:{y}}} = {c}.') + (f' Say {s.unit}.' if s.unit else '')
        first = f'The ten frame has 10 boxes. {{b:{x}}} have dots.' if s.st and 'ten frame' in s.st[0] else f'The whole is {c}. {"You keep" if s.form == "c-?" else "One part is"} {{b:{x}}}.'
        return chart(s.title, ex, [('Find the whole', first, svg(118, s.p1())), ('Count the rest', f'Count the yellow boxes: {{y:{y}}}.' if tf_ else f'Draw {c} dots: {{b:{x} blue}}, the rest orange. Count the orange dots: {{o:{y}}}.' if c < 11 else f'Start at {{b:{x}}}. Count on to {c}. That is {{o:{y}}} more.', svg(118, two)), ('Check', w + ' {g:✓}', svg(118, big(54 if s.unit else 72, *e, z=38) + (tx(110, 102, f'{y} {s.unit}', 24) if s.unit else '')))], f'Do not add {c} and {x}. {c} is the whole.', f'“{x} and {y} make {c}.”')
    def wrong(s): return (s.a - 1 if s.a > 1 else s.a + 1), 'did not count to the whole' if s.a > 1 else 'went past the whole'


class Whole(Add):
    """The parts are 3 and 5. What is the whole? / Write the number sentence."""
    def __init__(s, a, b, sent=False): super().__init__(a, b); s.sent = sent; s.title = 'Write the number sentence' if sent else 'Find the whole'
    def text(s): return f'The parts are {s.x} and {s.y}. ' + ('Write the number sentence.' if s.sent else 'What is the whole?')
    def ans(s): return f'{s.x} + {s.y} = {s.a}' if s.sent else str(s.a)
    def sum(s): return [f'{s.x} + {s.y} = ?', f'{s.a}', f'{s.x} + {s.y} = {s.a}.' if s.sent else f'The whole is {s.a}.']
    def how(s): return [f'Find the parts: {s.x} and {s.y}', f'Count on: {s.x}, [[{s.on()}]]', 'Write the whole: ' + (f'[[{s.x}]] + [[{s.y}]] = [[{s.a}]]' if s.sent else f'[[{s.a}]]')]
    def p1(s): return bd('?', s.x, s.y)
    def say(s): return (f'The parts are {s.x} and {s.y}. / I put them together.', f'{s.x} + {s.y} = [{s.a}].' if s.sent else f'The whole is [{s.a}].')
    def figs(s): return bd('?', s.x, s.y, 'w'), bd(s.a, s.x, s.y, 'w')
    def chart(s):
        x, y, a = s.x, s.y, s.a
        return chart(s.title, f'The parts are {{b:{x}}} and {{o:{y}}}.', [('Find the parts', f'One part is {{b:{x}}}. One part is {{o:{y}}}.', svg(118, s.p1())), ('Count on', f'Say {{b:{x}}}. Then count {{o:{s.on()}}}.', svg(118, dots(x, y, 46, lambda i: '' if i < x - 1 else str(i + 1)))), ('Write the whole', f'{{b:{x}}} + {{o:{y}}} = {{y:{a}}}.', svg(118, eqn(72, x, '+', y, a) if s.sent else bd(a, x, y, 'w')))], f'The whole is all of it. It is not {max(x, y)}.', f'“{x} is a part. {y} is a part. The whole is {a}.”')


class Twin(K):
    """The parts are 4 and 2. The whole is 6. Write 2 addition facts.   kind + or −; one = the first fact is there"""
    def __init__(s, x, y, o='+', one=False): s.x, s.y, s.o, s.one = x, y, o, one; s.c = x + y; f = (lambda a, b: f'{a} + {b} = {s.c}') if o == '+' else (lambda a, b: f'{s.c} {M} {a} = {b}'); s.f1, s.f2 = f(x, y), f(y, x); s.a = s.f2 if one else f'{s.f1} and {s.f2}'; w = 'addition' if o == '+' else 'subtraction'; s.w = w; s.title = 'Swap the parts' if one else f'Write 2 {w} facts'
    def key(s): return ('b', *sorted((s.x, s.y)))
    def size(s): return s.c
    def ok(s): return s.x != s.y
    def text(s): return f'{s.f1}. Write the other {s.w} fact.' if s.one else f'The parts are {s.x} and {s.y}. The whole is {s.c}. Write 2 {s.w} facts.'
    def how(s):
        b = lambda f: f'[[{f}]]'
        if s.one: return [f'Read the fact: the parts are {s.x} and {s.y}', f'Swap the parts: [[{s.y}]] and [[{s.x}]]', f'Write the new fact: {b(s.f2)}']
        return [f'Find the numbers: {s.c}, {s.x} and {s.y}', f'Write 1 fact: {b(s.f1)}', f'Swap the parts: {b(s.f2)}']
    def tools(s): return [tf(s.x, s.y), ct(s.c)]
    def sum(s): return [(f'{s.y} + {s.x} = ?' if s.o == '+' else f'{s.c} {M} {s.y} = ?'), f'{s.c if s.o == "+" else s.x}', f'{s.a}.']
    def say(s): return ('I swap the parts. / The whole stays the same.' if s.o == '+' else 'The whole comes first. / I swap the parts.', f'{s.f1}. / [{s.f2}].')
    def cv(s): return ([f'Put out {s.x} blue and {s.y} orange counters.', 'Say one fact.', 'Turn them around. Say the other fact.'], [f'Draw a part-whole model: {s.c}, {s.x}, {s.y}.', 'Write one fact.', 'Swap the parts.'])
    def figs(s): return bd(s.c, s.x, s.y), words((s.f1, BL), (s.f2, OR, 1), z=30, y=46, g=50)
    def chart(s):
        x, y, c = s.x, s.y, s.c; a, b = (lambda p, q, u, v: f'{{{u}:{p}}} + {{{v}:{q}}} = {c}', '') if s.o == '+' else (lambda p, q, u, v: f'{c} {M} {{{u}:{p}}} = {{{v}:{q}}}', '')
        i1 = [(x, BL), ('+', Q), (y, OR), ('=', Q), (c, Q)] if s.o == '+' else [(c, Q), (M, Q), (x, BL), ('=', Q), (y, OR)]; i2 = [(y, OR), ('+', Q), (x, BL), ('=', Q), (c, Q)] if s.o == '+' else [(c, Q), (M, Q), (y, OR), ('=', Q), (x, BL)]
        bad = 'The whole does not move. Only the parts swap.' if s.o == '+' else f'Do not start with a part. {x} {M} {c} is not a fact in this family.'
        if s.one: return chart(s.title, f'{a(x, y, "b", "o")}. The other fact?', [('Read the fact', f'The parts are {{b:{x}}} and {{o:{y}}}. The whole is {c}.', svg(118, bd(c, x, y))), ('Swap the parts', f'Take away {{o:{y}}} now. {{b:{x}}} is left.' if s.o != '+' else f'{{o:{y}}} goes first. {{b:{x}}} goes second.', svg(118, tx(70, 34, x, 34, BL) + tx(150, 34, y, 34, OR) + arr(78, 44, 140, 70, BL) + arr(142, 44, 80, 70, OR) + tx(70, 102, y, 34, OR) + tx(150, 102, x, 34, BL))), ('Write the new fact', a(y, x, 'o', 'b') + '. The whole is still ' + f'{c}.', svg(118, big(72, *i2, z=36)))], bad, f'“{s.f1} and {s.f2}.”')
        return chart(s.title, f'Parts {{b:{x}}} and {{o:{y}}}. Whole {c}.', [('Find the numbers', f'The whole is {c}. The parts are {{b:{x}}} and {{o:{y}}}.', svg(118, bd(c, x, y))), ('Write 1 fact', ('Add the parts. ' if s.o == '+' else 'Start with the whole. ') + a(x, y, 'b', 'o') + '.', svg(118, big(72, *i1, z=36))), ('Swap the parts', a(y, x, 'o', 'b') + '. {g:✓}', svg(118, big(44, *i1, z=30) + big(100, *i2, z=30) + arr(110, 54, 110, 72, RE)))], bad, f'“{s.f1} and {s.f2}.”')


class Inv(Sub):
    """6 + 4 = 10. So 10 − 4 = ___"""
    def __init__(s, x, y): s.p, s.o2 = x, y; super().__init__(x + y, y); s.title = 'Add and take away'
    def key(s): return ('b', *sorted((s.p, s.o2)))
    def text(s): return f'{s.p} + {s.o2} = {s.x}. So {s.x} {M} {s.o2} = ___'
    def how(s): return [f'Look at the fact: the whole is {s.x}', f'Take away a part, {s.o2}: [[{s.p}]] is left', f'Write it: {s.x} {M} {s.o2} = [[{s.p}]]']
    def tools(s): return [pw(s.x, [s.y, '?'], s.a), tf(s.x, 0, s.y)] + ([ct(s.x)] if s.x < 11 else [])
    def say(s): return (f'{s.x} is the whole. / {s.o2} is a part.', f'{s.x} {M} {s.o2} = [{s.p}].')
    def p1(s): return bd(s.x, s.p, s.o2)
    def figs(s): return bd(s.x, '?', s.o2, 'a'), bd(s.x, s.p, s.o2, 'a')
    def chart(s):
        x, y, c = s.p, s.o2, s.x
        return chart(s.title, f'{{b:{x}}} + {{o:{y}}} = {c}. So {c} {M} {{o:{y}}} = {{y:?}}', [('Look at the fact', f'{{b:{x}}} and {{o:{y}}} are the parts. {c} is the whole.', svg(118, bd(c, x, y))), ('Take away a part', f'Take away {{o:{y}}}. {{b:{x}}} is left.', svg(118, bd(c, x, y, 'a') + f'<path d="M134 96L178 54" stroke="{RE}" stroke-width="4"/>')), ('Write it', f'{c} {M} {{o:{y}}} = {{y:{x}}}.', svg(118, big(72, (c, Q), (M, Q), (y, OR), ('=', Q), (x, BL, 1), z=36)))], f'Start with the whole, {c}. Do not start with a part.', f'“{x} + {y} = {c}, so {c} {M} {y} = {x}.”')


# ------------------------------------------------------------------ the difference
class Diff(K):
    """What is the difference between 9 and 5? / Ali has 9 cars. Sara has 5 cars. How many more cars does Ali have?"""
    def __init__(s, a, b, st=None): s.x, s.y, s.st = max(a, b), min(a, b), st; s.a = s.x - s.y; s.q = True if st else None; s.unit = st[1] if st else ''; s.title = st2(st) if st else 'Find the difference'
    def key(s): return ('d', s.x, s.y)
    def ok(s): return not s.st or min(s.y, s.a) > 1
    def size(s): return s.x + s.a / 2
    def text(s): return s.st[0].format(a=s.x, b=s.y) if s.st else f'What is the difference between {s.x} and {s.y}?'
    def stmt(s, v): return f'the difference between {s.x} and {s.y} is {v}'
    def ans(s): return f'{s.a} {s.unit}'.strip()
    def how(s): return [f'Draw 2 rows: {s.x} and {s.y}', f'Match: [[{s.a}]] extra', f'Write it: {s.x} {M} {s.y} = [[{s.a}]]' + (f' {s.unit}' if s.unit else '')]
    def tools(s): return [cu(s.x, s.y), nl(*span(s.x, s.y), (s.y, s.x)), ct(s.x) if s.x < 11 else tf(s.x, 0, s.y)]
    def sum(s): return [f'{s.x} {M} {s.y} = ?', f'{s.a}', f'{s.a} {s.unit}.' if s.unit else f'The difference is {s.a}.']
    def say(s): return ('I match them 1 to 1. / I count the extra ones.', f'{s.x} {M} {s.y} = [{s.a}].' + (f' / [{s.a}] {s.unit}.' if s.unit else ' / The difference is ' + f'[{s.a}].'))
    def cv(s): return ([f'Make a tower of {s.x} and a tower of {s.y}.', 'Put them side by side.', 'Count the extra cubes.'], [f'Draw {s.x} dots. Draw {s.y} dots under them.', 'Match them.', 'Count the extra dots.'])
    def figs(s): return pairs(s.x, s.y, False, s.x, s.y, lit=False), pairs(s.x, s.y, True, s.x, s.y)
    def chart(s):
        x, y, a, u = s.x, s.y, s.a, s.unit; ex = s.st[0].format(a=f'{{b:{x}}}', b=f'{{o:{y}}}') if s.st else f'The difference between {{b:{x}}} and {{o:{y}}}'
        return chart(s.title, ex, [('Draw 2 rows', f'Draw {{b:{x}}} dots. Draw {{o:{y}}} dots under them.', svg(118, pairs(x, y, False, x, y, lit=False))), ('Match', f'Match 1 to 1. Count the {{y:extra}} ones: {{y:{a}}}.', svg(118, pairs(x, y, True, x, y))), ('Write it', f'{{b:{x}}} {M} {{o:{y}}} = {{y:{a}}}.' + (f' Say {u}.' if u else ''), svg(118, eqn(54 if u else 72, x, M, y, a) + (tx(110, 102, f'{a} {u}', 24) if u else '')))], f'Do not add. {x + y} is not the difference.', f'“The difference between {x} and {y} is {a}.”')
    def wrong(s): return s.x + s.y, 'added the numbers'


# ------------------------------------------------------------------ compare and order
def rel(a, b): return '>' if a > b else '<' if a < b else '='
SW = {'>': 'is greater than', '<': 'is less than', '=': 'is equal to'}
class Cmp(K):
    """form: sign (7 ___ 4), great / less (Which is greater: 7 or 4?), word (Is 7 greater than or less than 4?)"""
    def __init__(s, a, b, form='sign'): s.x, s.y, s.form = a, b, form; s.r = rel(a, b); s.a = s.r if form == 'sign' else max(a, b) if form == 'great' else min(a, b) if form == 'less' else {'>': 'greater', '<': 'less'}.get(s.r, ''); s.title = {'sign': 'Write <, > or =', 'great': 'Find the greater number', 'less': 'Find the smaller number', 'word': 'Greater or less?'}[form].replace('<', '&lt;').replace('>', '&gt;'); s.B = max(a, b) > 20
    def key(s): return ('c', *sorted((s.x, s.y)))
    def size(s): return -abs(s.x - s.y)
    def text(s): return {'sign': f'{s.x} ___ {s.y}', 'great': f'Which is greater: {s.x} or {s.y}?', 'less': f'Which is less: {s.x} or {s.y}?', 'word': f'{s.x} is ___ than {s.y}. Write greater or less.'}[s.form]
    def ans(s): return f'{s.x} {s.r} {s.y}' if s.form == 'sign' else str(s.a)
    def stmt(s, v): return f'{s.x} {v} {s.y}'
    def tens(s): return s.x // 10, s.y // 10
    def same(s): return s.tens()[0] == s.tens()[1]
    def how(s):
        a, b = s.tens(); o1, o2 = s.x % 10, s.y % 10; g = max(s.x, s.y); eq_ = s.x == s.y
        f = {'sign': f'Write it: {s.x} [[{s.r}]] {s.y}', 'great': f'Write the greater number: [[{s.a}]]', 'less': f'Write the smaller number: [[{s.a}]]', 'word': f'Write the word: {s.x} is [[{s.a}]] than {s.y}'}[s.form]
        if s.B: return [f'Look at the tens: {a} and {b}', f'Look at the ones: [[{o1}]] and [[{o2}]]' if s.near else f'Compare the tens: same. Ones: [[{o1}]] and [[{o2}]]' if eq_ else f'Compare the tens: [[{max(a, b)}]] tens is more', f]
        if s.far(): return [f'Find both: {s.x} and {s.y}', f'Look right: [[{g}]] is greater', f]
        return [f'Draw 2 rows: {s.x} and {s.y}', 'Match 1 to 1. Extra dots: [[0]]' if eq_ else f'Match 1 to 1. The row of [[{g}]] has extra dots', f]
    near = property(lambda s: s.same() and (s.x != s.y or s.nearset)); nearset = False      # nearset: a type where the tens are always the same
    def far(s): return max(s.x, s.y) > 10 and not s.B          # 11 to 20: a number line, not 20 dots
    def hd(s, k): return ''.join(hl(X - 9 + (17 if k else -17), 26, 26, 40) for X in (52, 164)) + ''.join(tx(X - 13, 58, n // 10, 38, C) + tx(X + 21, 58, n % 10, 38, C) + tx(X - 13, 92, 'tens', 13) + tx(X + 21, 92, 'ones', 13) for X, n, C in ((50, s.x, BL), (162, s.y, OR)))
    def p1(s): return s.hd(0) if s.B else line((s.x, s.y), lit=(s.x, s.y)) if s.far() else s.pic(False)
    def tools(s):
        t = [dict(k='compare', a=s.x, b=s.y)]; r = span(s.x, s.y) if abs(s.x - s.y) < 11 else (0, 100)
        if s.B and s.x == s.y: return t + [dict(k='bundles', tens=s.x // 10, ones=s.x % 10)]
        if s.B: return t + [dict(k='base10', a=s.x, b=s.y)] + ([nl(*r)] if s.form != 'less' and s.x != s.y else [])
        z = nl(*((0, 10) if max(s.x, s.y) < 11 else (0, 20))); c = [cu(s.x, s.y)] if min(s.x, s.y) else []
        if s.form == 'sign': return t + ([z] if s.x != s.y else c)
        return t + (c or [dict(k='base10', a=s.x, b=s.y)] if s.form == 'less' else c + [z])
    def sum(s): return ([f'{s.x // 10} tens and {s.x % 10} ones = ?', f'{s.x}', f'{s.x} = {s.x}.'] if s.B and s.x == s.y else None) if s.form == 'sign' else [f'Which is greater: {s.x} or {s.y}?', f'{max(s.x, s.y)}', f'{s.x} is {s.a} than {s.y}.'] if s.form == 'word' else [s.text(), f'{s.a}', {'great': f'{s.a} is greater', 'less': f'{s.a} is less', 'word': f'{s.x} is {s.a} than {s.y}'}.get(s.form, '') + '.']
    def say(s): return (('I look at the tens first.' if s.B and not s.same() else 'The tens are the same. / I look at the ones.') if s.B else 'The number that comes later / is greater.' if s.x != s.y else 'The numbers are the same.', {'sign': f'{s.x} [{SW[s.r]}] {s.y}.', 'great': f'[{s.a}] is greater.', 'less': f'[{s.a}] is less.', 'word': f'{s.x} is [{s.a}] than {s.y}.'}[s.form])
    def cv(s): return ([f'Make {s.x} and {s.y} with tens and ones.' if s.B else f'Make a tower of {s.x} and a tower of {s.y}.', 'Put them side by side.', 'Look: which has more?'], [f'Draw {s.x} and {s.y} as tens and ones.' if s.B else f'Draw {s.x} dots and {s.y} dots in rows.', 'Match them.' if not s.B else 'Look at the tens first.', 'Find the greater number.'])
    def pic(s, link): return (rods(*divmod(s.x, 10), x=6, y=12, z=(z := min(.78, .66 if max(s.x, s.y) > 79 else .72 if max(s.x, s.y) > 69 else 1))) + rods(*divmod(s.y, 10), x=118, y=12, z=z) + tx(52, 108, s.x, 24, BL) + tx(162, 108, s.y, 24, OR)) if s.B else pairs(s.x, s.y, link, s.x, s.y, lit=link)
    def figs(s): return s.pic(False), (big(74, (s.x, BL), (s.r.replace('<', '&lt;').replace('>', '&gt;'), RE), (s.y, OR), z=48) if s.form == 'sign' and s.B else s.pic(True) + ('' if not s.B else ''))
    def chart(s):
        x, y, r = s.x, s.y, s.r; a, b = s.tens(); R = r.replace('<', '&lt;').replace('>', '&gt;'); g = max(x, y); l = min(x, y)
        big3 = lambda: svg(118, f'<g>{tx(50, 76, x, 46, BL)}{hl(88, 34, 44, 52)}{tx(110, 76, R, 46, RE)}{tx(172, 76, y, 46, OR)}</g>')
        fin = {'sign': ('Write it', f'{{b:{x}}} {SW[r]} {{o:{y}}}. The open side is next to the greater number.', big3()), 'great': ('Write the greater number', f'{{y:{g}}} is greater than {l}.', svg(118, big(76, (g, Q, 1), z=54))), 'less': ('Write the smaller number', f'{{y:{l}}} is less than {g}.', svg(118, big(76, (l, Q, 1), z=54))), 'word': ('Write the word', f'{{b:{x}}} is {{y:{s.a}}} than {{o:{y}}}.', svg(118, words((x, BL), (f'{s.a} than', Q, 1), (y, OR), z=27, y=30, g=38)))}[s.form]
        if s.B:
            q = s.same(); hd = lambda k: svg(118, s.hd(k))
            c1 = ('Look at the tens', f'{{b:{a} tens}} and {{o:{b} tens}}. ' + ('They are the {y:same}.' if q else 'Which is more?'), hd(0))
            c2 = ('Look at the ones', f'{{b:{s_(x % 10, "one")}}} and {{o:{s_(y % 10, "one")}}}. {max(x % 10, y % 10)} is more.', hd(1)) if q else ('Compare the tens', f'{max(a, b)} tens is more than {min(a, b)} tens. So {{y:{g}}} is greater.', svg(118, s.pic(False)))
            return chart(s.title, f'{{b:{x}}} and {{o:{y}}}', [c1, c2, fin], 'The tens are the same, so look at the ones.' if q else 'Look at the tens first, not the ones.', f'“{x} {SW[r]} {y}.”' if s.form != 'great' else f'“{g} is greater.”')
        c12 = [('Draw 2 rows', f'Draw {{b:{x}}} dots. Draw {{o:{y}}} dots under them.', svg(118, s.pic(False))), ('Match', f'Match 1 to 1. The row of {g} has {{y:extra}} dots.', svg(118, s.pic(True)))]
        if s.far(): c12 = [('Find both', f'Find {{b:{x}}} and {{o:{y}}} on a number line.', svg(118, s.p1())), ('Look right', f'{{y:{g}}} is farther to the right. It is greater.', svg(118, line((x, y), lit=(g,)) + arr(at(l, x, y), 48, at(g, x, y), 48, OR) + tx((at(l, x, y) + at(g, x, y)) / 2, 38, 'greater', 17, OR)))]
        return chart(s.title, f'{{b:{x}}} and {{o:{y}}}', [*c12, fin], {'sign': f'The open side goes to the greater number, {g}.', 'great': f'Greater means more. Do not write {l}.', 'less': 'Less means fewer. Read the word in the question.', 'word': 'Start with the first number you read.'}[s.form], f'“{x} {SW[r]} {y}.”' if s.form in ('sign', 'word') else f'“{g} is greater than {l}.”' if s.form == 'great' else f'“{l} is less than {g}.”')
    def wrong(s): return {'>': '<', '<': '>', '=': '>'}[s.r], 'turned the sign around' if s.r != '=' else 'did not see that they are the same'
class CmpR(Right):
    """Ali says 7 < 4. Is Ali right?"""
    def tools(s): return [dict(k='compare', a=s.k.x, b=s.k.y), nl(0, 10 if max(s.k.x, s.k.y) < 11 else 20)] if not s.k.B else [nl(*(span(s.k.x, s.k.y) if abs(s.k.x - s.k.y) < 11 else (0, 100)))] + [dict(k='base10', a=s.k.x, b=s.k.y)]
    def sum(s): return [f'Which is greater: {s.k.x} or {s.k.y}?', f'{max(s.k.x, s.k.y)}', f'{s.a}. {s.true()}.']
    def say(s): return ('I look at both numbers. / Then I look at the sign.', f'{s.k.x} [{SW[s.k.r]}] {s.k.y}. / {s.who} is [{"right" if s.ok else "not right"}].')
    def how(s): return [f'Find the greater number: [[{max(s.k.x, s.k.y)}]]', f'The sign: {s.k.x} [[{s.k.r}]] {s.k.y}', f'Say Yes or No: [[{s.a}]]']
    def p1(s): return s.k.pic(True)
    def chart(s):
        k = s.k; e = lambda t: t.replace('<', '&lt;').replace('>', '&gt;')
        return chart(s.title, f'{s.who} says {e(k.stmt(s.w))}.', [('Find the greater number', f'{{y:{max(k.x, k.y)}}} is greater than {min(k.x, k.y)}.', svg(118, s.p1())), ('The sign', 'The open side must be next to the {y:greater} number.', svg(118, tx(6, 44, s.who, 17, Q, 'start') + tx(130, 46, e(k.stmt(s.w)), 27, RE) + tx(6, 98, 'Me', 17, Q, 'start') + tx(130, 100, e(k.stmt(k.r)), 27, BL) + tx(203, 78, '✗', 30, RE))),
            ('Say Yes or No', f'{{r:No.}} {s.who} {s.why}.', svg(118, tx(110, 44, 'No.', 34, RE) + tx(110, 94, e(s.true()), 30, '#0D47A1')))], 'Look at the numbers and the sign.', f'“{k.x} {SW[k.r]} {k.y}. {s.who} is not right.”')


class Who(Cmp):
    """Ali has 6 cars. Sara has 3 cars. Who has more cars?"""
    q = True
    def __init__(s, a, b, form, n1, n2, u): super().__init__(a, b, form); s.n1, s.n2, s.u = n1, n2, u; s.w = 'more' if form == 'great' else 'fewer'; s.v = s.a; s.a = n1 if s.v == a else n2; s.title = f'Who has {s.w}?'
    def text(s): return f'{s.n1} has {s.x} {s.u}. {s.n2} has {s.y} {s.u}. Who has {s.w} {s.u}?'
    def ans(s): return s.a
    def how(s): return [f'Draw 2 rows: {s.x} and {s.y}', f'Match 1 to 1. The row of [[{s.v}]] has {s.w} dots', f'Write the name: [[{s.a}]]']
    def sum(s): return [f'Which is {"greater" if s.w == "more" else "less"}: {s.x} or {s.y}?', f'{s.v}', f'{s.a} has {s.w} {s.u}.']
    def tools(s): return [dict(k='compare', a=s.x, b=s.y), cu(s.x, s.y)] + ([nl(0, 10)] if s.w == 'more' else [])
    def say(s): return (f'{s.v} is {"greater" if s.w == "more" else "less"} than {s.x + s.y - s.v}.', f'[{s.a}] has {s.w} {s.u}.')
    def chart(s):
        x, y = s.x, s.y
        return chart(s.title, f'{s.n1} has {{b:{x} {s.u}}}. {s.n2} has {{o:{y} {s.u}}}. Who has {s.w} {s.u}?', [('Draw 2 rows', f'{{b:{x}}} for {s.n1}. {{o:{y}}} for {s.n2}.', svg(118, s.pic(False))), ('Match', f'Match 1 to 1. The row of {s.v} has {{y:{s.w}}} dots.', svg(118, s.pic(True))), ('Write the name', f'{{y:{s.a}}} has {s.w} {s.u}.', svg(118, words((s.a, Q, 1), (f'has {s.w}', Q), z=30)))], 'More means a greater number.' if s.w == 'more' else 'Fewer means a smaller number. Do not look for more.', f'“{s.v} is {"more" if s.w == "more" else "less"} than {x + y - s.v}. {s.a} has {s.w}.”')
class Same(K):
    """Ali has 4 cars. Sara has 4 cars. Do they have the same?"""
    q = True; title = 'Is it the same?'
    def __init__(s, a, b, n1, n2, u): s.x, s.y, s.n1, s.n2, s.u = a, b, n1, n2, u; s.a = 'Yes' if a == b else 'No'
    def key(s): return ('c', *sorted((s.x, s.y)))
    def size(s): return s.x + s.y
    def text(s): return f'{s.n1} has {s.x} {s.u}. {s.n2} has {s.y} {s.u}. Do they have the same?'
    def full(s): return f'Yes. Both have {s.x}.' if s.a == 'Yes' else f'No. {max((s.x, s.n1), (s.y, s.n2))[1]} has more.'
    def how(s): return [f'Draw 2 rows: {s.x} and {s.y}', f'Match 1 to 1. Extra dots: [[{abs(s.x - s.y)}]]', f'Say Yes or No: [[{s.a}]]']
    def tools(s): return [cu(s.x, s.y), dict(k='compare', a=s.x, b=s.y)]
    def sum(s): return [f'{max(s.x, s.y)} {M} {min(s.x, s.y)} = ?', f'{abs(s.x - s.y)}', s.full()]
    def say(s): return ('Same means no extra ones.', f'[{s.a}]. / There are [{abs(s.x - s.y)}] extra.')
    def cv(s): return Cmp(s.x, s.y).cv()
    def figs(s): return pairs(s.x, s.y, False, s.x, s.y, lit=False), pairs(s.x, s.y, True, s.x, s.y)
    def chart(s):
        x = s.x
        return chart(s.title, f'{s.n1} has {{b:{x} {s.u}}}. {s.n2} has {{o:{s.y} {s.u}}}. Do they have the same?', [('Draw 2 rows', f'Draw {{b:{x}}} dots. Draw {{o:{s.y}}} dots under them.', svg(118, pairs(x, s.y, False, x, s.y, lit=False))), ('Match', 'Match 1 to 1. There are {y:0 extra} dots.', svg(118, pairs(x, s.y, True, x, s.y))), ('Say Yes or No', 'No extra dots. {g:Yes}, it is the same.', svg(118, words(('Yes', GR), (f'{x} = {s.y}', Q, 1), z=32)))], 'If 1 row has extra dots, it is not the same.', f'“{x} and {s.y} are the same.”')


class Order(K):
    """Write in order, smallest first: 12, 8, 15 / Which is the greatest: 12, 8 or 15?"""
    def __init__(s, L, form='up'): s.q = None if form in ('up', 'down') else max(L) > 9; s.L, s.form = list(L), form; s.S = sorted(L, reverse=form == 'down'); s.a = {'top': max(L), 'low': min(L)}.get(form) or (0 if form == 'low' else seqt(s.S)); s.title = {'up': 'Smallest first', 'down': 'Greatest first', 'top': 'Find the greatest number', 'low': 'Find the smallest number'}[form]
    def key(s): return ('o', *sorted(s.L))
    def size(s): return max(s.L)
    def ok(s): return len(set(s.L)) == 3 and s.L != s.S and s.L != s.S[::-1]
    def text(s): L = s.L; return f'Write in order, {"smallest" if s.form == "up" else "greatest"} first: {seqt(L)}' if s.form in ('up', 'down') else f'Which is the {"greatest" if s.form == "top" else "smallest"}: {L[0]}, {L[1]} or {L[2]}?'
    def how(s):
        a, b, c = s.S
        if s.form in ('up', 'down'): return [f'Find the {"smallest" if s.form == "up" else "greatest"}: [[{a}]]', f'Find the next one: [[{b}]]', f'Write them in order: [[{seqt(s.S)}]]']
        m = s.m2(); w = 'greater' if s.form == 'top' else 'smaller'
        return [f'First 2 numbers: [[{m}]] is {w}', f'Last number: [[{s.a}]] is {w}', f'Write the {"greatest" if s.form == "top" else "smallest"}: [[{s.a}]]']
    def m2(s): return max(s.L[:2]) if s.form == 'top' else min(s.L[:2])
    def p1(s): return cards(s.L, lit=(s.L.index(s.S[0]),)) if s.form in ('up', 'down') else cards(s.L[:2], lit=(s.L.index(s.m2()),))
    def rg(s): return (0, 10) if max(s.L) < 11 else (0, 20)
    def tools(s): z = dict(k='numberline', **{'from': s.rg()[0]}, to=s.rg()[1], step=1, marks=s.L); return [z, cu(*s.L)] if min(s.L) else [z]
    def sum(s): return None if s.form in ('up', 'down') else [s.text(), f'{s.a}', f'{s.a} is the {"greatest" if s.form == "top" else "smallest"}.']
    def say(s): return (f'I find the {"smallest" if s.form in ("up", "low") else "greatest"} number first.', ', '.join(f'[{x}]' for x in s.S) + '.' if s.form in ('up', 'down') else f'[{s.a}] is the {"greatest" if s.form == "top" else "smallest"}.')
    def cv(s): return (['Make a tower for each number.', 'Put the towers in order.', 'Read the numbers.'], ['Find each number on a number line.', 'Read them from the left.' if s.form in ('up', 'low') else 'Read them from the right.', 'Write them.'])
    def figs(s): return cards(s.L), stairs(s.S) if min(s.L) or 1 else ''
    def chart(s):
        up = s.form in ('up', 'low'); a, b, c = s.S if s.form in ('up', 'down') else sorted(s.L, reverse=not up); w = 'smallest' if up else 'greatest'; L = s.L
        if s.form in ('top', 'low'):
            m = s.m2(); G = 'greater' if s.form == 'top' else 'smaller'
            return chart(s.title, seqt(L), [('First 2 numbers', f'{L[0]} and {L[1]}: {{y:{m}}} is {G}.', svg(118, s.p1())), ('Last number', f'{m} and {L[2]}: {{y:{a}}} is {G}.', svg(118, cards([m, L[2]], lit=([m, L[2]].index(a),)))), (f'Write the {w}', f'{{y:{a}}} is the {w}. {{g:✓}}', svg(118, stairs([a, b, c])))], 'Look at all 3 numbers, not only the first 2.', f'“{a} is the {w}.”')
        fin = ('Write them in order', f'{{b:{a}}}, {{o:{b}}}, {{g:{c}}}.', svg(118, stairs([a, b, c]))) if s.form in ('up', 'down') else ('Check', f'{{y:{a}}} is the {w}. {{g:✓}}', svg(118, stairs([a, b, c])))
        return chart(s.title, seqt(L), [(f'Find the {w}', f'Look at all 3 numbers. The {w} is {{y:{a}}}.', svg(118, s.p1())), ('Find the next one', f'Next is {{o:{b}}}. Last is {{g:{c}}}.', svg(118, cards([x for x in L if x != a], lit=([x for x in L if x != a].index(b),)))), fin], f'Read the words. {w.capitalize()} {"first" if s.form in ("up", "down") else ""} means start with {a}.'.replace('  ', ' ') if s.form in ('up', 'down') else f'Look at all 3 numbers, not only the first 2.', f'“{seqt([a, b, c])}.”' if s.form in ('up', 'down') else f'“{a} is the {w}.”')


# ------------------------------------------------------------------ tens and ones
class TO(K):
    """form: n (3 tens and 4 ones = ___), to (34 = ___ tens and ___ ones), + (30 + 4 =), = (34 = 30 + ___), o (34 has 3 tens and ___ ones), st, left"""
    def __init__(s, t, o, form='n', st=None): s.t, s.o, s.form, s.st = t, o, form, st; s.n = t * 10 + o; s.q = True if st else None; s.unit = st[1][:-1] if st and form == 'left' and o == 1 else st[1] if st else ''; s.a = {'to': f'{s_(t, "ten")} and {s_(o, "one")}', '=': o, 'o': o, 't': t * 10}.get(form, s.n) if form != 'left' else o; s.title = st2(st) if st else {'n': 'Write the number', 'r': 'Write the number', 'to': 'Find the tens and ones', '+': 'Put the parts together', '=': 'Find the ones part', 'o': 'How many ones?', 't': 'Find the tens part'}[form]
    def st0(s): return s.st[0].replace('{o} more ' + s.st[1], '{o} more ' + s.st[1][:-1]) if s.o == 1 else s.st[0]
    def key(s): return ('to', s.n)
    def size(s): return s.n // 30
    def text(s):
        t, o, n = s.t, s.o, s.n
        if s.st: return s.st0().format(t=t, o=o, n=n)
        return {'n': f'{s_(t, "ten")} and {s_(o, "one")} = ___', 'to': f'{n} = ___ tens and ___ ones' if t > 1 else f'{n} = ___ ten and ___ ones', '+': f'{t * 10} + {o} =', 'r': f'{s_(o, "one")} and {s_(t, "ten")} = ___', '=': f'{n} = {t * 10} + ___', 't': f'{n} = ___ + {o}', 'o': f'{n} is {s_(t, "ten")} and ___ {"one" if o == 1 else "ones"}'}[s.form]
    def ans(s): return f'{s.a} {s.unit}'.strip()
    def stmt(s, v): return f'{s_(s.t, "ten")} and {s_(s.o, "one")} is {v}'
    def how(s):
        t, o, n = s.t, s.o, s.n; TT_, OO_ = s_(t, 'ten'), s_(o, 'one'); u = f' {s.unit}' if s.unit else ''
        if s.box(): return ['Find the ten: 10', f'Find the ones: [[{o}]]', f'Write: [[{o}]]{u}' if s.form == 'left' else f'Write: 10 + {o} = [[{n}]]{u}']
        if s.form == 'to': return [f'Look at each digit: {t} and {o}', f'Show it: [[{t}]] {"ten" if t == 1 else "tens"} and [[{o}]] {"one" if o == 1 else "ones"}', f'Check: [[{t * 10}]] and [[{o}]] is {n}']
        if s.form in ('=', 't', 'o'): return [f'Look at each digit: {t} and {o}', f'Say each part: [[{t * 10}]] and [[{o}]]', 'Write it: ' + {'=': f'{n} = {t * 10} + [[{o}]]', 't': f'{n} = [[{t * 10}]] + {o}', 'o': f'{TT_} and [[{o}]] {"one" if o == 1 else "ones"}'}[s.form]]
        return [f'Count the tens: {TT_} is [[{t * 10}]]', f'Add the ones: {o} more', f'Write the number: [[{n}]]{u}']
    def box(s): return bool(s.st) and s.t == 1                  # 1 box of 10 and some more
    def p1(s): return s.digits() if s.form in ('to', '=', 't', 'o') else rods(s.t, 0, y=8) + tx(110, 110, seqt(range(10, s.t * 10 + 1, 10)), 18 if s.t < 6 else 14, BL)
    def tools(s):
        b = dict(k='bundles', tens=s.t, ones=s.o); c = dict(k='arrowcards', n=s.n); d = dict(k='base10', a=s.n); z = pw('?', [s.t * 10, s.o], s.n) if s.form in ('n', '+', 'st', 'r') else pw(s.n, ['?', s.o], s.t * 10) if s.form == 't' else pw(s.n, [s.t * 10, '?'], s.o)
        return [b, d, c] if s.form in ('to', 'n', 'r') else [z, d if not s.st and s.form != 'o' else b]
    def sum(s):
        f = f'{s.n} is {s_(s.t, "ten")} and {s_(s.o, "one")}'
        return {'to': [f'{s.n} = ? tens and ? ones', s.a, f + '.'], '=': [f'{s.n} = {s.t * 10} + ?', f'{s.o}', f'{s.n} = {s.t * 10} + {s.o}.'], 't': [f'{s.n} = ? + {s.o}', f'{s.t * 10}', f'{s.n} = {s.t * 10} + {s.o}.'], 'o': [f'{s.n} = {s.t * 10} + ?', f'{s.o}', f + '.'], 'left': [f'{s.n} = 10 + ?', f'{s.o}', f'{s.ans()}.']}.get(s.form) or [f'{s.t * 10} + {s.o} = ?', f'{s.n}', f'{s.n} {s.unit}'.strip() + '.']
    def say(s):
        if s.form in ('to', 'o', 'left'): return ('The first digit tells the tens. / The last digit tells the ones.', f'{s.n} is [{s.t}] {"ten" if s.t == 1 else "tens"} / and [{s.o}] {"one" if s.o == 1 else "ones"}.')
        return (f'{s_(s.t, "ten")} is {s.t * 10}. / {s.o} more is {s.n}.', f'{s.t * 10} and {s.o} is [{s.n}].' if s.form not in ('=', 't') else f'{s.n} = {s.t * 10} + [{s.o}].' if s.form == '=' else f'{s.n} = [{s.t * 10}] + {s.o}.')
    def cv(s): return ([f'Make {s_(s.t, "ten")} with rods or straws.', f'Put {s_(s.o, "one")} next to {"it" if s.t == 1 else "them"}.', 'Say the number.'], [f'Draw {s_(s.t, "long line")} for the tens.', f'Draw {s_(s.o, "dot")} for the ones.', 'Write the number.'])
    def rd(s, lab=True): return rods(s.t, s.o, y=8) + (tx(110, 110, f'{s_(s.t, "ten")} and {s_(s.o, "one")}', 17) if lab else '')
    def figs(s): return (words((s.n, BL), z=56, y=78) if s.form in ('to', 'o', '=', 't', 'left') else rods(s.t, s.o, y=16)), s.rd() if s.form in ('to', 'o', 'left') else rods(s.t, s.o, y=4) + tx(110, 111, f'{s.t * 10} + {s.o} = {s.n}', 22)
    def digits(s): return hl(62, 18, 44, 58, LB) + hl(114, 18, 44, 58, LO) + tx(84, 64, s.t, 46, BL) + tx(136, 64, s.o, 46, OR) + tx(80, 104, 'tens', 18, BL) + tx(142, 104, 'ones', 18, OR)
    def chart(s):
        t, o, n = s.t, s.o, s.n; TT_, OO_ = s_(t, 'ten'), s_(o, 'one'); rev = int(f'{o}{t}')
        put = svg(118, big(72, (t * 10, BL), ('+', Q), (o, OR), ('=', Q), (n, Q, 1), z=36))
        if s.box(): return chart(s.title, s.st0().format(t=t, o=f'{{o:{o}}}', n=n), [('Find the ten', f'{{b:{s.st[0].split(".")[0]}}} is 1 ten.', svg(118, s.p1())), ('Find the ones', f'{{o:{o} more}} is {{o:{OO_}}}.', svg(118, s.rd())), ('Write', f'{{b:10}} and {{o:{o}}} is {{y:{n}}}. Say {s.unit}.', svg(118, big(52, (10, BL), ('+', Q), (o, OR), ('=', Q), (n, Q, 1), z=34) + tx(110, 102, f'{n} {s.unit}', 24)))], 'Read the question. Does it ask for all of them, or for the ones not in the box?', f'“{TT_} and {OO_} is {n}.”')
        if s.form in ('n', '+', 'st', 'r'):
            ex = s.st0().format(t=f'{{b:{t}}}', o=f'{{o:{o}}}', n=n) if s.st else f'{{b:{TT_}}} and {{o:{OO_}}}' if s.form == 'n' else f'{{b:{t * 10}}} + {{o:{o}}}'
            fin = ('Write the number', f'{{b:{t * 10}}} and {{o:{o}}} is {{y:{n}}}.' + (f' Say {s.unit}.' if s.unit else ''), put if not s.unit else svg(118, big(52, (t * 10, BL), ('+', Q), (o, OR), ('=', Q), (n, Q, 1), z=34) + tx(110, 102, f'{n} {s.unit}', 24)))
            return chart(s.title, ex, [('Count the tens', f'{{b:{TT_}}} is {{b:{t * 10}}}.', svg(118, s.p1())), ('Add the ones', f'Then {{o:{OO_}}}: {t * 10} and {{o:{o}}} more.', svg(118, s.rd())), fin], f'The tens come first. It is not {rev}.' if rev != n else f'{TT_} is {t * 10}, not {t}.', f'“{TT_} and {OO_} is {n}.”')
        if s.form == 'to': return chart(s.title, f'{n}', [('Look at each digit', f'{{b:{t}}} is in the tens. {{o:{o}}} is in the ones.', svg(118, s.p1())), ('Show it', f'{{b:{TT_}}} and {{o:{OO_}}}.', svg(118, s.rd())), ('Check', f'{{b:{t * 10}}} and {{o:{o}}} is {n}. {{g:✓}}', put)], f'The {t} in {n} is {TT_}. It is {t * 10}, not {t}.', f'“{n} is {TT_} and {OO_}.”')
        O_ = s.form == 'o'; return chart(s.title, f'{n} is {{b:{TT_}}} and {{y:?}} ones' if O_ else f'{n} = {{b:{t * 10}}} + {{y:?}}' if s.form == '=' else f'{n} = {{y:?}} + {{o:{o}}}', [('Look at each digit', f'{{b:{t}}} is in the tens. {{o:{o}}} is in the ones.', svg(118, s.digits())), ('Say each part', f'{{b:{TT_}}} is {{b:{t * 10}}}. {{o:{OO_}}} is {{o:{o}}}.', svg(118, bd(n, t * 10, o))), ('Write it', f'{n} is {{b:{TT_}}} and {{o:{OO_}}}.' if O_ else f'{n} = {{b:{t * 10}}} + {{o:{o}}}.', svg(118, words((TT_, BL), (OO_, OR, 1), z=34)) if O_ else svg(118, big(72, (n, Q), ('=', Q), (t * 10, BL, *([1] if s.form == 't' else [])), ('+', Q), (o, OR, *([1] if s.form == '=' else [])), z=36)))], f'{TT_} is {t * 10}. Do not write {t} + {o}.', f'“{n} is {t * 10} and {o}.”')
    def wrong(s): r = int(f'{s.o}{s.t}'); return (r, 'turned the digits around') if r != s.n else (s.n - 1, 'counted 1 too few')


class Tens(K):
    """form: n (3 tens = ___), t (30 = ___ tens), st (3 boxes of 10 pens), o (30 ones = ___ tens)"""
    def __init__(s, t, form='n', st=None): s.t, s.form, s.st = t, form, st; s.n = t * 10; s.q = True if st else None; s.unit = st[1] if st else ''; s.a = s.n if form in ('n', 'st') else t; s.title = st2(st) if st else 'Write the number' if form == 'n' else 'How many tens?'
    def key(s): return ('t', s.t)
    def size(s): return s.t // 5
    def text(s): return s.st[0].format(t=s.t) if s.st else {'n': f'{s_(s.t, "ten")} = ___', 't': f'{s.n} = ___ tens', 'o': f'{s.n} ones = ___ tens'}[s.form]
    def ans(s): return f'{s.a} {s.unit}'.strip()
    def stmt(s, v): return f'{s_(s.t, "ten")} is {v}'
    def cnt(s): return seqt(range(10, s.n + 1, 10))
    def how(s):
        if s.form == 'st': return [f'See the tens: {s_(s.t, "ten")}', f'Count by 10s: [[{s.cnt()}]]', f'Write the number: [[{s.n}]] {s.unit}']
        return [f'Count by 10s: [[{s.cnt()}]]', f'Count the tens: [[{s.t}]]', 'Write it: ' + (f'{s_(s.t, "ten")} = [[{s.n}]]' if s.form == 'n' else f'{s.n} = [[{s.t}]] tens')]
    def p1(s): return rods(s.t, y=16) if s.form == 'st' else s.lines()
    def tools(s): return [dict(k='bundles', tens=s.t, ones=0), dict(k='countingstick', start=10, step=10) if s.form in ('n', 'st') else dict(k='base10', a=s.n)] + ([nl(0, max(50, s.n), *((i * 10, i * 10 + 10) for i in range(s.t)), step=10)] if s.form in ('n', 'st') else [])
    def sum(s): return [f'{s.t} tens = ?', f'{s.n}', f'{s.t} tens is {s.n}.' if not s.unit else f'{s.n} {s.unit}.'] if s.form in ('n', 'st') else [f'{s.n} = ? tens', f'{s.t}', f'{s.n} is {s.t} tens.']
    def say(s): return ('I count by 10s.', f'{s.t} tens is [{s.n}].' if s.form in ('n', 'st') else f'{s.n} is [{s.t}] tens.')
    def cv(s): return ([f'Put out {s.t} rods or bundles of 10.', 'Touch each one. Count by 10s.', 'Say the number.'], [f'Draw {s.t} long lines.', 'Write 10, 20, 30 ... under them.', 'Read the last number.'])
    def figs(s): return rods(s.t, y=16) if s.form in ('n', 'st') else words((s.n, BL), z=56, y=78), s.lines()
    def lines(s):
        t = s.t; w = min(38, 212 / t); x0 = 110 - t * w / 2; return ''.join(rods(1, x=x0 + (i + .5) * w - 4.2, y=6) + tx(x0 + (i + .5) * w, 112, (i + 1) * 10, 19 if w > 28 else 14 if w > 22 else 12, Q if i == t - 1 else BL) for i in range(t))
    def chart(s):
        t, n = s.t, s.n; ex = s.st[0].format(t=f'{{b:{t}}}') if s.st else f'{{b:{t} tens}}' if s.form == 'n' else f'{{b:{n}}} = {{y:?}} tens'
        if s.form == 'st': c = [('See the tens', f'{{b:{t} tens}}. Each one is 10.', svg(118, s.p1())), ('Count by 10s', f'Touch each ten. Say {{b:{s.cnt()}}}.', svg(118, s.lines())), ('Write the number', f'{t} tens is {{y:{n}}}. Say {s.unit}.', svg(118, words((f'{t} tens', BL), (f'{n} {s.unit}', Q, 1), z=32)))]
        else: c = [('Count by 10s', f'Say 1 number for each ten: {{b:{s.cnt()}}}.', svg(118, s.p1())), ('Count the tens', f'You said {t} numbers. That is {{b:{t} tens}}.', svg(118, rods(t, y=6) + ''.join(tx(110 + (i - (t - 1) / 2) * 12.4, 112, i + 1, 15, OR) for i in range(t)))), ('Write it', f'{{b:{t} tens}} is {{y:{n}}}.' if s.form == 'n' else f'{{b:{n}}} is {{y:{t} tens}}.', svg(118, words(*((f'{t} tens', BL), (n, Q, 1)) if s.form == 'n' else ((n, BL), (f'{t} tens', Q, 1)), z=34)))]
        return chart(s.title, ex, c, f'{t} tens is not {t}. Each ten is 10 ones.' if s.form in ('n', 'st') else f'{n} is {n} ones, but only {t} tens.', f'“{t} tens is {n}.”')
    def wrong(s): return s.n - 10 if s.n > 10 else 1, 'missed 1 ten'


# ------------------------------------------------------------------ equal groups
class Gr(K):
    """form: + (2 + 2 + 2 =), g (3 groups of 2 = ___), st; how many groups (gr), how many in each group (sh)"""
    def __init__(s, g, e, form='g', st=None): s.g, s.e, s.form, s.st = g, e, form, st; s.n = g * e; s.q = True if st or form in ('gr', 'sh') else None; s.unit = (st and st[1] or 'groups') if form == 'gr' else st[1] if st else ''; s.pre = st[3] if st and len(st) > 3 else ''; s.a = g if form == 'gr' else e if form == 'sh' else s.n; s.title = {'+': 'Add the groups', 'g': 'Count the groups'}.get(form) or st2(st)
    def key(s): return ('g', s.g, s.e)
    def size(s): return s.n
    def plus(s): return ' + '.join([str(s.e)] * s.g)
    def text(s): return s.st[0].format(g=s.g, e=s.e, n=s.n) if s.st else f'{s.plus()} =' if s.form == '+' else f'{s.g} groups of {s.e} = ___'
    def ans(s): return f'{s.pre} {s.a}' if s.pre else f'{s.a} {s.unit}'.strip()
    def stmt(s, v): return {'gr': f'{s.n} makes {s_(v, "group") if str(v).isdigit() else str(v) + " groups"} of {s.e}', 'sh': f'{s.n} shared into {s.g} groups is {v} each'}.get(s.form, f'{s.g} groups of {s.e} is {v}')
    def cnt(s): return seqt(range(s.e, s.n + 1, s.e))
    def how(s):
        u = f' {s.unit}' if s.unit else ''
        if s.form == 'gr' and s.tok: return [f'Count by {s.e}s to {s.n}: [[{s.cnt()}]]', f'Count the notes: [[{s.g}]]', f'Check: [[{s.g}]] notes of QR {s.e} is QR {s.n}']
        if s.form == 'gr': return [f'Draw them all: {s.n} dots', f'Circle groups of {s.e}: [[{s.cnt()}]]', f'Count the groups: [[{s.g}]]']
        if s.form == 'sh': return [f'Draw the groups: {s.g} circles', f'Share 1 each time: use all {s.n} dots', f'Count 1 group: [[{s.e}]] in each group']
        return [f'See the {s.tok or "group"}s: ' + (f'{s.g} notes of QR {s.e}' if s.tok == 'note' else f'{s.g} counters, each worth {s.e}' if s.tok else f'{"draw " if s.e < 7 else ""}{s.g} groups of {s.e}'), f'Count by {s.e}s: [[{s.cnt()}]]', 'Write the total: ' + (f'QR [[{s.n}]]' if s.pre else f'[[{s.n}]]{u}')]
    tok = property(lambda s: '' if not s.st else 'counter' if 'worth' in s.st[0] else 'note' if 'note' in s.st[0] else '')      # 1 thing that is worth 2, 5 or 10
    def toks(s, y=22, cnt=None):
        """the notes or counters, each with its worth; cnt = 'sum' (the running total) or 'n' (1, 2, 3) under each one"""
        w = min(50, 214 / s.g); X = lambda i: 110 + (i - (s.g - 1) / 2) * w
        return ''.join((f'<rect x="{X(i) - w / 2 + 2:.1f}" y="{y + 8}" width="{w - 4:.1f}" height="34" rx="3" fill="#D6ECD0" stroke="#222" stroke-width="1.8"/>' + tx(X(i), y + 30, f'QR {s.e}', 14 if w > 44 else 11) if s.tok == 'note' else dot(X(i), y + 25, s.e, B5, 19 if w > 40 else 16)) + (tx(X(i), y + 72, (i + 1) * (s.e if cnt == 'sum' else 1), 21 if w > 40 else 18, OR if i < s.g - 1 else Q) if cnt else '') for i in range(s.g))
    def p1(s): return s.toks(12, 'sum') if s.tok and s.form == 'gr' else s.toks(28) if s.tok else s.loose() if s.form == 'gr' else groups(s.g, 0, y=22, sizes=[0] * s.g) if s.form == 'sh' else groups(s.g, s.e, y=22)
    def tools(s):
        if s.form in ('gr', 'sh'): return [dict(k='counters', n=s.n, **(dict(rows=s.e) if s.form == 'gr' else {})), dict(k='equalgroups', groups=s.g, each=s.e, total=s.n)]
        H = [(i * s.e, i * s.e + s.e) for i in range(s.g)]; m = max(10, -(-s.n // 10) * 10) if s.e > 2 else max(10, s.n); st = s.e if s.e > 1 else 1
        return [dict(k='equalgroups', groups=s.g, each=s.e), dict(k='numberline', **{'from': 0}, to=s.n if s.n % st == 0 and s.n > 9 else (-(-10 // st)) * st, step=st, jumps=[[a, b, f'+{s.e}'] for a, b in H])]
    def sum(s): return {'gr': [f'{s.n} in groups of {s.e} = ?', f'{s.g}', f'{s.g} {s.unit}.'], 'sh': [f'{s.n} shared by {s.g} = ?', f'{s.e}', f'{s.ans()}.']}.get(s.form) or [f'{s.plus()} = ?', f'{s.n}', f'{s.ans()}.']
    def say(s):
        if s.form == 'gr': return (f'I make groups of {s.e}. / I count the groups.', f'There are [{s.g}] groups.')
        if s.form == 'sh': return (f'I share into {s.g} equal groups.', f'Each group has [{s.e}].')
        return (f'There are {s.g} equal groups. / I count by {s.e}s.', f'{s.g} groups of {s.e} is [{s.n}].')
    def cv(s):
        if s.form == 'gr': return ([f'Put out {s.n} counters.', f'Make groups of {s.e}.', 'Count the groups.'], [f'Draw {s.n} dots.', f'Circle groups of {s.e}.', 'Count the circles.'])
        if s.form == 'sh': return ([f'Put out {s.n} counters and {s.g} plates.', 'Give 1 to each plate. Do it again.', 'Count 1 plate.'], [f'Draw {s.g} circles.', f'Share {s.n} dots, 1 each time.', 'Count 1 circle.'])
        return ([f'Make {s.g} groups of {s.e} counters.', f'Count by {s.e}s.'], [f'Draw {s.g} circles with {s.e} in each.', f'Count by {s.e}s.'])
    def loose(s):
        n = s.n; c = min(10, n) if n < 21 else 10; k = 212 / 10; return ''.join(dot(110 - min(c, n - (i // c) * c) * k / 2 + k * (i % c + .5), (60 if n <= c else 40) + (i // c) * 24 - (0 if n < 21 else 26), '', B5, 8.5) for i in range(n))
    def figs(s): return (s.loose() if s.form in ('gr', 'sh') else groups(s.g, s.e, y=22)), groups(s.g, s.e, cnt=True) if s.form != 'sh' else groups(s.g, s.e, y=6) + tx(110, 108, f'{s.e} in each group', 21)
    def chart(s):
        g, e, n = s.g, s.e, s.n; ex = s.st[0].format(g=f'{{b:{g}}}', e=f'{{o:{e}}}', n=f'{n}') if s.st else s.text().replace('___', '{y:?}').rstrip('= ')
        if s.form == 'gr' and s.tok: return chart(s.title, ex, [(f'Count by {e}s', f'Stop at QR {n}: {{o:{s.cnt()}}}.', svg(118, s.p1())), ('Count the notes', f'You said {g} numbers. That is {{y:{g} notes}}.', svg(118, s.toks(12, 'n'))), ('Check', f'{{y:{g}}} notes of {{o:QR {e}}} is QR {n}. {{g:✓}}', svg(118, tx(110, 48, s.plus(), min(28, 200 / (len(s.plus()) * .5)), OR) + tx(110, 100, f'QR {n}', 30)))], f'Count the notes. The answer is not {n}.', f'“{g} notes of QR {e} make QR {n}.”')
        if s.form == 'gr': return chart(s.title, ex, [('Draw them all', f'Draw {{b:{n}}} dots.', svg(118, s.p1())), (f'Circle groups of {e}', f'Put {{o:{e}}} in each group.', svg(118, groups(g, e, y=22))), ('Count the groups', f'There are {{y:{g} groups}}.', svg(118, groups(g, e, h=62) + ''.join(tx(110 + (i - (g - 1) / 2) * min(66, 214 / g), 98, i + 1, 23, OR) for i in range(g))))], f'Count the groups, not the dots in a group.', f'“{n} is {g} groups of {e}.”')
        if s.form == 'sh': return chart(s.title, ex, [('Draw the groups', f'Draw {{b:{g}}} circles.', svg(118, s.p1())), ('Share 1 each time', f'Give {{o:1}} to each group. Do it again until all {n} are used.', svg(118, groups(g, 1, y=8) + arr(110, 82, 110, 108))), ('Count 1 group', f'Each group has {{y:{e}}}.', svg(118, groups(g, e, y=6, lit=0) + tx(110, 108, f'{e} in each group', 21)))], 'The groups must be equal. Count each group to check.', f'“{n} shared into {g} groups is {e} in each group.”')
        return chart(s.title, ex, [(f'See the {s.tok or "group"}s', f'{{b:{g} notes}}. Each note is {{o:QR {e}}}.' if s.tok == 'note' else f'{{b:{g} counters}}. Each is worth {{o:{e}}}.' if s.tok else f'Draw {{b:{g} groups}}. Put {{o:{e}}} in each group.' if e < 7 else f'{{b:{g} groups}}. Each group has {{o:{e}}}.', svg(118, s.p1())), (f'Count by {e}s', f'Count 1 time for each {s.tok or "group"}: {{o:{s.cnt()}}}.', svg(118, s.toks(12, 'sum') if s.tok else groups(g, e, cnt=True))), ('Write the total', f'{g} groups of {e} is {{y:{n}}}.' + (f' Say {s.unit}.' if s.unit else ''), svg(118, tx(110, 48, s.plus(), min(28, 200 / (len(s.plus()) * .5)), OR) + (hl(110 - len(s.ans()) * 9 - 6, 70, len(s.ans()) * 18 + 12, 38) + tx(110, 100, s.ans(), 30))))], f'Do not add {g} and {e}. There are {g} groups of {e}.', f'“{g} groups of {e} is {n}.”')
    def wrong(s): return {'gr': (s.g - 1, 'missed 1 group'), 'sh': (s.e - 1, 'did not share them all')}.get(s.form) or (s.g + s.e, f'added {s.g} and {s.e}')


class Eq(K):
    """Groups: 3, 3 and 2. form: q (Are the groups equal?), n (___ groups of ___), m (How many more make them equal?)"""
    def __init__(s, L, form='q'): s.L, s.form = list(L), form; s.e = max(L); s.eq_ = len(set(L)) == 1; s.a = {'q': 'Yes' if s.eq_ else 'No', 'n': f'{len(L)} groups of {s.e}', 'm': s.e - min(L)}[form]; s.title = {'q': 'Are the groups equal?', 'n': 'Say the equal groups', 'm': 'Make the groups equal'}[form]
    def lst(s): return ', '.join(map(str, s.L[:-1])) + f' and {s.L[-1]}'
    def key(s): return ('e', *sorted(s.L))
    def size(s): return sum(s.L)
    def text(s): return {'q': f'The groups have {s.lst()}. Are the groups equal?', 'n': f'The groups have {s.lst()}. ___ equal groups of ___', 'm': f'The groups have {s.lst()}. How many more make them equal?'}[s.form]
    def full(s): return {'q': f'{s.a}. ' + (f'Each group has {s.e}.' if s.eq_ else f'One group has {min(s.L)}.' if s.L.count(min(s.L)) == 1 else f'One group has {s.e}.'), 'n': f'{len(s.L)} equal groups of {s.e}', 'm': f'{s.a} more'}[s.form]
    def how(s):
        if s.form == 'q': return [f'Count each group: {s.lst()}', f'Look for a different one: [[{"none" if s.eq_ else min(s.L) if s.L.count(min(s.L)) == 1 else s.e}]]', f'Say Yes or No: [[{s.a}]]']
        if s.form == 'n': return [f'Count the groups: [[{len(s.L)}]]', f'Count 1 group: [[{s.e}]]', f'Write it: [[{len(s.L)}]] equal groups of [[{s.e}]]']
        return [f'Count each group: {s.lst()}', f'Find the least: [[{min(s.L)}]]', f'Count on to {s.e}: [[{s.a}]] more']
    def p1(s): g = len(s.L); return groups(g, s.e, y=6) + ''.join(tx(110 + (k - (g - 1) / 2) * min(66, 214 / g), 104, k + 1, 23, BL) for k in range(g)) if s.form == 'n' else groups(0, 0, y=6, sizes=s.L) + s.lab()
    def tools(s):
        if s.form == 'q': return [cu(max(s.L), min(s.L)), tf(max(s.L), min(s.L))] if not s.eq_ else [dict(k='equalgroups', groups=len(s.L), each=s.e), dict(k='array', rows=len(s.L), cols=s.e)]
        if s.form == 'n': return [dict(k='equalgroups', groups=len(s.L), each=s.e), dict(k='array', rows=len(s.L), cols=s.e)]
        return [tf(min(s.L), s.a), nl(0, 10, (min(s.L), s.e))]
    def sum(s): m = min(s.L); one = s.L.count(m) == 1; return {'q': [f'{" + ".join(map(str, s.L))} = ?', f'{sum(s.L)}', s.full()] if s.eq_ else [f'Which is {"less" if one else "greater"}: {s.e} or {m}?', f'{m if one else s.e}', s.full()], 'n': [f'{" + ".join(map(str, s.L))} = ?', f'{sum(s.L)}', s.full() + '.'], 'm': [f'{min(s.L)} + ? = {s.e}', f'{s.a}', f'{s.a} more.']}[s.form]
    def say(s): return ('Equal means the same number / in each group.', {'q': f'The groups are [{"equal" if s.eq_ else "not equal"}].', 'n': f'[{len(s.L)}] equal groups of [{s.e}].', 'm': f'[{s.a}] more makes them equal.'}[s.form])
    def cv(s): return (['Make each group with counters.', 'Count each group.', 'Look: are they the same?'], ['Draw a circle for each group.', 'Draw the dots.', 'Count each circle.'])
    def lab(s): g = len(s.L); w = min(66, 214 / g); return ''.join(tx(110 + (i - (g - 1) / 2) * w, 104, v, 23, BL if v == s.e else RE) for i, v in enumerate(s.L))
    def figs(s): return groups(0, 0, y=22, sizes=s.L), groups(0, 0, y=6, sizes=s.L, lit=False if s.eq_ else s.L.index(min(s.L))) + s.lab()
    def chart(s):
        L, e, m = s.L, s.e, min(s.L); g = len(L); i = L.index(m); pic = svg(118, s.p1())
        if s.form == 'q': return chart(s.title, f'Groups of {s.lst()}', [('Count each group', f'Count the dots in each group: {s.lst()}.', pic), ('Look for a different one', f'{{r:{m}}} is not the same as {{b:{e}}}.', svg(118, groups(0, 0, y=6, sizes=L, lit=i) + s.lab())), ('Say Yes or No', '{r:No.} The groups are not equal.', svg(118, words(('No', RE), ('not equal', Q, 1), z=32)))], 'Count every group, not only the first one.', '“Equal groups have the same number in each group.”')
        if s.form == 'n': return chart(s.title, f'Groups of {s.lst()}', [('Count the groups', f'There are {{b:{g} groups}}.', pic), ('Count 1 group', f'Each group has {{o:{e}}}.', svg(118, groups(g, e, y=22, lit=0))), ('Write it', f'{{b:{g}}} equal groups of {{o:{e}}}.', svg(118, words((f'{g} groups', BL), (f'of {e}', OR), z=34)))], f'Say how many groups first. Then say how many in each group.', f'“{g} equal groups of {e}.”')
        return chart(s.title, f'Groups of {s.lst()}', [('Count each group', f'The groups have {s.lst()}.', pic), ('Find the least', f'{{r:{m}}} is less than {{b:{e}}}.', svg(118, groups(0, 0, y=6, sizes=L, lit=i) + s.lab())), ('Count on', f'From {{r:{m}}} to {{b:{e}}} is {{y:{s.a} more}}.', svg(118, line((m, e), hops=((m, e),), lit=(m, e), lab=f'+{s.a}')))], f'Do not write {e}. Write how many more.', f'“{m} and {s.a} more is {e}.”')


# ------------------------------------------------------------------ doubles and near doubles
class Dbl(Add):
    """form: is (Double 4 is ___), + (4 + 4 =), inv (Double ___ is 8)"""
    def __init__(s, n, form='is'): super().__init__(n, n); s.n, s.form = n, form; s.tot = 2 * n; s.a = n if form == 'inv' else 2 * n; s.title = {'is': 'Find the double', '+': 'Find the double', 'inv': 'What was doubled?'}[form]
    def key(s): return ('dbl', s.n)
    def size(s): return s.n // 4
    def text(s): return {'is': f'Double {s.n} is ___', '+': f'{s.n} + {s.n} =', 'inv': f'Double ___ is {s.tot}'}[s.form]
    def stmt(s, v): return f'double {s.n} is {v}'
    def ans(s): return str(s.a)
    def how(s): return [f'Draw the number: {s_(s.n, "dot")}', f'Draw it again: {s.n} more', f'Count them all: {s.n} + {s.n} = [[{s.tot}]]'] if s.form != 'inv' else [f'Draw them all: {s.tot} dots', 'Make 2 equal rows', f'Count 1 row: [[{s.n}]]. Double [[{s.n}]] is {s.tot}.']
    def p1(s): return dots(s.n, 0, 40) if s.form != 'inv' else dots(s.tot) if s.tot < 11 else Gr(1, s.tot, 'g').loose()
    def tools(s): return [cu(s.n, s.n), tf(s.n, s.n), pw('?', [s.n, s.n], s.tot)] if s.form != 'inv' else [cu(s.n, s.n), tf(s.n, s.n), pw(s.tot, ['?', '?'], s.n)]
    def sum(s): return [f'{s.n} + {s.n} = ?', f'{s.tot}', f'Double {s.n} is {s.tot}.'] if s.form != 'inv' else [f'{s.tot} {M} {s.n} = ?', f'{s.n}', f'Double {s.n} is {s.tot}.']
    def say(s): return ('Double means / the same number 2 times.', f'Double {s.n} is [{s.tot}].' if s.form != 'inv' else f'Double [{s.n}] is {s.tot}.')
    def cv(s): return ([f'Make a tower of {s.n}. Make the same again.', 'Count all the cubes.'], [f'Draw {s.n} dots. Draw {s.n} under them.', 'Count all the dots.'])
    def figs(s): return (pairs(s.n, s.n, False, s.n, '?', lit=False) if 0 else pairs(s.n, s.n, False, lit=False)), pairs(s.n, s.n, True, lit=False, y=20) + tx(110, 112, f'{s.n} + {s.n} = {s.tot}', 24)
    def chart(s):
        n, t = s.n, s.tot
        if s.form == 'inv': return chart(s.title, f'Double {{y:?}} is {{b:{t}}}', [('Draw them all', f'Draw {{b:{t}}} dots.', svg(118, s.p1())), ('Make 2 equal rows', 'Put the same number in each row.', svg(118, pairs(n, n, True, lit=False).replace(O5, B5).replace(OR, BL))), ('Count 1 row', f'Each row has {{y:{n}}}. Double {{y:{n}}} is {t}.', svg(118, pairs(n, n, False, n, n, lit=False).replace(O5, B5).replace(OR, BL)))], f'Do not double {t}. {t} is the total.', f'“Double {n} is {t}.”')
        return chart(s.title, f'Double {{b:{n}}}' if s.form == 'is' else f'{n} + {n}', [('Draw the number', f'Draw {{b:{n}}} dot{"s" if n > 1 else ""}.', svg(118, s.p1())), ('Draw it again', f'Draw {{o:{n}}} more. The rows are the {{y:same}}.', svg(118, pairs(n, n, True, lit=False))), ('Count them all', f'{{b:{n}}} + {{o:{n}}} = {{y:{t}}}.', svg(118, eqn(72, n, '+', n, t)))], f'Double {n} is {n} and {n}. It is not {n} and 2.' if n != 2 else 'Double means the same number again, not 1 more.', f'“Double {n} is {t}.”')
    def wrong(s): return s.n + 1 if s.n in (1, 2) and s.n + 1 != 2 * s.n else (3 if s.n == 1 else s.n + 2), ('added 1, not 2' if s.n == 2 else 'added 2, not 1' if s.n == 1 else f'added 2, not {s.n}')


class Near(Add):
    """4 + 5 = ; known: 4 + 4 = 8. So 4 + 5 = ___"""
    def __init__(s, n, known=False, turn=False): x, y = (n + 1, n) if turn else (n, n + 1); super().__init__(x, y); s.n, s.known, s.D = n, known, 2 * n; s.title = 'Use the double' if known else 'Add a near double'
    def text(s): return f'{s.n} + {s.n} = {s.D}. So {s.x} + {s.y} = ___' if s.known else f'{s.x} + {s.y} ='
    def size(s): return s.n
    def how(s): return [f'Find the double: {s.n} + {s.n}', f'Say the double: {s.n} + {s.n} = [[{s.D}]]', f'Add 1 more: {s.x} + {s.y} = [[{s.a}]]']
    def tools(s): return [cu(s.x, s.y), tf(s.x, s.y), pw('?', [s.x, s.y], s.a)]
    def say(s): return (f'Double {s.n} is {s.D}. / I add 1 more.', f'{s.x} + {s.y} = [{s.a}].')
    def cv(s): return ([f'Make 2 towers of {s.n}.', f'Double {s.n} is {s.D}.', 'Put on 1 more.'], [f'Draw 2 rows of {s.n}.', 'Draw 1 more.', 'Count them all.'])
    def figs(s): return pairs(s.n, s.n, True, lit=False), pairs(s.x, s.y, True, y=20) + tx(110, 112, f'{s.D} + 1 = {s.a}', 24)
    def chart(s):
        n, D, a = s.n, s.D, s.a
        return chart(s.title, f'{{b:{s.x}}} + {{o:{s.y}}}' if not s.known else f'{n} + {n} = {D}. So {{b:{s.x}}} + {{o:{s.y}}} = {{y:?}}', [('Find the double', f'{s.x} and {s.y} are next to each other. Use {n} + {n}.', svg(118, pairs(n, n, True, lit=False))), ('Say the double', f'Double {n} is {{b:{D}}}.', svg(118, big(72, (n, BL), ('+', Q), (n, OR), ('=', Q), (D, BL), z=38))), ('Add 1 more', f'{{b:{D}}} and {{y:1 more}} is {{y:{a}}}.', svg(118, pairs(s.x, s.y, True, y=20) + tx(110, 112, f'{D} + 1 = {a}', 24)))], f'Do not stop at {D}. Add 1 more.', f'“Double {n} is {D}. 1 more is {a}.”')
    def wrong(s): return s.D, 'forgot the 1 more'


# ------------------------------------------------------------------ words, places in a line, near which ten
class Word(K):
    """form: n (Write the number: seven), w (Write the word: 7), g (Which is greater: six or four?)"""
    def __init__(s, n, form='n', m=None): s.n, s.form, s.m = n, form, m; s.a = {'n': n, 'w': W[n]}.get(form, max(n, m or 0)); s.title = {'n': 'Read the word', 'w': 'Write the word', 'g': 'Compare number words'}[form]
    def key(s): return ('w', s.n) if s.form != 'g' else ('c', *sorted((s.n, s.m)))
    def size(s): return len(W[s.n]) if s.form != 'g' else s.n + s.m
    def text(s): return {'n': f'Write the number: {W[s.n]}', 'w': f'Write the word: {s.n}', 'g': f'Which is greater: {W[s.n]} or {W[s.m or 0]}? Write the number.'}[s.form]
    def how(s):
        if s.form == 'g': return [f'Read the words: [[{s.n}]] and [[{s.m}]]', f'Compare: [[{s.a}]] has extra dots', f'Write the number: [[{s.a}]]']
        return [f'Read the word: {W[s.n]}', f'Show it: draw [[{s.n}]] {"dot" if s.n == 1 else "dots"}', f'Write the number: [[{s.n}]]'] if s.form == 'n' else [f'Say the number: {s.n}', f'Say each letter: [[{seqt(W[s.n])}]]', f'Write the word: [[{W[s.n]}]]']
    def p1(s):
        if s.form == 'g': return tx(62, 48, W[s.n], 26, BL) + tx(160, 48, W[s.m], 26, OR) + arr(62, 56, 62, 76) + arr(160, 56, 160, 76) + tx(62, 108, s.n, 32, BL) + tx(160, 108, s.m, 32, OR)
        return words((W[s.n], BL), z=44, y=74) if s.form == 'n' else dots(s.n, 0, 28) + tx(110, 104, s.n, 46, BL)
    def tools(s): return [dict(k='compare', a=s.n, b=s.m), cu(s.n, s.m), nl(0, 10)] if s.form == 'g' else [ct(s.n), dict(k='fingers', n=s.n), dict(k='dotcards', n=s.n)]
    def sum(s): return [f'Which is greater: {s.n} or {s.m}?', f'{s.a}', f'{W[s.a].capitalize()} is greater: {s.a}.'] if s.form == 'g' else [s.text(), f'{s.a}', f'{s.n} is {W[s.n]}.']
    def say(s): return ('I read the words first.', f'[{s.a}] is greater.') if s.form == 'g' else ('I read the word. / I say the number.' if s.form == 'n' else 'I say the number. / I write the letters.', f'{W[s.n].capitalize()} is [{s.n}].' if s.form == 'n' else f'{s.n} is [{W[s.n]}].')
    def cv(s): return (['Say the word.', 'Show it with counters.', 'Find the number card.'], ['Say the word.', 'Draw the dots.', 'Write it.'])
    def dd(s, y=40): return dots(s.n, 0, y) if s.n else tx(110, y + 8, 'no dots', 22)
    def figs(s):
        if s.form == 'g': return cards([W[s.n], W[s.m]], w=92), pairs(s.n, s.m, True, s.n, s.m)
        return words(((W[s.n] if s.form == 'n' else s.n), BL), z=44, y=74), s.dd(34) + tx(110, 98, f'{s.n}  {W[s.n]}', 32)
    def chart(s):
        n = s.n; w = W[n]
        if s.form == 'g': return chart(s.title, f'{{b:{w}}} or {{o:{W[s.m]}}}', [('Read the words', f'{{b:{w.capitalize()}}} is {{b:{n}}}. {{o:{W[s.m].capitalize()}}} is {{o:{s.m}}}.', svg(118, s.p1())), ('Compare', f'Match 1 to 1. {max(n, s.m)} has {{y:extra}} dots.', svg(118, pairs(n, s.m, True, n, s.m))), ('Write the number', f'{{y:{s.a}}} is greater.', svg(118, big(76, (s.a, Q, 1), z=54)))], 'A long word is not always a greater number.', f'“{W[s.a].capitalize()} is greater.”')
        L = [('Read the word', f'Say {{b:{w}}}.', svg(118, s.p1())), ('Show it', f'Draw {{b:{n}}} dots. Count them.', svg(118, dots(n, 0, 46, lambda i: str(i + 1)))), ('Write the number', f'{w.capitalize()} is {{y:{n}}}.', svg(118, big(76, (n, Q, 1), z=54)))] if s.form == 'n' else [('Say the number', f'Say {{b:{n}}}.', svg(118, s.p1())), ('Say each letter', 'Write {o:1 letter} in each box.', svg(118, track(list(w), y=42, col={i: OR for i in range(len(w))}))), ('Write the word', f'{n} is {{y:{w}}}. {{g:✓}}', svg(118, words((w, Q, 1), z=42, y=74)))]
        return chart(s.title, f'{{b:{w}}}' if s.form == 'n' else f'{{b:{n}}}', L, 'Read the whole word. Six and seven both start with s.' if s.form == 'n' else 'Check each letter. One, two and eight do not sound like they look.', f'“The word {w} is the number {n}.”')


class Place(K):
    """form: who (K, B, T, M. K is 1st. Which letter is 3rd?), pos (What place is T?), line (3 children are in front of Omar)"""
    def __init__(s, k, form='who', L='', name='', unit='children'): s.k, s.form, s.L, s.name, s.u = k, form, L, name, unit; s.a = L[k - 1] if form == 'who' else nth(k); s.q = form == 'line' or None; s.title = {'who': 'Find who is in a place', 'pos': 'Say the place', 'line': 'Places in a line'}[form].replace('who', 'what')
    def key(s): return ('p', s.form, s.k, s.L)
    def size(s): return s.k
    def text(s): return {'who': f'{", ".join(s.L)}. {s.L[:1]} is 1st. Which letter is {nth(s.k)}?', 'pos': f'{", ".join(s.L)}. {s.L[:1]} is 1st. What place is {s.L[s.k - 1:s.k]}?', 'line': f'{s_(s.k - 1, "child") if s.k == 2 else str(s.k - 1) + " children"} {"is" if s.k == 2 else "are"} in front of {s.name}. What place is {s.name}?'}[s.form]
    def to(s): return ', '.join(nth(i + 1) for i in range(s.k))
    def how(s):
        return [f'Find the front: {s.L[0] + " is" if s.L else "say"} 1st', f'Count the places: [[{s.to()}]]', 'Write the answer: ' + (f'the {nth(s.k)} letter is [[{s.a}]]' if s.form == 'who' else f'{s.L[s.k - 1] if s.L else s.name} is [[{s.a}]]')]
    def tools(s): return [tr(1, 10, s.k - 1, s.k), nl(0, 10, (s.k - 1, s.k))]
    def sum(s): return [f'{s.k - 1} + 1 = ?', f'{s.k}', {'who': f'The {nth(s.k)} letter is {s.a}.', 'pos': f'{s.L[s.k - 1:s.k]} is {s.a}.', 'line': f'{s.name} is {s.a}.'}[s.form]]
    def say(s): return ('I start at the front. / The front is 1st.', {'who': f'The {nth(s.k)} letter is [{s.a}].', 'pos': f'{s.L[s.k - 1:s.k]} is [{s.a}].', 'line': f'{s.name} is [{s.a}].'}[s.form])
    def cv(s): return (['Put cubes in a line.', 'Touch the front one. Say 1st.', 'Go on: 2nd, 3rd ...'], ['Draw a line of dots.', 'Write 1st under the first one.', 'Write the next places.'])
    def row(s, up, lit=False):
        n = max(len(s.L), s.k); w = min(44, 212 / n); x0 = 110 - n * w / 2; L = s.L or [''] * n
        return tx(x0 + w / 2, 24, 'front', 14) + arr(x0 + w / 2, 28, x0 + w / 2, 40, BL) + ''.join(f'<rect x="{x0 + i * w:.1f}" y="44" width="{w - 3:.1f}" height="36" rx="5" fill="{YE if lit and i == s.k - 1 else LB}" stroke="#222" stroke-width="1.6"/>' + (tx(x0 + (i + .5) * w - 1.5, 70, L[i], 23) if L[i] else tx(x0 + (i + .5) * w - 1.5, 68, s.name[0], 18) if i == s.k - 1 else dot(x0 + (i + .5) * w - 1.5, 62, '', B5, 9)) + (tx(x0 + (i + .5) * w - 1.5, 102, nth(i + 1), 17 if w > 38 else 14, OR if i < s.k - 1 else Q) if i < up else '') for i in range(n))
    def figs(s): return s.row(1), s.row(s.k, True)
    def chart(s):
        k = s.k; e = {'who': f'{s.to().split(", ")[0]}', 'pos': '', 'line': ''}; end = {'who': f'The {nth(k)} letter is {{y:{s.a}}}.', 'pos': f'{s.L[k - 1:k]} is {{y:{s.a}}}.', 'line': f'{s.name} is {{y:{s.a}}}.'}[s.form]
        return chart(s.title, s.text().replace(nth(k), f'{{y:{nth(k)}}}') if s.form == 'who' else s.text(), [('Find the front', 'The front is {b:1st}.', svg(118, s.row(1))), ('Count the places', f'Point and say {{o:{s.to()}}}.', svg(118, s.row(k))), ('Write the answer', end, svg(118, s.row(k, True)))], f'{nth(k)} is 1 place. It does not mean {k} things.' if s.form != 'line' else f'{k - 1} in front does not mean {nth(k - 1)}. {s.name} is next.', {'who': f'“The {nth(k)} letter is {s.a}.”', 'pos': f'“{s.L[k - 1:k]} is {s.a}.”', 'line': f'“{s.name} is {s.a}.”'}[s.form])


class Close(K):
    """Is 17 closer to 10 or to 20?   side: Is 43 before or after 45?"""
    def __init__(s, n, side=False): s.n, s.side = n, side; s.lo = n // 10 * 10; s.hi = s.lo + 10; s.h = s.lo + 5; s.a = ('before' if n < s.h else 'after') if side else (s.lo if n < s.h else s.hi); s.title = 'Before or after halfway?' if side else 'Which ten is closer?'
    def ok(s): return s.n % 10 not in (0, 5)
    def key(s): return ('cl', s.n)
    def size(s): return -abs(s.n - s.h)
    def text(s): return f'Is {s.n} before or after {s.h}?' if s.side else f'Is {s.n} closer to {s.lo} or to {s.hi}?'
    def stmt(s, v): return f'{s.n} is closer to {v}'
    def how(s):
        if s.side: return [f'Find halfway: {s.h}', f'Find the number: {s.n}', f'Before or after? {s.n} is [[{s.a}]] {s.h}']
        return [f'Find the number: {s.n} is between {s.lo} and {s.hi}', f'Count the jumps: [[{s.n - s.lo}]] to {s.lo}, [[{s.hi - s.n}]] to {s.hi}', f'Find the closer ten: [[{s.a}]]']
    def p1(s): return s.ln(lit=(s.h,)) if s.side else s.ln() + arr(14 + 19.2 * (s.n - s.lo), 40, 14 + 19.2 * (s.n - s.lo), 64, BL)
    def tools(s):
        z = dict(k='numberline', **{'from': s.lo}, to=s.hi, step=1, marks=[s.n]); return [z, tr(max(1, s.lo), s.hi, s.n)] + ([] if s.side or not s.lo else [dict(k='rounding', n=s.n, to=10)])
    def sum(s):
        if s.side: a, b = max(s.n, s.h), min(s.n, s.h); return [f'{a} {M} {b} = ?', f'{a - b}', f'{s.n} is {s.a} {s.h}.']
        a, b = (s.n, s.lo) if s.a == s.lo else (s.hi, s.n); return [f'{a} {M} {b} = ?', f'{a - b}', f'{s.n} is closer to {s.a}.']
    def say(s): return (f'{s.h} is halfway.', f'{s.n} is [{s.a}] {s.h}.' if s.side else f'{s.n} is closer to [{s.a}].')
    def cv(s): return ([f'Put a string from {s.lo} to {s.hi}. Mark {s.h}.', f'Put a peg at {s.n}.', 'Look: which end is closer?' if not s.side else f'Look: is it before or after {s.h}?'], [f'Draw a number line from {s.lo} to {s.hi}.', f'Mark {s.h} in the middle.', f'Mark {s.n}.'])
    def ln(s, hops=(), lit=()): return line((s.n, s.h), hops=hops, lit=lit, rng=(s.lo, s.hi))
    def figs(s): return s.ln(lit=(s.h,)), s.ln(lit=(s.n,), hops=((s.n, s.a),)) if not s.side else s.ln(lit=(s.n, s.h)) + tx(62, 40, 'before', 17, BL) + tx(160, 40, 'after', 17, OR)
    def chart(s):
        n, lo, hi, h = s.n, s.lo, s.hi, s.h; a, b = n - lo, hi - n
        if s.side: return chart(s.title, f'Is {{b:{n}}} before or after {{y:{h}}}?', [('Find halfway', f'{{y:{h}}} is halfway from {lo} to {hi}.', svg(118, s.ln(lit=(h,)))), ('Find the number', f'Find {{b:{n}}}.', svg(118, s.ln() + arr(14 + 19.2 * (n - lo), 40, 14 + 19.2 * (n - lo), 64, BL))), ('Before or after?', f'{{b:{n}}} is {{y:{s.a}}} {h}.', svg(118, s.ln(lit=(n, h)) + tx(62, 40, 'before', 17, BL) + tx(160, 40, 'after', 17, OR)))], f'Before means less. After means greater.', f'“{n} is {s.a} {h}.”')
        far = hi if s.a == lo else lo
        return chart(s.title, f'Is {{b:{n}}} closer to {lo} or to {hi}?', [('Find the number', f'{{b:{n}}} is between {lo} and {hi}.', svg(118, s.ln() + arr(14 + 19.2 * (n - lo), 40, 14 + 19.2 * (n - lo), 64, BL))), ('Count the jumps', f'{{r:{s_(a, "jump")}}} to {lo}. {{o:{s_(b, "jump")}}} to {hi}.', svg(118, line((n, h), hops=((n, lo),), rng=(lo, hi)) + line((n, h), hops=((n, hi),), rng=(lo, hi), only=()) + tx(14 + 9.6 * a, 34, a, 21, RE) + tx(206 - 9.6 * b, 34, b, 21, OR))), ('Find the closer ten', f'{min(a, b)} is less than {max(a, b)}. {{y:{s.a}}} is closer.', svg(118, s.ln(lit=(s.a,), hops=((n, s.a),))))], f'{h} is halfway. {n} is {"before" if n < h else "after"} {h}, so it is closer to {s.a}.', f'“{n} is closer to {s.a}.”')
    def wrong(s): return s.hi if s.a == s.lo else s.lo, 'did not count the jumps'


class Next(K):
    """Bonds to 5 in order: 5 + 0, 4 + 1, 3 + 2. What is the next bond?"""
    title = 'Find the next bond'
    def __init__(s, c, i, up=False): s.c, s.i, s.up = c, i, up; s.B = [(c - k, k) for k in range(c + 1)]; s.B = s.B[::-1] if up else s.B; s.S = s.B[i - 2:i]; s.x, s.y = s.B[i]; s.a = f'{s.x} + {s.y}'; s.b = lambda t: f'{t[0]} + {t[1]}'
    def key(s): return ('nx', s.c, s.i, s.up)
    def size(s): return s.c
    def text(s): return f'Bonds to {s.c} in order: {s.b(s.S[0])}, {s.b(s.S[1])}. What is next?'
    def how(s): return [f'Look at the first number: {s.S[1][0]}, then [[{s.x}]]', f'Look at the second number: {s.S[1][1]}, then [[{s.y}]]', f'Write the next bond: [[{s.x}]] + [[{s.y}]] = {s.c}']
    def tools(s): return [tf(s.x, s.y) if s.x and s.y else ct(s.c), pw(s.c, [s.x, '?'], s.y)]
    def sum(s): return [f'{s.x} + ? = {s.c}', f'{s.y}', f'The next bond is {s.a}.']
    def say(s): return ('One part goes up 1. / The other part goes down 1.', f'The next bond is [{s.a}].')
    def cv(s): return ([f'Put out {s.c} counters: {s.S[1][0]} blue and {s.S[1][1]} orange.', 'Change 1 counter.', 'Say the new bond.'], [f'Draw {s.c} dots in a row.', 'Color them for each bond.', 'Change 1 dot each time.'])
    def rows(s, L, lit=False): return ''.join(dots(a, b, 22 + 38 * i, W_=min(130, 26 * s.c)).replace('cx="', 'cx="').join(['<g transform="translate(-38 0)">', '</g>']) + (hl(152, 7 + 38 * i, 64, 30) if lit and i == len(L) - 1 else '') + tx(184, 30 + 38 * i, f'{a} + {b}', 21) for i, (a, b) in enumerate(L))
    def figs(s): return s.rows(s.S), s.rows(s.S + [(s.x, s.y)], True)
    def chart(s):
        a, b = s.S; d = 'up' if s.up else 'down'; e = 'down' if s.up else 'up'
        return chart(s.title, f'Bonds to {s.c}: {s.b(a)}, {s.b(b)}, {{y:?}}', [('Look at the first number', f'{a[0]}, {b[0]}: it goes {{b:{d} by 1}}.', svg(118, s.rows([a, b]))), ('Look at the second number', f'{a[1]}, {b[1]}: it goes {{o:{e} by 1}}.', svg(118, tx(64, 44, a[0], 38, BL) + tx(110, 44, '+', 30) + tx(156, 44, a[1], 38, OR) + arr(64, 52, 64, 74) + arr(156, 52, 156, 74) + tx(64, 106, b[0], 36, BL) + tx(110, 104, '+', 30) + tx(156, 106, b[1], 36, OR))), ('Write the next bond', f'{{y:{s.a}}} makes {s.c}. {{g:✓}}', svg(118, s.rows([a, b, (s.x, s.y)], True)))], f'The parts must always make {s.c}.', f'“{s.b(a)}, {s.b(b)}, {s.a}.”')


def lessons(): return {}
