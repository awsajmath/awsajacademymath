"""Mastery Practice, Pre-K group po (add, take away, parts, doubles, sharing, sorting, matching, measuring, time): the shared parts.
4 makers: num (count, then circle a number), pick (circle or color the right one), join (lines from left to right), todo (the child draws)."""
import random, re
from pa_count import *
from qf_count import vessel, balance, icon
from pics import art
ins = lambda s: s.split('>', 1)[1].rsplit('</svg>', 1)[0]
_mk = mk
def one(v):
    """1 dots = 1 dot, in all the words of a problem (not in the names of pictures)"""
    if isinstance(v, str): return v if re.fullmatch(r'\d+ dots', v) else re.sub(r'(?<!\d)(?<!\d, )(?<!\d\.)((?:\[\[|\[|<b>)?1(?:\]\]|\]|</b>)?) ((?:more )?)(dot|cube|spot|ball|apple|star|leaf|cookie)s\b', r'\1 \2\3', re.sub(r'There are (\[\[1\]\]|1)(?= in|\.| cube)', r'There is \1', v))
    if isinstance(v, dict): return {k: one(x) for k, x in v.items()}
    return type(v)(one(x) for x in v) if isinstance(v, (list, tuple)) else v
def mk(q, how, ans, tools, say, cv, fig, a='', key='', short='', **k):
    """the shared maker; a child of 4 never writes a word, so a step has no empty line for one"""
    how, ans, tools, say, cv, k = one(how), one(ans), one(tools), one(say), one(cv), one(k)
    how = [re.sub(r'\[\[w\|([^\]]*)\]\]', r'\1', h) for h in how]
    tools = [dict(k='tenframe', count=t['n']) if t['k'] == 'counters' and set(t) == {'k', 'n'} and t['n'] < 4 else t for t in tools]; tools = [t for i, t in enumerate(tools) if t not in tools[:i]]      # the counters have no Show me for 1, 2 or 3
    if k.get('done'): how = [re.sub(r':? \[\[(?=[^\]]*([6-9]|10))[^\]]*\]\]\.?$', '.', h) if 0 < i < len(how) - 1 else h for i, h in enumerate(how)]      # numbers over 5 are said, not written
    l = how[-1].replace('[', '').replace(']', ''); assert re.search(rf'(?<![\w.,]){re.escape(short)}(?![\w])', l), (q, 'last step', l, short)
    return _mk(q, how, ans, tools, say, cv, fig, a, key, short, **k)
TURN = [0]
def OPT(n, lo=1, hi=10):
    """3 numbers to pick from; the answer is first, last or in the middle, in turn"""
    TURN[0] += 1; a = n - (2, 0, 1, 0, 2, 1, 1)[TURN[0] % 7]; a = max(lo, min(a, hi - 2)); return [a, a + 1, a + 2]
def rowc(n, h=114, y0=6):
    """rows of 5; fewer than 5 stand in the middle"""
    d = 208 / 5 * (5 - n) / 2 if n < 5 else 0; return [(x + d, y) for x, y in rows([0] * n, 0, h, y0=y0, x0=6, W=208)]
