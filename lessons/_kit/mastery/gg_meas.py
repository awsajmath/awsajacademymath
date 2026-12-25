"""Mastery Practice, Grade 2: two units together (m and cm, cm and mm, kg and g, L and mL, riyals and dirhams, feet and inches,
hours and minutes): change, make 1 whole, add, subtract, compare; perimeter; money; change."""
from gg_core import *
from gg_big import TB

class U:
    """a big unit B = R small units s. And = the word between them"""
    def __init__(u, B, s, R, And=' ', Bn=None, sn=None, one=None): u.B, u.s, u.R, u.And, u.Bn, u.sn, u.one = B, s, R, And, Bn or B, sn or s, one or {}
    def big(u, v): return f'QR {n_(v)}' if u.B == 'QR' else f'{n_(v)} {u.one.get(u.B, u.B) if v == 1 else u.B}'
    def sm(u, v): return f'{n_(v)} {u.one.get(u.s, u.s) if v == 1 else u.s}'
    def two(u, w, v): return u.And.join(([u.big(w)] if w else []) + ([u.sm(v)] if v or not w else []))
    def of(u, t): return u.two(*divmod(t, u.R))
MC = U('m', 'cm', 100, Bn='meters', sn='centimeters'); CM = U('cm', 'mm', 10, Bn='centimeters', sn='millimeters'); KG = U('kg', 'g', 1000, Bn='kilograms', sn='grams'); LM = U('L', 'mL', 1000, Bn='liters', sn='milliliters')
QD = U('QR', 'dh', 100, ' and ', 'riyals', 'dirhams'); FI = U('feet', 'inches', 12, ' ', one={'feet': 'foot', 'inches': 'inch'}); YF = U('yards', 'feet', 3, ' ', one={'yards': 'yard', 'feet': 'foot'})
HM = U('hours', 'minutes', 60, ' and ', one={'hours': 'hour', 'minutes': 'minute'}); MS = U('minutes', 'seconds', 60, ' and ', one={'minutes': 'minute', 'seconds': 'second'}); DH_ = U('days', 'hours', 24, one={'days': 'day', 'hours': 'hour'}); WD = U('weeks', 'days', 7, one={'weeks': 'week', 'days': 'day'})
cap = lambda t: t[0].upper() + t[1:]
AR = lambda op, a, b, r: TO(op, a, b, r) if op in '+-' else TB(op, a, b, r) if max(a, b) > 12 or op == '÷' and a > 60 else TO(op, a, b, r)
def sh_(t): return re.sub(' hours?', ' h', re.sub(' minutes?', ' min', re.sub(' seconds?', ' s', t)))
def eqs(*L): return lines(*L, z=24, y=36 if len(L) > 2 else 52, g=42 if len(L) > 2 else 50)
def rate(u): return f'{u.big(1)} = {u.sm(u.R)}'


# ------------------------------------------------------------------ change
def Small(w, v, u):
    """3 m 20 cm in cm"""
    t = w * u.R; r = t + v; A = u.two(w, v); a = u.sm(r); m = f'{w} × {n_(u.R)}'
    k1 = f'Know the fact: {u.big(1)} = [[{n_(u.R)}]] {u.s}'
    st = [k1, f'Change the {u.Bn}: {u.big(w)} = [[{n_(t)}]] {u.s}', f'Add: {n_(t)} + {v} = [[{n_(r)}]]'] if v else [k1, f'Multiply: {m} = [[{n_(t)}]]', f'Write the unit: [[{a}]]']
    C = [('Know the fact', f'{{b:{u.big(1)}}} is {{o:{u.sm(u.R)}}}.', eqs((u.big(1), BL), (f'= {u.sm(u.R)}', OR)))]
    if v: C += [(f'Change the {u.Bn}', f'{{b:{u.big(w)}}} = {{b:{u.sm(t)}}}.', bond(110, 36, '?', '', '', '#111', BL, OR, 50, 25, 16) + tx(60, 84, sh_(u.big(w)), 13 if len(sh_(u.big(w))) < 6 else 12, BL) + tx(160, 84, sh_(u.sm(v)), 13 if len(sh_(u.sm(v))) < 6 else 12, OR) + tx(60, 124, n_(t), 18, BL) + tx(160, 124, v, 18, OR)), ('Add', f'{{b:{n_(t)}}} + {{o:{v}}} = {{y:{a}}}. {{g:✓}}', eqs((f'{n_(t)} + {v}', '#111'), (f'= {a}', '#111', 1)))]
    else: C += [('Multiply', f'{{b:{w}}} × {{o:{n_(u.R)}}} = {n_(t)}.', bar(w, n_(u.R), n_(t), foot=u.big(w)) if w < 7 else pic_word(f'{m} = {n_(t)}')), ('Write the unit', f'{u.big(w)} = {{y:{a}}}. {{g:✓}}', eqs((u.big(w), BL), (f'= {a}', '#111', 1)))]
    z = str(w) + str(v)
    return Q(t=f'Write {A} in {u.sn}.', q=True, a=a, fin=f'{A} = {a}', sm=(f'{n_(t)} + {v}' if v else m, n_(r)), T=AR('+', t, v, r) if v else AR('×', w, u.R, r), st=st, sy=f'{rate(u)}. / I change the {u.Bn}' + (f'. / Then I add the {u.sn}.' if v else ' by multiplying.'), mk=[f'Make a card for each {u.one.get(u.B, u.Bn.rstrip("s"))}: {w}.', f'Write {n_(u.R)} {u.sn} on each card.', 'Add all the numbers.'], se=['Draw a bar.', f'Write {n_(u.R)} in each part. Draw {w} parts.' if w > 1 else f'Write {n_(u.R)} in the bar.', f'Add {v} more.' if v else 'Find the whole.'], title=f'Change to {u.sn}', ex=A, key=('Small', w, v, u.B, u.s), lv=r,
             F=(eqs((A, BL), (f'= ? {u.s}', '#111')), eqs((f'{u.big(w)} = {u.sm(t)}', BL), *([(f'+ {u.sm(v)}', OR)] if v else []), (f'= {a}', '#111', 1))), C=C, w=(u.sm(int(z) if int(z) != r else w + v), f'did not change the {u.Bn} to {u.sn}') if v else (u.sm(w * (10 if u.R != 10 else 100)), f'did not multiply by {n_(u.R)}'), fix=f'{rate(u)}.', bad=f'Do not write {u.sm(int(z))}. Change the {u.Bn} first.' if v and int(z) != r else f'{u.big(1)} is <b>not</b> {u.sm(10 if u.R != 10 else 100)}. It is {u.sm(u.R)}.', say=f'“{u.big(w)} is {u.sm(t)}' + (f'. {n_(t)} and {v} is {n_(r)}.”' if v else '.”'))
