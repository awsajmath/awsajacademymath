"""Perimeter, area, volume, arrays (Mastery Practice, "Two of each"): what every kind of problem has. A kind = a class with its words, steps, tools
and pictures; prob() makes "find it", right() makes "Is Ali right?", chA() and chR() their charts, lesson() puts a lesson together:
2 plain pictures and 2 to draw on each back page. Kinds: qa_perim.py, qa_area.py, qa_vol.py, qa_arr.py."""
import random, re
from draw import *
from content import P, M
from column import WHO, index
from pics import art
from qa_draw import cap, tw

def s_(n, w): return f'{n} {w}' + ('' if n == 1 else 's')
def plus(L): return ' + '.join(map(str, L))
def lst(L): L = [str(x) for x in L]; return L[0] if len(L) == 1 else ', '.join(L[:-1]) + ' and ' + L[-1]
def under(pic, *t, y=136, z=20, lit=True): return pic + ''.join(cap(x, y + i * 24, z=z, lit=lit and i == len(t) - 1) for i, x in enumerate(t))

class I:
    """num = the number the tools end on, a = the short answer with its unit, eq = the sum as in 9 + 4 + 9 + 4"""
    like = None      # the kind that is on the chart: a problem uses the same steps
    def did(s): return svg(140, s.cards()[0][0][2])      # the first Finish it: step 1 is done on the picture, as on card 1 of the chart
    long = False; small = True                                            # a picture to draw on is smaller when "Is Ali right?" has many words
    big = False; noun = 'perimeter'; title = ''; u = 'cm'; yes = 'The numbers match.'
    def full(s, draw): return s.a
    def fin(s, a=None): return f'The {s.noun} is {a or s.a}'
    def claim(s, a): return f'the {s.noun} is {a}'
    def plain(s): return ''
    def blank(s): return ''
    def art(s, draw): return s.blank() if draw else s.plain()
    def pgiven(s): return ''                                # the words before "Ali says" with a picture, and with a picture to draw
    def dgiven(s): return f'{s.given()} {s.drawit}'
    def ok(s): return True
    after = ''      # the unit after a fraction answer
    def cmp(s, ok): return 'Compare: [[' + ('the same' if ok else 'not the same') + ']]'
    def rtools(s): return s.tools()
    def sq(s): return f'{s.eq} = ?'
    def rfig(s): return s.figs()

def prob(s, draw=False, done=0):
    p = P(s.ask(draw), s.how(), s.full(draw), s.tools(), (s.say(), s.fin(f'[{s.a}]') + '.'), s.cv(), q=True, done=done)
    p['sum'] = [s.sq(), str(s.num), s.fin() + '.']; p['fig'] = list(s.figs()); return art(p, done and s.did() or s.art(draw), s.key(), s.a, s.big and not (draw and s.small))
def right(s, who, ok, draw=False, done=0):
    w, why = s.wrong(); assert w != s.a, (s.a, w); y = s.yes if ok else f'{who} {why}.'
    q = f'{s.dgiven() if draw else s.pgiven()} {who} says {s.claim(s.a if ok else w)}. Is {who} right?'.strip()
    p = P(q, [s.solve(), s.cmp(ok), f'Say why: [[w|{y}]]'] if not draw else [s.solve().replace('Solve it yourself', 'Solve'), 'The same? [[' + ('Yes' if ok else 'No') + ']]'],
          f'{"Yes" if ok else "No"}. {"It is " + s.a + s.after if draw else s.fin()}. {y}', [t for t in s.tools() if t['k'] != 'geoboard'] if len([t for t in s.tools() if t['k'] != 'geoboard']) > 1 else s.rtools(), ('I solve it myself. / Then I compare.', s.fin(f'[{s.a}]') + f'. / {who} is [{"right" if ok else "not right"}].'), s.cv(), q=True, done=done)
    p['sum'] = [s.sq(), str(s.num), f'{s.fin()}. {who} is {"right" if ok else "not right"}.']; p['fig'] = list(s.rfig()); return art(p, done and s.figs()[1] or s.art(draw), s.key(), s.a, s.big and not ((draw or s.long) and s.small))
