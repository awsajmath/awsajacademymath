"""Mastery Practice for Pre-K, group ps (shapes, patterns, position, maps): drawings and problem makers. No lessons here.
The child circles, colors, joins with a line or draws; the teacher reads the words. Plain pictures are black on white."""
import math
from pa_count import pk, ty
from qg_kit import *
from qg_count import IC, ic, C_, P_, E_
from qc_solid import solid, MESH
from qc_pos import pc, ar

L5 = '#8FC1F3'      # the light blue of an answer
SOL = {'cube': 'cube', 'sphere': 'sphere', 'cylinder': 'cylinder', 'cone': 'cone', 'pyramid': 'square pyramid', 'cuboid': 'cuboid'}
EL = lambda x, y, a, b, f='F': f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}"/>'
W = '#fff'
# plain pictures of things, each in a box of 40 round 0, 0; "F" = the color
IC2 = dict(
    orange=C_(0, 2, 16) + P_('M0 -14C2 -21 10 -21 13 -18C10 -13 4 -12 0 -14Z', W) + E_((-6, 6, 1.2), (3, 9, 1.2), (6, 1, 1.2), (-3, -3, 1.2)),
    drum=P_('M-16 -6V11A16 6 0 0 0 16 11V-6Z') + EL(0, -6, 16, 6, W) + P_('M-12 -19L-3 -7M12 -19L3 -7', 'none') + P_('M-16 2L-8 15L0 5L8 15L16 2', 'none'),
    tin=P_('M-13 -13V13A13 5 0 0 0 13 13V-13Z') + EL(0, -13, 13, 5, W) + P_('M-13 -5A13 5 0 0 0 13 -5M-13 7A13 5 0 0 0 13 7', 'none'),
    box=P_('M-18 -8H8V18H-18Z') + P_('M-18 -8L-8 -18H18L8 -8Z', W) + P_('M8 -8L18 -18V8L8 18Z', W) + P_('M-5 -8V2', 'none'),
    crate=P_('M-19 -9H19V18H-19Z') + P_('M-19 0H19M-19 9H19', 'none'),
    button=C_(0, 0, 17) + C_(0, 0, 12, 'none') + E_((-4, -4, 2), (4, -4, 2), (-4, 4, 2), (4, 4, 2)),
    plate=C_(0, 0, 18) + C_(0, 0, 11, W), coin=C_(0, 0, 16) + '<circle cx="0" cy="0" r="12" fill="none" stroke-dasharray="1.5 3"/>',
    clock=C_(0, 0, 18) + P_('M0 0V-12M0 0L8 4', 'none') + E_((0, -15, 1.1), (15, 0, 1.1), (0, 15, 1.1), (-15, 0, 1.1)),
    wheel=C_(0, 0, 18) + C_(0, 0, 13, W) + P_('M0 -13V13M-11.3 -6.5L11.3 6.5M-11.3 6.5L11.3 -6.5', 'none') + C_(0, 0, 3.5, W),
    tent=P_('M0 -17L20 15H-20Z') + P_('M0 -4L7 15H-7Z', W), sail=P_('M-12 -19V17H15Z') + P_('M-12 -19V20', 'none'),
    hat=P_('M0 -14L14 18H-14Z') + C_(0, -16, 3.4, W) + P_('M-5 -2L6 0M-9 8L10 10', 'none'),
    slice=P_('M-16 -13L16 -13L0 19Z') + E_((-6, -7, 2.4), (6, -7, 2.4), (0, 3, 2.4)),
    door=P_('M-10 -19H10V19H-10Z') + E_((6, 1, 1.8)), book=P_('M-14 -17H14V17H-14Z') + P_('M-9 -17V17', 'none') + P_('M-3 -10H9V-3H-3Z', W),
    window=P_('M-15 -15H15V15H-15Z') + P_('M0 -15V15M-15 0H15', 'none'), kite=P_('M0 -19L13 -5L0 15L-13 -5Z') + P_('M0 -19V15M-13 -5H13M0 15Q6 18 2 21', 'none'),
    brick=P_('M-19 -9H19V9H-19Z') + P_('M-19 0H19M-6 -9V0M7 0V9', 'none'), bed=P_('M-19 2H19V10H-19Z') + P_('M-19 -12V17M19 -2V17', 'none') + P_('M-16 -4H-6V2H-16Z', W),
    house=P_('M-14 -2H14V18H-14Z') + P_('M-19 -2L0 -19L19 -2Z') + P_('M-4 6H4V18H-4Z', W), palm=P_('M-2 19Q1 5 -1 -6H3Q5 6 4 19Z', W) + P_('M1 -7C-6 -17 -15 -14 -18 -6C-12 -10 -5 -9 1 -7C-7 -6 -12 0 -10 6C-7 0 -3 -4 1 -7C3 -3 9 0 11 6C13 0 8 -6 1 -7C8 -10 14 -10 18 -6C16 -15 8 -17 1 -7C1 -13 -2 -18 -6 -19C-5 -14 -3 -10 1 -7Z'),
    tree=P_('M-3 6H3V19H-3Z', W) + P_('M0 8C-10 11 -18 4 -14 -4C-18 -13 -8 -18 -2 -16C5 -21 16 -15 14 -6C19 3 9 11 0 8Z'),
    school=P_('M-19 -3H19V18H-19Z') + P_('M-9 -3V-10L0 -16L9 -10V-3Z') + P_('M-4 7H4V18H-4Z', W) + P_('M-15 3H-9V9H-15ZM9 3H15V9H9Z', W) + P_('M0 -16V-21H7V-17H0', W),
    mosque=P_('M-12 2H16V18H-12Z') + P_('M-9 2C-9 -12 13 -12 13 2Z') + P_('M-19 -10H-14V18H-19ZM-19 -10L-16.5 -18L-14 -10Z') + P_('M-1 18V10A3 3 0 0 1 5 10V18Z', W) + P_('M2 -9V-13', 'none'),
    shop=P_('M-16 -4H16V18H-16Z') + P_('M-19 -14H19V-6A4 4 0 0 1 9.5 -6A4 4 0 0 1 0 -6A4 4 0 0 1 -9.5 -6A4 4 0 0 1 -19 -6Z') + P_('M-11 4H1V12H-11ZM6 4H12V18H6Z', W),
    table=P_('M-20 -8H20V-3H-20Z') + P_('M-17 -3H-13V18H-17ZM13 -3H17V18H13Z'), chair=P_('M-12 -19H-7V1H13V5H12V18H8V5H-7V18H-12Z'),
    hay=P_('M-19 -9H19V18H-19Z') + P_('M-19 0H19M-19 9H19M-8 -9V18M8 -9V18', 'none'), fence=P_('M-19 -2H19V2H-19ZM-19 8H19V12H-19Z') + P_('M-16 18V-9L-13 -13L-10 -9V18ZM-3 18V-9L0 -13L3 -9V18ZM10 18V-9L13 -13L16 -9V18Z'),
    log=P_('M-14 -7H13V9H-14A6 8 0 0 1 -14 -7Z') + EL(13, 1, 6, 8, W) + EL(13, 1, 2.5, 3.6, 'none') + P_('M-10 -2H2M-6 4H5', 'none'),
    hen=P_('M-16 -10L-8 2C-4 -2 2 0 6 -4L7 -11C8 -17 16 -17 16 -10V-3C16 9 8 13 0 13C-10 13 -16 6 -16 -10Z') + P_('M9 -15C8 -20 12 -20 12 -17C13 -21 17 -19 15 -14', W) + P_('M16 -10L20 -8L16 -6Z', W) + E_((12, -10, 1.5)) + P_('M-2 13V19H2M5 12V19H9', 'none'),
    sheep=P_('M-10 8V18M8 8V18M-5 9V18M3 9V18', 'none') + P_('M-12 7C-18 6 -18 -2 -13 -3C-14 -10 -6 -12 -3 -9C0 -14 8 -13 9 -8C16 -9 18 0 13 2C15 8 8 10 5 8C1 12 -4 11 -6 8C-8 10 -11 10 -12 7Z') + P_('M-14 -7C-20 -7 -21 3 -16 5C-11 4 -10 -6 -14 -7Z', W) + E_((-16.5, -2, 1.3)),
    cow=P_('M-11 -10C-11 -16 11 -16 11 -10L10 6C10 18 -10 18 -10 6Z') + P_('M-11 -9L-19 -11C-19 -4 -14 -4 -11 -5M11 -9L19 -11C19 -4 14 -4 11 -5', W) + P_('M-7 -14L-10 -20M7 -14L10 -20', 'none') + EL(0, 9, 9, 6, W) + E_((-5, -4, 1.8), (5, -4, 1.8), (-3, 9, 1.3), (3, 9, 1.3)),
    duck=P_('M-17 2C-12 4 -6 2 -3 -2C-7 -9 -2 -17 6 -16C13 -15 14 -8 11 -3C17 3 12 14 0 14C-12 14 -17 9 -17 2Z') + P_('M12 -11L20 -9L12 -6Z', W) + E_((7, -10, 1.6)) + P_('M-8 6C-4 10 2 9 5 5', 'none'),
    pond=P_('M-19 2C-20 -7 -8 -9 0 -8C10 -10 20 -5 19 3C18 11 7 12 -1 11C-11 13 -18 9 -19 2Z') + P_('M-10 0Q-7 -3 -4 0T2 0M-2 6Q1 3 4 6T10 6', 'none'),
    slide=P_('M-14 18V-14H-6V18M-14 -4H-6M-14 6H-6', 'none') + P_('M-6 -14C2 -12 4 14 19 14V18C0 18 -2 -4 -6 -6Z'), boat=P_('M-18 6H18L12 17H-12Z') + P_('M-2 6V-18', 'none') + P_('M-2 -18L13 2H-2Z', W),
    bridge=P_('M-20 12V4C-10 -10 10 -10 20 4V12H13C10 2 -10 2 -13 12Z') + P_('M-13 -2V-9M0 -6V-13M13 -2V-9M-15 -9C-8 -15 8 -15 15 -9', 'none'),
    cave=P_('M-20 18C-19 -4 -10 -17 2 -17C13 -17 19 0 20 18Z') + P_('M-8 18C-8 2 8 2 8 18Z', '#333'), flag=P_('M-10 19V-19', 'none') + P_('M-10 -18H14L8 -10L14 -2H-10Z'),
    bench=P_('M-20 -4H20V2H-20Z') + P_('M-16 2H-11V16H-16ZM11 2H16V16H11Z') + P_('M-20 -14H20V-9H-20ZM-14 -9V-4M14 -9V-4'),
    rocket=P_('M-7 -6H7V12H-7Z') + P_('M0 -20L7 -6H-7Z', W) + C_(0, 1, 3, W) + P_('M-7 4L-14 16H-7ZM7 4L14 16H7Z', W))
