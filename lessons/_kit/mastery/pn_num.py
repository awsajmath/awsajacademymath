"""Mastery Practice for Pre-K: count, find, show and see numbers. The pictures and the problem makers are in pn_kit.py."""
from pn_kit import *

one = lambda *a, **k: one_(*a, **k)[0]
def dotsup(a, b, n=None, done=0):
    """2 plates: draw a dots and b dots"""
    n = a + b; f = lambda c: svg(130, g_(0, 10, disp(('p', a if c else 0), 106, 106, a)) + g_(114, 10, disp(('p', b if c else 0), 106, 106, b).replace(LB, LO)))
    return dr(f'Draw {a} dots here. Draw {pl(b, "dot")} there.' if a > 1 else f'Draw 1 dot here. Draw {pl(b, "dot")} there.', f(0), f(1), n, 'dot', [f'Draw [[{a}]] and [[{b}]].', f'In all: [[{n}]]'], (f'I draw {a} and {b}.', f'{a} and {b} make [{n}].'), [dict(k='partwhole', whole='?', parts=[a, b], answer=n), dict(k='tenframe', count=a, count2=b)], done, f'{pl(a, "dot")} and {pl(b, "dot")}. That is {n} in all.', (f'{a} + {b} = ?', str(n), f'{a} and {b} make {n}.'))
