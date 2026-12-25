"""Mastery Practice, Grade 2: what all my kinds of problems share. A problem is a Q (its words, steps, answer, bare sum, tools,
pictures and, for the anchor chart, its 3 cards); lesson() makes the 3 types of a lesson from makers of Qs."""
import random, re
from draw import *
from content import P, M
from column import WHO, index
from decimals import chartR, vs
from decops import lines, rect, top, two_bar

n_ = lambda v: f'{v:,}'
def vs_(v): return re.sub(r'(s|sh|ch|x|o)$', r'\1e', re.sub(r'([^aeiou])y$', r'\1ie', v)) + 's'          # carry, carries; go, goes
def ask(t):
    """a last question that would read badly as "Goal: find ..." is told as a plain sentence: "Find what time it ends." """
    if not t: return t
    for a, b in ((r'How long are they in all\?', 'Find how long they are in all.'), (r'What is the (total mass|mass of the box|number)\?', r'Find the \1.'), (r'How long is the blue rope\?', 'Find how long the blue rope is.'), (r'How long is 1 piece\?', 'How long is each piece?'),
                 (r'How much longer is [^?]+\?', 'Find the difference in length.'), (r'How much taller is [^?]+\?', 'Find the difference in height.'), (r'How much heavier is [^?]+\?', 'Find the difference in mass.'), (r'How much more does the big bottle hold\?', 'Find the difference.'), (r'How wide is it\?', 'Find how wide it is.'), (r'How much liquid is that in all\?', 'How much liquid in all?'), (r'How many ways can a player pick\?', 'How many ways are there to pick?'),
                 (r'How many more points does Team A score\?', 'Find the difference in points.'), (r'How far does car B go\?', 'Find how far car B goes.'), (r'How much does 1 pen cost\?', 'How much does each pen cost?'), (r'What fraction does each (child|friend) get\?', r'Find the fraction each \1 gets.'),
                 (r'What fraction is each part\?', 'Find the fraction for each part.'), (r'What fraction of a (km|meter|liter) is each part\?', r'Find each part as a fraction of a \1.'), (r'What fraction of the ([a-z]+) is (1 [a-z]+)\?', r'Find \2 as a fraction of the \1.'),
                 (r'What time are they ready\?', 'Find what time they are ready.'), (r'Where do you stop\?', 'Find where you stop.'), (r'How many marks do you draw between 0 and 1\?', 'How many marks are there between 0 and 1?')): t = re.sub(a, b, t)
    return re.sub(r'What time does (it|the [a-z]+|[A-Z][a-z]+) ([a-z]+)( [^?}]*)?\?', lambda m: f'Find what time {m[1]} {vs_(m[2])}{m[3] or ""}.', t)
class Q:
    """t words, st steps, a answer, fin 'the sentence that ends with the answer', sm (bare sum, its answer), T tools, sy why, mk/se
    (Make it, See it), F (before, after); for a chart: title, ex, C cards, bad, say; w = (a usual wrong answer, why), fix"""
    q = False; lv = 0; w = None; pic = ''; bold = None; drawn = ''          # drawn = what the student draws in step 1: it is in Work here when step 1 is ticked
   
    t, two, ex = (property(lambda s, k=k, d=d: ask(s.__dict__.get(k, d)), lambda s, v, k=k: s.__dict__.__setitem__(k, v)) for k, d in (('t', ''), ('two', None), ('ex', '')))
    def __init__(s, **d):
        s.__dict__.update(d)
        if 'key' not in d: s.key = (type(s).__name__, tuple(sorted(re.findall(r'[\d,:]+', s.sm[0]))), s.t[:3])
        s.a = str(s.a); s.lv = s.lv or float(s.sm[1].replace(',', '')) if re.fullmatch(r'[\d,.]+', s.sm[1]) else 0
        assert s.fin.endswith(s.a), (s.fin, s.a)
    @property
    def K(s): return s.key[1:] if s.key[0] == 'R' else s.key          # the kind and its numbers
    def eqn(s, v): return s.fin[:len(s.fin) - len(s.a)] + v