def Big(r, u):
    """265 cm in m and cm"""
    w, v = divmod(r, u.R); t = w * u.R; A = u.sm(r); a = u.two(w, v)
    if not w: return None
    k1 = f'Know the fact: {u.sm(u.R)} = [[{u.big(1)}]]'
    st = [k1, f'Take out the {u.Bn}: [[{u.big(w)}]], [[{u.sm(v)}]] left', f'Write both: [[{a}]]'] if v else [k1, f'Divide: {n_(r)} ÷ {n_(u.R)} = [[{w}]]', f'Write the unit: [[{a}]]']
    C = [('Know the fact', f'{{o:{u.sm(u.R)}}} is {{b:{u.big(1)}}}.', eqs((u.sm(u.R), OR), (f'= {u.big(1)}', BL)))]
    if v: C += [(f'Take out the {u.Bn}', f'{{b:{u.sm(t)}}} = {{b:{u.big(w)}}}. {{o:{u.sm(v)}}} {"is" if v == 1 else "are"} left.', bond(110, 36, n_(r), n_(t), v, '#111', BL, OR, 50, 25, 15) + tx(60, 124, u.big(w), 17, BL)), ('Write both', f'{A} = {{y:{a}}}. {{g:✓}}', eqs((A, '#111'), (f'= {a}', '#111', 1)))]
    else: C += [('Divide', f'{{b:{n_(r)}}} ÷ {{o:{n_(u.R)}}} = {w}.', eqs((f'{n_(r)} ÷ {n_(u.R)}', '#111'), (f'= {w}', '#111', 1))), ('Write the unit', f'{A} = {{y:{a}}}. {{g:✓}}', eqs((A, BL), (f'= {a}', '#111', 1)))]
    return Q(t=f'Write {A} in {u.Bn}' + (f' and {u.sn}.' if v else '.'), q=True, a=a, fin=f'{A} = {a}', sm=(f'{n_(r)} {M} {n_(t)}', n_(v)) if v else (f'{n_(r)} ÷ {n_(u.R)}', str(w)), T=AR('-', r, t, v) if v else AR('÷', r, u.R, w), st=st, sy=f'{u.sm(u.R)} is {u.big(1)}. / I make as many {u.Bn} as I can.', mk=[f'Write {n_(r)} on a card.', f'Take out {n_(u.R)} each time. That is {u.big(1)}.', 'Write what is left.' if v else f'Count the {u.Bn}.'], se=[f'Draw a bar for {n_(r)}.', f'Cut it into parts of {n_(u.R)}.', f'Count the {u.Bn}' + (' and what is left.' if v else '.')], title=f'Change to {u.Bn}' + (f' and {u.sn}' if v else ''), ex=A, key=('Big', r, u.B, u.s), lv=r,
             F=(eqs((A, BL), ('= ?', '#111')), eqs((f'{u.sm(t)} = {u.big(w)}', BL), *([(f'{u.sm(v)} left', OR)] if v else []), (f'= {a}' if v else a, '#111', 1))), C=C, w=(u.two(w - 1, v), f'forgot 1 {u.one.get(u.B, u.Bn.rstrip("s"))}') if w > 1 else (u.big(r), 'only changed the unit'), fix=f'{rate(u)}.', bad=f'{u.big(1)} is <b>not</b> {u.sm(10 if u.R != 10 else 100)}. It is {u.sm(u.R)}.', say=f'“{u.sm(t)} is {u.big(w)}' + (f'. {u.sm(v)} {"is" if v == 1 else "are"} left.”' if v else '.”'))