def long(t): return re.sub(r'square (cm|m)\b', lambda m: 'square ' + dict(cm='centimeters', m='meters')[m[1]], t).replace('cm²', 'square centimeters').replace('m²', 'square meters').replace('cm³', 'cubic centimeters').replace('m³', 'cubic meters')      # how we say it
def chA(s): c, bad, sy = s.cards(); sy = long(sy); return chart(s.title, s.show(), [(t, w, svg(140, v)) for t, w, v in c], bad, sy)
def vs(a, b):
    def put(t, y, c):
        if len(t) < 15: f = min(24, 118 / len(t) / .54); return tx(122, y + 26, t, round(f, 1), c)
        w = t.split(); n = min(range(1, len(w)), key=lambda i: max(len(' '.join(w[:i])), len(' '.join(w[i:])))); return tx(122, y + 14, ' '.join(w[:n]), 15, c) + tx(122, y + 30, ' '.join(w[n:]), 15, c)
    return tx(28, 48, 'Omar', 17) + hl(62, 24, 120, 34, YE) + put(a, 24, RE) + tx(28, 112, 'Me', 17) + hl(62, 88, 120, 34, YE) + put(b, 88, BL) + tx(200, 84, '✗', 32, RE)
def chR(s):
    w, why = s.wrong(); c = [('Solve it yourself', s.mine(), s.figs()[1]), ('Compare', 'Look at the 2 {y:answers}. They are not the same.', svg(140, vs(w, s.a))), ('Say why', f'{{r:Omar {why}.}} {s.fix()}', svg(140, s.fixpic()))]
    return chart('Is it right?', f'Omar says {s.claim(w)}.', c, 'Solve it first. Then say yes or no.', f'“I solve it myself. {long(s.fin())}. Omar is not right.”')

def lesson(slug, types, info, exit=None):
    """types = [(pick(r, i) -> a kind, 'solve' or 'right')]; i = 0 the chart, 1 to 6 the problems (5 and 6 are drawn), 7 the exit ticket"""
    r = random.Random(slug); used = set(); who = WHO[1:]; r.shuffle(who); w = lambda: (who.append(who.pop(0)), who[-1])[1]
    def get(f, i, right=False):
        for _ in range(6000):
            s = f(r, i)
            if s is None or s.k in used or not s.ok() or right and s.wrong()[0] in (s.a, None): continue
            used.add(s.k); s.like = s; return s
        raise AssertionError((slug, i, 'no new numbers'))
    out, X = [], []
    for f, mode in types:
        R = mode == 'right'; s = [get(f, i, R) for i in [0, 1, 2, 3, 4, 5, 6] + ([5 if X else 7] if len(X) < 2 and not R else [])]
        for x in s: x.like = s[0]
        if R:
            t = r.random() < .5; name = 'Is it right?'
            fi = [right(s[1], w(), False, done=1), right(s[2], w(), True)]; ow = [right(s[3], w(), t), right(s[4], w(), not t), right(s[5], w(), False, True), right(s[6], w(), True, True)]
            if not t: ow[2:] = [right(s[5], w(), True, True), right(s[6], w(), False, True)]
        else: name = s[0].title; fi = [prob(s[1], done=1), prob(s[2])]; ow = [prob(s[3]), prob(s[4]), prob(s[5], True), prob(s[6], True)]
        if len(s) > 7: X.append(s[7])
        out.append(dict(name=name, chart=(chR if R else chA)(s[0]), finish=fi, own=ow))
    if len(X) < 2: X.append(get(types[0][0], 5))
    g = slug[0].upper() if slug[0] == 'k' else slug[1]
    return dict(grade=g, cls='gk' if g == 'K' else 'g' + g, std=info['ccss'].replace(', ', ' · '), title=info['title'].replace('entimetre', 'entimeter'), types=out, exit=[prob(X[0]), prob(X[1], True)])
def lessons(): return {}