def dot_(t): return t if t.endswith('.') else t + '.'          # "9:45 a.m." has its full stop
def finish(s, p, fin): p['sum'] = [s.sm[0] + ' = ?', s.sm[1], fin]; p['fig'] = [svg(130, s.F[0]), svg(130, s.F[1])]; return p
def bars1(s):
    """a bar model of 1 group shows nothing; in a comparison the bar model reads the sum, not the amounts of the question"""
    T = [t for t in s.T if not (t['k'] == 'barmodel' and t.get('groups') == 1)]; T = T if len(T) > 1 else s.T
    return [dict(t, fits=f'{s.sm[0]} = ?') if t['k'] == 'barmodel' and (s.t.startswith('Write <') or 'Use a.m. or p.m.' in s.t) else t for t in T]
def prob(s, done=0, pic=False):
    s.T = bars1(s); return finish(s, P(s.two if done and s.two else s.t, s.st, s.a, s.T, (s.sy, dot_(s.eqn(f'[{s.a}]'))), (s.mk, s.se), q=s.q, done=done, pic=svg(130, s.drawn or s.C[0][2]) if done and (s.drawn or getattr(s, 'C', None)) else svg(100, s.pic) if pic and s.pic else ''), dot_(s.fin))
def right(s, who, ok, done=0):
    w, why = s.w; assert w != s.a, s.fin; y = 'My answer is the same.' if ok else f'{who} {why}.'
    p = P(f'{who} says {dot_(s.eqn(s.a if ok else w))} Is {who} right?', [f'Solve it yourself: {getattr(s, "sol", None) or s.eqn("[[" + s.a + "]]")}', 'Compare: [[' + ('match' if ok else 'do not match') + ']]', f'Say why: [[w|{y}]]'], f'Yes. {dot_(s.fin)}' if ok else f'No. {dot_(s.fin)} {y}',
          s.T, ('I solve it myself. / Then I compare.', f'{dot_(s.eqn("[" + s.a + "]"))} / {who} is [{"right" if ok else "not right"}].'), (s.mk, s.se), q=True, done=done)
    return finish(s, p, f'So {dot_(s.fin)} {who} is {"right" if ok else "not right"}.' if '=' in s.fin else p['ans'])
def chA(s): return chart(s.title, s.ex or s.t, [(t, w, svg(140, v)) for t, w, v in s.C], s.bad, s.say)
def chR(s): w, why = s.w; f = s.fin if len(s.fin) < 17 else f'{s.sm[0]} = {s.sm[1]}'; z = lambda t, k, W: min(k, W / len(t) / .53); return chartR(tx(122, 48, f, round(z(f, 17, 158), 1), '#0D47A1'), s.eqn(w), why, s.fix, s.F[1], tx(30, 48, 'Omar', 17) + hl(62, 24, 122, 34) + tx(123, 48, w, round(z(w, 25, 114), 1), RE) + tx(30, 112, 'Me', 17) + hl(62, 88, 122, 34) + tx(123, 112, s.a, round(z(s.a, 25, 114), 1), BL) + tx(202, 80, '✗', 30, RE))


# ------------------------------------------------------------------ pictures (220 wide)
def array(n, k, cut=None, x=14, y=8, W=130, H=116, c=(B5, O5), labels=None):
    """n rows of k dots; the rows after `cut` in the second color; labels = words at the right of the 2 parts"""
    q = min(W / k, H / n, 21); y += (H - q * n) / 2; o = ''
    if not labels: x = 110 - q * k / 2
    for i in range(n):
        for j in range(k): o += f'<circle cx="{x + (j + .5) * q:.1f}" cy="{y + (i + .5) * q + (3 if cut and i >= cut else 0):.1f}" r="{q * .38:.1f}" fill="{c[1] if cut and i >= cut else c[0]}" stroke="#222" stroke-width="1"/>'
    if labels:
        X = x + q * k + 8; z = lambda t: min(17, (214 - X) / len(t) / .55); f = lambda t, a, b, C: f(t.split()[-1], a, b, C) if z(t) < 13 and ' ' in t else tx((X + 214) / 2, y + q * (a + b) / 2 + 6 + (3 if a else 0), t, round(z(t), 1), C)
        o += f(labels[0], 0, cut or n, BL) + (f(labels[1], cut, n, OR) if cut else '')
    return o