# ------------------------------------------------------------------ make 1 whole
def Fill(x, u, form='+', w=1):
    """450 g + ? = 1 kg;  1 kg − 450 g = ?"""
    T = u.R * w; y = T - x; W = u.big(w); a = u.sm(y); t = f'{u.sm(x)} + ___ = {W}' if form == '+' else f'{W} {M} {u.sm(x)} ='; e = f'{n_(T)} {M} {x}'
    return Q(t=t, a=a, fin=f'{u.sm(x)} + {a} = {W}. The answer is {a}' if form == '+' else f'{W} {M} {u.sm(x)} = {a}', sm=(e, n_(y)), T=AR('-', T, x, y), st=[f'Change the whole: {W} = [[{n_(T)}]] {u.s}', f'Subtract: {e} = [[{n_(y)}]]', f'Check: {x} + {n_(y)} = [[{n_(T)}]]'], sy=f'{W} is {u.sm(T)}. / I subtract to find the other part.', mk=[f'Write {n_(T)} on a card. It is {W}.', f'Take away {x}.', 'Write what is left.'], se=['Draw a bar with 2 parts.', f'The whole is {n_(T)}. 1 part is {x}.', 'Find the other part.'], title=f'Make {W}' if form == '+' else f'Subtract from {W}', ex=t.rstrip(' ='), key=('Fill', x, T, u.B), lv=0,
             F=(top(10, 210, 48, W) + two_(x, y, 'b'), top(10, 210, 48, f'{W} = {n_(T)}') + two_(x, y)), w=(u.sm(y + (100 if u.R == 1000 else 10 if u.R == 100 else 1)), 'made more than ' + W), fix=f'The 2 parts must make {n_(T)}.', C=[('Change the whole', f'{{y:{W}}} is {{y:{u.sm(T)}}}.', eqs((W, '#111'), (f'= {u.sm(T)}', '#111', 1))), ('Subtract', f'{n_(T)} {M} {{b:{x}}} = {{o:{n_(y)}}}.', two_bar(x, y, T, 54)), ('Check', f'{{b:{x}}} + {{o:{n_(y)}}} = {n_(T)}. The answer is {{y:{a}}}. {{g:✓}}', eqs((f'{x} + {n_(y)}', '#111'), (f'= {n_(T)}', '#111', 1)))], bad=f'The 2 parts must make <b>{n_(T)}</b>, not {n_(T // 10) if T >= 100 else n_(T * 10)}.', say=f'“{W} is {u.sm(T)}. {x} and {n_(y)} make {n_(T)}.”')
def two_(a, b, q=None):
    k = max(56, min(144, 200 * a / (a + b))); return rect(10, k, 54, 38, LB, n_(a), BL) + rect(10 + k, 200 - k, 54, 38, YE if q else LO, '?' if q else n_(b), '#111' if q else OR)


# ------------------------------------------------------------------ add and subtract
def One(a, b, op, u, big=False):
    """34 cm + 25 cm"""
    r = a + b if op == '+' else a - b; s = '+' if op == '+' else M; f = u.big if big else u.sm; e = f'{f(a)} {s} {f(b)}'; un_ = (u.Bn if big else u.sn); A = f(r); x = f'{n_(a)} {s} {n_(b)}'
    return Q(t=f'{e} =', a=A, fin=f'{e} = {A}', sm=(x, n_(r)), T=TO(op, a, b, r), st=['Look at the units: they are [[w|the same]]', f'{"Add" if op == "+" else "Subtract"}: {x} = [[{n_(r)}]]', f'Write the unit: [[{A}]]'], sy=f'The units are the same. / I {"add" if op == "+" else "subtract"} the numbers.', mk=[f'Make {n_(a)} with 10s and 1s blocks.', f'{"Add" if op == "+" else "Take away"} {n_(b)}.', f'Read the number. Say "{un_}".'.replace('"', '')], se=['Draw a bar with 2 parts.', f'Write {n_(a)} and {n_(b)} on it.', 'Find the part you do not know.' if op == '-' else 'Find the whole.'], title=f'{"Add" if op == "+" else "Subtract"} {un_}', ex=e, key=('One', op, *sorted((a, b)), u.B, big), lv=r, F=(two_bar(a, b, r, 54, 'w'), two_bar(a, b, r, 54)) if op == '+' else (two_bar(b, r, a, 54, 'b'), two_bar(b, r, a, 54)),
             C=[('Look at the units', f'Both are {un_}. The units are {{y:the same}}.', eqs((f(a), BL), (f(b), OR))), ('Add' if op == '+' else 'Subtract', f'{{b:{n_(a)}}} {s} {{o:{n_(b)}}} = {{y:{n_(r)}}}.', two_bar(a, b, r, 54) if op == '+' else two_bar(b, r, a, 54)), ('Write the unit', f'The answer is {{y:{A}}}. {{g:✓}}', eqs((x, '#111'), (f'= {A}', '#111', 1)))], w=(f(r - 10 if op == '+' else r + 10), 'forgot 1 ten'), fix='Work with the ones, then the tens.', bad=f'Do not write only {n_(r)}. Write the unit: {A}.', say=f'“{n_(a)} {"and" if op == "+" else "take away"} {n_(b)} is {n_(r)}. The answer is {A}.”')
def Mix(a, b, op, u, sw=False):
    """30 mm + 6 cm = ? cm: change first"""
    A = a * u.R; r = a + b if op == '+' else b - a; s = '+' if op == '+' else M; e = f'{u.sm(A)} + {u.big(b)}' if op == '+' and not sw else f'{u.big(b)} {s} {u.sm(A)}'; x = f'{a} + {b}' if op == '+' and not sw else f'{b} {s} {a}'; an = u.big(r); wn = b + A if op == '+' else abs(b - A)
    L, R_ = (a, b) if op == '+' and not sw else (b, a)
    return Q(t=f'{e} = ? Write it in {u.B}.', a=an, fin=f'{e} = {an}', sm=(x, str(r)), T=TO(op, L, R_, r), st=[f'Change: {u.sm(A)} = [[{u.big(a)}]]', f'{"Add" if op == "+" else "Subtract"}: {x} = [[{r}]]', f'Write the unit: [[{an}]]'], sy=f'The units are not the same. / I change {u.s} to {u.B} first.', mk=[f'Write {u.sm(A)} on a card.', f'Change it to {u.big(a)}.', f'{"Add" if op == "+" else "Subtract"} with {u.big(b)}.'], se=['Look at the units.', f'Draw {u.big(a)} for {u.sm(A)}.', f'{"Add" if op == "+" else "Subtract"} the {u.Bn}.'], title='Change the unit first', ex=f'{e} = ? {u.B}', key=('Mix', op, a, b, u.B), lv=r, F=(eqs((e, '#111'), (f'{u.sm(A)} = {u.big(a)}', OR)), eqs((f'{u.sm(A)} = {u.big(a)}', OR), (f'{x} = {r}', '#111'), (an, '#111', 1))), w=(u.big(wn), 'did not change the unit'), fix=f'Change {u.s} to {u.B} first.',
             C=[('Change', f'{{o:{u.sm(A)}}} = {{o:{u.big(a)}}}. Now the units are the same.', eqs((u.sm(A), OR), (f'= {u.big(a)}', OR))), ('Add' if op == '+' else 'Subtract', f'{x} = {{y:{r}}}.', two_bar(L, R_, r, 54) if op == '+' else two_bar(a, r, b, 54)), ('Write the unit', f'The answer is {{y:{an}}}. {{g:✓}}', eqs((e, '#111'), (f'= {an}', '#111', 1)))], bad=f'Do not {"add" if op == "+" else "subtract"} {L if L == b else A} and {b if L != b else A}. The units are not the same.', say=f'“{u.sm(A)} is {u.big(a)}. The answer is {an}.”')
