"""Mastery Practice: timetables (schedules), Grade 4 (2 lessons). Rows are stops, columns are buses. 2 timetables are read; on 2 the student draws
the hands of a clock, the jumps on a time line, or writes the time that is missing. g = dict(bus (Bus or Train), S (stops), C (names), t [row][column] minutes)."""
from qd_base import *
from decimals import summed
from pics import clock

ST = ['School', 'Park', 'Museum', 'Library', 'Beach', 'Zoo', 'Market', 'Pool', 'Stadium']
hm = lambda m: f'{m // 60:02d}:{m % 60:02d}'
MI = lambda n: f'{n} minute' + ('' if n == 1 else 's')
def grid(g, y=1, W=220, hide=(), lit=(), row=None, col=None, cc=None, rh=23):
    """the timetable; hide = boxes left empty, lit = {(row, column): color} times in color, row / col = its name in yellow"""
    n = len(g['C']); a = max(wide(s, 14) for s in g['S']) + 12; w = (W - 3 - a) / n; o = ''; lit = lit or {}
    for i in range(-1, len(g['S'])):
        for j in range(-1, n):
            x, ww = (1.5, a) if j < 0 else (1.5 + a + j * w, w); yy = y + (i + 1) * rh; t = 'Stop' if i < 0 and j < 0 else f'{g["bus"]} {g["C"][j]}' if i < 0 else g['S'][i] if j < 0 else hm(g['t'][i][j])
            o += bx(x, yy, ww, rh, YE if (j < 0 and i == row and i >= 0) or (i < 0 and j == col and j >= 0) else '#EEF2F7' if i < 0 or j < 0 else '#fff', '#444', 1.3)
            if (i, j) in lit: o += f'<rect x="{x + 2.5:.1f}" y="{yy + 2.5:.1f}" width="{ww - 5:.1f}" height="{rh - 5}" rx="5" fill="none" stroke="{lit[i, j]}" stroke-width="2.4"/>'
            if (i, j) not in hide: o += tx(round(x + ww / 2, 1), yy + 16.5, t, fit(t, ww - 6, 14), lit.get((i, j), '#111'))
    return o, y + (len(g['S']) + 1) * rh
