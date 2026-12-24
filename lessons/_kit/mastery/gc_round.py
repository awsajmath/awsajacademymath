"""Mastery Practice: rounding to the nearest 10, 100, 1,000 and whole number, Grades 3 and 4 (7 lessons), made with place.py's rounding."""
from place import R, rnd, rch, rright, rchR
from gc_base import Mk


def whole(lo, hi, e, st=1): return lambda r: (r.randrange(lo // st, hi // st) * st, 0, e)
def dec(lo, hi, p): return lambda r: (r.randrange(lo * 10 ** p, hi * 10 ** p), p, 0)
def mix(*L): return lambda r: r.choice(L)(r)
LIST = {
    'g3-round-to-the-nearest-10': [('Round a 2-digit number to the nearest 10', whole(11, 100, 1)), ('Round a 3-digit number to the nearest 10', whole(101, 1000, 1))],
    'g3-round-to-the-nearest-100': [('Round a number that ends in 0', whole(110, 1000, 2, 10)), ('Round any 3-digit number', whole(101, 1000, 2))],
    'g3-round-to-the-nearest-1000': [('Round a number that ends in 00', whole(1100, 10000, 3, 100)), ('Round any 4-digit number', whole(1001, 10000, 3))],
    'g3-round-to-the-nearest-10-100-or-1000': [('Round to the nearest 10', whole(1001, 10000, 1)), ('Round to the nearest 100 or 1,000', mix(whole(1001, 10000, 2), whole(1001, 10000, 3)))],
    'g3-round-to-the-nearest-whole-number': [('Round a number less than 10', dec(1, 10, 1)), ('Round a number more than 10', dec(10, 50, 1))],
    'g4-round-to-the-nearest-10-100-or-1000': [('Round to the nearest 10 or 100', mix(whole(101, 10000, 1), whole(1001, 10000, 2))), ('Round to the nearest 1,000', mix(whole(1001, 10000, 3), whole(10001, 100000, 3)))],
    'g4-round-to-the-nearest-whole-number': [('Round a number with 1 decimal place', dec(1, 60, 1)), ('Round a number with 2 decimal places', dec(1, 40, 2))],
}



def noh(p):                                    # "Khalid rounds 625": the number line has no Show me when the number is exactly halfway
    p['tools'] = [t for t in p['tools'] if not (t['k'] == 'numberline' and t['to'] - t['from'] > 1 and t.get('marks') and abs(2 * float(t['marks'][0]) - t['from'] - t['to']) < 1e-6)]; return p


def lesson(slug, T):
    m = Mk(slug); r = m.r; seen = set(); n = []
    def nx(i, f=lambda s: s.d < 9):            # as many go up as stay
        if not n: n.extend([True, False] * 2); r.shuffle(n)
        w = n.pop()
        for _ in range(50000):
            x, p, e = T[i][1](r)
            if x % 10 ** (e + p) == 0 or x % 10 == 0 and (p or i) or x < 10 ** (e + p): continue
            s = R((x, p), e)
            if s.up == w and s.q not in seen and f(s): seen.add(s.q); return s
        raise SystemExit('no numbers for ' + slug)
    c = lambda s: s.d < 9 and .15 < s.f < .85 and abs(s.f - .5) > .08 and len(set(str(s.x[0]))) > 1
    ty = [dict(name=t[0], chart=rch(nx(i, c), t[0]), finish=[rnd(nx(i), 1 - j, True) for j in range(2)], own=[rnd(nx(i, (lambda s: True) if j == 3 else lambda s: s.d < 9)) for j in range(4)]) for i, t in enumerate(T)]
    ty.append(dict(name='Is it right?', chart=rchR(nx(1, c)), finish=[noh(rright(nx(i), m.who[i], m.oks[i], 1 - i)) for i in range(2)], own=[noh(rright(nx(i % 2), m.who[i], m.oks[i])) for i in range(2, 6)]))
    return m.out(ty, [rnd(nx(0)), rnd(nx(1))])


def lessons(): return {s: lesson(s, T) for s, T in LIST.items()}