def Sum2(a, b, u):
    """54 cm + 72 cm, in m and cm"""
    r = a + b; w, v = divmod(r, u.R); e = f'{u.sm(a)} + {u.sm(b)}'; A = u.two(w, v)
    if not w: return None
    return Q(t=f'{e} = ? Write it in {u.B} and {u.s}.' if v else f'{e} = ? Write it in {u.B}.', q=True, a=A, fin=f'{e} = {A}', sm=(f'{a} + {b}', n_(r)), T=TO('+', a, b, r), st=[f'Add: {a} + {b} = [[{n_(r)}]]', f'Make {u.big(1)}: ' + (f'{n_(r)} {M} {n_(w * u.R)} = [[{v}]] {u.s} left' if v else f'{u.sm(u.R)} = [[{u.big(1)}]]'), f'Write: {u.sm(r)} = [[{A}]]'], sy=f'I add the {u.sn}. / {u.sm(u.R)} make {u.big(1)}.', mk=[f'Make {a} and {b} with blocks.', f'Take out {n_(u.R)}. It is {u.big(1)}.', 'Write what is left.'], se=['Draw a bar with 2 parts.', 'Add the parts.', f'Circle {n_(u.R)}. It is {u.big(1)}.'], title=f'Add, then make {u.big(1)}', ex=e, key=('One', '+', *sorted((a, b)), u.B, False), lv=r, F=(two_bar(a, b, r, 54, 'w'), eqs((f'{a} + {b} = {n_(r)}', BL), (f'{u.sm(r)} = {A}' if len(A) < 9 else A, '#111', 1))), w=(u.two(w, v + 10), 'added 1 ten too many'), fix='Add the ones, then the tens.',
             C=[('Add', f'{{b:{a}}} + {{o:{b}}} = {n_(r)}.', two_bar(a, b, r, 54)), (f'Make {u.big(1)}', f'{u.sm(u.R)} is {{y:{u.big(1)}}}. {v} {u.s} are left.' if v else f'{u.sm(u.R)} is {{y:{u.big(1)}}}.', bond(110, 36, n_(r), n_(w * u.R), v, '#111', BL, OR, 50, 24, 16) if v else eqs((u.sm(u.R), BL), (f'= {u.big(1)}', '#111', 1))), ('Write', f'{u.sm(r)} = {{y:{A}}}. {{g:✓}}', eqs((u.sm(r), '#111'), (f'= {A}', '#111', 1)))], bad=f'{u.sm(u.R)} make {u.big(1)}, <b>not</b> {u.big(10)}.', say=f'“{a} and {b} is {n_(r)}. That is {A}.”')
