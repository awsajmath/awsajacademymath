"""Mastery Practice for Pre-K. 2 kinds of problems in a lesson, each front and back: a picture chart and 1 "Finish it" in front,
2 big "On your own" on the back (one plain picture, one where the child draws, colors or circles). The teacher reads the words."""
import random
from pa_steps import follow, begun
from qg_kit import *
from qg_count import *
from qg_shape import ty_ as ty

def pk(slug, types, ex):
    l = lesson(slug, types, ex); follow(slug, types); ktalk(types); ktalk(ex); l.update(grade='PK', cls='gk pk'); return l
def new(O, slug, *T):
    """the problems of a lesson's skill page, one list for each type (skill.py)"""
    ktalk(T); O[slug]['more'] = list(T)
def choose(nums, hit=None, y=150, x0=110):
    """the numbers to pick from; hit = the one with a ring"""
    o = ''
    for i, m in enumerate(nums):
        x = x0 + (i - (len(nums) - 1) / 2) * 52
        if m == hit: o += f'<circle cx="{x:g}" cy="{y}" r="19" fill="{YE}" stroke="{GR}" stroke-width="3"/>'
        o += tx(x, y + 10, m, 28)
    return o
def pickn(k, n, nums, r, done=0):
    """count, then circle the number"""
    sp = spots(n, r, H=122); W = pls(k); f = lambda c: svg(176, things([k] * n, sp, col={i: LB for i in range(n)} if c else None, num={i: i + 1 for i in range(n)} if c else None).split('>', 1)[1].rsplit('</svg>', 1)[0] + choose(nums, n if c else None))
    a, b = f(0), f(1)
    return mk(f'Count the {W}. Circle the number.', [f'Touch and count: [[{one2(n)}]]', f'Circle [[{n}]].'], str(n), [ob(k, n), dict(k='tenframe', count=n), dict(k='fingers', n=n)], (f'I touch each {k} one time. / I count to {n}.', f'There are [{n}] {W}.'), CV(n, W), (a, b), a, b, str(n), done=done)
def chPick(k, n, nums, r):
    sp = spots(n, r); W = pls(k); f = lambda m: things([k] * n, sp, col={i: LB for i in range(m)}, num={i: i + 1 for i in range(m)})
    return chart(f'Count the {W}', f'How many {W}?', [('Touch', 'Say {r:1}.', f(1)), ('Count', f'{{r:{one2(n)}}}', f(n)), ('Circle', f'The last number is {{y:{n}}}.', svg(130, choose(nums, n, 65)))], 'Touch each one <b>1 time</b>.', f'“There are {n} {W}.”')
def chOut(k, c, n):
    W = pls(k); sp = rows([k] * n, 0, 112, y0=6, x0=6, W=208); f = lambda m, h=0: things([k] * n, sp, z=33, col={i: YE for i in range(m)}, num={i: i + 1 for i in range(m)}, post=hoop(sp, c) if h else '')
    return chart(f'Find {c}', f'Circle {c} {W}.', [('Touch', 'Say {r:1}.', f(1)), (f'Stop at {c}', f'{{r:{one2(c)}}}', f(c)), ('Circle', f'Circle the {{y:{c}}}.', f(c, 1))], f'Do not count them all. <b>Stop</b> at {c}.', f'“Stop. I have {c}.”')
def lessons():
    O = {}; s = 'pk-find-6-7-and-8'; r = random.Random(s); N = [6, 7, 8]
    O[s] = pk(s, [ty('Count and circle the number', chPick('apple', 7, N, r), [pickn('star', 6, N, r, 1)], [pickn('fish', 8, N, r), drawn('ball', 7)]),
                  ty('Find 6, 7 and 8', chOut('leaf', 6, 10), [circ('ball', 7, 10, 1)], [circ('car', 6, 10), circ('apple', 8, 10)])], [pickn('flower', 7, N, r)])
    # the skill page (skill.py): new problems for each type
    new(O, s, [pickn('car', 7, N, r), drawn('ball', 6)], [circ('star', 7, 10), circ('leaf', 8, 10)])
    return O