ALL = {**{k: v for k, v in IC.items() if k not in ('circle', 'square', 'hat')}, **IC2}
TN = {'party hat': 'hat', 'can': 'tin'}      # the drawing's name (and the tools' name) for a thing that has another name in words
def base(n): return n.split('@')[0].split('/')[0]
def D(n, x, y, z, f='#fff', w=2.4):
    """any picture by its name: a flat shape (triangle/1@30 = look 1, turned 30), a solid or a thing, about z big"""
    b = base(n); b = TN.get(b, b); rot = int(n.split('@')[1]) if '@' in n else 0; v = int(n.split('@')[0].split('/')[1]) if '/' in n else 0
    if b in NS: return S(b, v, rot).draw(x, y, z * (.92 if b not in ('circle',) else .86), fill=f, w=w)
    if b in ('star', 'heart'): return pc(b, x, y, z, f)
    if b in SOL:
        k = SOL[b]; c = None if f == '#fff' else {i: f for i in range(9)} if k in MESH else dict(side=f, flat='#fff'); return solid(k, x, y, z * (.96 if k in MESH else 1.12), col=c, w=w)
    q = z / 40; s = ALL[b].replace('"F"', f'"{f}"'); return f'<g transform="translate({x:g} {y:g}) scale({q:g})" stroke="#111" stroke-width="{w / q:.2f}" stroke-linejoin="round" stroke-linecap="round">{s}</g>'