def tt(g, extra=None, h=0, **k): o, y = grid(g, **k); return svg(round(y + h + 2), o + (extra(y) if extra else ''))
def hands(t, col=False): return lambda y: re.sub(r'^<svg[^>]*>|</svg>$', '', clock(t, 110, y + 60, 53, col=col))
import re
def line(a, b, y=0, jumps=None, W=220):
    """a time line from a to b with the o'clock on it; jumps = the 2 jumps with their minutes"""
    x0, x1 = 24, W - 24; X = lambda m: x0 + (m - a) * (x1 - x0) / (b - a); h = -(-a // 60) * 60; Y = y + 58; o = ln(8, Y, W - 8, Y, '#111', 2.4)
    for m in range(-(-a // 5) * 5, b + 1, 5): o += ln(X(m), Y - 4, X(m), Y + 4, '#111', 1.4)
    for m in (a, h, b): o += ln(X(m), Y - 9, X(m), Y + 9, '#111', 2.4)
    P_ = [(X(a), hm(a)), (X(h), hm(h)), (X(b), hm(b))]; low_ = X(h) - X(a) < 44 or X(b) - X(h) < 44
    for i, (x, t) in enumerate(P_): o += tx(round(x, 1), Y + (26 if i != 1 or not low_ else 42), t, 14)
    for p, q, c in ([(a, h, OR), (h, b, BL)] if jumps else []): o += f'<path d="M{X(p):.1f} {Y - 8}Q{(X(p) + X(q)) / 2:.1f} {Y - 46} {X(q) - 1:.1f} {Y - 10}" fill="none" stroke="{c}" stroke-width="2.6"/>' + tx(round((X(p) + X(q)) / 2, 1), Y - 33, f'{q - p} min' if X(q) - X(p) > 36 else q - p, 14, c)
    return o

class B_:
    def __init__(s, kinds, ex, five=True): s.kinds, s.ex, s.five = kinds, ex, five
    def start(s, slug): s.r = random.Random(slug); s.seen = set(); s.i = 0; s.who = WHO[:]; s.r.shuffle(s.who)
    def g(s, ok, five=True):
        r = s.r; s.i += 1; bus = ('Bus', 'Train')[s.i % 3 == 0]
        for _ in range(90000):
            q = 5 if five else 1; S = r.sample(ST, 3); st = r.randint(10 * 60 // q, 11 * 60 // q) * q; g1 = [r.randint(10 // q, 40 // q) * q for _ in range(2)]; t = [[], [], []]; b = st
            for j in range(3):
                x = b
                for i in range(3): t[i].append(x); x += (g1[i] + r.choice([0, 0, 5, -5])) if i < 2 else 0
                b += r.choice([25, 30, 35, 40, 45])
            if max(t[2]) > 13 * 60 - 5 or any(b_ - a_ < 10 for R in zip(*t) for a_, b_ in zip(R, R[1:])): continue
            g = dict(bus=bus, S=S, C=['A', 'B', 'C'], t=t); x = ok(g)
            if not x or str(x) + str(t) in s.seen: continue
            s.seen.add(str(x) + str(t)); g['x'] = x; return g
        raise AssertionError('no timetable')
    N = staticmethod(lambda g, j: f'{g["bus"]} {g["C"][j]}')
    P = staticmethod(lambda g, i: g['S'][i] if g['S'][i] == 'School' else 'the ' + g['S'][i])
    def tool(s, g, hide=()): return dict(k='datatable', cols=[s.N(g, j) for j in range(3)], rows=g['S'], data=[['?' if (i, j) in hide else hm(v) for j, v in enumerate(R)] for i, R in enumerate(g['t'])], corner='Stop')
    def tl(s, a, b, clk_=False): return dict(k='timeline', start=hm(a), end=hm(b), ticks=5, **({'clock': True} if clk_ else {}))
    def ck(s, t): return dict(k='clock', time=f'{(t // 60 - 1) % 12 + 1}:{t % 60:02d}')
    CV = (['Put a counter on the name of the stop.', 'Slide it across to the bus.', 'Read the time.'], ['Put a finger on the stop.', 'Put a finger on the bus.', 'Move both fingers until they meet.'])
    def end(s, p, g, plain, col, draw, t, short, big=True, st=''):
        """plain: the timetable to read. draw: a clock with no hands under it"""
        p['st'] = st
        if draw: A = tt(g, hands(None), 118, **plain); Z = tt(g, hands(t, True), 118, **{**plain, **col})
        else: A = tt(g, **plain); Z = tt(g, **{**plain, **col})
        p['fig'] = [tt(g, hands(None), 118, **{**plain, **{k: v for k, v in col.items() if k in ('row', 'col')}}) if draw else tt(g, **{**plain, **{k: v for k, v in col.items() if k in ('row', 'col')}}), Z]; return art(p, A, Z, short, big)
    HD = staticmethod(lambda t: f'Draw the hands: [[{hm(t)}]]')
    # ---- read a time
    def arr_(s, g, draw=False, done=0):
        i, j = g['x'][1:3]; t = g['t'][i][j]; n = s.N(g, j)
        p = P(f'Find the time {n} gets to {s.P(g, i)}.{" Draw it on the clock." if draw else ""}', [f'Look at the top: find {n}', f'Look at the side: find {g["S"][i]}', s.HD(t) if draw else f'Read the time: [[{hm(t)}]]'], hm(t), [s.tool(g)] + ([s.ck(t)] if 1 else []), (f'I find {n} and {g["S"][i]}. / I look where they meet.', f'It is [{hm(t)}].'), s.CV, q=True, done=done)
        return s.end(p, g, {}, dict(row=i, col=j, lit={(i, j): RE}), draw, t, hm(t), st=tt(g, col=j))
    def darr(s, g, done=0): return s.arr_(g, True, done)
    def next_(s, g, draw=False, done=0):
        i, j, now, k = g['x'][1:5]; u, t = g['t'][i][j], g['t'][k][j]; w = s.who[s.i % len(s.who)]; b = g['bus'].lower(); L = ', '.join(hm(x) for x in g['t'][i])
        p = P(f'{w} is at {s.P(g, i)} at {hm(now)} and takes the next {b}. Find the time it gets to {s.P(g, k)}.' + ' Draw it on the clock.' * bool(draw), [f'Find the stop: {g["S"][i]}', f'Find the first time after {hm(now)}: [[{hm(u)}]]', s.HD(t) if draw else f'Go down to {g["S"][k]}: [[{hm(t)}]]'], hm(t), [s.tool(g), s.ck(t)], (f'The next {b} leaves at {hm(u)}. / I stay on {s.N(g, j)}.', f'It gets there at [{hm(t)}].'), s.CV, q=True, done=done)
        return s.end(p, g, {}, dict(row=i, col=j, lit={(i, j): OR, (k, j): RE}), draw, t, hm(t), st=tt(g, row=i))
    def dnext(s, g, done=0): return s.next_(g, True, done)
    def late(s, g, draw=False, done=0):
        i, j, by, k = g['x'][1:5]; t = g['t'][k][j]; w = s.who[s.i % len(s.who)]; b = g['bus'].lower(); e = g['t'][i][j]
        p = P(f'{w} must be at {s.P(g, i)} by {hm(by)}. ' + f'Find the time of the latest {b} from {s.P(g, k)}.' + ' Draw it on the clock.' * bool(draw), [f'Find the stop: {g["S"][i]}', f'Find the last good time: [[{hm(e)}]]', s.HD(t) if draw else f'Go up to {g["S"][k]}: [[{hm(t)}]]'], hm(t), [s.tool(g), s.ck(t)], (f'{s.N(g, j)} gets there at {hm(e)}. / That is before {hm(by)}.', f'It leaves at [{hm(t)}].'), s.CV, q=True, done=done)
        return s.end(p, g, {}, dict(row=i, col=j, lit={(i, j): OR, (k, j): RE}), draw, t, hm(t), st=tt(g, row=i))
    def dlate(s, g, done=0): return s.late(g, True, done)
    # ---- how long
    def steps(s, a, b): h = -(-a // 60) * 60; return ([f'Read 2 times: [[w|{hm(a)}, {hm(b)}]]', f'Jump to the o’clock: [[w|{h - a} min, {b - h} min]]', f'Add the jumps: {h - a} + {b - h} = [[{b - a}]]'], (h - a, b - h)) if a < h < b else ([f'Read 2 times: [[w|{hm(a)}, {hm(b)}]]', f'Look at the minutes: [[{b % 60 or 60} and {a % 60}]]', f'Subtract: {b % 60 or 60} − {a % 60} = [[{b - a}]]'], None)
    def long(s, g, draw=False, done=0):
        i, k, j = g['x'][1:4]; a, b = g['t'][i][j], g['t'][k][j]; d = b - a; how, J = s.steps(a, b); n = s.N(g, j)
        p = P(f'Find how long {n} takes from {s.P(g, i)} to {s.P(g, k)}.{" Draw the jumps on the time line." if draw else ""}', how, MI(d), [s.tl(a, b), s.tool(g)], (f'{n} leaves at {hm(a)}. / It gets there at {hm(b)}.', f'It takes [{d}] minutes.'), s.CV, q=True, done=done)
        if J: summed(p, f'{J[0]} + {J[1]} =', str(d))
        else: summed(p, f'{b % 60 or 60} − {a % 60} =', str(d))
        C = dict(row=None, col=j, lit={(i, j): OR, (k, j): BL}); L = lambda q: (lambda y: line(a, b, y, q))
        if draw: A = tt(g, L(None), 100); Z = tt(g, L(1), 100, **C); p['fig'] = [tt(g, L(None), 100, col=j), Z]
        else: A = tt(g); Z = tt(g, L(1), 100, **C) if J else tt(g, **C); p['fig'] = [tt(g, col=j), Z]
        A = low(A) if draw else A; p['st'] = low(tt(g, L(None), 100, **C)) if draw else tt(g, **C); return art(p, A, Z, str(d), True)
    def dlong(s, g, done=0): return s.long(g, True, done)
    # ---- the time that is missing
    def miss(s, g, draw=False, done=0):
        i, k, j, back = g['x'][1:5]; a, b = g['t'][i][j], g['t'][k][j]; d = b - a; n = s.N(g, j); H = {(i if back else k, j)}; t = a if back else b; u = b if back else a; h = b // 60 * 60 if back else -(-a // 60) * 60; x = a < h < b
        q = (f'{n} got to {s.P(g, k)} at {hm(b)}. It left {s.P(g, i)} {d} minutes earlier. Find the time it left.' if back else f'{n} leaves {s.P(g, i)} at {hm(a)}. The trip takes {d} minutes. Find the time it gets to {s.P(g, k)}.') + ('' if not draw else ' Draw it on the clock.' if draw == 1 else ' Write it in the schedule.')
        if x and not back: how = [f'Read the start: [[{hm(a)}]]', f'Add to the o’clock: [[{h - a}]] min', f'Add the rest: [[{b - h}]] min, [[{hm(b)}]]'][:2 if draw else 3]
        elif x: how = [f'Back to {hm(h)}: [[{b - h}]] minutes', f'{d} − {b - h} = [[{d - b + h}]] more minutes']
        else: how = [f'It {"gets there" if back else "leaves"} at [[{hm(u)}]]', f'{"Go back" if back else "Add"} {d} minutes: {u % 60} {"−" if back else "+"} {d} = [[{t % 60 if t % 60 or back else 60}]]']
        p = P(q, how + ([s.HD(t)] if draw == 1 else [] if x and not back else [f'Write: [[{hm(t)}]]']), hm(t), [s.tl(a, b, True), s.ck(t)], (f'It {"gets there" if back else "leaves"} at {hm(u)}. / I {"go back" if back else "add"} {d} minutes.', f'It is [{hm(t)}].'), s.CV, q=True, done=done)
        return s.end(p, g, dict(hide=H), dict(hide=(), col=j, lit={(i, j): RE if back else OR, (k, j): OR if back else RE}), draw == 1, t, hm(t), st=tt(g, col=j, hide=H, lit={(k if back else i, j): OR}))
    def dmiss(s, g, done=0): return s.miss(g, 1, done)
    def wmiss(s, g, done=0): return s.miss(g, 2, done)
    # ---- what each kind needs
    def pick(s, k):
        r = s.r; calc = not s.five; dr = k[0] == 'd' or k == 'wmiss'; five = s.five or dr or k in ('late', 'miss'); K = k[1:] if dr else k
        C = lambda a, b: -(-a // 60) * 60; over = lambda a, b: a < C(a, b) < b and C(a, b) - a >= 5 and b - C(a, b) >= 5
        if K == 'arr': return s.g(lambda g: ('a', r.randint(1, 2), r.randrange(3)))
        if K in ('next_', 'next'):
            def f(g): i = r.randrange(2); j = r.randint(1, 2); lo, hi = g['t'][i][j - 1], g['t'][i][j]; return ('n', i, j, r.randint(lo // 5 + 1, hi // 5 - 1) * 5, r.randint(i + 1, 2)) if hi - lo > 14 else 0
            return s.g(f)
        if K == 'late':
            def f(g): i = r.randint(1, 2); j = r.randint(0, 1); lo, hi = g['t'][i][j], g['t'][i][j + 1]; by = r.randint(lo // 5 + 1, hi // 5 - 1) * 5 if hi - lo > 14 else 0; return by and ('l', i, j, by, r.randrange(i))
            return s.g(f)
        if K == 'long':
            def f(g): i, k_ = r.choice([(0, 1), (1, 2), (0, 2)]); j = r.randrange(3); a, b = g['t'][i][j], g['t'][k_][j]; return ('t', i, k_, j) if b - a < 60 and (over(a, b) and min(C(a, b) - a, b - C(a, b)) >= (10 if dr else 3) if calc or dr else a // 60 == b // 60 and a % 60) else 0
            return s.g(f, five)
        def f(g): i, k_ = r.choice([(0, 1), (1, 2)]); j = r.randrange(3); a, b = g['t'][i][j], g['t'][k_][j]; back = calc and r.random() < .4; return ('m', i, k_, j, back) if (over(a, b) if calc else a // 60 == b // 60 and a % 60) else 0
        return s.g(f, five)
    def do(s, k, done=0):
        if k == 'miss1':          # like the chart: the start is known
            g = s.pick('miss')
            while g['x'][4]: g = s.pick('miss')
            return s.miss(g, done=done)
        return getattr(s, {'arr': 'arr_', 'next': 'next_'}.get(k, k))(s.pick(k), done=done)
    def chart(s, k):
        B = '#111'; g = s.pick(k); x = g['x']; big = lambda *R: eqp(R, 130, 30)
        if k == 'arr':
            i, j = x[1:3]; t = hm(g['t'][i][j]); n = s.N(g, j); c = g['S'][i]; return chart('Read a schedule', f'Find the time {n} gets to {s.P(g, i)}.', [('Look at the top', f'Find {{y:{n}}}. Go down.', tt(g, col=j)), ('Look at the side', f'Find {{y:{c}}}. Go across.', tt(g, col=j, row=i)), ('Read the time', f'They meet at {{r:{t}}}. {{g:✓}}', tt(g, col=j, row=i, lit={(i, j): RE}))], f'Stay in the {n} column. Do not read the time of another {g["bus"].lower()}.', f'“{n} gets to {s.P(g, i)} at {t}.”')
        if k == 'next':
            i, j, now, q = x[1:5]; t = g['t'][i][j]; e = g['t'][q][j]; b = g['bus'].lower(); return chart(f'Take the next {b}', f'Sara is at {s.P(g, i)} at {hm(now)} and takes the next {b}. Find the time it gets to {s.P(g, q)}.', [('Find the stop', f'Look at the {{y:{g["S"][i]}}} row only.', tt(g, row=i)), ('Find the first time after', f'It is {hm(now)}. The next {b} is at {{o:{hm(t)}}}.', tt(g, row=i, lit={(i, j): OR})), ('Go down', f'Stay on {s.N(g, j)}. It gets to {s.P(g, q)} at {{r:{hm(e)}}}. {{g:✓}}', tt(g, col=j, lit={(i, j): OR, (q, j): RE}))], f'Find a time after {hm(now)}. The {hm(g["t"][i][j - 1])} {b} left already.', f'“The next {b} is at {hm(t)}. It gets there at {hm(e)}.”')
        if k == 'late':
            i, j, by, q = x[1:5]; b = g['bus'].lower(); e, t = g['t'][i][j], g['t'][q][j]; return chart(f'Find the latest {b}', f'Omar must be at {s.P(g, i)} by {hm(by)}. Find the time of the latest {b} from {s.P(g, q)}.', [('Find the stop', f'Look at the {{y:{g["S"][i]}}} row. Omar must be there by {hm(by)}.', tt(g, row=i)), ('Find the last good time', f'{{o:{hm(e)}}} is before {hm(by)}. {{r:{hm(g["t"][i][j + 1])}}} is too late.', tt(g, row=i, lit={(i, j): OR, (i, j + 1): RE})), ('Go up', f'Stay on {s.N(g, j)}. It leaves {s.P(g, q)} at {{b:{hm(t)}}}. {{g:✓}}', tt(g, col=j, lit={(i, j): OR, (q, j): BL}))], f'Do not use the {hm(g["t"][i][j + 1])} {b}. It gets there after {hm(by)}.', f'“The latest {b} is at {hm(t)}.”')
        if k == 'long':
            i, q, j = x[1:4]; a, b = g['t'][i][j], g['t'][q][j]; n = s.N(g, j); how, J = s.steps(a, b); h = -(-a // 60) * 60
            c1 = ('Read 2 times', f'{n} leaves at {{o:{hm(a)}}}. It gets there at {{b:{hm(b)}}}.', tt(g, col=j, lit={(i, j): OR, (q, j): BL}))
            if J: c = [c1, ('Jump to the o’clock', f'{hm(a)} to {hm(h)} is {{o:{J[0]}}} minutes. {hm(h)} to {hm(b)} is {{b:{J[1]}}} minutes.', svg(104, line(a, b, 0, 1))), ('Add the jumps', f'{{o:{J[0]}}} + {{b:{J[1]}}} = {{y:{b - a}}} minutes. {{g:✓}}', big([(J[0], OR), ('+', B), (J[1], BL)], [('=', B), (f'{b - a} min', B, 1)]))]; w = f'1 hour is 60 minutes, not 100. Do not subtract {hm(a)} from {hm(b)} like numbers.'
            else: c = [c1, ('Look at the minutes', f'The hour is the same. Use the minutes: {{b:{b % 60}}} and {{o:{a % 60}}}.', big([(hm(b), BL)], [(hm(a), OR)])), ('Subtract', f'{{b:{b % 60}}} − {{o:{a % 60}}} = {{y:{b - a}}} minutes. {{g:✓}}', big([(b % 60, BL), ('−', B), (a % 60, OR)], [('=', B), (f'{b - a} min', B, 1)]))]; w = f'Read both times in the {n} column. Do not use 2 different columns.'
            return chart('Find how long it takes', f'Find how long {n} takes from {s.P(g, i)} to {s.P(g, q)}.', c, w, f'“From {hm(a)} to {hm(b)} is {b - a} minutes.”')
        while g['x'][4]: g = s.pick(k)
        i, q, j = g['x'][1:4]; a, b = g['t'][i][j], g['t'][q][j]; n = s.N(g, j); h = -(-a // 60) * 60; d = b - a
        return chart('Find the missing time', f'{n} leaves {s.P(g, i)} at {hm(a)}. The trip takes {d} minutes. Find the time it gets to {s.P(g, q)}.', [('Read the start', f'{n} leaves {s.P(g, i)} at {{o:{hm(a)}}}.', tt(g, col=j, hide={(q, j)}, lit={(i, j): OR})), ('Add to the o’clock', f'Add {{o:{h - a}}} minutes. It is {hm(h)}. Then {d} − {h - a} = {{b:{b - h}}} minutes are left.', svg(104, line(a, b, 0, 1))), ('Add the rest', f'{hm(h)} and {{b:{b - h}}} minutes is {{r:{hm(b)}}}. {{g:✓}}', tt(g, col=j, lit={(i, j): OR, (q, j): RE}))], f'After {h // 60 - 1:02d}:59 comes {hm(h)}. There is no {a // 60:02d}:{a % 60 + d}.', f'“{d} minutes after {hm(a)} is {hm(b)}.”')
    def ends(s, T):
        E = [s.do(s.ex[0], 2), s.do(s.ex[1])]
        for t, (_, ch, F_, _) in zip(T, s.kinds):          # both problems to finish are the kind on the chart
            for i, k in enumerate((F_[0], 'dlong' if F_[1] == 'dlong' else F_[0])):
                if F_[i] != k or ch == 'miss': t['finish'][i] = s.do(k + '1' if ch == 'miss' else k, 1 - i)
        ticked(T); return E
    def lesson(s, slug, info):
        s.start(slug); T = [dict(name=nm, chart=s.chart(ch), finish=[s.do(F_[0], 1), s.do(F_[1])], own=[s.do(k) for k in O]) for nm, ch, F_, O in s.kinds]
        return dict(grade='4', cls='g4', std=info['ccss'].replace(', ', ' · '), title=info['title'], types=T, exit=s.ends(T))
LIST = {'g4-read-and-interpret-timetables': B_([('Read a schedule', 'arr', ('arr', 'darr'), ('arr', 'arr', 'darr', 'darr')), ('Take the next bus', 'next', ('next', 'dnext'), ('next', 'next', 'dnext', 'dnext')), ('Find how long it takes', 'long', ('long', 'wmiss'), ('long', 'long', 'wmiss', 'wmiss'))], ('long', 'dnext')),
        'g4-calculate-with-timetables': B_([('Find how long it takes', 'long', ('long', 'dlong'), ('long', 'long', 'dlong', 'dlong')), ('Find the missing time', 'miss', ('miss', 'dmiss'), ('miss', 'miss', 'dmiss', 'dmiss')), ('Find the latest bus', 'late', ('late', 'dlate'), ('late', 'late', 'dlate', 'dlate'))], ('long', 'dmiss'), five=False)}
def lessons(): I = index(); return {k: v.lesson(k, I[k]) for k, v in LIST.items()}