def rings(n, k, W=212, H=126, c=(LB, B5), foot=None):
    """n rings with k dots in each: equal groups"""
    m = {1: 1, 2: 2, 3: 3, 4: 2, 5: 3, 6: 3, 8: 4, 9: 3, 10: 5}.get(k, 4); R = -(-k // m); H -= 20 if foot else 0
    # the number of rings side by side that makes the dots biggest
    q, per = max((min((W / p - 8) / (m + .6), (H / -(-n // p) - 8) / (R + .6), 21), p) for p in range(1, n + 1)); w, h = q * (m + .6), q * (R + .6); rows = -(-n // per); o = ''
    for i in range(n):
        r = i // per; N = min(per, n - r * per); x = 110 + (i % per - (N - 1) / 2) * (w + 8); y = 2 + H / 2 + (r - (rows - 1) / 2) * (h + 8)
        o += f'<rect x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{min(w, h) * .4:.1f}" fill="#fff" stroke="{BL}" stroke-width="2"/>'
        for j in range(k): a, b = divmod(j, m); L = min(m, k - a * m); o += f'<circle cx="{x + (b - (L - 1) / 2) * q:.1f}" cy="{y + (a - (R - 1) / 2) * q:.1f}" r="{q * .36:.1f}" fill="{O5}" stroke="#222" stroke-width="1"/>'
    return o + (tx(110, H + 20, foot, 17) if foot else '')
GROUPING = []          # stories with a known size of 1 group (gg_times fills it): the bar has parts of that size
def bar(k, each, whole, q=None, y=50, foot=None, c=LB, nc=BL, wc='#111', fc=OR):
    """k equal parts with the whole over them; q = 'e' or 'w': the number we do not know"""
    w = 200 / k; t = '?' if q == 'e' else str(each); z = min(20, w / max(1, len(t)) * 1.35)
    return top(10, 210, y - 6, '?' if q == 'w' else str(whole), q=q == 'w', c=wc) + ''.join(rect(10 + i * w, w, y, 40, YE if q == 'e' and not i else c, t if q != 'e' or not i else '', '#111' if q == 'e' else nc, round(max(10, z), 1)) for i in range(k)) + (tx(110, y + 64, foot, 16, fc) if foot else '')
def line(p, lab, y=74, ends=(), c=None, z=17):
    """an open number line: points p (their words), jumps `lab` between them, evenly spaced"""
    N = len(p); x = [26 + i * 168 / max(1, N - 1) for i in range(N)]; o = f'<path d="M8 {y}H212" stroke="#222" stroke-width="2.2"/>'
    for i, t in enumerate(p):
        t = str(t); k = min(z, (212 / N) / max(1, len(t)) / .55) if N > 2 else min(z, 90 / max(1, len(t)) / .5); w = len(t) * k * .58 + 8; X = min(max(x[i], w / 2 + 2), 218 - w / 2)
        o += f'<path d="M{x[i]:.1f} {y - 7}v14" stroke="#222" stroke-width="2.2"/>' + (hl(X - w / 2, y + 11, w, 24) if i in ends else '') + tx(round(X, 1), y + 29, t, round(k, 1), BL if not i else '#111')
        if i: l = lab[i - 1]; o += arc(round(x[i - 1], 1), round(x[i], 1), y - 8, True, l, (c or [OR] * N)[i - 1])
    return o
def pic_word(t, sub='', c='#111'): return tx(110, 66, t, min(40, 200 / len(t) / .55), c) + (tx(110, 104, sub, min(20, 200 / len(sub) / .55), OR) if sub else '')


# ------------------------------------------------------------------ tools: each reads the bare sum
def TO(op, a, b, r):
    """the tools for a op b = r"""
    pw = dict(k='barmodel', mode='partwhole')
    if op == '+': return [dict(pw, whole='?', parts=[a, b], answer=r)] + ([dict(k='base10', a=a, b=b, op='+')] if r < 1000 else []) + [dict(k='column', op='+', a=a, b=b, mode='steps')] if r > 20 else [dict(pw, whole='?', parts=[a, b], answer=r), dict(k='partwhole', whole='?', parts=[a, b], answer=r)]
    if op == '-': return [dict(pw, whole=a, parts=[b, '?'], answer=r)] + ([dict(k='base10', a=a, b=b, op='-')] if a < 1000 else []) + [dict(k='column', op='-', a=a, b=b, mode='steps')] if a > 20 else [dict(pw, whole=a, parts=[b, '?'], answer=r), dict(k='partwhole', whole=a, parts=[b, '?'], answer=r)]
    if op == '×': return ([dict(k='equalgroups', groups=a, each=b, total='?', answer=r), dict(k='array', rows=a, cols=b)] if a <= 12 and b <= 12 else []) + [dict(k='barmodel', mode='equal', groups=a, each=b, total='?', answer=r)]
    return [dict(k='barmodel', mode='share', total=a, groups=b, each='?', answer=r)] + ([dict(k='equalgroups', groups=b, each='?', total=a, answer=r), dict(k='sharemat', total=a, groups=b, mode='share', answer=r)] if a <= 60 and b <= 10 else [])


# ------------------------------------------------------------------ the lesson
def types(r):
    """makers for one lesson: pick() never gives the same problem twice"""
    seen = set(); who = [w for w in WHO if w != 'Omar']; r.shuffle(who); W = iter(who * 3)
    def pick(mk, f=lambda s: True):
        for _ in range(60000):
            s = mk()
            if s is None or s.key in seen or not f(s): continue
            seen.add(s.key); return s
        raise SystemExit('no numbers')
    easy = lambda L: sorted(L, key=lambda s: s.lv)
    def calc(mk, chart_=lambda s: True, name=None):
        c = pick(mk, chart_); f = easy([pick(mk) for _ in range(6)]); ti = lambda s: [re.sub(r'\d+', '#', x[0]) for x in s.C]; f.sort(key=lambda s: ti(s) != ti(c))          # the same way as the chart comes first, on the front
        return dict(name=name or c.title, chart=chA(c), finish=[prob(f[0], 1, True), prob(f[1], 0, True)], own=[prob(s) for s in f[2:]])
    def check(mk, chart_=lambda s: True):
        ok = lambda s: s.w and s.w[0] not in ('0', s.a) and s.w[0]; oks = [False, True] + r.sample([False, True, True, False], 4)
        def tag(): s = mk(); s and s.__dict__.update(key=('R',) + s.key); return s
        c = pick(tag, lambda s: ok(s) and chart_(s)); f = easy([pick(tag, ok) for _ in range(6)]); return dict(name='Is it right?', chart=chR(c), finish=[right(f[0], next(W), oks[0], 1), right(f[1], next(W), oks[1])], own=[right(s, next(W), o) for s, o in zip(f[2:], oks[2:])])
    def stories(name, L, mk):
        """L = 7 or more stories; mk(story) = its Q. The shortest go on the front"""
        L = L[:]; r.shuffle(L); L = sorted(L[:7], key=lambda t: len(t[0] + t[1])); L = [L[2], L[0], L[1]] + L[3:]; x = [pick(lambda: mk(t)) for t in L]; f = x[1:3] + easy(x[3:7])
        if len({s.C[1][0] for s in x}) > 1 and all(s.C[1][0] in NM.values() for s in x):          # + and − (or × and ÷) in one set: one name for the step, so that the steps follow the cards
            for s in x: s.st = [t.replace(f'{s.C[1][0]}: ', 'Work it out: ', 1) if i == 1 else t for i, t in enumerate(s.st)]; s.C = [s.C[0], ('Work it out', *s.C[1][1:]), *s.C[2:]]
        return dict(name=name, chart=chA_(x[0], name), finish=[prob(f[0], 1), prob(f[1])], own=[prob(s) for s in f[2:]])
    chA_ = lambda s, name: chart(name, s.two or s.t, [(t, w, svg(130, v)) for t, w, v in s.C], s.bad, s.say)
    return pick, calc, check, stories


# ------------------------------------------------------------------ stories: {a} blue, {b} orange, the question yellow
UQ = lambda v, u: f'QR {n_(v)}' if u == 'QR' else f'{n_(v)} {ONE.get(u, u[:-1] if u.endswith("s") else u) if v == 1 else u}'
ONE = {'boxes': 'box', 'bunches': 'bunch', 'children': 'child', 'days': 'day'}
def words(t, a, b, color):
    f = lambda x, c: (lambda v: v if c else plain(v))(re.sub(r'(QR )?\{([ab])\}( (?:km|kg|cm|mm|mL|m|L|g)\b)?', lambda m: (lambda v: '{' + ('b' if m[2] == 'a' else 'o') + ':' + v + '}' if c else v)((m[1] or '') + n_(a if m[2] == 'a' else b) + (m[3] or '')), x))
    return f(t[0], color) + ' ' + ('{y:' + f(t[1], False) + '}' if color else f(t[1], False))
WHY = {'+': 'I put 2 amounts together, / so I add.', '-': 'I know the whole and 1 part, / so I subtract.', '>': 'I find the difference, / so I subtract.', '×': 'The groups are equal, / so I multiply.', '÷': 'The groups are equal, / so I divide.'}
NM = {'+': 'Add', '-': 'Subtract', '>': 'Subtract', '×': 'Multiply', '÷': 'Divide'}
def story(t, op, a, b, col=None, why=None):
    """t = (story, question, unit); a op b. For ×: a groups of b"""
    r = {'+': a + b, '-': a - b, '>': a - b, '×': a * b, '÷': a // b}[op]; sg = {'-': M, '>': M}.get(op, op); e = f'{n_(a)} {sg} {n_(b)}'; u = t[2]; A = UQ(r, u); N = NM[op]; grp = t in GROUPING; F = bars(op, a, b, r, grp); T_ = TO('-' if op == '>' else op, a, b, r)
    if grp: T_ = [dict(k='barmodel', mode='group', total=a, each=b, groups='?', answer=r)] + ([dict(k='equalgroups', groups='?', each=b, total=a, answer=r), dict(k='sharemat', total=a, each=b, mode='group')] if a <= 60 and b <= 10 else [])
    if op == '×': mk = [f'Make {a} groups. Put {b} counters in each group.', 'Put the groups together.', 'Count or multiply.'] if r <= 60 else [f'Make {a} groups of {b} with 10s and 1s blocks.', 'Put the groups together.', 'Count the tens, then the ones.']; se = [f'Draw a bar with {a} equal parts.', f'Write {b} in each part.', 'Find the whole.']
    elif op == '÷': mk = [f'Take {a} counters.', f'Make groups of {b}.' if grp else f'Share them into {b} equal groups.', 'Count the groups.' if grp else 'Count 1 group.']; se = [f'Draw a bar for {a}.', f'Draw parts of {b}.' if grp else f'Cut it into {b} equal parts.', 'Count the parts.' if grp else 'Find 1 part.']
    elif op == '>': mk = [f'Make {n_(a)} and {n_(b)}.', 'Put one under the other.', 'Find how much is extra.']; se = [f'Draw 2 bars: {n_(a)} and {n_(b)}.', 'Line them up on the left.', 'The extra part is the difference.']
    else: mk = [f'Make {n_(a)} with 10s and 1s blocks.', f'{"Add" if op == "+" else "Take away"} {n_(b)}.', 'Read the number you have now.']; se = ['Draw a bar with 2 parts.', f'Write {n_(a)} and {n_(b)} on it.', 'Put ? on the part you do not know.']
    col = col or {'+': 'Color the {b:first amount} and the {o:second amount}. Draw a bar.', '-': 'Color the {b:whole amount} and the {o:part} we know. Draw a bar.', '>': 'Color the {b:bigger} and the {o:smaller} amount. Draw 2 bars.', '×': 'Color the {b:groups} and {o:how many in each}. Draw equal parts.', '÷': 'Color the {b:whole} and {o:how many in each group}. Draw the groups.' if grp else 'Color the {b:whole} and {o:how many groups}. Draw equal parts.'}[op]
    why = why or {'+': 'We put 2 amounts together, so we {y:add}.', '-': 'We know the whole and one part, so we {y:subtract}.', '>': 'We want the {y:difference}, so we subtract.', '×': 'The groups are equal, so we {y:multiply}.', '÷': 'The groups are equal, so we {y:divide}.'}[op]
    return Q(t=words(t, a, b, False), two=words(t, a, b, True), q=True, st=['Read and color.', f'{N}: {e} = [[{n_(r)}]]', f'Write the unit: [[{A}]]'], a=A, fin=f'The answer is {A}', sm=(e, n_(r)), T=T_, sy=WHY[op], mk=mk, se=se, F=F, title='Solve a word problem',
             C=[('Read and color', col, F[0]), (N, why, lines((e, '#111'), (f'= {n_(r)}', '#111', 1), z=28, y=50, g=50)), ('Write the unit', f'Look at the question again. The answer is {{y:{A}}}. {{g:✓}}', F[1])], bad=f'Do not stop at the number. Write {A}.' if u != 'QR' else f'Do not forget the money. Write {A}.', say=f'“{e} = {n_(r)}. The answer is {A}.”', key=('W', op, a, b))
def bars(op, a, b, r, grp=False):
    if op == '+': return two_bar(a, b, r, 54, 'w'), two_bar(a, b, r, 54)
    if op == '-':                                           # what is taken away is orange, on the right
        k = max(56, min(144, 200 * r / a)); f = lambda t, c: rect(10, k, 54, 38, c, t, '#111') + rect(10 + k, 200 - k, 54, 38, LO, n_(b), OR) + top(10, 210, 48, n_(a), c=BL); return f('?', YE), f(n_(r), LB)
    if op == '>':
        k = max(70, min(150, 200 * b / a)); f = lambda t: rect(10, 200, 28, 34, LB, n_(a), BL) + rect(10, k, 70, 34, LO, n_(b), OR) + f'<rect x="{10 + k:.1f}" y="70" width="{200 - k:.1f}" height="34" fill="{YE}" stroke="#222" stroke-dasharray="5 4"/>' + tx(110 + k / 2, 93, t, min(19, (190 - k) / max(1, len(t)) / .55)); return f('?'), f(n_(r))
    if op == '×': return (bar(a, b, r, 'w', foot=f'{a} groups of {b}', c=LO, nc=OR, fc=BL), bar(a, b, r, foot=f'{a} groups of {b}', c=LO, nc=OR, fc=BL)) if a <= 10 else (bar(b, a, r, 'w', foot=f'{a} × {b}'), bar(b, a, r, foot=f'{a} × {b}'))
    if grp: return bar(r, b, a, c=LO, nc=OR, wc=BL, foot=f'How many groups of {b}?'), bar(r, b, a, c=LO, nc=OR, wc=BL, foot=f'{r} groups of {b}')
    if b <= 10: return bar(b, r, a, 'e', foot=f'{b} equal parts', c=LO, wc=BL), bar(b, r, a, foot=f'{b} equal parts', c=LO, nc='#111', wc=BL)
    return bar(r, b, a, 'w'), bar(r, b, a)


def lesson(slug, info, make):
    """make(r, pick, calc, check, stories) = (types, exit)"""
    r = random.Random(slug)
    try: T_, ex = make(r, *types(r))
    except SystemExit as e: raise SystemExit(f'{slug}: {e}')
    return dict(grade='2', cls='g2', std=info['ccss'].replace(', ', ' · '), title=info['title'].replace('litre', 'liter').replace('metre', 'meter'), types=T_, exit=[prob(s) for s in ex])


def lessons(): return {}        # build.py asks every file; the lessons are in the other gg_ files