RB = lambda x, y, w, h, c='#222', f='#fff', r=12, k=1.8: f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{f}" stroke="{c}" stroke-width="{k}"/>'
CV_ = lambda a, b: (a, b)
def grid(n, x, y, w, h, z=34, per=None):
    """n places in a box, in tidy rows; and how big a thing can be"""
    per = per or (1 if n == 1 else 2 if n < 5 or w < 70 else 3 if n < 7 or w < 130 else 5); R = -(-n // per) or 1; z = min(z, w / per - 3, h / R - 3); g = min(w / per, z + 8); v = min(h / R, z + 8)
    return [(round(x + w / 2 + (i % per - (min(per, n - i // per * per) - 1) / 2) * g, 1), round(y + h / 2 + (i // per - (R - 1) / 2) * v, 1)) for i in range(n)], z
def put(k, sp, z, col='#fff', nums=None):
    if k == 'dot':
        r = min(z * .36, 11); return ''.join(f'<circle cx="{x:g}" cy="{y:g}" r="{r:.1f}" fill="{(col if isinstance(col, str) else col.get(i, "#fff"))}" stroke="#111" stroke-width="2"/>' + (tx(x, y + r * .48, nums + i, round(r * 1.35 if nums + i < 10 else r * 1.15, 1)) if nums else '') for i, (x, y) in enumerate(sp))
    return ''.join(ic(k, x, y, z, col if isinstance(col, str) else col.get(i, '#fff')) for i, (x, y) in enumerate(sp)) + (''.join(nb(x + z * .3, y + z * .28, nums + i) for i, (x, y) in enumerate(sp)) if nums else '')
def groups(k, G, H=124, y=4, col=None, count=False, ring=None, top=None, rx=44, z=34, each=False, empty=()):
    """groups in a row, each in its own ring; col = a color for each group; count = 1, 2, 3 ... on the things"""
    n = len(G); w = (216 - 6 * (n - 1)) / n; o = ''; c = 1; k = k if isinstance(k, (list, tuple)) else [k] * n
    for i, m in enumerate(G):
        x = 2 + i * (w + 6); t = 22 if top else 0; o += RB(x, y + t, w, H - 8 - t, GR if ring == i else '#222', YE if ring == i else '#fff', min(rx, w / 2 - 2), 3 if ring == i else 2) + (tx(x + w / 2, y + 14, top[i], 16) if top else '')
        if m is None: o += tx(x + w / 2, y + t + (H - 8 - t) / 2 + 12, '?', 34) if i not in empty else ''; continue
        sp, z1 = grid(m, x + 7, y + t + 6, w - 14, H - 20 - t, z); o += put(k[i], sp, z1, (col[i] if col else '#fff'), c if count and not (each and i and False) else None); c = c + m if not each else 1
    return o
def num(q, body, n, nums, how, tools, say, cv, sum_=None, done=0, ans=None):
    """body(0) = the plain picture, body(1) = with colors (124 high); the child circles n"""
    if isinstance(nums, tuple): nums = OPT(n, *nums)
    assert n in nums and len(set(nums)) == 3, (q, n, nums); f = lambda c: svg(176, body(c) + choose(nums, n if c else None)); a, b = f(0), f(1)
    return mk(q, how + [f'Circle [[{n}]].'], ans or str(n), tools, say, cv, (a, b), a, b, str(n), sum_=sum_, done=done)
def todo(q, body, how, ans, short, tools, say, cv, H=132, sum_=None, done=0):
    a, b = svg(H, body(0)), svg(H, body(1)); return mk(q, how, ans, tools, say, cv, (a, b), a, b, str(short), sum_=sum_, done=done)
def cells(L, hit=(), H=136, per=None, color=False):
    """L = (draw(x, y, fill), ...) in cells; hit = the ones with a ring (or colored in)"""
    n = len(L); per = per or (n if n < 5 else -(-n // 2)); R = -(-n // per); w = 216 / per; h = (H - 4) / R; o = ''
    for i, d in enumerate(L):
        m = min(per, n - i // per * per); x = 110 + (i % per - (m - 1) / 2) * w; y = 2 + h * (i // per + .5); on = i in hit
        if on and not color: o += RB(x - w / 2 + 2, y - h / 2 + 1, w - 4, h - 2, GR, YE, 16, 3)
        o += d(round(x, 1), round(y, 1), LB if on and color else '#fff')
    return svg(H, o)
def pick(q, L, hit, how, ask, bx, fin, wh, say, cv, H=136, per=None, color=False, ans=None, short=None, tools=None, done=0, hot=0, t2=True):
    """L = (draw, the tool's picture, its name); hit = the right ones; ask, bx = the yes or no question and its 2 boxes; fin has [the answer]"""
    hit = [hit] if isinstance(hit, int) else list(hit); nm = [x[2] for x in L]; short = short or nm[hit[0]]; assert short in fin.replace('[', '').replace(']', ''), (fin, short)
    a, b = cells([x[0] for x in L], H=H, per=per), cells([x[0] for x in L], hit, H, per, color); e = wh; eq = (f'{cap(bx[0])}:', short)
    t = (tools or []) + [asktool(ask, [x[1] for x in L], hit, bx, fin, wh, e, eq, names=nm)] + ([boxtool([(x[1], 0 if i in hit else 1, cap(f'{x[2]}: ' + ('yes' if i in hit else 'no')), x[2]) for i, x in enumerate(L)], bx, f'Look at [each one]. {ask}', fin, wh, e, eq)] if t2 else [])
    return mk(q, how, ans or cap(short), t[:3], say, cv, (a, b), a, b, short, done=done)
def join(q, L, R, to, how, why, say, cv, short, ans, H=None, done=0, tools=None, z=None):
    """L, R = (draw(x, y), the tool's picture); to = the right number for each left one"""
    n = len(L); H = H or (n * 58 if n > 2 else 150); h = H / n; hr = H / len(R)
    if done and any('w|' in x for x in how): how = [re.sub(r'\[\[w\|([^\]]*)\]\]', r'\1', how[0]), 'Each one gets 1 line.']; short = '1 line'
    f = lambda c: svg(H, ''.join(d[0](44, round(h * (i + .5), 1)) for i, d in enumerate(L)) + ''.join(d[0](176, round(hr * (i + .5), 1)) for i, d in enumerate(R)) + ''.join(f'<circle cx="82" cy="{h * (i + .5):g}" r="4" fill="#111"/>' for i in range(n)) + ''.join(f'<circle cx="138" cy="{hr * (i + .5):g}" r="4" fill="#111"/>' for i in range(len(R)))
                      + (''.join(f'<path d="M82 {h * (i + .5):g}L138 {hr * (j + .5):g}" stroke="{RE}" stroke-width="3.4"/>' for i, j in enumerate(to)) if c else '')); a, b = f(0), f(1)
    t = [dict(k='matchline', a=n, b=len(R), kind_a='counter', kind_b='counter', work=dict(do='join', left=[x[1] for x in L], right=[x[1] for x in R], to=list(to), why=why, done=ans.rstrip('.'), eq=short, echo='Each one has <b>1 line</b>.'))]
    return mk(q, how, ans, (tools or []) + t, say, cv, (a, b), a, b, short, done=done)
def type_(name, ch, fin, own): assert len(fin) == 1 and len(own) == 2, name; return ty(name, ch, fin, own)
def dom(x, y, a, b, w=60, h=110, c=None, line=False, num=False):
    """a domino that stands up: a dots on top, b below; None = an empty half"""
    o = RB(x - w / 2, y - h / 2, w, h, r=9, k=2.2) + f'<path d="M{x - w / 2:g} {y:g}H{x + w / 2:g}" stroke="#222" stroke-width="2"/>'; r = w * .085
    P = {0: [], 1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)]}
    for j, m in enumerate((a, b)):
        for u, v in P[m or 0]: o += f'<circle cx="{x + u * w * .27:.1f}" cy="{y + (j * 2 - 1) * h / 4 + v * h * .14:.1f}" r="{r:.1f}" fill="{(c[j] if c else "#111")}"' + (' stroke="#111" stroke-width="1.4"' if c else '') + '/>'
    return o
def lessons(): return {}
