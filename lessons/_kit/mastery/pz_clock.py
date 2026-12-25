"""Mastery Practice: tell the time, Kindergarten to Grade 2 (9 lessons). The clock is the question; on each back page 2 clocks are read and 2 are drawn.
A time = minutes after 12:00. S = how the lesson writes a time: w = in words (half past 3), d = in digits (3:40)."""
import random
from draw import *
from content import P
from column import WHO, index
from decimals import vs
from pics import art, side, clock

h12 = lambda t: t // 60 % 12 or 12
def words(t):
    h, m = h12(t), t % 60; n = h12(t + 60)
    return f"{h} o'clock" if not m else f'half past {h}' if m == 30 else f'quarter past {h}' if m == 15 else f'quarter to {n}' if m == 45 else f'{m} minutes past {h}' if m < 30 else f'{60 - m} minutes to {n}'
dig = lambda t: f'{h12(t)}:{t % 60:02d}'
def where(t):
    """the short hand in words"""
    h, m = h12(t), t % 60; return f'at {h}' if not m else f'just past {h}' if m < 25 else f'halfway between {h} and {h12(t + 60)}' if 25 <= m <= 35 else f'nearly at {h12(t + 60)}'
def long(t): m = t % 60; return 'at 12' if not m else f'at {m // 5}' if m % 5 == 0 else f'{m % 5} small mark{"s" if m % 5 > 1 else ""} past {m // 5 or 12}'
def by5(m): return ', '.join(str(i) for i in range(5, m + 1, 5))
def pic(t=None, **k): return svg(150, clock(t, **k), 150)
def pic2(a, b, **k): return svg(136, clock(a, 53, 68, 50, **k) + clock(b, 167, 68, 50, **k))
def tick(t, z=34): s = t if isinstance(t, str) else dig(t); z = min(z, 190 / len(s) / .52); return hl(110 - len(s) * z * .29 - 9, 56, len(s) * z * .58 + 18, z * 1.5) + tx(110, 56 + z * 1.08, s, round(z, 1))