def Two(w1, s1, w2, s2, op, u):
    """2 L 600 mL + 1 L 300 mL, with or without a change of 1 big unit"""
    s = '+' if op == '+' else M; A, B = u.two(w1, s1), u.two(w2, s2); e = f'{A} {s} {B}'; R = u.R
    if op == '+':
        v0 = s1 + s2; car = v0 >= R; w, v = w1 + w2 + car, v0 - R * car; x = f'{s1} + {s2}'; y0 = v0
        if not s1 or not s2: return None
        st = [f'Add the {u.sn}: {x} = ' + (f'{n_(v0)}, [[{u.two(1, v0 - R)}]]' if car else f'[[{n_(v0)}]]'), f'Add the {u.Bn}: {w1} + {w2}' + ' + 1' * car + f' = [[{w}]]', f'Write both: [[{u.two(w, v)}]]']
    else:
        bor = s1 < s2; S = s1 + R * bor; W = w1 - bor; v, w = S - s2, W - w2; x = f'{n_(S)} {M} {s2}'; y0 = v; car = bor
        if w < 0 or not s2 or w * R + v == 0: return None
        su = f'Subtract the {u.sn}: {x} = [[{v}]]'; an = u.two(w, v)
        st = [f'Change 1 {u.one.get(u.B, u.Bn.rstrip("s"))}: {A} = ' + (u.big(W) + u.And if W else '') + f'[[{u.sm(S)}]]', su, f'Finish: ' + (f'{W} {M} {w2} = [[{w}]], ' if W or w2 else '') + f'[[{an}]]'] if bor else [su, f'Subtract the {u.Bn}: {W} {M} {w2} = [[{w}]]', f'Write both: [[{an}]]']
    an = u.two(w, v); vb = 'Add' if op == '+' else 'Subtract'; bx = lambda: eqs((x + f' = {n_(y0)}', OR), (f'{(w1 if op == "+" else W)} {s} {w2}' + (' + 1' if car and op == '+' else '') + f' = {w}', BL), (an, '#111', 1)); a_, b_ = (s1, s2) if op == '+' else (S, s2)
    C1 = (f'{vb} the {u.sn}', f'{{o:{x}}} = {{o:{n_(y0)}}}.' + (f' {u.sm(v0)} is {{r:{u.two(1, v0 - R)}}}.' if op == '+' and car else ''), eqs((x, OR), (f'= {n_(y0)}', OR)))
    C2 = (f'{vb} the {u.Bn}', f'{{b:{w1 if op == "+" else W} {s} {w2}}}' + (' + {r:1}' if car and op == '+' else '') + f' = {{b:{w}}}.', eqs((f'{w1 if op == "+" else W} {s} {w2}' + (' + 1' if car and op == '+' else ''), BL), (f'= {w}', BL)))
    if op == '-' and car: C = [(f'Change 1 {u.one.get(u.B, u.Bn.rstrip("s"))}', f'{{b:{A}}} = {{b:{u.big(W)}}}{u.And}{{r:{u.sm(S)}}}.' if W else f'{{b:{A}}} = {{r:{u.sm(S)}}}.', eqs((A, BL), (f'= {u.big(W) + u.And if W else ""}{u.sm(S)}', RE))), C1, ('Finish', (C2[1] + ' ' if W or w2 else '') + f'The answer is {{y:{an}}}. {{g:✓}}', eqs((f'{W} {M} {w2} = {w}', BL), (an, '#111', 1)))]
    else: C = [C1, C2, ('Write both', f'The answer is {{y:{an}}}. {{g:✓}}', eqs((e, '#111'), (f'= {an}', '#111', 1)))]
    wr = (u.two(w1 + w2, v), f'forgot the extra {u.big(1)}') if op == '+' and car else (u.two(w1 - w2, v), f'did not change {u.big(1)}') if op == '-' and car else (u.two(w + 1, v), f'made a mistake with the {u.Bn}')
    return Q(t=f'{e} =', a=an, fin=f'{e} = {an}', sm=(x, n_(y0)), T=TO(op, a_, b_, y0), st=st, sy=f'I {vb.lower()} the {u.sn}. / Then I {vb.lower()} the {u.Bn}.' if not car else f'I {vb.lower()} the {u.sn} first. / {rate(u)}.', mk=[f'Write {A} on 2 cards.', f'{"Add" if op == "+" else "Take away"} the {u.sn}. Then the {u.Bn}.', f'Read the {u.Bn} and the {u.sn}.'], se=[f'Write the {u.Bn} in one box and the {u.sn} in another.', f'{vb} in each box.', f'{u.sm(R)} make {u.big(1)}.' if car else 'Write both numbers.'], title=(f'{vb} {u.Bn} and {u.sn}' if u.B != 'QR' else f'{vb} money') if not car else f'Change {u.big(1)}', ex=e, key=('Two', op, *(sorted([(w1, s1), (w2, s2)]) if op == '+' else [(w1, s1), (w2, s2)]), u.B), lv=(1000 if car else 0) + w, A=A, B=B, mid=f'{x} = [[{n_(y0)}]], {w1 if op == "+" else W} {s} {w2}' + (' + 1' if car and op == '+' else '') + f' = [[{w}]]',
             F=(eqs((A, BL), (f'{s} {B}', OR)), bx()), C=C, w=wr, fix=f'{rate(u)}.' if car else f'Work with the {u.Bn} again.', bad=f'{vb} {u.sn} with {u.sn}, and {u.Bn} with {u.Bn}.' if not car else f'{u.big(1)} is {u.sm(R)}, <b>not</b> {u.sm(R // 10 if R != 60 else 100)}.', say=f'“{cap(u.sn)}: {n_(y0)}. {cap(u.Bn)}: {w}. The answer is {an}.”')
def tale(s, t):
    """the same problem in a story: {A} and {B} are its 2 amounts"""
    if not s: return None
    s.st = ['Read and color: 2 amounts', ('Add: ' if s.key[1] == '+' else 'Subtract: ') + s.mid, f'Write the unit: [[{s.a}]]']
    s.__dict__.update(t=f'{t[0].format(A=s.A, B=s.B)} {t[1]}', two=f'{t[0].format(A="{b:" + s.A + "}", B="{o:" + s.B + "}")} {{y:{t[1]}}}', q=True, fin=f'The answer is {s.a}'); op = s.key[1]
    s.C = [('Read and color', f'Color the {{b:first amount}} and the {{o:second amount}}. ' + ('We put them together, so {y:add}.' if op == '+' else 'We find what is left or the difference, so {y:subtract}.'), s.F[0]), ('Add' if op == '+' else 'Subtract', ' '.join(c[1].replace(' {g:✓}', '') for c in s.C[:2] if 'is {y:' not in c[1]), s.F[1]), ('Write the unit', f'The answer is {{y:{s.a}}}. {{g:✓}}', pic_word(s.a, '', '#111'))]; s.key = ('T',) + s.key; s.bad = 'Do not forget the units. Write both.' if ' ' in s.a else s.bad; return s


