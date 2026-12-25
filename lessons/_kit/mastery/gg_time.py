"""Mastery Practice, Grade 2: start, end and how long, a.m. and p.m."""
from gg_meas import *

def ck(m):
    """minutes after midnight as 9:45 a.m."""
    m %= 1440; h = m // 60; return f'{h % 12 or 12}:{m % 60:02d} {"a.m." if h < 12 else "p.m."}'
c_ = lambda m: ck(m)[:-5]                                           # 9:45
mn = lambda v: f'{v} {"minute" if v == 1 else "minutes"}'
hr = lambda v: f'{v} {"hour" if v == 1 else "hours"}'
D_ = lambda v: mn(v) if v < 60 else HM.of(v)
def tl(p, lab, ends=(), z=15): return line(p, lab, ends=ends, z=z)
BM = lambda a, b, r, u='+': TO(u, a, b, r)
def dots_(t): return t if t.endswith('.') else t + '.'


def End(s, d, t=None, half=True):
    """start + d minutes; crosses at most 1 whole hour"""
    e = s + d; H = (s // 60 + 1) * 60; A, Z = ck(s), ck(e); m = s % 60; a1 = H - s; a2 = e - H
    if d >= 60 or m == 0 and 0: return None
    if a2 > 0: st = [f'{c_(s)} to {c_(H)} is [[{a1}]] minutes.', f'{d} {M} {a1} = [[{a2}]] minutes left', f'{c_(H)} and {a2} minutes: [[{Z}]]']; sm = (f'{d} {M} {a1}', str(a2)); T_ = TO('-', d, a1, a2); p, l = [c_(s), c_(H), c_(e)], [f'{a1} min', f'{a2} min']
    else: st = [f'Start at {c_(s)}.', f'{m} + {d} = [[{m + d}]] minutes', f'Write: [[{Z}]]']; sm = (f'{m} + {d}', str(m + d)); T_ = TO('+', m, d, m + d); p, l = [c_(s), c_(e)], [f'{d} min']; st[0] = f'The minutes at the start are [[{m if m else "00"}]].'
    wr = f'{s // 60 % 12 or 12}:{m + d:02d}' if a2 > 0 else None
    q = Q(t='', q=True, a=Z, fin=f'The end time is {Z}', sm=sm, T=T_, st=st, sy=f'I start at {c_(s)}. / I jump {d} minutes' + (f', / first to {c_(H)}.' if a2 > 0 else '.'), mk=[f'Set a clock to {c_(s)}.', f'Move the long hand {d} minutes.', 'Read the time.'], se=['Draw a time line.', f'Start at {c_(s)}.' + (f' Jump to {c_(H)}.' if a2 > 0 else ''), f'Jump {a2} more minutes.' if a2 > 0 else f'Jump {d} minutes.'], title='Find the end time', ex=f'{A} and {d} minutes', key=('End', s, d), lv=(100 if a2 > 0 else 0) + d, F=(tl(p[:-1] + ['?'], l), tl(p, l, ends=(len(p) - 1,))),
          C=[('Find the start', f'Start at {{b:{A}}} {{o:{d} minutes}} go by.', tl([c_(s), '?'], [f'{d} min'])), ('Jump to the next hour', f'{c_(s)} to {c_(H)} is {{o:{mn(a1)}}}. {{o:{mn(a2)}}} left.', tl(p[:-1] + ['?'], l)) if a2 > 0 else ('Add the minutes', f'{{b:{m}}} + {{o:{d}}} = {{y:{m + d}}}.', eqs((f'{m} + {d}', '#111'), (f'= {m + d}', '#111', 1))), ('Write the end time', f'The end time is {{y:{Z}}} {{g:✓}}', tl(p, l, ends=(len(p) - 1,)))], bad=f'Do not write {wr}. A new hour starts at 60 minutes.' if a2 > 0 else 'Add to the <b>minutes</b>, not to the hour.', say=f'“{mn(a1)} to {c_(H)}. {mn(a2)} more is {c_(e)}.”' if a2 > 0 else f'“{m} and {d} is {m + d}. The end time is {c_(e)}.”')
    if t: story_(q, t, A, mn(d) if d not in (30,) or not half else mn(d))
    return q
def story_(q, t, A, B):
    q.t = f'{t[0].format(A=A, B=B)} {t[1]}'; q.two = f'{t[0].format(A="{b:" + A + "}", B="{o:" + B + "}")} {{y:{t[1]}}}'; q.ex = q.t; return q
def Begin(e, d, t):
    """end − d"""
    s = e - d; m = e % 60; H = e // 60 * 60; A, Z = ck(e), ck(s)
    if d >= 60: return None
    if m >= d: st = [f'The minutes at the end are [[{m}]].', f'{m} {M} {d} = [[{m - d}]] minutes', f'Write: [[{Z}]]']; sm = (f'{m} {M} {d}', str(m - d)); T_ = TO('-', m, d, m - d) if d < m else None; p, l = [c_(s), c_(e)], [f'{d} min']
    elif m: r = d - m; st = [f'{c_(e)} back to {c_(H)} is [[{m}]] minutes.', f'{d} {M} {m} = [[{r}]] minutes left', f'Back {r} more minutes: [[{Z}]]']; sm = (f'{d} {M} {m}', str(r)); T_ = TO('-', d, m, r); p, l = [c_(s), c_(H), c_(e)], [f'{r} min', f'{m} min']
    else: st = [f'1 hour is [[60]] minutes.', f'60 {M} {d} = [[{60 - d}]]', f'Write: [[{Z}]]']; sm = (f'60 {M} {d}', str(60 - d)); T_ = TO('-', 60, d, 60 - d); p, l = [c_(s), c_(e)], [f'{d} min']
    if not T_: return None
    q = Q(t='', q=True, a=Z, fin=f'The start time is {Z}', sm=sm, T=T_, st=st, sy=f'I start at the end, {c_(e)}. / I count back {d} minutes.', mk=[f'Set a clock to {c_(e)}.', f'Move the long hand back {d} minutes.', 'Read the time.'], se=['Draw a time line.', f'Write {c_(e)} at the right.', f'Jump back {d} minutes.'], title='Find the start time', key=('Begin', e, d), lv=(100 if m and m < d else 0) + d, F=(tl(['?'] + p[1:], l), tl(p, l, ends=(0,))),
          C=[('Find the end', f'The end is {{b:{A}}} Count back {{o:{d} minutes}}.', tl(['?', c_(e)], [f'{d} min'])), ('Jump back', (f'Back {{o:{m}}} to {c_(H)}. {{o:{d - m}}} left.' if m and m < d else f'{sm[0]} = {{y:{sm[1]}}}.'), tl(['?'] + p[1:], l) if m and m < d else eqs((sm[0], '#111'), (f'= {sm[1]}', '#111', 1))), ('Write the start time', f'The start time is {{y:{Z}}} {{g:✓}}', tl(p, l, ends=(0,)))], bad='We know the end, so count <b>back</b>. The start is earlier.', say=f'“{c_(e)}. Go back {d} minutes. The start is {c_(s)}.”')
    return story_(q, t, A, mn(d))
def Dur(s, e, t=None):
    """from s to e; up to 3 hours"""
    d = e - s; H = -(-s // 60) * 60; K = e // 60 * 60; a1 = H - s; a2 = e - K; h = (K - H) // 60; a = D_(d); A, B = ck(s), ck(e); lead = s // 60 == e // 60
    if d <= 0: return None
    if lead: sm = (f'{e % 60} {M} {s % 60}', str(d)); st = ['Is it the same hour? [[Yes]]', f'Subtract the minutes: {sm[0]} = [[{d}]]', f'Write: [[{a}]]']; T_ = TO('-', e % 60, s % 60, d) if s % 60 else TO('+', d - 5, 5, d); p, l = [c_(s), c_(e)], [f'{d} min']
    elif h == 0 and a1 and a2: sm = (f'{a1} + {a2}', str(a1 + a2)); st = [f'{c_(s)} to {c_(H)} is [[{a1}]] minutes.', f'{c_(H)} to {c_(e)} is [[{a2}]] minutes.', f'Add: {a1} + {a2} = [[{a1 + a2}]]'] + ([f'Write: [[{a}]]'] if d > 59 else [f'Write: [[{a}]]']); T_ = TO('+', a1, a2, d); p, l = [c_(s), c_(H), c_(e)], [f'{a1} min', f'{a2} min']
    elif a1 and a2: x = a1 + a2; sm = (f'{a1} + {a2}', str(x)); st = [f'To {c_(H)}: [[{a1}]] minutes', f'To {c_(K)}: [[{hr(h)}]]', f'To {c_(e)}: [[{a2}]] minutes', f'Add: [[{a}]]']; T_ = TO('+', a1, a2, x); p, l = [c_(s), c_(H), c_(K), c_(e)], [f'{a1} min', hr(h), f'{a2} min']
    else: return None
    if len(l) == 3: l = [x.replace(' hours', ' h').replace(' hour', ' h') for x in l]
    q = Q(t=f'Start: {A} End: {B} Find the duration.', q=True, a=a, fin=f'{c_(s)} to {c_(e)} = {a}', sm=sm, T=T_, st=st, sy='I count from the start to the end' + ('.' if lead else f', / first to {c_(H)}.'), mk=[f'Set a clock to {c_(s)}.', f'Move it to {c_(e)}.', 'Count the minutes.'], se=['Draw a time line.', f'Write {c_(s)} and {c_(e)}.', 'Write a number on each jump. Add.' if not lead else 'Write a number on the jump.'], title='Find how long', ex=f'{c_(s)} to {c_(e)}', key=('Dur', s, e), lv=(0 if lead else 100) + d, F=(tl(p, ['?'] * len(l)), tl(p, l)), w=(None if lead or h else (f'{d + 40} minutes', 'used 100 minutes for 1 hour')), fix='1 hour is 60 minutes.' if not lead else 'Subtract the minutes.',
          C=[('Draw a time line', f'Start at {{b:{c_(s)}}}. End at {{b:{c_(e)}}}.', tl(p, ['?'] * len(l)))] + ([('Subtract the minutes', f'{e % 60} {M} {s % 60} = {{y:{d}}}.', eqs((sm[0], '#111'), (f'= {d}', '#111', 1)))] if lead else [('Stop at each hour', f'{{o:{a1}}} minutes to {c_(H)}. {{o:{a2}}} minutes after {c_(K)}.' + (f' {{o:{hr(h)}}} between.' if h else ''), tl(p, l))]) + [('Add' if not lead else 'Write the unit', f'The duration is {{y:{a}}}. {{g:✓}}', eqs(*([(f'{sm[0]} = {sm[1]}', '#111')] if not lead else []), (a, '#111', 1)))], bad='Do not subtract as if 1 hour is 100 minutes. 1 hour is <b>60</b> minutes.' if not lead else 'The duration is how <b>long</b> it takes. It is not the end time.', say=f'“From {c_(s)} to {c_(e)} is {a}.”')
    if t: story_(q, t, A, B); q.fin = f'The answer is {a}'
    return q


# ------------------------------------------------------------------ a.m. and p.m.
DAY = [(7, 'eats breakfast', 'morning'), (8, 'walks to school', 'morning'), (6, 'wakes up', 'morning'), (9, 'reads in class', 'morning'), (10, 'plays at break', 'morning'), (11, 'has a math lesson', 'morning'), (2, 'goes home from school', 'afternoon'), (1, 'eats lunch', 'afternoon'), (4, 'plays football', 'afternoon'), (3, 'does homework', 'afternoon'), (5, 'visits a friend', 'afternoon'), (7, 'eats dinner', 'evening'), (8, 'brushes teeth for bed', 'evening'), (6, 'watches the sun set', 'evening')]
def AmPm(d, who, m):
    h, act, part = d; am = part == 'morning'; x = 'a.m.' if am else 'p.m.'; tm = f'{h}:{m:02d}'; a = f'{tm} {x}'; k = 12 - h if am else h; w = 'before' if am else 'after'; o = 'p.m.' if am else 'a.m.'
    base = (f'12 {M} {h}', str(12 - h)) if am else (f'12 + {h}', str(12 + h))
    day = lambda q: '<path d="M10 74H210" stroke="#222" stroke-width="2.2"/><path d="M110 64v20" stroke="#222" stroke-width="2.2"/>' + tx(110, 104, '12 noon', 16) + (hl(18, 26, 78, 32) if am and not q else hl(124, 26, 78, 32) if not q else '') + tx(57, 49, 'a.m.', 22, BL) + tx(163, 49, 'p.m.', 22, OR)
    return Q(t=f'{who} {act} at {tm} in the {part}. Write the time. Use a.m. or p.m.', two=f'{who} {act} at {{b:{tm}}} in the {{o:{part}}}. {{y:Write the time. Use a.m. or p.m.}}', q=True, a=a, fin=f'{tm} in the {part} is {a}', sm=base, T=TO('-' if am else '+', 12, h, int(base[1])), st=[f'Is the {part} before or after 12 noon? [[{w}]]', f'{cap(w)} noon is [[{x}]]', f'Write: [[{a}]]'], sy=f'The {part} is {w} 12 noon. / {cap(w)} noon is {x}', mk=['Make a card for a.m. and a card for p.m.', f'Say the time of day: {part}.', 'Choose the card.'], se=['Draw a line for the day. Mark 12 noon.', f'Put {tm} {w} noon.', f'Write {x}'], title='Use a.m. or p.m.', ex=f'{who} {act} at {tm} in the {part}.', key=('AmPm', act), lv=.1, F=(day(True), day(False)),
             C=[('Read the time of day', f'{{b:{tm}}} is in the {{o:{part}}}.', pic_word(tm, part, BL)), ('Before or after noon?', f'The {part} is {{y:{w}}} 12 noon.', day(False)), ('Write', f'{cap(w)} noon is {x} Write {{y:{a}}} {{g:✓}}', pic_word(a, f'{w} noon', '#111'))], bad='a.m. is before 12 noon. p.m. is after 12 noon.', say=f'“{tm} in the {part} is {a}”')
def Noon(s, h, back=False, t=None):
    """whole hours from a morning time s (hour) to a p.m. time: how long, or the end"""
    e = s + h; A, B = f'{s}:00 a.m.', f'{e - 12}:00 p.m.'; a1, a2 = 12 - s, e - 12
    if not 0 < a2 < 12 or s > 11: return None
    p = [f'{s}:00', '12:00', f'{e - 12}:00']
    if not t or t == 'dur':
        a = hr(h); return Q(t=f'Start: {A} End: {B} How many hours go by?', q=True, a=a, fin=f'{A} to {B} = {a}', sm=(f'{a1} + {a2}', str(h)), T=TO('+', a1, a2, h), st=[f'{A} to 12 noon is [[{hr(a1)}]].', f'12 noon to {B} is [[{hr(a2)}]].', f'Add: {a1} + {a2} = [[{h}]] hours'], sy='I count to 12 noon first. / Then I count on.', mk=[f'Set a clock to {s}:00.', 'Turn the hands to 12:00. Count the hours.', f'Turn the hands to {e - 12}:00. Count on.'], se=['Draw a line for the day. Mark 12 noon.', 'Write the hours before noon and after noon.', 'Add.'], title='Count hours past noon', ex=f'{A} to {B}', key=('Noon', s, h), lv=h, F=(tl(p, ['?', '?']), tl(p, [hr(a1), hr(a2)])), w=(hr(abs(e - 12 - s) or 12), 'subtracted the numbers') if e - 12 != s else (hr(h + 1), 'counted 1 hour too many'), fix='Count to 12 noon first. Then count on.',
                          C=[('Count to 12 noon', f'{{b:{A}}} to 12 noon is {{o:{hr(a1)}}}.', tl(p, [hr(a1), '?'])), ('Count past noon', f'12 noon to {{b:{B}}} is {{o:{hr(a2)}}}.', tl(p, [hr(a1), hr(a2)])), ('Add', f'{a1} + {a2} = {{y:{a}}}. {{g:✓}}', eqs((f'{a1} + {a2}', '#111'), (f'= {a}', '#111', 1)))], bad=f'Do not subtract {min(s, e - 12)} from {max(s, e - 12)}. Stop at <b>12 noon</b>.' if s != e - 12 else f'{A} and {B} are <b>not</b> the same time.', say=f'“{hr(a1)} to noon. {hr(a2)} more. That is {a}.”')
    q = Q(t='', q=True, a=B, fin=f'The end time is {B}', sm=(f'{h} {M} {a1}', str(a2)), T=TO('-', h, a1, a2), st=[f'{A} to 12 noon is [[{hr(a1)}]].', f'Hours left: {h} {M} {a1} = [[{a2}]]', f'{hr(a2)} after noon: [[{B}]]'], sy='I count to 12 noon. / After noon, I write p.m.', mk=[f'Set a clock to {s}:00.', f'Turn the hands {h} hours.', 'You pass 12 noon. Write p.m.'], se=['Draw a line for the day. Mark 12 noon.', f'Jump from {s}:00 to noon.', f'Jump {a2} more.'], title='Go past noon', ex='', key=('NoonE', s, h), lv=h, F=(tl(p[:2] + ['?'], [hr(a1), hr(a2)]), tl(p, [hr(a1), hr(a2)], ends=(2,))),
          C=[('Count to 12 noon', f'{{b:{A}}} to 12 noon is {{o:{hr(a1)}}}.', tl(p[:2] + ['?'], [hr(a1), '?'])), ('Find what is left', f'{h} {M} {a1} = {{o:{hr(a2)}}} left.', eqs((f'{h} {M} {a1}', '#111'), (f'= {a2}', OR, 1))), ('Write the end time', f'After noon is p.m.: {{y:{B}}} {{g:✓}}', tl(p, [hr(a1), hr(a2)], ends=(2,)))], bad=f'After 12 noon, write <b>p.m.</b> The time is not {B[:-4]}a.m.', say=f'“{hr(a1)} to noon. {hr(a2)} more is {B}”')
    return story_(q, t, A, hr(h))


# ------------------------------------------------------------------ the lessons
ENDT = [('Class starts at {A} It lasts {B}.', 'What time does it end?'), ('A game starts at {A} It lasts {B}.', 'What time does it end?'), ('Sara reads from {A} Sara reads for {B}.', 'What time does Sara stop?'), ('A film starts at {A} It lasts {B}.', 'What time does it end?'), ('A bus leaves at {A} The trip takes {B}.', 'What time does the bus arrive?'), ('Cakes go in the oven at {A} They bake for {B}.', 'What time are they ready?'), ('Ali starts to swim at {A} Ali swims for {B}.', 'What time does Ali stop?'), ('A show starts at {A} It lasts {B}.', 'What time does it end?')]
BEG = [('Class ends at {A} It lasts {B}.', 'What time does it start?'), ('A film ends at {A} It lasts {B}.', 'What time does it start?'), ('A bus arrives at {A} The trip takes {B}.', 'What time does the bus leave?'), ('Bread is ready at {A} It bakes for {B}.', 'What time does it go in the oven?'), ('Noor stops reading at {A} Noor reads for {B}.', 'What time does Noor start?'), ('A game ends at {A} It lasts {B}.', 'What time does it start?'), ('Mo gets home at {A} The walk takes {B}.', 'What time does Mo start to walk?')]
DURT = [('Omar gets to the park at {A} Omar leaves at {B}', 'How long is Omar at the park?'), ('A lesson is from {A} to {B}', 'How long is the lesson?'), ('A trip starts at {A} It ends at {B}', 'How long is the trip?'), ('Huda reads from {A} to {B}', 'How long does Huda read?'), ('A film is from {A} to {B}', 'How long is the film?'), ('A cake goes in the oven at {A} It is ready at {B}', 'How long does it bake?'), ('A game starts at {A} It ends at {B}', 'How long is the game?')]
LATE = [('School starts at {A} It lasts {B}.', 'What time does it end?'), ('A shop opens at {A} It closes {B} later.', 'What time does it close?'), ('A trip starts at {A} It takes {B}.', 'What time does it end?'), ('A fair opens at {A} It is open for {B}.', 'What time does it close?'), ('Reem starts work at {A} Reem works for {B}.', 'What time does Reem stop?'), ('A train leaves at {A} The trip takes {B}.', 'What time does it arrive?'), ('A cook starts at {A} The cook works for {B}.', 'What time does the cook stop?')]
RACE = [('Omar runs a race in {A}. Joud runs it in {B}.', 'How many seconds faster is the winner?')]
def starts(r, t=None): return r.choice([8, 9, 10, 11, 13] if t and re.match('Class|A lesson', t[0]) else [7, 8, 9, 10, 13, 14, 15, 16, 17, 18]) * 60 + r.choice([5 * k for k in range(1, 12)])
def durations(r, pick, calc, check, stories):
    E = lambda t: End(starts(r, t), r.choice([15, 20, 25, 30, 35, 40, 45, 50]), t); B = lambda t: Begin(starts(r, t), r.choice([10, 15, 20, 25, 30, 35, 40, 45]), t)
    e = lambda t: (lambda s: s if s and len(s.F[1]) and s.lv > 100 else None)(E(t)); ch = lambda: Big(r.randrange(61, 180) // 5 * 5, HM)
    return [stories('Find the end time', ENDT[:7], e), stories('Find the start time', BEG, lambda t: (lambda s: s if s and s.lv > 100 or s and r.random() < .3 else None)(B(t))), calc(ch, lambda s: s.K[1] % 60 and s.K[1] < 120)], [pick(lambda: E(ENDT[7])), pick(ch)]
def startend(r, pick, calc, check, stories):
    s_ = lambda: starts(r); near = lambda: (lambda s: Dur(s, s + r.randrange(20, 56) // 5 * 5))(s_()); far = lambda t: (lambda s, d: Dur(s, s + d, t) if d % 60 else None)(starts(r, t), r.randrange(70, 170) // 5 * 5)
    hard = lambda s: s.lv > 100; ff = lambda t: (lambda s: s if s and s.st[0][:3] == 'To ' and int(s.sm[1]) < 60 else None)(far(t))
    return [calc(near, hard), check(near, hard), stories('Find how long', DURT, ff)], [pick(near, hard), pick(lambda: ff(DURT[1]))]
def solvetime(r, pick, calc, check, stories):
    E = lambda t: End(starts(r, t), r.choice([15, 20, 30, 45]), t); near = lambda t: (lambda s: Dur(s, s + r.randrange(20, 56) // 5 * 5, t))(starts(r, t))
    cm = lambda: (lambda x, y: C2(x, y, *r.choice([(HM, '2', 's'), (HM, 's', '2'), (MS, '2', 's'), (MS, 's', '2')])))(*(lambda a: r.sample([a, a + r.choice([-10, 10, 20, 40, 0, 0])], 2))(r.randrange(65, 190) // 5 * 5))
    return [stories('Find the end time', ENDT[:7], lambda t: (lambda s: s if s and s.lv > 100 else None)(E(t))), stories('Find how long', DURT, lambda t: (lambda s: s if s and s.lv > 100 else None)(near(t))), calc(cm, lambda s: s.K[1] != s.K[2])], [pick(lambda: E(ENDT[7])), pick(cm)]
def minsec(r, pick, calc, check, stories):
    sm = lambda: Small(r.randrange(1, 6), r.choice([0, *range(5, 58), *range(5, 58)]), MS); bg = lambda: Big(r.randrange(61, 330), MS); cm = lambda: (lambda x, y: C2(x, y, MS, *r.choice([('2', 's'), ('s', '2')])))(*(lambda a: r.sample([a, a + r.choice([-9, 7, 12, 30, 40, 0, 0])], 2))(r.randrange(65, 290)))
    return [calc(sm, lambda s: s.K[2]), calc(bg, lambda s: s.K[1] % 60 and s.K[1] > 120), calc(cm, lambda s: s.K[1] != s.K[2])], [pick(sm), pick(bg)]
FAST = [('Omar runs a race in {A} seconds. Joud runs it in {B} seconds.', 'How many seconds faster is Joud?'), ]
def unitstime(r, pick, calc, check, stories):
    R = r.randrange; pr = [(DH_, 4), (WD, 9), (HM, 6), (MS, 6)]; c = []
    def ch(): u, m = pr[(c.append(0) or len(c)) % 4]; return Small(R(2, m), 0, u)
    def bk_(): u, m = pr[(c.append(0) or len(c)) % 4]; return Big(R(2, m) * u.R, u)
    def cm(): u, m = pr[(c.append(0) or len(c)) % 4]; a = R(1, m); x = a * u.R; y = x + r.choice([-2, 0, 2, 4] if u in (WD, DH_) else [-10, 0, 10, 20, 30]); return C2(*r.choice([(x, y, u, '2', 's'), (y, x, u, 's', '2')]))
    return [calc(ch, lambda s: s.K[3] == 'weeks', 'Change to the smaller unit'), calc(bk_, lambda s: s.K[2] == 'hours', 'Change to the bigger unit'), calc(cm, lambda s: s.K[1] != s.K[2])], [pick(ch), pick(cm)]
def ampm(r, pick, calc, check, stories):
    D1 = DAY[:]; r.shuffle(D1); am = [d for d in D1 if d[2] == 'morning'][:4]; pm = [d for d in D1 if d[2] != 'morning'][:5]; order = [x for p in zip(am, pm) for x in p] + pm[4:]; it = iter(order); W = iter(r.sample([w for w in WHO if w != 'Omar'], 10))
    one = lambda: AmPm(next(it), next(W), r.choice([5, 10, 15, 20, 25, 30, 40, 45])); R = r.randrange; dr = lambda: Noon(R(6, 12), R(2, 10)); en = lambda t: Noon(R(7, 9), R(5, 8), t=t) if t[0][:6] == 'School' else Noon(R(6, 12), R(3, 10), t=t)
    return [calc(one, name='Use a.m. or p.m.'), calc(dr, lambda s: s.K[2] in range(4, 8)), stories('Go past noon', LATE, en)], [pick(one), pick(dr)]
TIME = {'g2-hours-and-minutes-use-durations': durations, 'g2-hours-and-minutes-use-start-and-end-times': startend, 'g2-solve-problems-with-time': solvetime, 'g2-minutes-and-seconds': minsec, 'g2-units-of-time': unitstime, 'g2-use-am-and-pm': ampm}

BUY1 = [('{A} is the price of a ball. You pay with {B}.', ''), ('A pen costs {A}. You pay with {B}.', ''), ('A cap costs {A}. You pay with {B}.', ''), ('A juice costs {A}. You pay with {B}.', ''), ('A book costs {A}. You pay with {B}.', ''), ('A cake costs {A}. You pay with {B}.', ''), ('A toy car costs {A}. You pay with {B}.', ''), ('A sandwich costs {A}. You pay with {B}.', ''), ('A notebook costs {A}. You pay with {B}.', ''), ('A ruler costs {A}. You pay with {B}.', '')]
CO = [('A cake costs {A}. A juice costs {B}.', 'How much do they cost in all?'), ('A ball costs {A}. A pen costs {B}.', 'How much do they cost in all?'), ('Noor has {A}. Noor gets {B} more.', 'How much money does Noor have now?'), ('Ali saves {A}. Sara saves {B}.', 'How much do they save in all?'), ('A book costs {A}. A ruler costs {B}.', 'How much do they cost in all?'), ('Huda spends {A} on bread and {B} on milk.', 'How much does Huda spend in all?'), ('Yusuf has {A} in a box and {B} in a bag.', 'How much money does Yusuf have in all?'), ('A sandwich costs {A}. A salad costs {B}.', 'How much do they cost in all?')]
SP = [('Noor has {A}. Noor spends {B}.', 'How much is left?'), ('Ali has {A}. Ali buys a juice for {B}.', 'How much is left?'), ('A ball costs {A}. A pen costs {B}.', 'How much more does the ball cost?'), ('Reem has {A}. Reem gives {B} to a friend.', 'How much is left?'), ('A book costs {A}. A cap costs {B}.', 'How much less does the cap cost?'), ('Hamad has {A}. Hamad puts {B} in a money box.', 'How much is left?'), ('Sara saves {A}. Mo saves {B}.', 'How much more does Sara save?'), ('Huda has {A}. Huda buys a cake for {B}.', 'How much is left?')]
CAP = [('A pitcher has {A} of water. Ali adds {B}.', 'How much water is in the pitcher now?', '+'), ('A red pot has {A} of soup. A blue pot has {B} of soup.', 'How much soup in all?', '+'), ('A tank has {A} of water. Huda uses {B}.', 'How much water is left?', '-'), ('A bucket has {A} of water. Noor pours out {B}.', 'How much water is left?', '-'), ('A big bottle holds {A}. A small bottle holds {B}.', 'How much more does the big bottle hold?', '-'), ('A cook uses {A} of milk and {B} of water.', 'How much liquid is that in all?', '+'), ('A shop sells {A} of juice in the morning and {B} at night.', 'How much juice is sold in all?', '+'), ('A pan holds {A}. It has {B} of water in it.', 'How much more water fits?', '-')]
MAS = [('A book is {A}. A bag is {B}.', 'What is the total mass?', '+'), ('A box of apples is {A}. A box of dates is {B}.', 'What is the total mass?', '+'), ('A bag of rice is {A}. A cook uses {B}.', 'How much rice is left?', '-'), ('A melon is {A}. A cake is {B}.', 'How much heavier is the melon?', '-'), ('Flour is {A}. Sugar is {B}.', 'What is the total mass?', '+'), ('A shop has {A} of fish. It sells {B}.', 'How much fish is left?', '-'), ('A big parcel is {A}. A small parcel is {B}.', 'How much heavier is the big parcel?', '-'), ('A farmer picks {A} of tomatoes and {B} of onions.', 'What is the total mass?', '+')]
AL = [('A table is {A} cm long. A desk is {B} cm long. They are end to end.', 'How long are they in all?'), ]
LN = [('A red ribbon is {a} cm long. A blue ribbon is {b} cm long.', 'How long are they in all?', 'cm'), ('A shelf is {a} cm long. A box is {b} cm long. They are end to end.', 'How long are they in all?', 'cm'), ('A train of blocks is {a} cm long. Ali adds {b} cm.', 'How long is it now?', 'cm'), ('Sara walks {a} m. Then Sara walks {b} m more.', 'How far does Sara walk in all?', 'm'), ('A plant is {a} cm tall. It grows {b} cm.', 'How tall is it now?', 'cm'), ('A rope is {a} m long. A second rope is {b} m long.', 'How long are they in all?', 'm'), ('Hamad draws a line of {a} mm. Then Hamad draws {b} mm more.', 'How long is the line now?', 'mm'), ('A fence is {a} m long. A farmer builds {b} m more.', 'How long is it now?', 'm')]
LS = [('A rope is {a} cm long. Saad cuts off {b} cm.', 'How much rope is left?', 'cm', '-'), ('A desk is {a} cm long. A book is {b} cm long.', 'How much longer is the desk?', 'cm', '>'), ('A path is {a} m long. Noor walks {b} m.', 'How far is left?', 'm', '-'), ('A plant is {a} cm tall. A flower is {b} cm tall.', 'How much taller is the plant?', 'cm', '>'), ('A ribbon is {a} cm long. Reem uses {b} cm.', 'How much ribbon is left?', 'cm', '-'), ('A bus is {a} m long. A car is {b} m long.', 'How much longer is the bus?', 'm', '>'), ('A pencil is {a} mm long. A crayon is {b} mm long.', 'How much longer is the pencil?', 'mm', '>'), ('A pipe is {a} cm long. A worker cuts off {b} cm.', 'How much pipe is left?', 'cm', '-')]
def alt(c, *L): return L[(c.append(0) or len(c)) % len(L)]
def addsub(u, S, hi):
    def make(r, pick, calc, check, stories):
        R = r.randrange; h = lambda a, b: R(a, b) * 50; c = []
        def one(): op = alt(c, '+', '-'); a, b = h(3, 15), h(2, 12); return One(a, b, op, u) if (a + b < 1000 if op == '+' else a > b + 50) else None
        def two(car=False, op=None): op = op or alt(c, '+', '-'); w1, w2 = R(1, hi), R(1, hi); s1, s2 = h(1, 20), h(1, 20); return Two(w1, s1, w2, s2, op, u) if (op == '+' or w1 > w2) and (s1 + s2 >= 1000 if op == '+' else s1 < s2) == car and s1 != s2 else None
        kg1 = lambda t: tale(two(False, t[2]), t)
        fill = lambda: Fill(h(2, 19), u, '-', r.choice([1, 1, 2]))
        return [calc(lambda: two(), lambda s: s.K[1] == '+', f'Add and subtract {u.B} and {u.s}'), calc(fill, lambda s: s.K[2] == 1000), stories('Solve a word problem', S[:7], kg1)], [pick(two), pick(fill)]
    return make
def addlen(r, pick, calc, check, stories):
    R = r.randrange; mm = lambda: Mix(R(2, 10), R(2, 15), '+', CM, r.random() < .5); two = lambda: (lambda a, b: Sum2(a, b, MC) if 100 < a + b < 200 and a % 5 + b % 5 else None)(R(35, 95), R(25, 95))
    def w(t): a, b = R(16, 75), R(12, 60); return story(t, '+', a, b) if a % 10 and b % 10 and a + b < 130 else None
    return [stories('Add lengths', LN[:7], w), calc(two), calc(mm)], [pick(two), pick(mm)]
def sublen(r, pick, calc, check, stories):
    R = r.randrange; mm = lambda: (lambda a, b: Mix(a, b, '-', CM) if b > a + 1 else None)(R(2, 9), R(6, 20)); fl_ = lambda: Fill(R(3, 19) * 5, MC, '-', r.choice([1, 1, 2, 3]))
    def w(t): a, b = (R(9, 15), R(3, 7)) if 'bus' in t[0] else (R(40, 99), R(12, 60)); return story(t[:3], t[3], a, b) if a > b + 5 and (b % 10) else None
    return [stories('Subtract lengths', LS[:7], w), calc(fl_, lambda s: s.K[2] == 100), calc(mm)], [pick(fl_), pick(mm)]
def perim(r, pick, calc, check, stories):
    R = r.randrange; U_ = ['cm', 'cm', 'm']; rec = lambda: (lambda l, w: Rec(l, w, r.choice(U_)) if l > w else None)(R(4, 14), R(2, 10)); sh = []; reg = lambda: Reg(alt(sh, 3, 4, 5, 6, 8, 5, 4), R(2, 11), r.choice(U_)); sd = lambda: (lambda l, w: Side(l, w, r.choice(U_)) if l > w + 1 else None)(R(4, 13), R(2, 9))
    return [calc(rec), calc(reg, lambda s: s.K[1] == 5), calc(sd)], [pick(rec), pick(reg)]
def convert(u, ws, vs_, both, S=None):
    """change to the small unit, change back, and is it right?"""
    def make(r, pick, calc, check, stories):
        w = lambda: r.choice(ws); v = lambda: r.choice(vs_); sm = lambda: Small(w(), v(), u); bg = lambda: Big(w() * u.R + v(), u); any_ = lambda: r.choice([sm, bg])()
        return [calc(sm, lambda s: s.K[2]), calc(bg, lambda s: s.K[1] % u.R), check(sm, lambda s: s.K[2])], [pick(sm), pick(bg)]
    return make
def whole(u, S):
    """make 1 L or 1 kg; how much is left of it; halves and thousands"""
    def make(r, pick, calc, check, stories):
        R = r.randrange; f = lambda: Fill(R(1, 19) * 50 + r.choice([0, 0, 0, 25]) * 0, u, '+'); g = lambda: Fill(R(2, 20) * 50, u, '-'); sm = lambda: Small(R(1, 9), r.choice([0, 100, 200, 250, 300, 500, 750]), u)
        def w(t): s = Fill(R(3, 19) * 50, u, '-'); x = 1000 - int(s.a.split()[0]); s.A, s.B = (u.sm(x), u.big(1)); s.__dict__.update(t=f'{t[0].format(A=s.A, B=s.B)} {t[1]}', two=f'{t[0].format(A="{o:" + s.A + "}", B="{b:" + s.B + "}")} {{y:{t[1]}}}', q=True, fin=f'The answer is {s.a}', key=('TF', x)); return s
        return [calc(f), calc(sm, lambda s: s.K[2]), stories('Solve a word problem', S, w)], [pick(f), pick(sm)]
    return make
WL = [('A bottle has {B} of water. Sara pours out {A}.', 'How much water is left?'), ('A pitcher holds {B}. It has {A} of water in it.', 'How much more water fits?'), ('Ali has {B} of milk. Ali drinks {A}.', 'How much milk is left?'), ('A cook needs {B} of water. The cook has {A}.', 'How much more water does the cook need?'), ('A pot has {B} of soup. A family eats {A}.', 'How much soup is left?'), ('A bottle holds {B}. Noor fills it with {A} of juice.', 'How much more juice fits?'), ('Huda has {B} of paint. Huda uses {A}.', 'How much paint is left?')]
WK = [('A bag has {B} of flour. Sara uses {A}.', 'How much flour is left?'), ('A cook needs {B} of rice. The cook has {A}.', 'How much more rice does the cook need?'), ('Ali has {B} of dates. Ali gives away {A}.', 'How much is left?'), ('A box holds {B} of nails. It has {A} in it.', 'How much more fits?'), ('A shop has {B} of cheese. It sells {A}.', 'How much cheese is left?'), ('A shop has {B} of soap. It sells {A}.', 'How much soap is left?'), ('Huda has {B} of clay. Huda uses {A}.', 'How much clay is left?')]
def mcm(r, pick, calc, check, stories):
    R = r.randrange; c = []; pr = lambda: alt(c, MC, CM); sm = lambda: (lambda u: Small(R(2, 10) if u is MC else R(2, 16), 0, u))(pr()); 
    def cm(): u = pr(); a = R(1, 10); x = a * u.R; return C2(*r.choice([(x, y, u, '2', 's'), (y, x, u, 's', '2')])) if (y := x + r.choice([0, -20, 30, 5, -5, 20, -2 * u.R // 5, 9 * u.R // 10])) > 0 else None
    def who(): a = R(101, 145); b = R(101, 145); return C2(a, b, MC, '2', 's') if abs(a - b) > 2 and a % 100 > 9 else None
    return [calc(sm, lambda s: s.K[3] == 'm', 'Change to the smaller unit'), calc(cm, lambda s: s.K[1] != s.K[2]), check(lambda: Small(R(1, 5), R(1, 10) * 10, MC) if r.random() < .5 else Small(R(2, 12), R(1, 10), CM), lambda s: s.K[3] == 'm')], [pick(sm), pick(cm)]
def inches(r, pick, calc, check, stories):
    R = r.randrange; c = []; pr = lambda: alt(c, (FI, 8), (YF, 14)); sm = lambda: (lambda p: Small(R(1, p[1]), 0, p[0]))(pr()); bg = lambda: (lambda p: Big(R(1, p[1]) * p[0].R, p[0]))(pr())
    def cm(): u, m = pr(); a = R(1, min(m, 7)); x = a * u.R; y = x + r.choice([0, 0, -2, 1, 3, 5, -1]); return C2(*r.choice([(x, y, u, '2', 's'), (y, x, u, 's', '2')])) if y > 0 else None
    return [calc(sm, lambda s: s.K[1] in (3, 4) and s.K[3] == 'feet', 'Change to the smaller unit'), calc(bg, lambda s: s.K[1] in (24, 36) and s.K[2] == 'feet', 'Change to the bigger unit'), calc(cm, lambda s: s.K[1] != s.K[2])], [pick(sm), pick(bg)]
def money(op):
    def make(r, pick, calc, check, stories):
        R = r.randrange; d = lambda: R(1, 19) * 5
        def two(car=None): a, b, x, y = R(1, 9), R(1, 9), d(), d(); k = x + y >= 100 if op == '+' else x < y; return Two(a, x, b, y, op, QD) if (op == '+' or a > b + (1 if k else 0)) and (car is None or k == car) and x + y != 100 and x != y else None
        S = (CO if op == '+' else SP)[:7]; c = []
        return [calc(lambda: two(False)), calc(lambda: two(True)), stories('Solve a word problem', S, lambda t: tale(two((t in c or c.append(t) or 1) and c.index(t) > 2 and r.random() < .5), t))], [pick(lambda: two(False)), pick(lambda: tale(two(False), (CO if op == '+' else SP)[7]))]
    return make
def change(r, pick, calc, check, stories):
    R = r.randrange
    def a(t): p = R(2, 19); y = r.choice([5, 10, 20, 50]); return paid(t, p * 100, y) if 1 < y - p < 45 else None
    def b(t): return paid(t, R(3, 19) * 5, 1)
    def c(t): w = R(1, 9); return paid(t, w * 100 + R(2, 19) * 5, r.choice([5, 10])) if w < 9 else None
    B = BUY1[1:]; cc = lambda t: (lambda s: s if s and len(s.st) == 3 and s.a.startswith('QR') else None)(c(t)); big = [B[k] for k in (1, 3, 4, 5, 6, 7, 2)]; sma = [B[k] for k in (0, 2, 8, 6, 7, 3, 4)]
    return [stories('Pay with riyals', big, a), stories('Pay with 1 riyal', [B[0], B[2], B[8], ('A pencil costs {A}. You pay with {B}.', ''), ('A stamp costs {A}. You pay with {B}.', ''), ('A balloon costs {A}. You pay with {B}.', ''), ('An eraser costs {A}. You pay with {B}.', '')], b), stories('Riyals and dirhams', big, cc)], [pick(lambda: b(B[7])), pick(lambda: cc(B[5]))]
def riyals(r, pick, calc, check, stories):
    N, K = [1, 5, 10, 50], [5, 10, 25, 50]; ct = lambda: Count(*sorted([r.choice(N), r.choice(N)], reverse=True), *sorted([r.choice(K), r.choice(K)], reverse=True)); ct_ = lambda: (lambda s: s if int(s.sm[1]) < 100 else None)(ct())
    bg = lambda: Big(r.randrange(21, 80) * 5, QD); cm = lambda: (lambda x, y: C2(*r.choice([(x, y, QD, '2', 's'), (y, x, QD, 's', '2')])))(*(lambda a: (a, a + r.choice([0, 0, -50, 50, 25, -25, 90])))(r.choice([100, 200, 300, 125, 150, 250, 110, 275, 400])))
    return [calc(ct_), calc(bg, lambda s: s.K[1] % 100), calc(cm, lambda s: s.K[1] != s.K[2])], [pick(ct_), pick(cm)]
V100 = [0, *range(5, 100, 5), *range(1, 100)]
MEAS = {'g2-add-and-subtract-capacity-and-volume': addsub(LM, CAP, 7), 'g2-add-and-subtract-mass': addsub(KG, MAS, 7), 'g2-add-lengths': addlen, 'g2-subtract-lengths': sublen, 'g2-calculate-perimeter': perim, 'g2-compare-units-inches-feet-yards-and-centimetres': inches, 'g2-equivalent-capacities-and-volumes-litres-and-millilitres': whole(LM, WL), 'g2-equivalent-masses-kilograms-and-grams': whole(KG, WK),
        'g2-equivalent-lengths-centimetres-and-millimetres': convert(CM, range(2, 13), [0, 0, *range(1, 10)], 1), 'g2-equivalent-lengths-metres-and-centimetres': convert(MC, range(1, 10), [0] * 12 + V100, 1), 'g2-metres-centimetres-and-millimetres': mcm, 'g2-add-money-us-dollars-cents': money('+'), 'g2-subtract-money-us-dollars-cents': money('-'), 'g2-convert-pounds-and-pence-us-dollars-cents': convert(QD, range(1, 10), [*V100] * 2, 1), 'g2-find-change-us-dollars-cents': change, 'g2-pounds-and-pence-us-dollars-cents': riyals}
LESSONS = {**MEAS, **TIME}
def lessons(): I_ = index(); return {s: lesson(s, I_[s], f) for s, f in LESSONS.items()}