def curl(x, y, r=40, c=OR):
    """a turn arrow round x, y"""
    return f'<path d="M{x - r * .5:.1f} {y - r * .87:.1f}A{r} {r} 0 0 1 {x + r * .87:.1f} {y - r * .5:.1f}" fill="none" stroke="{c}" stroke-width="4.5"/><path d="M{x + r * .87 + 9:.1f} {y - r * .5 - 6:.1f}L{x + r * .87 - 9:.1f} {y - r * .5 + 4:.1f}L{x + r + 4:.1f} {y - r * .5 + 13:.1f}Z" fill="{c}"/>'
def body(s): return s.split('>', 1)[1].rsplit('</svg>', 1)[0]
def ringed(x, y, r, ry=None): return f'<ellipse cx="{x:g}" cy="{y:g}" rx="{r:g}" ry="{ry or r:g}" fill="none" stroke="{GR}" stroke-width="4.5"/>'
def box_(x, y, w, h, c='#777', dash=True, f='none', sw=2.2): return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="7" fill="{f}" stroke="{c}" stroke-width="{sw}"' + (' stroke-dasharray="7 6"' if dash else '') + '/>'
def g_(x, y, s, k=1): return f'<g transform="translate({x:g} {y:g}) scale({k:g})">{s}</g>'