# ------------------------------------------------------------------ compare
def C2(x, y, u, fx, fy, who=None):
    """two amounts (in small units), written fx and fy"""
    f = lambda v, k: u.sm(v) if k == 's' else u.of(v); A, B = f(x, fx), f(y, fy); s = '<' if x < y else '>' if x > y else '='; W = {'<': 'less than', '>': 'greater than', '=': 'the same as'}[s]
    big, bf = (x, fx) if fx != 's' else (y, fy); w, v = divmod(big, u.R); sm = (f'{w} × {n_(u.R)}', n_(big)) if not v else (f'{n_(w * u.R)} + {v}', n_(big)); T_ = AR('×', w, u.R, big) if not v else AR('+', w * u.R, v, big); g = max(x, y)
    if A == B: return None
    br = lambda val, y0, c, C, t: rect(10, max(40, 200 * val / g), y0, 32, c, t, C, 17)
    end = lambda q: br(x, 14, LB, BL, '?' if q else n_(x)) + br(y, 78, LO, OR, '?' if q else n_(y)) + tx(12, 62, A, 14, BL, 'start') + tx(12, 126, B, 14, OR, 'start')
    ch = lambda val, t: f'{sh_(t)} = [[{n_(val)}]] {sh_(" " + u.s).strip()}' if len(t) > 14 else f'{t} = [[{n_(val)}]] {u.s}'
    st = ['Use the same unit: ' + ', '.join(([ch(x, A)] if fx != 's' else []) + ([ch(y, B)] if fy != 's' else [])), f'Compare the numbers: {n_(x)} is [[w|{W}]] {n_(y)}', f'Write the sign: {n_(x)} [[{s}]] {n_(y)}']
    q = f'Write <, > or =. {A} ___ {B}'; a = f'{A} {s} {B}'
    return Q(t=q, q=True, a=a, fin=a, sm=sm, T=T_, st=st, sy=f'I change both to {u.sn}. / Then I compare.', mk=[f'Write each amount in {u.sn} on a card.', 'Put the cards side by side.', 'Compare the numbers.'], se=['Draw a bar for each amount.', f'Write the {u.sn}.', 'Compare the bars.'], F=(end(True), end(False)), title='Compare: <, > or =', ex=f'{A} and {B}', key=('C2', *sorted((x, y)), u.B, u.s), lv=0,
             C=[('Use the same unit', (f'{{b:{A}}} = {{b:{u.sm(x)}}}.' if fx != 's' else f'{{o:{B}}} = {{o:{u.sm(y)}}}.') + f' {rate(u)}.', eqs((A, BL), (f'= {u.sm(x)}', BL)) if fx != 's' else eqs((B, OR), (f'= {u.sm(y)}', OR))), ('Compare the numbers', f'{{b:{n_(x)}}} is {{y:{W}}} {{o:{n_(y)}}}.', end(False)), ('Write the sign', f'{A} {{y:{s}}} {B}. {{g:✓}}', tx(86, 78, n_(x), min(30, 150 / len(n_(x))), BL, 'end') + hl(92, 46, 40, 44) + tx(112, 78, s, 32) + tx(138, 78, n_(y), min(30, 150 / len(n_(y))), OR, 'start'))], bad='Do not look only at the numbers. Look at the <b>units</b> first.', say=f'“{u.sm(x)} is {W} {u.sm(y)}.”', w=None)


# ------------------------------------------------------------------ perimeter
def quad(l, w, u, q=None, sq=False):
    W, H = (96, 60) if not sq else (70, 70); x, y = 110 - W / 2, 34; return rect(x, W, y, H, LB) + tx(110, y - 8, l, 18, BL) + tx(110, y + H + 20, l, 18, BL) + tx(x - 8, y + H / 2 + 6, w, 18, OR, 'end') + tx(x + W + 8, y + H / 2 + 6, w, 18, OR, 'start') + (tx(110, y + H / 2 + 7, q, 20) if q else '')
def Rec(l, w, u):
    s, r = l + w, 2 * (l + w); a = f'{r} {u}'; f = lambda v: f'{v} {u}'
    return Q(t=f'A rectangle is {l} {u} long and {w} {u} wide. Find the perimeter.', q=True, a=a, fin=f'{l} + {w} + {l} + {w} = {r}. The perimeter is {a}', sm=(f'{l} + {w} + {l} + {w}', str(r)), T=[dict(k='barmodel', mode='partwhole', whole='?', parts=[l, w, l, w], answer=r), dict(k='column', op='+', a=l + w, b=l + w, mode='steps')] if 0 else [dict(k='barmodel', mode='partwhole', whole='?', parts=[l, w, l, w], answer=r), dict(k='partwhole', whole='?', parts=[l, w, l, w], answer=r)], st=[f'Label all 4 sides: {l}, {w}, [[{l}]], [[{w}]]', f'Add the sides: {l} + {w} + {l} + {w} = [[{r}]]', f'Write the unit: [[{a}]]'], sy='A rectangle has 4 sides. / I add every side 1 time.', mk=[f'Use strips of {l} and {w}. Make a rectangle.', 'Put the 4 strips in a line.', 'Add the lengths.'], se=['Draw the rectangle.', 'Write a number on all 4 sides.', 'Add the 4 numbers.'], title='Perimeter of a rectangle', ex=f'{l} {u} by {w} {u}', key=('Rec', l, w, u), lv=r, F=(quad(l, w, u, '?'), quad(l, w, u, a)), w=(f(s), 'added only 2 sides'), fix='Add all 4 sides.',
             C=[('Label all 4 sides', f'Opposite sides are equal: {{b:{l}}}, {{o:{w}}}, {{b:{l}}}, {{o:{w}}}.', quad(l, w, u)), ('Add the sides', f'{{b:{l}}} + {{o:{w}}} + {{b:{l}}} + {{o:{w}}} = {r}.', eqs((f'{l} + {w} = {s}', '#111'), (f'{s} + {s} = {r}', '#111', 1))), ('Write the unit', f'The perimeter is {{y:{a}}}. {{g:✓}}', quad(l, w, u, a))], bad=f'Do not add only {l} and {w}. A rectangle has <b>4 sides</b>.', say=f'“{l}, {w}, {l} and {w} make {r}. The perimeter is {a}.”')
