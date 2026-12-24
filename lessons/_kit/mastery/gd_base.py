"""Mastery Practice, Grade 5 (gd_ files): what every problem of these lessons shares. S = one problem as plain data; L = one lesson's picker.
A maker mk(i) gives an S (or None: try again): i = 0 the chart, 1 and 2 Finish it, 3 to 6 On your own, 7 the exit ticket, so problems can grow."""
import random, re
from draw import *
from content import P, M
from column import WHO, index
from decimals import chartR, vs, summed, two
from decops import n, fl, lines, rect, top, two_bar, equal_bar

def cap(s): return s[0].upper() + s[1:]
def join(L): return L[0] if len(L) == 1 else ', '.join(L[:-1]) + ' and ' + L[-1]
def ev(op, a, b): return a + b if op == '+' else a - b if op == M else a * b if op == '×' else a / b if a % b else a // b
INV = {'+': M, M: '+', '×': '÷', '÷': '×'}
VERB = {'+': 'Add', M: 'Subtract', '×': 'Multiply', '÷': 'Divide'}

# ------------------------------------------------------------------ tools (each has a Show me that ends on the answer; the problem's sum says what to work out)
def g(v): return float(v) if v % 1 else int(v)
def bmul(k, e): return dict(k='barmodel', mode='equal', groups=int(k), each=g(e), total='?', answer=g(k * e))
def bdiv(t, k): return dict(k='barmodel', mode='share', total=g(t), groups=int(k), each='?', answer=g(ev('÷', t, k)))
def badd(*p): return dict(k='barmodel', mode='partwhole', whole='?', parts=[g(x) for x in p], answer=g(sum(p)))
def bsub(w, p): return dict(k='barmodel', mode='partwhole', whole=g(w), parts=[g(p), '?'], answer=g(w - p))
def col(op, a, b): return dict(k='column', op={M: '-'}.get(op, op), a=n(a).replace(',', ''), b=n(b).replace(',', ''), **(dict(layout='short') if op == '÷' else dict(mode='steps')))
def ex(e): return dict(k='expression', expr=e.replace(',', ''), steps=True)
def nl(f, t, st, *j, **k): return dict(k='numberline', **{'from': g(f)}, to=g(t), step=g(st), **k, **(dict(jumps=[list(x) for x in j]) if j else {}))
def fm(i, rules, o, a=None): return dict(k='functionmachine', input=i, rules=rules, output=o, **({} if a is None else dict(answer=a)))
def rtab(rule, *i): return dict(k='ruletable', rule=rule, inputs=list(i), outputs=['?'] * len(i))
def bar1(op, a, b): return bmul(b, a) if op == '×' else bdiv(a, b) if op == '÷' else badd(a, b) if op == '+' else bsub(a, b)

def chain(e):
    """a sum as one function machine: (first number, its rules), or None: (12 − 3) × 2 is 12, then − 3, then × 2"""
    t = re.findall(r'[\d.]+|[-+−×÷(){}\[\]]', e.replace(',', '')); at = [0]
    def atom():
        x = t[at[0]]; at[0] += 1
        if x in '([{': v = expr(); at[0] += 1; return v
        return float(x), []
    def join2(a, op, b):
        if a is None or b is None: return None
        if not b[1]: return a[0], a[1] + [f'{op} {n(b[0])}'.replace(',', '')]
        return (b[0], b[1] + [f'{op} {n(a[0])}'.replace(',', '')]) if op in '+×' and not a[1] else None
    def term():
        v = atom()
        while at[0] < len(t) and t[at[0]] in '×÷': op = t[at[0]]; at[0] += 1; v = join2(v, op, atom())
        return v
    def expr():
        v = term()
        while at[0] < len(t) and t[at[0]] in '+' + M: op = t[at[0]]; at[0] += 1; v = join2(v, op, term())
        return v
    return expr()