# ---------------------------------------------------------------- places for 2, 3 or 4 pictures
def at(n, H=0):
    """the places, the size and the height for n pictures: up to 3 in a row, 4 as 2 and 2"""
    if n == 4: return [(60, 44), (160, 44), (60, 130), (160, 130)], 70, 174
    return ([(58, 60), (162, 60)], 88, 120) if n == 2 else ([(38, 48), (110, 48), (182, 48)], 60, 96)
def show(L, hit=(), act='circle', lit=(), extra='', col=None):
    """the pictures; hit = the right ones: with a ring, or in color"""
    P, z, h = at(len(L)); o = ''
    for i, n in enumerate(L):
        f = (col or {}).get(i) or (YE if i in lit else L5 if i in hit and act == 'color' else W); s = n if callable(n) else None
        o += (s(P[i][0], P[i][1], z, f) if s else D(n, *P[i], z, f)) + (ringed(*P[i], min(z * .58, 41)) if i in hit and act == 'circle' else '')
    return svg(h, o + extra)
CVP = lambda a, b, c: ([a, b, c], ['Point to each picture.', 'Say yes or no.', c])

def pick(q, L, hit, names, rule, ans, how, ask, bx, why, act='circle', done=0, tools=(), tn=None, short='', make=None, col=None, two=True):
    """circle or color the right pictures. names = what each one is; rule = how we know; ask = a yes or no question for each; bx = [yes box, no box];
    why = {name: 'It is round'}: said for each one in the Sorter"""
    a, b = show(L), show(L, hit, act, col=col); T = tn or [toolname(n, i) for i, n in enumerate(L)]; do = 'Color' if act == 'color' else 'Circle'; short = short or ans
    t = list(tools) + [asktool(ask, T, list(hit), bx, f'{do} [{short}].', rule.split(' / ')[0], f'We {do.lower()} <b>{short}</b>.', ('Answer:', short), names=names)]
    if two: t.append(boxtool([(T[i], 0 if i in hit else 1, why[names[i]], names[i]) for i in range(len(L))], bx, f'{ask.replace("Is it", "Is each one").replace("Does it", "Does each one")} Look at [each one].', f'{do} [{short}].', rule.split(' / ')[0], f'We {do.lower()} <b>{short}</b>.', ('Answer:', short)))
    cv = make or CVP('Find things like the pictures.', f'Ask: {ask}', f'{do} {ans}.'); return mk(q, how, ans, t[:3], (rule, f'{do} [{short}].'), cv, (a, b), a, b, short, done=done)
COL = ('blue', 'red', 'yellow', 'green')
VOC = {'orange', 'tin', 'drum', 'box', 'button', 'plate', 'coin', 'house', 'palm', 'cat', 'duck', 'cow', 'sheep', 'car', 'fish', 'leaf', 'flower', 'star', 'heart', 'apple', 'cup', 'spoon', 'table', 'door', 'book', 'brick', 'cookie', 'bed', 'hat', 'ball'}
def toolname(n, i=0):
    """the tools' name for a picture; a thing the tools cannot draw is a word card"""
    b = base(n) if not callable(n) else 'x'; b = TN.get(b, b)
    if b in ('circle', 'triangle', 'square', 'rectangle', 'hexagon'): return f'{COL[i % 4]} {b}'
    return 'teddy' if b == 'bear' else b if b in SOL or b in VOC else 'word ' + base(n)