class T:
    """one lesson: S = words or digits, step = minutes to go on, mins = the minutes its times have"""
    def __init__(s, S, mins, on, k=False): s.S, s.mins, s.on, s.k = S, mins, on, k
    def say(s, t): return words(t) if s.S == 'w' else dig(t)
    def onw(s, d): return {15: 'a quarter of an hour', 30: 'half an hour', 60: '1 hour'}.get(d, f'{d} minutes')
    def how(s, t, draw=False):
        m, h = t % 60, h12(t)
        k = m // 5 * 5
        if s.S == 'w': return [f'Look at the long hand: at [[{m // 5 or 12}]]', 'Look at the short hand: ' + (f'[[{where(t)}]]' if m else f'at [[{h}]]'), f'Write the time: [[w|{words(t)}]]']
        return [f'Read the short hand: the hour is [[{h}]]', 'Count by 5s: ' + (f'{k}, then [[{m % 5}]] more' if m % 5 and k else f'[[{m}]] minutes'), f'Write the time: [[{dig(t)}]]']
    def cv(s, t): return ([f'Take a clock. Turn the long hand to {t % 60 // 5 or 12}.', 'Look at the short hand. It moves too.', f'Say the time: {s.say(t)}.'], ['Draw a circle with 12 numbers.', f'Draw the short hand {where(t)}.', f'Draw the long hand {long(t)}.'])
    def tool(s, t, **k): return [dict(k='clock', time=dig(t), digital=False, hands=True, **k)]
    def figs(s, t, a='col'): m = t % 60 // 5; return svg(150, clock(t, 110, 75, 68, col=True)), svg(166, clock(t, 110, 83, 64, col=True, fives=m if s.S == 'd' else 0, lit=(m or 12,)))
    def read(s, t, done=0):
        a = s.say(t); p = P('What time is it?', s.how(t), a, s.tool(t), (f'The short hand is {where(t)}. / The long hand is {long(t)}.', f'It is [{a}].'), s.cv(t), q=True, done=done); p['fig'] = s.figs(t); l = t % 60 // 5 or 12
        return art(p, pic(t, col=True, lit=(l if s.S == 'w' else h12(t),)) if done else pic(t), pic(t, col=True), a, True)
    def draw(s, t, done=0):
        a = s.say(t); p = P(f'Draw the hands. The time is {a}.', [f'Long hand: {long(t)}', f'Short hand: {where(t)}'], f'Short hand {where(t)}. Long hand {long(t)}.', s.tool(t), (f'I draw the long hand {long(t)}. / The short hand is {where(t)}.', f'My clock shows [{a}].'), s.cv(t), q=True, done=done)
        p['fig'] = [svg(150, clock(None, 110, 75, 68)), s.figs(t)[1]]; return art(p, pic(), pic(t, col=True), a, True)
    def later(s, t, d, done=0, draw=False):
        u = t + d; a, w = s.say(u), s.onw(d)
        how = [f'Read the time: [[w|{s.say(t)}]]', 'Turn the long hand: ' + (f'[[{u % 60}]] minutes' if u % 5 else f'[[{u % 60 // 5 or 12}]]'), f'Read again: [[w|{a}]]']
        q = f'It is {s.say(t)}. Draw the time {w} later.' if draw else f'What time is it {w} later?'
        p = P(q, how, f'{a}. Short hand {where(u)}. Long hand {long(u)}.' if draw else a, [dict(k='clock', time=dig(t), to='?', answer=dig(u))], (f'It is {s.say(t)} now. / I go on {w}.', f'It is [{a}].'), s.cv(u), q=True, done=done)
        p['fig'] = [svg(136, clock(t, 53, 68, 50, col=True) + clock(None, 167, 68, 50)), pic2(t, u, col=True)]; return art(p, pic() if draw else pic(t), pic(u, col=True), a, True)
    def wrong(s, t):
        """a real mistake: (the time said, why)"""
        m, h = t % 60, h12(t)
        if m == 0: return 0, 'read the long hand for the hour'
        if s.S == 'w' and m in (15, 45): return t - 30 if m == 15 else t + 30, 'mixed up past and to'
        if m >= 30: return t + 60, f'read the next hour. The short hand is not at {h12(t + 60)} yet'
        return (m // 5 or 12) * 60 + h % 12 * 5, 'mixed up the 2 hands'
    def right(s, t, who, ok, done=0, draw=False):
        w, why = s.wrong(t); a = s.say(t); said = s.say(t if ok else w); y = 'The hands match.' if ok else f'{who} {why}.'
        if draw:      # the clock was drawn wrong: draw it the right way
            p = P(f'Fix the mistake. Draw the hands on the second clock for {a}.', [f'Long hand: {long(t)}', f'Short hand: {where(t)}'], f'Short hand {where(t)}. Long hand {long(t)}.', s.tool(t), (f'The long hand is {long(t)}. / The short hand is {where(t)}.', f'Now it shows [{a}].'), s.cv(t), q=True, done=done)
            p['fig'] = [pic2(w, None), pic2(w, t, col=True)]; return art(p, pic2(w, None), pic(t, col=True), a)
        p = P(f'{who} says it is {said}. Is {who} right?', [f'Read it yourself: [[w|{a}]]', 'Compare: same time? [[' + ('Yes' if ok else 'No') + ']]', f'Say why: [[w|{y}]]'], f'{"Yes" if ok else "No"}. It is {a}. {y}', s.tool(t), ('I read the clock myself. / Then I compare.', f'It is [{a}]. / {who} is [{"right" if ok else "not right"}].'), s.cv(t), q=True, done=done)
        p['fig'] = s.figs(t); return art(p, pic(t), '', a, True)
    # ---- the charts
    def chRead(s, t):
        m, h, n = t % 60, h12(t), h12(t + 60); a = s.say(t); big = lambda **k: svg(176, clock(t, 110, 88, k.pop('r', 74), col=True, **k)); C3 = ('Write the time', 'Hour first, then minutes. {g:✓}' if s.S == 'd' else f'It is {{y:{a}}}. {{g:✓}}', svg(150, tick(a)))
        if s.S == 'w':
            f = {0: "{o:o'clock}", 30: '{o:half past}', 15: '{o:quarter past}', 45: '{o:quarter to}'}[m]
            c = [('Look at the long hand', f'The {{o:long hand}} is at {{o:{m // 5 or 12}}}. This means {f}.', big(only='m', lit=(m // 5 or 12,))), ('Look at the short hand', f'The {{b:short hand}} is ' + (f'{{b:halfway}} between {h} and {n}.' if m == 30 else f'{{b:{where(t)}}}.'), big(lit=(h,) if m != 45 else (n,))), C3]
            bad = 'The short hand tells the hour. Do not read the <b>long</b> hand for the hour.' if not m else f'Half past {h}: the short hand is not at {h}. It is halfway to {n}.' if m == 30 else f'The long hand is at {m // 5}, but we do <b>not</b> say {m // 5}. We say {words(t).rsplit(" ", 1)[0]}.'
            return chart('Read the clock', 'What time is it?', c, bad, f'“The long hand is at {m // 5 or 12}. It is {a}.”')
        k = m // 5; x = m % 5
        c = [('Read the short hand', f'The {{b:short hand}} is past {{b:{h}}}' + (f' and not at {n} yet' if m > 30 else '') + f'. The hour is {{b:{h}}}.', big(only='h', lit=(h,))),
             ('Count by 5s', f'The {{o:long hand}} is {long(t)}. Count: {{r:{by5(k * 5) if k < 6 else "5, 10, 15 ... " + str(k * 5)}}}' + (f', then {{r:{x} more}}' if x else '') + '.', big(fives=k, r=64)), C3]
        return chart('Read the clock', 'What time is it?', c, f'The long hand is {"at" if not x else "past"} {k}, but it is <b>not</b> {k} minutes. It is {m} minutes.', f'“The hour is {h}. The minutes are {m}. It is {dig(t)}.”')
    def chLater(s, t, d):
        u = t + d; a, w = s.say(u), s.onw(d); full = d == 60; b = lambda x, **k: svg(176, clock(x, 110, 88, 74, col=True, **k)); ms = '' if s.S == 'w' else f' Count {by5(d)}.' if d <= 25 else ''
        c = [('Read the time', f'It is {{b:{s.say(t)}}}.', b(t)), ('Turn the long hand', ('The {o:long hand} goes {o:all the way around}, back to ' + str(t % 60 // 5 or 12) if full else f'The {{o:long hand}} goes on {{o:{w}}}, to {f"{u % 60} minutes" if u % 5 else u % 60 // 5 or 12}') + '.' + ms, b(u, lit=() if u % 5 else (u % 60 // 5 or 12,))),
             ('Read again', f'Now it is {{y:{a}}}. {{g:✓}}', svg(150, tick(a)))]
        return chart(f'{w[0].upper() + w[1:]} later', f'It is {{b:{s.say(t)}}}. What time is it {{o:{w} later}}?', c, 'The short hand moves too. ' + (f'It goes from {h12(t)} to {h12(u)}.' if full else 'It moves slowly to the next hour.'), f'“{w[0].upper() + w[1:]} after {s.say(t)} is {a}.”')
    def chRight(s, t):
        w, why = s.wrong(t); a, said = s.say(t), s.say(w); z = min(25, 100 / len(a) / .5)
        cmp = tx(30, 48, 'Omar', 17) + hl(60, 24, 118, 34, YE) + tx(119, 50, said, min(24, 112 / len(said) / .5), RE) + tx(30, 112, 'Me', 17) + hl(60, 88, 118, 34, YE) + tx(119, 114, a, min(24, 112 / len(a) / .5), BL) + tx(198, 86, '✗', 34, RE)
        c = [('Read it yourself', 'Use the steps. Do not look at Omar’s answer first.', svg(176, clock(t, 110, 88, 74, col=True))), ('Compare', 'Look at the 2 {y:times}. They do not match.', svg(150, cmp)), ('Say why', f'{{r:Omar {why}.}}', svg(150, clock(t, 56, 75, 52, col=True) + tx(166, 66, 'No.', 26, RE) + tx(166, 98, a, min(20, 100 / len(a) / .5), BL)))]
        return chart('Is it right?', f'Omar says it is {said}.', c, 'Read the clock first. Then say yes or no.', f'“It is {a}. Omar is not right.”')

LIST = {'k-tell-the-time-to-the-hour': T('w', [0], [60], True), 'k-tell-the-time-to-the-half-hour': T('w', [30, 30, 0], [30, 60], True), 'g1-tell-time-to-the-hour': T('w', [0], [60]), 'g1-o-clock-and-half-past': T('w', [30, 0], [30, 60]),
        'g1-quarter-past-and-quarter-to': T('w', [15, 45], [30, 15]), 'g1-tell-time-past-the-hour': T('d', [5, 10, 15, 20, 25, 30], [10, 5, 15]), 'g1-tell-the-time-to-5-minutes': T('d', list(range(5, 60, 5)), [10, 15, 5]),
        'g2-tell-the-time-to-5-minutes': T('d', list(range(5, 60, 5)), [20, 15, 25, 10]), 'g2-tell-the-time-to-the-minute': T('d', [m for m in range(1, 60) if m % 5], [10, 20, 5])}

def lesson(slug, L, info):
    r = random.Random(slug); used = set(); i = [0]; who = WHO[1:]; r.shuffle(who); B = []
    def t(test=lambda t: True):
        for _ in range(4000):
            if not B: B.extend(L.mins); r.shuffle(B)
            m = B[-1]; x = r.randint(1, 12) % 12 * 60 + m
            # the two hands must be easy to tell apart, and no time comes twice for the same kind of question
            if x in used or abs((x / 2 - m * 6 + 180) % 360 - 180) < 25 and m or not test(x): r.shuffle(B); continue
            B.pop(); used.add(x); return x
        assert used, (slug, L.mins); used.clear(); return t(test)
    def mis(x): w = L.wrong(x)[0]; return w % 720 != x and (w % 5 == 0 or L.mins[0] % 5) and (w % 60 == 0 or abs((w / 2 - w % 60 * 6 + 180) % 360 - 180) > 14)
    ex = t(lambda x: x % 60 == L.mins[0] if L.S == 'w' else 16 < x % 60 < 37); f1, f2, a, b, c, d = t(), t(), t(), t(), t(), t()
    ty = [dict(name='Read the clock', chart=L.chRead(ex), finish=[L.read(f1, 1), L.read(f2)], own=[L.read(a), L.read(b), L.draw(c), L.draw(d)])]
    used.clear(); on = lambda k: L.on[k % len(L.on)]
    X = [(t(), on(k)) for k in range(7)]
    ty.append(dict(name='What time is it later?', chart=L.chLater(*X[0]), finish=[L.later(*X[1], 1), L.later(*X[2])], own=[L.later(*X[3]), L.later(*X[4]), L.later(*X[5], draw=True), L.later(*X[6], draw=True)]))
    used.clear(); Y = [t(mis) for _ in range(6)]; w = lambda: who.pop()
    ty.append(dict(name='Is it right?', chart=L.chRight(t(mis)), finish=[L.right(Y[0], w(), False, 1), L.right(Y[1], w(), True)], own=[L.right(Y[2], w(), True), L.right(Y[3], w(), False), L.right(Y[4], w(), False, draw=True), L.right(Y[5], w(), False, draw=True)]))
    g = slug[0].upper() if slug[0] == 'k' else slug[1]
    return dict(grade=g, cls='gk' if g == 'K' else 'g' + g, std=info['ccss'].replace(', ', ' · '), title=info['title'], types=ty, exit=[L.read(t()), L.draw(t())])

def lessons(): I = index(); return {s: lesson(s, L, I[s]) for s, L in LIST.items()}