def fit(tools, sm):
    """each tool must work out the whole sum: a tool for one part of a longer sum becomes one function machine for all of it (3 rules at most)"""
    out = []; e = sm[0].replace(' = ?', '') if sm and '= ?' in sm[0] else ''; k = len(re.findall(r' [+−×÷] ', e))
    for t in tools:
        if not t: continue
        if t['k'] == 'functionmachine': t = dict(t, rules=[r.replace(',', '') for r in t['rules']])
        if k > 1 and (t['k'] == 'column' or t['k'] == 'functionmachine' and t['input'] != '?' and len(t['rules']) < k):
            c = chain(e)
            if not c or len(c[1]) > 3 or any(x['k'] == 'functionmachine' for x in out): continue
            t = dict(k='functionmachine', input=g(c[0]), rules=c[1], output='?')
        if k > 1 and t['k'] == 'barmodel' and 'answer' in t and n(t['answer']) != sm[1]: continue
        out.append(t)
    return out

# ------------------------------------------------------------------ pictures
def box(x, y, w, h, t, c=LB, col='#111', z=20, r=6):
    z = min(z, w / max(1, len(t)) / .56); return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="{r}" fill="{c}" stroke="#222" stroke-width="1.6"/>' + tx(round(x + w / 2, 1), round(y + h / 2 + z * .36, 1), t, round(z, 1), col)
def machine(vals, ops, y=40, back=None):
    """input, rule, (middle, rule,) output; '?' is yellow. back = the opposite rules, drawn under it from right to left"""
    k = len(ops); W = (54, 56) if k == 1 else (34, 37); gp = (214 - W[0] * (k + 1) - W[1] * k) / (2 * k); x = 3; o = ''; at = []
    for i in range(k + 1):
        v = vals[i]; o += box(x, y, W[0], 40, v, YE if v == '?' else '#fff' if v == '' else LB, BL if v != '?' else '#111', 22 if k == 1 else 16); at.append(x + W[0] / 2); x += W[0]
        if i < k: o += arr(x, y + 20, x + gp, y + 20, '#555') + box(x + gp, y - 5, W[1], 50, ops[i], LO, OR, 22 if k == 1 else 15, 12) + arr(x + gp + W[1], y + 20, x + 2 * gp + W[1], y + 20, '#555'); x += 2 * gp + W[1]
    o += tx(at[0], y - 10, 'in', 14, '#444') + tx(at[-1], y - 10, 'out', 14, '#444')
    for i, b in enumerate(back or []): a, c = at[i + 1] - 4, at[i] + 4; o += f'<path d="M{a:.1f} {y + 45} v16 H{c:.1f} v-12" fill="none" stroke="{RE}" stroke-width="2.4"/><path d="M{c:.1f} {y + 44} l-5 9 h10 z" fill="{RE}"/>' + tx((a + c) / 2, y + 81, b, 18, RE)
    return o
def tall(L, z=24, y=36, g=36): return lines(*L, z=z, y=y, g=g)
def side(s, c, p, w=26): return tx(110, 124, s, min(17, 205 / len(s) / .53), c)
def pbar(parts, y=54, whole=None, wq=False, h=38):
    """a bar of parts (label, width share, color, text color) with the whole over it"""
    t = sum(p[1] for p in parts); x = 10; o = ''
    for lab, w, c, tc in parts: k = 200 * w / t; o += rect(x, k, y, h, c, lab, tc, min(20, k / max(1, len(lab)) * 1.6)); x += k
    return o + (top(10, 210, y - 6, whole, q=wq) if whole else '')


# ------------------------------------------------------------------ one problem
class S:
    """T = the words ({b:} {o:} {y:} color them); how = its steps; a = its answer; sum = [bare sum, its answer, the last line];
    figs = [before, after]; claim(v) = "3 × 4 = v" for Is it right; w, why = the usual mistake; cards, bad, sy = the chart"""
    q = True; key = pic = None; pre = ''; ok = True; name = ''; fix = 'Use the steps.'; swhy = 'I solve it myself. / Then I compare.'; ex_ = note = None
    def __init__(s, **k): s.__dict__.update(k); s.tools = fit(s.tools, s.sum); s.t = plain(s.T); s.key = s.key or s.t

def prob(s, done=0):
    p = P(s.T if done and s.q else s.t, s.how, s.a, s.tools, s.say, s.cv, q=s.q, done=done, pic=svg(100, s.pic) if s.pic else '')
    p['fig'] = [svg(130, x) for x in s.figs]; return summed(p, *s.sum) if s.sum else p