# ---------------------------------------------------------------- draw a line from each one to its place
def lines_(L, R, to, k=0, h=176, zl=50, zr=50, lit=False):
    n = len(L); Y = lambda i, m: h * (i + .5) / m; o = ''.join(f'<path d="M{44 + zl / 2 - 6} {Y(i, n):.0f}L{176 - zr / 2 - 4} {Y(to[i], len(R)):.0f}" stroke="{(BL, OR, GR)[i]}" stroke-width="4.5" stroke-linecap="round"/>' for i in range(k)); c = (LB, LO, HH)
    o += ''.join(f'<circle cx="{74 + zl / 2 - 20}" cy="{Y(i, n):.0f}" r="3.6" fill="#111"/>' for i in range(n)) + ''.join(f'<circle cx="{146 - zr / 2 + 20}" cy="{Y(i, len(R)):.0f}" r="3.6" fill="#111"/>' for i in range(len(R)))
    for i, t in enumerate(L): f = c[i] if i < k else W; o += (t(38, Y(i, n), zl, f) if callable(t) else D(t, 38, Y(i, n), zl, f))
    for j, t in enumerate(R): f = c[to.index(j)] if j in to and to.index(j) < k else W; o += (t(182, Y(j, len(R)), zr, f) if callable(t) else D(t, 182, Y(j, len(R)), zr, f))
    return svg(h, o)
def join(q, L, R, to, nl, nr, how, rule, why, done=0, tl=None, tr=None, tools=(), h=176, z=50, zr=0, head=('Look at', 'Goes with')):
    """nl, nr = their names; why = a reason for each line"""
    ans = ', '.join(f'{a} to {nr[t]}' for a, t in zip(nl, to)); T1 = tl or [toolname(n, i) for i, n in enumerate(L)]; T2 = tr or [toolname(n, i) for i, n in enumerate(R)]; k = dict(h=h, zl=z, zr=zr or z); a, b = lines_(L, R, to, 1 if done else 0, **k), lines_(L, R, to, len(L), **k)      # to finish: 1 line is there
    how = how or [f'Join the {nl[0]}: [[1]] line', f'Join the {nl[1]}.' if len(nl) == 2 else 'Join the others.']
    t = list(tools) + [dict(k='matchline', a=2, b=2, kind_a='counter', kind_b='counter', work=dict(do='join', left=T1, right=T2, to=to, why=why, wh=rule.split(' / ')[0], echo=f'We match <b>{ans}</b>.', eq=ans, done=ans)),
        tabtool(head, [[n, f'{nr[to[i]]}@{i + 1}'] for i, n in enumerate(nl)], [f'Look at [{nl[0]}] first.'] + [w + '.' * (w[-1] != '.') + (f' [{ans}].' if i == len(why) - 1 else '') for i, w in enumerate(why)], ('Match:', ans), rule.split(' / ')[0], f'*{ans}*.')]
    return mk(q, how, ans[0].upper() + ans[1:] + '.', t, (rule, f'I join [{ans}].'), (['Find things like the pictures.', 'Put 2 together.', 'Say why they go together.'], ['Look on the left.', 'Find its partner on the right.', 'Join them with a line.']), (a, b), a, b, ans, done=done)

# ---------------------------------------------------------------- draw it, or any other picture question
def pic(q, a, b, how, ans, short, tools, rule, last, cv, done=0):
    """a drawing of 1 flat shape: the shape tool gets the bare question, it cannot see our picture"""
    return mk(q, how, ans, tools, (rule, last), cv, (a, b), a, b, short, sum_=('What shape is it?', short, f'It is a {short}.') if any(t['k'] == 'shapes2d' for t in tools) else None, done=done)
def lookup(head, rows, say, eq, why, echo): return tabtool(head, rows, say, eq, why, echo)
def number(q, a, b, how, n, thing, rule, nums, done=0, tools=()):
    """count, then circle the number under the picture. a, b = the picture and its answer, without the numbers, at most 126 high"""
    from pa_count import choose
    f = lambda s, h: svg(176, body(s) + choose(nums, h, 152)); W2 = thing if n != 1 else thing[:-1]; a, b = f(a, None), f(b, n)
    return mk(q, how, str(n), list(tools) + [dict(k='counters', n=n), dict(k='tenframe', count=n), dict(k='fingers', n=n)][:3 - len(tools)], (rule, f'There are [{n}] {W2}.'), ([f'Take {n} counters.', 'Put 1 on each part.', f'Count to {n}.'], [f'Draw {n} dots.', f'Count: {upto(n)}.', f'Circle {n}.']), (a, b), a, b, str(n), done=done)
def ch(name, ex, cards, bad, say): return chart(name, ex, cards, bad, f'“{say}”')
def lessons(): return {}