SH = {3: 'triangle', 4: 'square', 5: 'pentagon', 6: 'hexagon', 8: 'octagon'}
import math
def poly(n, e, q=None):
    R = 50; cx, cy = 110, 66; P_ = [(cx + R * math.cos(2 * math.pi * (i + .5) / n + math.pi / 2), cy + R * math.sin(2 * math.pi * (i + .5) / n + math.pi / 2)) for i in range(n)]
    if n == 3: cy = 78; P_ = [(cx + 56 * math.cos(2 * math.pi * (i + .5) / 3 + math.pi / 2), cy + 56 * math.sin(2 * math.pi * (i + .5) / 3 + math.pi / 2)) for i in range(3)]
    o = '<polygon points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in P_) + f'" fill="{LB}" stroke="#222" stroke-width="2"/>'
    for i in range(n): (x1, y1), (x2, y2) = P_[i], P_[(i + 1) % n]; mx_, my = (x1 + x2) / 2, (y1 + y2) / 2; d = math.hypot(mx_ - cx, my - cy); o += tx(round(cx + (mx_ - cx) * (d + 13) / d, 1), round(cy + (my - cy) * (d + 13) / d + 6, 1), e, 16, OR)
    return f'<g transform="translate({110 - 110 * .92:.1f} 4) scale(.92)">{o}</g>' + (tx(110, 72 if n > 3 else 82, q, 17) if q else '')
def Reg(n, e, u):
    r = n * e; a = f'{r} {u}'; nm = SH[n]; t = f'A square has sides of {e} {u}. Find the perimeter.' if n == 4 else f'{"An" if nm[0] in "aeiou" else "A"} {nm} has {n} equal sides. Each side is {e} {u}. Find the perimeter.'
    return Q(t=t, q=True, a=a, fin=f'{n} × {e} = {r}. The perimeter is {a}', sm=(f'{n} × {e}', str(r)), T=TO('×', n, e, r), st=[f'Count the sides: [[{n}]] equal sides', f'Multiply: {n} × {e} = [[{r}]]', f'Write the unit: [[{a}]]'], sy='All the sides are equal, / so I multiply.', mk=[f'Take {n} strips of {e}.', f'Make a {nm}.', 'Add the strips.'] if nm[0] != 'o' else [f'Take {n} strips of {e}.', 'Make the shape.', 'Add the strips.'], se=['Draw the shape.', f'Write {e} on all {n} sides.', f'Add {e}, {n} times.'], title='Equal sides: multiply', ex=f'{nm}, each side {e} {u}', key=('Reg', n, e, u), lv=r, F=(poly(n, e, '?'), poly(n, e, a)), w=(f'{n + e} {u}', f'added {n} and {e}'), fix=f'There are {n} sides of {e}.',
             C=[('Count the sides', f'A {nm} has {{b:{n}}} sides.' if nm[0] != 'o' else f'An {nm} has {{b:{n}}} sides.', poly(n, '')), ('Multiply', f'{{b:{n}}} sides of {{o:{e}}}. {n} × {e} = {r}.', bar(n, e, r)), ('Write the unit', f'The perimeter is {{y:{a}}}. {{g:✓}}', poly(n, e, a))], bad=f'Do not add {n} and {e}. There are <b>{n} sides</b> of {e}.', say=f'“{n} sides of {e} make {r}. The perimeter is {a}.”')
def Side(l, w, u):
    P0 = 2 * (l + w); a = f'{w} {u}'; h = l + w
    return Q(t=f'A rectangle has a perimeter of {P0} {u}. It is {l} {u} long. How wide is it?', q=True, a=a, fin=f'{h} {M} {l} = {w}. The width is {a}', sm=(f'{h} {M} {l}', str(w)), T=TO('-', h, l, w), st=[f'Take half: {P0} ÷ 2 = [[{h}]]', f'Subtract the length: {h} {M} {l} = [[{w}]]', f'Check: {l} + {w} + {l} + {w} = [[{P0}]]'], sy='Half of the perimeter / is 1 length and 1 width.', mk=[f'Take a string of {P0}. Fold it in half.', f'Cut off {l}.', 'What is left is the width.'], se=['Draw the rectangle.', f'Write {l} on the 2 long sides.', 'Find the 2 short sides.'], title='Find the width', ex=f'perimeter {P0} {u}, length {l} {u}', key=('Side', l, w, u), lv=P0, F=(quad(l, '?', u, f'{P0} {u}'), quad(l, w, u, f'{P0} {u}')), w=(f'{P0 - l} {u}', 'took away only 1 side'), fix='A rectangle has 2 long sides.',
             C=[('Take half', f'{P0} ÷ 2 = {{y:{h}}}. That is 1 length and 1 width.', two_bar(l, w, h, 54, 'b')), ('Subtract the length', f'{h} {M} {{b:{l}}} = {{o:{w}}}.', eqs((f'{h} {M} {l}', '#111'), (f'= {w}', OR, 1))), ('Check', f'{l} + {w} + {l} + {w} = {P0}. The width is {{y:{a}}}. {{g:✓}}', quad(l, w, u, f'{P0} {u}'))], bad=f'Do not take {l} from {P0} and stop. The rectangle has <b>2</b> long sides.', say=f'“Half of {P0} is {h}. {h} take away {l} is {w}. The width is {a}.”')