def right(s, who, ok, done=0):
    y = 'My answer is the same.' if ok else f'{who} {s.why}.'; c = s.claim; C = lambda x: cap(c(x)) if re.match('[a-z]{3}', c(x)) else c(x); v = str(s.v); w = str(s.w); assert v != w, s.t
    p = P(f'{s.pre}{who} says {c(v if ok else w)}. Is {who} right?', [f'Solve: {c("[[" + v + "]]")}', 'Compare: [[' + ('match' if ok else 'do not match') + ']]', f'Say why: [[w|{y}]]'], f'Yes. {C(v)}.' if ok else f'No. {C(v)}. {y}', s.tools,
          (s.swhy, f'{c("[" + v + "]")}. / {who} is [{"right" if ok else "not right"}].'), s.cv, q=True, done=done)
    p['fig'] = [svg(130, x) for x in s.figs]; return summed(p, s.sum[0], s.sum[1], f'So {c(v)}. {who} is {"right" if ok else "not right"}.')
def chA(s, name=None): return wide(name or s.name, s.ex_ or s.T, chart(name or s.name, s.ex_ or s.T, [(t, w, svg(h[0] if h else 140, v)) for t, w, v, *h in s.cards], s.bad, s.sy))
def wide(name, e, h): return h.replace('ms-chart in"', 'ms-chart"') if len(name) + len(plain(e)) > 42 else h          # a long example goes under the name
def chR(s): t = s.note or s.claim(str(s.v)); h = chartR(tx(122, 48, t, min(17, 158 / len(t) / .53), '#0D47A1'), '@@', s.why, s.fix, s.figs[1], vs2(str(s.w), str(s.v))); return wide('Is it right?', s.pre + s.claim(str(s.w)), h.replace('Omar says @@.', T(f'{s.pre}Omar says {s.claim(str(s.w))}.')))
def vs2(a, b): z = min(25, 100 / max(len(a), len(b)) / .56); return tx(30, 48, 'Omar', 17) + hl(66, 24, 104, 34, YE) + tx(118, 50, a, z, RE) + tx(30, 112, 'Me', 17) + hl(66, 88, 104, 34, YE) + tx(118, 114, b, z, BL) + tx(194, 86, '✗', 34, RE)


class L:
    def __init__(s, slug, info):
        s.slug, s.info, s.r = slug, info, random.Random(slug); s.R = s.r.randrange; s.seen = set(); s.who = [w for w in WHO if w != 'Omar']; s.r.shuffle(s.who); s.nx = 0; s.ex = []
    def pick(s, mk, i, f=lambda x: True):
        for _ in range(50000):
            x = mk(i)
            if x is None or not x.ok or x.key in s.seen or x.t in s.seen or not f(x): continue
            s.seen |= {x.key, x.t}; return x
        raise SystemExit(f'no numbers for {s.slug} ({i})')
    def person(s): s.nx += 1; return s.who[s.nx % len(s.who)]
    def T3(s, mk, name=None, exit=False):
        c = s.pick(mk, 0); t = dict(name=name or c.name, chart=chA(c, name), finish=[prob(s.pick(mk, 1), 1), prob(s.pick(mk, 2))], own=[prob(s.pick(mk, i)) for i in range(3, 7)])
        if exit: s.ex.append(prob(s.pick(mk, 7)))
        return t
    def R3(s, mk, name='Is it right?', exit=False):
        ok = [False, True] + s.r.sample([False, True, True, False], 4); f = lambda x: x.w not in (None, '') and str(x.w) != str(x.v); q = lambda i, d=0: right(s.pick(mk, i, f), s.person(), ok[i - 1], d)
        t = dict(name=name, chart=chR(s.pick(mk, 0, f)), finish=[q(1, 1), q(2)], own=[q(i) for i in range(3, 7)])
        if exit: s.ex.append(right(s.pick(mk, 7, f), s.person(), False))
        return t
    def done(s, *t): assert len(t) == 3 and len(s.ex) == 2, s.slug; return dict(grade='5', cls='g5', std=s.info['ccss'].replace(', ', ' · '), title=s.info['title'], types=list(t), exit=s.ex)


def run(D): I = index(); return {k: f(L(k, I[k])) for k, f in D.items()}
def lessons(): return {}