def two_col(k, a, b, done=0):
    """color a in red and b in blue"""
    n = a + b; per = 5 if n > 8 else n if n < 6 else -(-n // 2); sp = rows([k] * n, 0, 118, per=per, x0=6, y0=4, W=208); f = lambda c: things([k] * n, sp, z=38, col={i: '#F29B94' if i < a else B5 for i in range(n)} if c else None)
    return begun(dr(f'Color {a} red. Color {b} blue.', f(0), f(1), n, k, [f'Color [[{a}]] red and [[{b}]] blue.', f'In all: [[{n}]]'], (f'I color {a} red and {b} blue.', f'{a} and {b} make [{n}].'), [dict(k='partwhole', whole='?', parts=[a, b], answer=n), dict(k='tenframe', count=a, count2=b)], done, f'{a} red and {b} blue. That is {n} in all.', (f'{a} + {b} = ?', str(n), f'{a} and {b} make {n}.')), things([k] * n, sp, z=38, col={i: '#F29B94' for i in range(a)}), done)
def chTwo(k, a, b):
    n = a + b; sp = rows([k] * n, 0, 118, per=5 if n > 8 else n if n < 6 else -(-n // 2), x0=6, y0=4, W=208); f = lambda p, q: things([k] * n, sp, z=38, col={i: '#F29B94' if i < p else B5 for i in range(q)})
    return chart('Color 2 parts', f'Color {a} red. Color {b} blue.', [('Color red', f'{{r:{a} red}}', f(a, a)), ('Color blue', f'{{b:{b} blue}}', f(a, n)), ('Say how many', f'{{y:{n}}} in all.', svg(130, choose([n], n, 65)))], 'Color <b>all</b> of them.', f'“{a} and {b} make {n}.”')

def lessons():
    O = {}
    def L(s, a, b, ex): O[s] = pk(s, [ty(*a), ty(*b)], [ex])
    N = [1, 2, 3]
    L('pk-find-1-2-and-3', ('Count and circle the number', chPick(('t', 'apple', 3), N), [pick(('t', 'car', 2), N, done=1)], [pick(('t', 'fish', 3), N), color('cup', 1, 3)]),
      ('Find 1, 2 and 3', chRing('Find 2', 'Which picture shows 2?', [('t', 'star', 3), ('t', 'ball', 2)], 2), [ring('Circle 3 stars.', [('t', 'star', 3), ('t', 'star', 1)], 3, done=1)], [ring('Circle 1 bird.', [('t', 'bird', 2), ('t', 'bird', 3), ('t', 'bird', 1)], 1), match_([('t', 'apple', 2), ('t', 'leaf', 3), ('t', 'flower', 1)], [1, 2, 3])]), pick(('t', 'flower', 2), N))
    N = [3, 4, 5]
    L('pk-find-4-and-5', ('Count and circle the number', chPick(('t', 'apple', 4), N), [pick(('t', 'car', 5), N, done=1)], [pick(('t', 'bird', 4), N), color('ball', 5, 6)]),
      ('Find 4 and 5', chRing('Find 5', 'Which picture shows 5?', [('t', 'star', 4), ('t', 'star', 5)], 5), [ring('Circle 4 fish.', [('t', 'fish', 4), ('t', 'fish', 3)], 4, done=1)], [ring('Circle 5 cups.', [('t', 'cup', 3), ('t', 'cup', 5), ('t', 'cup', 4)], 5), color('leaf', 4, 6)]), pick(('t', 'cookie', 5), N))
    N = [8, 9, 10]
    L('pk-find-9-and-10', ('Count and circle the number', chPick(('t', 'apple', 9), N), [pick(('t', 'star', 10), N, done=1)], [pick(('t', 'fish', 9), N), color('ball', 9, 10)]),
      ('Find 9 and 10', chRing('Find 10', 'Which ten frame shows 10?', [('F', 9), ('F', 10)], 10, True), [ring('Circle 9 counters.', [('F', 9), ('F', 8)], 9, True, 1)], [ring('Circle 10 counters.', [('F', 9), ('F', 8), ('F', 10)], 10, True), match_([('F', 10), ('F', 9)], [9, 10])]), pick(('t', 'flower', 10), N))
    N = [0, 1, 2]
    L('pk-find-0-to-5', ('Count and circle the number', chPick(('t', 'ball', 3), [2, 3, 4]), [pick(('t', 'bird', 4), [3, 4, 5], done=1)], [pick(('p', 0), N), color('apple', 2, 5)]),
      ('Find the number', chRing('Find 0', 'Which plate has 0 dots?', [('p', 3), ('p', 0)], 0), [ring('Circle 5 dots.', [('p', 5), ('p', 4)], 5, done=1)], [ring('Circle the plate with 0 dots.', [('p', 1), ('p', 0), ('p', 2)], 0), match_([('p', 5), ('p', 1), ('p', 0)], [0, 5, 1])]), pick(('t', 'fish', 5), [3, 4, 5]))
    L('pk-introduce-zero', ('Find zero', chRing('Find zero', 'Which plate has zero cookies?', [('o', 'cookie', 2), ('o', 'cookie', 0)], 0), [ring('Circle zero fish.', [('o', 'fish', 0), ('o', 'fish', 3)], 0, done=1)], [ring('Circle zero apples.', [('o', 'apple', 1), ('o', 'apple', 4), ('o', 'apple', 0)], 0), match_([('p', 2), ('p', 0)], [0, 2])]),
      ('How many now?', chPick(('p', 0), N, 'Say zero'), [pick(('f', 0), N, done=1)], [pick(('o', 'apple', 0), [2, 0, 1]), None]), pick(('b', 0), [0, 1, 3]))
    s = 'pk-introduce-zero'
    k, n = 'ball', 3; f = lambda c: svg(176, ''.join(ic(k, 40 + i * 70, 56, 50) + (f'<path d="M{18 + i * 70} 34L{62 + i * 70} 78M{62 + i * 70} 34L{18 + i * 70} 78" stroke="{RE}" stroke-width="5" stroke-linecap="round"/>' if c else '') for i in range(n)) + choose([0, 1, 3], 0 if c else None))
    O[s]['types'][1]['own'][1] = mk('3 balls. Cross them all out. How many now?', ['Cross out [[3]] balls.', 'There is [[nothing]]. Circle [[0]].'], '0', [dict(k='partwhole', whole=3, parts=[3, '?'], answer=0), dict(k='numberline', **{'from': 0}, to=5, step=1, jumps=[[3, 0, '−3']])], ('I take them all away.', 'Now there are [0] balls.'), (['Put out 3 counters.', 'Take all 3 away.', 'Say: zero.'], ['Draw 3 dots.', 'Cross out all 3.', 'Say: zero.']), (f(0), f(1)), f(0), f(1), '0', sum_=('3 − 3 = ?', '0', 'There are 0 balls now.'))
    # show a number
    N = [1, 2, 3]
    L('pk-represent-1-2-and-3', ('Count and circle the number', chPick(('t', 'cup', 2), N), [pick(('t', 'banana', 3), N, done=1)], [pick(('f', 2), N), color('spoon', 3, 4)]),
      ('Show 1, 2 and 3', chDraw('ball', 3), [draw1('apple', 2, 1)], [ring('Circle 3 counters.', [('f', 2), ('f', 3), ('f', 1)], 3, True), draw1('spoon', 1)]), frame_(3, 'f'))
    N = [3, 4, 5]
    L('pk-represent-4-and-5', ('Count and circle the number', chPick(('t', 'leaf', 5), N), [pick(('t', 'fish', 4), N, done=1)], [pick(('f', 5), N), color('box', 4, 5)]),
      ('Show 4 and 5', chFill(5, 'f'), [frame_(4, 'f', done=1)], [match_([('p', 5, 1), ('p', 4, 1)], [('f', 4), ('f', 5)]), drawn('ball', 5)]), plate(4))
    L('pk-represent-0-to-5', ('Count and circle the number', chPick(('f', 4), [3, 4, 5]), [pick(('t', 'apple', 3), [2, 3, 4], done=1)], [pick(('f', 0), [0, 1, 2]), match_([('f', 2), ('t', 'star', 5), ('p', 4)], [4, 2, 5])]),
      ('Show a number', chFill(3, 'f'), [frame_(5, 'f', done=1)], [ring('Circle 1 counter.', [('f', 0), ('f', 1), ('f', 3)], 1, True), drawn('ball', 4)]), frame_(2, 'f'))
    N = [6, 7, 8]
    L('pk-represent-6-7-and-8', ('Count on a ten frame', chPick(('F', 7), N), [pick(('F', 6), N, done=1)], [pick(('F', 8), N), match_([('d', 5, 3), ('d', 5, 1)], [('F', 6), ('F', 8)])]),
      ('Show 6, 7 and 8', chFill(8), [frame_(7, done=1)], [ring('Circle 7 counters.', [('F', 6), ('F', 8), ('F', 7)], 7, True), frame_(8, a=5)]), frame_(6))
    N = [8, 9, 10]
    L('pk-represent-9-and-10', ('Count and circle the number', chPick(('F', 10), N), [pick(('F', 9), N, done=1)], [pick(('c', 10), N), match_([('d', 5, 4), ('d', 5, 5)], [10, 9])]),
      ('Show 9 and 10', chFill(9), [frame_(10, done=1)], [ring('Circle 9 cubes.', [('c', 10), ('c', 9), ('c', 8)], 9, True), drawn('ball', 10)]), frame_(9))
    # see how many
    Q = 'Look at the dots. Circle the number.'; N = [1, 2, 3]
    L('pk-subitise-1-2-and-3', ('See how many', chPick(('p', 3), N, 'See 1, 2 and 3', True), [pick(('p', 2), N, Q, 1, True)], [pick(('p', 3, 1), N, Q, see=True), plate(1)]),
      ('Find the dots', chRing('Find 2', 'Which plate has 2 dots?', [('p', 1), ('p', 2)], 2), [ring('Circle 3 dots.', [('p', 2, 1), ('p', 3)], 3, done=1)], [ring('Circle 2 dots.', [('p', 3), ('p', 2, 1), ('p', 1)], 2), plate(3)]), pick(('p', 2, 1), N, Q, see=True))
    N = [3, 4, 5]
    L('pk-subitise-4-and-5', ('See how many', chPick(('p', 5), N, 'See 4 and 5', True), [pick(('p', 4), N, Q, 1, True)], [pick(('p', 5, 1), N, Q, see=True), plate(4, v=1)]),
      ('Find the dots', chRing('Find 4', 'Which plate has 4 dots?', [('p', 5), ('p', 4)], 4), [ring('Circle 5 dots.', [('p', 5), ('p', 3)], 5, done=1)], [ring('Circle 4 dots.', [('p', 5, 1), ('p', 3, 1), ('p', 4, 1)], 4), plate(5)]), pick(('p', 4, 1), N, Q, see=True))
    L('pk-subitise-0-to-5', ('See how many', chPick(('p', 4), [2, 3, 4], 'See how many', True), [pick(('p', 3), [2, 3, 4], Q, 1, True)], [pick(('p', 0), [0, 1, 2], Q, see=True), plate(2)]),
      ('Match the dots', chRing('Find 1', 'Which plate has 1 dot?', [('p', 2), ('p', 1)], 1), [ring('Circle 4 dots.', [('p', 4, 1), ('p', 5)], 4, done=1)], [ring('Circle 5 dots.', [('p', 4), ('p', 5, 1), ('p', 3)], 5), match_([('p', 3, 1), ('p', 1), ('p', 5)], [5, 3, 1])]), pick(('p', 5), [3, 4, 5], Q, see=True))
    Q = 'How many in all? Circle the number.'
    L('pk-conceptual-subitising-to-5', ('See 2 parts', chPick(('d', 2, 1), [2, 3, 4], 'See 2 parts'), [pick(('d', 3, 1), [3, 4, 5], Q, 1)], [pick(('d', 2, 3), [3, 4, 5], Q), dotsup(1, 1)]),
      ('Make 2 parts', chTwo('ball', 2, 2), [two_col('circle', 1, 2, 1)], [ring('Circle 5 dots.', [('d', 2, 2), ('d', 1, 4)], 5, True), two_col('star', 3, 2)]), pick(('d', 1, 3), [3, 4, 5], Q))
    N = [6, 7, 8]
    L('pk-conceptual-subitising', ('See 2 parts', chPick(('d', 5, 1), N, 'Find the parts'), [pick(('d', 5, 2), N, Q, 1)], [pick(('d', 4, 4), N, Q), dotsup(4, 2)]),
      ('Make 2 parts', chTwo('circle', 4, 3), [two_col('ball', 5, 3, 1)], [ring('Circle 7 dots.', [('d', 3, 3), ('d', 4, 3)], 7, True), two_col('star', 3, 3)]), pick(('d', 5, 3), N, Q))
    N = [8, 9, 10]
    L('pk-conceptual-subitising-to-10', ('See 2 parts', chPick(('d', 5, 3), [7, 8, 9], 'Find the parts'), [pick(('d', 3, 3), [5, 6, 7], Q, 1)], [pick(('d', 4, 5), N, Q), dotsup(5, 5)]),
      ('Make 2 parts', chTwo('circle', 5, 4), [two_col('ball', 5, 2, 1)], [ring('Circle 8 dots.', [('d', 6, 1), ('d', 6, 2)], 8, True), two_col('star', 6, 4)]), pick(('d', 6, 3), N, Q))
    # 1 more, 1 less
    L('pk-1-more', ('1 more', chOne('apple', 3, 1), [one('fish', 2, 1, done=1)], [oneof(3, 1, [2, 4, 5]), one('ball', 4, 1)]), ('Draw 1 more', chDots(2, 1), [onedots(1, 1, 1)], [track_([1, 2, 3, 4, 5], 5, q='What is 1 more than 4?'), onedots(2, 1)]), one('flower', 1, 1))
    L('pk-1-less', ('1 less', chOne('fish', 4, -1, '1 swims away.'), [one('car', 3, -1, '1 drives away.', 1)], [oneof(2, -1, [3, 1, 4]), one('ball', 5, -1)]), ('Draw 1 less', chDots(3, -1), [onedots(4, -1, 1)], [oneof(5, -1, [4, 2, 3]), onedots(3, -1)]), one('bird', 2, -1, '1 flies away.'))
    # beyond 10
    N = [11, 12, 13]
    L('pk-build-numbers-beyond-10-10-13', ('Count 10 and more', chPick(('G', 12), N, '10 and some more'), [pick(('G', 11), N, done=1)], [pick(('G', 13), N), match_([('G', 12), ('G', 10)], [10, 12])]),
      ('Build 11, 12 and 13', chFill(13, 'G', 10), [frame_(12, 'G', 10, 1)], [ring('Circle 13 dots.', [('G', 11), ('G', 13)], 13, True), frame_(13, 'G', 11)]), frame_(11, 'G', 10))
    L('pk-build-numbers-beyond-10-14-20', ('Count 10 and more', chPick(('c', 14), [13, 14, 15], '10 and some more'), [pick(('c', 16), [15, 16, 17], done=1)], [pick(('c', 19), [18, 19, 20]), None]),
      ('Build numbers to 20', chFill(15, 'G', 10), [frame_(17, 'G', 10, 1)], [ring('Circle 18 blocks.', [('c', 15), ('c', 18)], 18, True), frame_(20, 'G', 16)]), pick(('c', 15), [14, 15, 16]))
    def colc(n, done=0, tot=20): e, b = (svg(130, disp(('c', c, tot), H=130, m=c)) for c in (0, n)); return dr(f'Count and color {n} blocks.', e, b, n, 'block', ['Color the top row: [[10]]', f'Color [[{n - 10}]] more.'] if n < 20 else ['Color 2 rows: [[20]]', f'Color [[{n - 20}]] more.'], (f'A full row is 10. / I count on to {n}.', f'I color [{n}] blocks.'), [dict(k='tenframe', count=n), dict(k='rekenrek', n=n)] if n <= 20 else over20(n), done)
    O['pk-build-numbers-beyond-10-14-20']['types'][0]['own'][1] = colc(14)
    P13 = [10, 11, 12, 13]
    L('pk-continue-patterns-beyond-10-10-13', ('What comes next?', chTrack([9, 10, 11], 11), [track_([10, 11, 12], 12, done=1)], [track_([8, 9, 10], 10), track_(P13, 13, q='Color the number after 12.', col=True)]),
      ('Find the missing number', chTrack(P13, 12), [track_(P13, 11, done=1)], [track_([11, 12, 13], 12, [13, 11, 12]), frame_(12, 'G', 11, q='What comes after 11? Draw it.')]), track_([11, 12, 13], 13, [11, 12, 13]))
    L('pk-continue-patterns-beyond-10-14-20', ('What comes next?', chTrack([14, 15, 16], 16), [track_([13, 14, 15], 15, done=1)], [track_([17, 18, 19], 19), track_([14, 15, 16, 17], 17, q='Color the number after 16.', col=True)]),
      ('Find the missing number', chTrack([15, 16, 17, 18], 17), [track_([17, 18, 19, 20], 18, done=1)], [track_([13, 14, 15, 16], 14), frame_(16, 'G', 15, q='What comes after 15? Draw it.')]), track_([18, 19, 20], 20, [18, 19, 20]))
    L('pk-verbal-counting-beyond-20', ('What comes next?', chTrack([21, 22, 23], 23), [track_([20, 21, 22], 22, done=1)], [track_([24, 25, 26], 26), track_([23, 24, 25, 26], 24, q='Color the number after 23.', col=True)]),
      ('Count past 20', chPick(('c', 22), [21, 22, 23], 'Count past 20'), [pick(('c', 21), [20, 21, 22], done=1)], [pick(('c', 25), [24, 25, 26]), colc(23, 0, 30)]), track_([25, 26, 27], 27))
    L('pk-verbal-counting-patterns', ('What comes after 9?', chTrack([18, 19, 20], 20), [track_([28, 29, 30], 30, [29, 30, 40], done=1)], [track_([38, 39, 40], 40, [30, 40, 50]), track_([18, 19, 20, 21], 20, q='Color the number after 19.', col=True)]),
      ('Find the missing number', chTrack([21, 22, 23, 24], 23), [track_([31, 32, 33, 34], 33, done=1)], [track_([19, 20, 21, 22], 21), track_([26, 27, 28, 29], 28, q='Color the number after 27.', col=True)]), track_([29, 30, 31], 31))
    # compare
    R = lambda k, n, w=10: ('r', k, n, w)
    L('pk-compare-amounts', ('Find more', chCmp_([R('apple', 5, 6), R('ball', 3, 6)]), [cmp_([R('car', 2, 6), R('fish', 4, 6)], done=1)], [cmp_([('t', 'star', 6), ('t', 'star', 3)], stack=False), None]),
      ('Find fewer', chCmp_([R('cup', 5, 6), R('leaf', 2, 6)], 'fewer'), [cmp_([R('bird', 3, 6), R('flower', 6, 6)], 'fewer', done=1)], [cmp_([('t', 'fish', 4), ('t', 'fish', 1)], 'fewer', stack=False), each1(3, 'bear', 'ball')]), cmp_([R('spoon', 5, 6), R('cup', 6, 6)]))
    p = more(4, 'cup', 2, 'spoon'); p['prompt'] = 'Draw lines. Circle the row with more.'; a, b = p['fig']; o_ = f'<rect x="3" y="4" width="214" height="44" rx="14" fill="none" stroke="{RE}" stroke-width="3"/>'; p['key'] = p['fig'][1] = b.replace('</svg>', o_ + '</svg>'); O['pk-compare-amounts']['types'][0]['own'][1] = p
    def dmore(n, d, done=0):
        a_ = n + d; mo = 'more' if d > 0 else 'fewer'; f = lambda c: svg(150, disp(('F', n), H=70, m=n if c else 0) + g_(0, 78, disp(('F', a_ if c else 0), H=70, m=a_).replace(LB, LO)))
        T = '+' if d > 0 else '−'; w = 'more' if d > 0 else 'less'
        return mk(f'Draw {mo} counters than this.', [f'I see [[{n}]].', f'1 {w}: draw [[{a_}]].'], f'any number {w} than {n}. {a_} is one way.', [dict(k='numberline', **{'from': 0}, to=10, step=1, jumps=[[n, a_, f'{T}1']]), dict(k='partwhole', whole='?', parts=[n, 1], answer=a_) if d > 0 else dict(k='partwhole', whole=n, parts=[1, '?'], answer=a_)], (f'I see {n}. / I need {mo}.', f'1 {w} is [{a_}]. I draw {a_}.'), CV(a_, 'counters'), (f(0), f(1)), f(0), f(1), str(a_), sum_=(f'{n} {T} 1 = ?', str(a_), f'I draw {a_}.'), done=done)
    L('pk-compare-numbers-to-10', ('Find more', chCmp_([('t', 'ball', 6), ('t', 'star', 8)], stack=False), [cmp_([('t', 'apple', 9), ('t', 'leaf', 7)], stack=False, done=1)], [cmp_([('t', 'fish', 5), ('t', 'car', 8)], stack=False), dmore(8, 1)]),
      ('Find fewer', chCmp_([('F', 9), ('F', 6)], 'fewer'), [cmp_([('F', 7), ('F', 10)], 'fewer', done=1)], [cmp_([('F', 8), ('F', 6)], 'fewer'), dmore(7, -1)]), cmp_([('t', 'flower', 10), ('t', 'cookie', 9)], stack=False))
    N = [8, 9, 10]
    L('pk-make-arrangements-of-10', ('Find 10', chPick(('d', 5, 5), N, '5 and 5 make 10'), [pick(('d', 6, 4), N, Q, 1)], [ring('Circle 10 dots.', [('d', 4, 4), ('d', 8, 2)], 10, True), drawn('dot', 10)]),
      ('Make 10', chFill(10, 'F', 8), [frame_(10, 'F', 7, 1)], [ring('Circle 10 counters.', [('F', 10), ('F', 9)], 10, True), frame_(10, 'F', 4)]), frame_(10, 'F', 6))
    # deepen understanding: marbles, legs, 2 tanks
    def boxs(n, tot, done=0):
        f = lambda c: svg(156, g_(0, 0, disp(('b', n), H=96, m=n if c else 0)) + ''.join(cube_(110 - tot * 13 + i * 26, 118, 26, LO if c and i < n else '#fff') for i in range(tot))); return dr('Count the marbles. Color 1 box for each.', f(0), f(1), n, 'box', [f'Count the marbles: [[{cn(n)}]]', f'Color [[{n}]] boxes.'], ('1 marble, 1 box.', f'I color [{n}] boxes.'), done=done)
    def legs(k, tot, done=0):
        n = 2 * k; f = lambda c: svg(160, ''.join(ic('chick', 110 + (i - (k - 1) / 2) * 73, 50, 68, LB if c else '#fff') for i in range(k)) + ''.join(cube_(110 - tot * 13 + i * 26, 120, 26, LO if c and i < n else '#fff') for i in range(tot))); return dr('Count the legs. Color 1 box for each leg.', f(0), f(1), n, 'box', [f'Count the legs: [[{cn(n)}]]', f'Color [[{n}]] boxes.'], (f'Each bird has 2 legs. / I count {n} legs.', f'I color [{n}] boxes.'), done=done)
    def tanks(k, a, b, nums, done=0):
        f = lambda c: svg(176, ''.join(f'<rect x="{4 + j * 110}" y="4" width="102" height="116" rx="8" fill="#fff" stroke="#222" stroke-width="2"/>' + g_(9 + j * 110, 9, disp(('t', k, m), 92, 106, m if c else 0).replace(LB, (LB, LO)[j])) for j, m in enumerate((a, b))) + choose(nums, a + b if c else None)); n = a + b; W = pls(k)
        return mk(f'Count all the {W}. Circle the number.', [f'I see [[{a}]] and [[{b}]].', f'Circle [[{n}]].'], str(n), [dict(k='partwhole', whole='?', parts=[a, b], answer=n), dict(k='tenframe', count=a, count2=b)], (f'I see {a} and {b}.', f'There are [{n}] {W} in all.'), CV(n, W), (f(0), f(1)), f(0), f(1), str(n), sum_=(f'{a} + {b} = ?', str(n), f'There are {n} {W} in all.'), done=done)
    L('pk-deepen-understanding', ('Count and show', chPick(('b', 5), [4, 5, 6]), [pick(('b', 6), [5, 6, 7], done=1)], [tanks('fish', 4, 3, [6, 7, 8]), legs(2, 6)]),
      ('Find the most', chCmp_([('b', 3), ('b', 5)], stack=True, title='Find more marbles'), [cmp_([('b', 4), ('b', 2)], done=1)], [cmp_([('t', 'apple', 5), ('t', 'apple', 3), ('t', 'apple', 7)], q='Circle the group with the most.', stack=False), boxs(7, 8)]), legs(3, 8))
    # the skill page (skill.py): new problems for each type
    N, Q = [1, 2, 3], 'Look at the dots. Circle the number.'; A = 'How many in all? Circle the number.'; m = lambda s, *T: new(O, s, *T)
    m('pk-find-1-2-and-3', [pick(('t', 'ball', 1), N), color('star', 2, 4)], [ring('Circle 2 cups.', [('t', 'cup', 3), ('t', 'cup', 1), ('t', 'cup', 2)], 2), match_([('t', 'spoon', 3), ('t', 'car', 1), ('t', 'ball', 2)], [2, 3, 1])])
    N = [3, 4, 5]
    m('pk-find-4-and-5', [pick(('t', 'flower', 5), N), color('car', 4, 5)], [ring('Circle 4 apples.', [('t', 'apple', 5), ('t', 'apple', 4), ('t', 'apple', 3)], 4), color('star', 5, 6)])
    N = [8, 9, 10]
    m('pk-find-9-and-10', [pick(('t', 'leaf', 9), N), color('star', 10, 10)], [ring('Circle 9 counters.', [('F', 10), ('F', 9), ('F', 8)], 9, True), match_([('F', 9), ('F', 8), ('F', 10)], [8, 10, 9])])
    m('pk-find-0-to-5', [pick(('t', 'star', 2), [1, 2, 3]), color('car', 3, 5)], [ring('Circle 4 dots.', [('p', 5), ('p', 4), ('p', 3)], 4), match_([('p', 2), ('p', 0), ('p', 4)], [4, 2, 0])])
    m('pk-introduce-zero', [ring('Circle zero stars.', [('o', 'star', 2), ('o', 'star', 0), ('o', 'star', 1)], 0), match_([('p', 0), ('p', 3), ('p', 1)], [1, 0, 3])], [pick(('o', 'cookie', 0), [1, 0, 2]), pick(('o', 'fish', 0), [0, 2, 3])])
    N = [1, 2, 3]
    m('pk-represent-1-2-and-3', [pick(('t', 'leaf', 1), N), color('apple', 3, 5)], [ring('Circle 2 counters.', [('f', 3), ('f', 1), ('f', 2)], 2, True), draw1('ball', 3)])
    N = [3, 4, 5]
    m('pk-represent-4-and-5', [pick(('t', 'apple', 5), N), color('cup', 5, 6)], [match_([('p', 4, 1), ('p', 3), ('p', 5, 1)], [('f', 5), ('f', 4), ('f', 3)]), drawn('star', 4)])
    m('pk-represent-0-to-5', [pick(('t', 'ball', 5), [3, 4, 5]), match_([('t', 'cup', 1), ('f', 5), ('p', 3)], [3, 1, 5])], [ring('Circle 4 counters.', [('f', 4), ('f', 5), ('f', 2)], 4, True), drawn('star', 3)])
    N = [6, 7, 8]
    m('pk-represent-6-7-and-8', [pick(('d', 5, 2), N), match_([('F', 7), ('F', 8), ('F', 6)], [8, 6, 7])], [ring('Circle 8 counters.', [('F', 7), ('F', 8), ('F', 6)], 8, True), frame_(7, a=5)])
    N = [8, 9, 10]
    m('pk-represent-9-and-10', [pick(('c', 9), N), match_([('F', 10), ('F', 8), ('F', 9)], [9, 10, 8])], [ring('Circle 10 cubes.', [('c', 9), ('c', 10), ('c', 8)], 10, True), drawn('star', 9)])
    N = [1, 2, 3]
    m('pk-subitise-1-2-and-3', [pick(('p', 1), N, Q, see=True), plate(2, v=1)], [ring('Circle 1 dot.', [('p', 2), ('p', 1), ('p', 3)], 1), match_([('p', 3, 1), ('p', 1), ('p', 2)], [2, 3, 1])])
    N = [3, 4, 5]
    m('pk-subitise-4-and-5', [pick(('p', 3), N, Q, see=True), plate(3)], [ring('Circle 5 dots.', [('p', 4), ('p', 5, 1), ('p', 3)], 5), match_([('p', 4, 1), ('p', 5), ('p', 3, 1)], [5, 3, 4])])
    m('pk-subitise-0-to-5', [pick(('p', 2), [1, 2, 3], Q, see=True), plate(3, v=1)], [ring('Circle 3 dots.', [('p', 2), ('p', 4), ('p', 3, 1)], 3), match_([('p', 4), ('p', 0), ('p', 2, 1)], [2, 4, 0])])
    m('pk-conceptual-subitising-to-5', [pick(('d', 1, 4), [3, 4, 5], A), dotsup(2, 1)], [ring('Circle 4 dots.', [('d', 3, 2), ('d', 2, 2)], 4, True), two_col('ball', 1, 3)])
    N = [6, 7, 8]
    m('pk-conceptual-subitising', [pick(('d', 3, 4), N, A), dotsup(5, 1)], [ring('Circle 6 dots.', [('d', 5, 2), ('d', 4, 2)], 6, True), two_col('ball', 5, 2)])
    N = [8, 9, 10]
    m('pk-conceptual-subitising-to-10', [pick(('d', 5, 5), N, A), dotsup(5, 4)], [ring('Circle 9 dots.', [('d', 5, 4), ('d', 5, 5)], 9, True), two_col('circle', 5, 3)])
    m('pk-1-more', [oneof(2, 1, [3, 1, 4]), one('star', 3, 1)], [track_([1, 2, 3, 4, 5], 4, q='What is 1 more than 3?'), onedots(4, 1)])
    m('pk-1-less', [oneof(3, -1, [2, 4, 1]), one('star', 4, -1)], [oneof(4, -1, [5, 3, 2]), onedots(2, -1)])
    N = [11, 12, 13]
    m('pk-build-numbers-beyond-10-10-13', [pick(('c', 12), N), match_([('G', 11), ('G', 13)], [13, 11])], [ring('Circle 12 dots.', [('G', 12), ('G', 13)], 12, True), frame_(13, 'G', 10)])
    m('pk-build-numbers-beyond-10-14-20', [pick(('c', 18), [17, 18, 19]), colc(16)], [ring('Circle 15 blocks.', [('c', 15), ('c', 17)], 15, True), frame_(19, 'G', 15)])
    m('pk-continue-patterns-beyond-10-10-13', [track_([9, 10, 11, 12], 12), track_(P13, 11, q='Color the number after 10.', col=True)], [track_([9, 10, 11], 10, [11, 10, 12]), frame_(13, 'G', 12, q='What comes after 12? Draw it.')])
    m('pk-continue-patterns-beyond-10-14-20', [track_([16, 17, 18], 18), track_([13, 14, 15, 16], 15, q='Color the number after 14.', col=True)], [track_([16, 17, 18, 19], 17), frame_(15, 'G', 14, q='What comes after 14? Draw it.')])
    m('pk-verbal-counting-beyond-20', [track_([22, 23, 24], 24), track_([26, 27, 28, 29], 28, q='Color the number after 27.', col=True)], [pick(('c', 24), [23, 24, 25]), colc(22, 0, 30)])
    m('pk-verbal-counting-patterns', [track_([48, 49, 50], 50, [40, 50, 60]), track_([28, 29, 30, 31], 30, q='Color the number after 29.', col=True)], [track_([36, 37, 38, 39], 37), track_([41, 42, 43, 44], 43, q='Color the number after 42.', col=True)])
    m('pk-compare-amounts', [cmp_([R('star', 3, 6), R('leaf', 5, 6)]), cmp_([('t', 'ball', 2), ('t', 'ball', 5)], stack=False)], [cmp_([R('apple', 4, 6), R('cup', 1, 6)], 'fewer'), cmp_([('t', 'car', 5), ('t', 'car', 3)], 'fewer', stack=False)])
    m('pk-compare-numbers-to-10', [cmp_([('t', 'star', 9), ('t', 'cup', 6)], stack=False), dmore(6, 1)], [cmp_([('F', 7), ('F', 9)], 'fewer'), dmore(9, -1)])
    N = [8, 9, 10]
    m('pk-make-arrangements-of-10', [ring('Circle 10 dots.', [('d', 7, 3), ('d', 6, 3)], 10, True), pick(('d', 5, 4), N, A)], [frame_(10, 'F', 8), frame_(10, 'F', 3)])
    m('pk-deepen-understanding', [tanks('star', 3, 2, [4, 5, 6]), pick(('b', 7), [6, 7, 8])], [cmp_([('t', 'star', 4), ('t', 'star', 8), ('t', 'star', 6)], q='Circle the group with the most.', stack=False), boxs(5, 8)])
    return O