# ------------------------------------------------------------------ money
def Count(n1, n2, c1, c2):
    w, v = n1 + n2, c1 + c2; a = QD.two(w, v); t = f'QR {n1}, QR {n2}, {c1} dh and {c2} dh'
    return Q(t=f'You have {t}. How much money in all?', q=True, a=a, fin=f'{w} riyals and {v} dirhams = {a}', sm=(f'{c1} + {c2}', str(v)), T=TO('+', c1, c2, v), st=[f'Add the riyals: {n1} + {n2} = [[{w}]]', f'Add the dirhams: {c1} + {c2} = [[{v}]]', f'Write both: [[{a}]]'], sy='I add the riyals. / Then I add the dirhams.', mk=['Put the riyals together.', 'Put the dirhams together.', 'Count each group.'], se=['Draw 2 boxes: riyals and dirhams.', 'Write each number in its box.', 'Add in each box.'], title='Count the money', ex=t, key=('Count', *sorted((n1, n2)), *sorted((c1, c2))), lv=w, F=(coins(n1, n2, c1, c2), coins(n1, n2, c1, c2, a)), w=(QD.two(w, c1), f'forgot the {c2} dh'), fix='Count every coin.',
             C=[('Add the riyals', f'{{b:{n1}}} + {{b:{n2}}} = {{b:QR {w}}}.', coins(n1, n2, 0, 0)), ('Add the dirhams', f'{{o:{c1}}} + {{o:{c2}}} = {{o:{v} dh}}.', coins(0, 0, c1, c2)), ('Write both', f'The money is {{y:{a}}}. {{g:✓}}', coins(n1, n2, c1, c2, a))], bad='Do not add riyals and dirhams together. 1 riyal is <b>not</b> 1 dirham.', say=f'“I have {w} riyals and {v} dirhams.”')
def coins(a, b, c, d, t=None):
    o = ''; y = 20 if c else 44
    for i, v in enumerate((a, b)):
        if v: o += rect(22 + i * 92, 84, y, 38, LB, f'QR {v}', BL, 18)
    for i, v in enumerate((c, d)):
        if v: Y = 82 if a else 66; o += f'<circle cx="{66 + i * 88}" cy="{Y}" r="{19 if a else 30}" fill="{LO}" stroke="#222" stroke-width="1.6"/>' + tx(66 + i * 88, Y + (5 if a else 7), f'{v} dh', 13 if a else 18, OR)
    return o + (tx(110, 124, t, 19) if t else '')
def Pay(p, pay):
    """change by counting up; p in dirhams, pay in riyals"""
    w, c = divmod(p, 100); r = pay * 100 - p; W, v = divmod(r, 100); P_ = QD.of(p); a = QD.of(r); up = (w + 1) * 100; pr = 'dh' if p < 100 else 'QR'
    if r <= 0: return None
    if c: st = [f'Start at the price: [[{P_}]]', f'Count up: [[{v} dh]]' + (f', then [[QR {W}]]' if W else f' to QR {w + 1}'), f'Write the change: [[{a}]]']; sm = (f'100 {M} {c}', str(v)); T_ = TO('-', 100, c, v)
    else: st = [f'Start at the price: [[{P_}]]', f'Count up: QR {w} to QR {pay} is [[QR {W}]]', f'Write the change: [[{a}]]']; sm = (f'{pay} {M} {w}', str(W)); T_ = TO('-', pay, w, W)
    pts, labs = (['price', f'QR {w + 1}', f'QR {pay}'], [f'{v} dh', f'QR {W}']) if c and W else ([P_, f'QR {pay}'], [a])
    s = Q(t='', q=True, a=a, fin=f'{P_} + {a} = QR {pay}. The change is {a}', sm=sm, T=T_, st=st, sy=f'I start at the price. / I count up to QR {pay}.', mk=[f'Put QR {pay} on the table.', f'Take away {P_}.', 'Count what is left.'], se=['Draw a number line.', f'Start at {P_}. Jump to ' + (f'QR {w + 1}, then to QR {pay}.' if c and W else f'QR {pay}.'), 'Add the jumps.'], title='Count up to find change', ex=f'Price {P_}. Pay QR {pay}.', key=('Pay', p, pay), lv=p, F=(line(pts, ['?'] * len(labs), z=14), line(pts, labs, z=14)), w=(QD.two(W + 1, v), 'counted 1 riyal too many') if c else (f'QR {W + 1}', 'counted 1 too many'), fix='100 dh make QR 1.',
          C=[('Start at the price', f'The price is {{b:{P_}}}.', line(pts, ['?'] * len(labs), z=14)), ('Count up', (f'{{b:{P_}}} and {{o:{v} dh}} is QR {w + 1}.' + (f' QR {w + 1} and {{o:QR {W}}} is QR {pay}.' if W else '')) if c else f'{{b:QR {w}}} and {{o:QR {W}}} is QR {pay}.', line(pts, labs, z=14)), ('Write the change', f'The change is {{y:{a}}}. {{g:✓}}', eqs((f'QR {pay} {M} {P_}', '#111'), (f'= {a}', '#111', 1)))], bad=f'Do not write {QD.two(W + 1, v)}. Count up to QR {w + 1} first.' if c else 'Do not add the price and the money. Count up from the price.', say=f'“I start at {P_}. I count up to QR {pay}. The change is {a}.”')
    return s
def paid(t, p, pay):
    s = Pay(p, pay)
    if s: P_ = QD.of(p); f = lambda A, B: t[0].format(A=A, B=B); s.__dict__.update(t=f'{f(P_, f"QR {pay}")} How much change?', two=f'{f("{b:" + P_ + "}", "{o:QR " + str(pay) + "}")} {{y:How much change?}}')
    return s
