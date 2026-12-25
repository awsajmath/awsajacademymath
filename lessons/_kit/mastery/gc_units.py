"""Mastery Practice: units, Grades 3 and 4: change to a smaller or a bigger unit, 2 units together, and stories."""
from gc_base import *
from gc_calc import cvs, ex, val, SG, st2, ST, hop

# the bigger unit, the smaller unit (one, many), how many; what a child who mixes it up uses
U = dict(kmm=('km', 'km', 'm', 'm', 1000, 100), kgg=('kg', 'kg', 'g', 'g', 1000, 100), lml=('L', 'L', 'mL', 'mL', 1000, 100), mmm=('m', 'm', 'mm', 'mm', 1000, 100), mcm=('m', 'm', 'cm', 'cm', 100, 10), cmm=('cm', 'cm', 'mm', 'mm', 10, 100), hmin=('hour', 'hours', 'minute', 'minutes', 60, 100), mins=('minute', 'minutes', 'second', 'seconds', 60, 100),
         dh=('day', 'days', 'hour', 'hours', 24, 12), wd=('week', 'weeks', 'day', 'days', 7, 5), ftin=('foot', 'feet', 'inch', 'inches', 12, 10), ydft=('yard', 'yards', 'foot', 'feet', 3, 12), lboz=('pound', 'pounds', 'ounce', 'ounces', 16, 10), galqt=('gallon', 'gallons', 'quart', 'quarts', 4, 2), qtpt=('quart', 'quarts', 'pint', 'pints', 2, 4), ptc=('pint', 'pints', 'cup', 'cups', 2, 4))
def B(k, n): return U[k][0 if n == 1 else 1]
def S(k, n): return U[k][2 if n == 1 else 3]
def fact(k): return f'1 {U[k][0]} = {c(U[k][4])} {U[k][3]}'
def conv(k, rows): return dict(k='convert', **{'from': U[k][1] if U[k][0] != U[k][1] else U[k][0]}, to=U[k][3], factor=U[k][4], rows=rows)
def ten(f): return f in (10, 100, 1000)
def shorter(k): return k in ('kmm', 'mmm', 'mcm', 'cmm', 'ftin', 'ydft')
def kind(k): return 'long' if shorter(k) else 'heavy' if k in ('kgg', 'lboz') else 'much' if k in ('lml', 'galqt', 'qtpt', 'ptc') else 'time'
def boxes(k, n, q):
    """n big units, each one cut into the smaller unit"""
    f = U[k][4]
    if n > 8: return L3(f'{c(n)} × {c(f)}', (f'= {"?" if q else c(n * f)} {S(k, 2)}', '#111', 1))
    w = 200 / n; t = f'{c(f)}'; z = fit(t, w - 7); return ''.join(rect(10 + i * w, w, 26, 32, LB, f'1 {U[k][0]}' if w > (len(U[k][0]) + 2) * 7 else '1', BL, fit(f'1 {U[k][0]}', w - 8, 16) if w > (len(U[k][0]) + 2) * 7 else 15) + rect(10 + i * w, w, 58, 32, LO, t if len(t) * z * .54 < w + 1 else '', OR, z) for i in range(n)) + (hl(60, 97, 100, 28) if q else hl(30, 97, 160, 28)) + tx(110, 118, f'? {S(k, 2)}' if q else f'{c(n * f)} {S(k, 2)}', fit('8' * 12, 150, 18))


def down(k, n):
    """3 km = ___ m"""
    f = U[k][4]; r = n * f; b, s = B(k, n), S(k, 2)
    return G(title=f'Change {U[k][1]} to {s}', e=f'{c(n)} {b}', k=('d', k, n), t=f'{c(n)} {b} = ___ {s}', S=f'{c(n)} {b} = ? {s}', V=lambda v: f'{c(n)} {b} = {v} {s}', a=c(r), q=False, h=[f'Know the fact: 1 {U[k][0]} = [[{c(f)}]] {s}', f'Multiply: {c(n)} × {c(f)} = [[{c(r)}]]', f'Write the unit: [[{c(r)} {s}]]'], T=[conv(k, sorted({1, 2, n} if n > 2 else {1, 2, 3})), dict(k='pvslide', n=str(n), op='×', by=f) if ten(f) else dict(k='barmodel', mode='equal', groups=n, each=f, total='?', answer=r)] + ([dict(k='barmodel', mode='equal', groups=n, each=f, total='?', answer=r)] if ten(f) and n < 13 else [dict(k='column', op='×', a=n, b=f, mode='steps')] if n > 12 or not ten(f) else []), f=(boxes(k, n, True), boxes(k, n, False)), Q=f'{n} × {f} = ?',
             y=f'{fact(k)}. / A smaller unit needs more of them, so I multiply.', v=([f'Take {n if n < 13 else 10} card{"s" * (n > 1)}. Each card is 1 {U[k][0]}.', f'Write {c(f)} {s} on each card.', f'Find how many {s} there are.'], [f'Draw {n if n < 13 else "some"} box{"es" * (n > 1)}, 1 for each {U[k][0]}.', f'Write {c(f)} in each box.', 'Multiply.']),
             C=[('Know the fact', f'{{b:1 {U[k][0]}}} = {{o:{c(f)} {s}}}.', L3((f'1 {U[k][0]}', BL), (f'= {c(f)} {s}', OR))), ('Multiply', f'{{b:{c(n)}}} × {{o:{c(f)}}} = {{y:{c(r)}}}.', boxes(k, n, False)), ('Write the unit', f'{c(n)} {b} = {{y:{c(r)} {s}}}. {{g:✓}}', L3((f'{c(n)} {b}', BL), (f'= {c(r)} {s}', '#111', 1)))], bad=f'1 {U[k][0]} is <b>not</b> {c(U[k][5])} {s}. It is {c(f)} {s}.', si=f'“{fact(k)}. {c(n)} {b} is {c(r)} {s}.”',
             w=(c(n * U[k][5]), f'used {c(U[k][5])}, not {c(f)}'), fix='Think of the fact.')
def up(k, n):
    """8,000 m = ___ km"""
    f = U[k][4]; r = n * f; b, s = B(k, n), S(k, 2); w = n * f // U[k][5] if n * f % U[k][5] == 0 else 0
    return G(title=f'Change {s} to {U[k][1]}', e=f'{c(r)} {s}', k=('u', k, n), t=f'{c(r)} {s} = ___ {U[k][1]}', S=f'{c(r)} {s} = ? {U[k][1]}', V=lambda v: f'{c(r)} {s} = {v} {U[k][0] if v == "1" else U[k][1]}', a=c(n), q=False, h=[f'Know the fact: [[{c(f)}]] {s} = 1 {U[k][0]}', f'Divide: {c(r)} ÷ {c(f)} = [[{c(n)}]]', f'Write the unit: [[{c(n)} {b}]]'], T=[dict(k='pvslide', n=str(r), op='÷', by=f) if ten(f) else dict(k='barmodel', mode='group', total=r, each=f, groups='?', answer=n), dict(k='ratiotable', rows=[U[k][1], s], pairs=[[1, f], ['?', r]]) if 0 else dict(k='barmodel', mode='group', total=r, each=f, groups='?', answer=n) if ten(f) else dict(k='column', op='÷', a=r, b=f, layout='short') if f < 13 else nl(0, r, f, jumps=[[i * f, i * f + f, f'+{f}'] for i in range(n)])], f=(L3((f'{c(r)} {s}', OR), (f'{c(f)} {s} = 1 {U[k][0]}', '#111')), boxes(k, n, False) if n < 9 else L3((f'{c(r)} ÷ {c(f)}', OR), (f'= {c(n)} {b}', '#111', 1))), Q=f'{r} ÷ {f} = ?',
             y=f'{c(f)} {s} make 1 {U[k][0]}. / I need fewer big units, so I divide.', v=([f'Make {c(r)} with place value counters.', f'Take groups of {c(f)}.', 'Count the groups.'], [f'Draw a bar: {c(r)} {s}.', f'Cut it in parts of {c(f)}.', 'Count the parts.']),
             C=[('Know the fact', f'{{o:{c(f)} {s}}} = {{b:1 {U[k][0]}}}.', L3((f'{c(f)} {s}', OR), (f'= 1 {U[k][0]}', BL))), ('Divide', f'{{o:{c(r)}}} ÷ {{o:{c(f)}}} = {{y:{c(n)}}}.', L3((f'{c(r)} ÷ {c(f)}', OR), (f'= {c(n)}', '#111', 1))), ('Write the unit', f'{c(r)} {s} = {{y:{c(n)} {b}}}. {{g:✓}}', boxes(k, n, False) if n < 9 else L3((f'{c(r)} {s}', OR), (f'= {c(n)} {b}', '#111', 1)))], bad=f'Do not multiply. {dict(km="Kilometers", kg="Kilograms", L="Liters", m="Meters", cm="Centimeters").get(U[k][1], U[k][1].capitalize())} are bigger, so you need <b>fewer</b>.', si=f'“{c(f)} {s} make 1 {U[k][0]}. {c(r)} {s} is {c(n)} {b}.”', w=(c(w), f'used {c(U[k][5])}, not {c(f)}') if w and w != n else (c(r * f), 'multiplied, but had to divide'), fix='Think of the fact.')
def md_(g):
    """for a sheet with both: is it × or ÷?"""
    if g:
        d = g.k[0] == 'd'; g.h[1] = g.h[1].replace('Multiply:' if d else 'Divide:', '× or ÷?'); _, w, v = g.C[1]
        g.C[1] = ('× or ÷?', ('To a smaller unit: multiply. ' if d else 'To a bigger unit: divide. ') + w, v)
    return g
def mixd(k, n, x):
    """2 km 50 m = ___ m"""
    f = U[k][4]; m = n * f; r = m + x; e = f'{n} {B(k, n)} {x} {S(k, x)}'; s = S(k, 2); w = int(f'{n}{x}')
    if not 0 < x < f: return None
    return G(title='Change 2 units to 1 unit', e=e, k=('md', k, n, x), t=f'{e} = ___ {s}', S=f'{e} = ? {s}', V=lambda v: f'{e} = {v} {s}', a=c(r), q=False, h=[f'Change the big unit: {n} {B(k, n)} = [[{c(m)}]] {s}', f'Add the rest: {c(m)} + {x} = [[{c(r)}]]', f'Write the unit: [[{c(r)} {s}]]'], T=[bar('+', m, x), jump('+', m, x), col('+', m, x)], f=(barn([m, x], r, 'w').replace(f'>{c(m)}<', f'>{n} {B(k, n)}<'), barn([m, x], r)), Q=f'{m} + {x} = ?',
             y=f'I change {n} {B(k, n)} to {s}. / Then I add {x}.', v=([f'Put out {n} card{"s" * (n > 1)} of {c(f)}.', f'Put out {x} more.', 'Add them.'], [f'Draw a bar with 2 parts.', f'Write {c(m)} and {x} in the parts.', 'Add the parts.']),
             C=[('Change the big unit', f'{{b:{n} {B(k, n)}}} = {n} × {c(f)} = {{b:{c(m)} {s}}}.', L3((f'{n} {B(k, n)}', BL), (f'= {c(m)} {s}', BL))), ('Add the rest', f'{{b:{c(m)}}} + {{o:{x}}} = {{y:{c(r)}}}.', barn([m, x], r)), ('Write the unit', f'{e} = {{y:{c(r)} {s}}}. {{g:✓}}', L3(e, (f'= {c(r)} {s}', '#111', 1)))], bad=f'Do not only put the digits together. It is <b>not</b> {c(w)} {s}.' if w != r else f'Do not stop at {c(m)}. Add the {x} {S(k, x)}.', si=f'“{n} {B(k, n)} is {c(m)} {s}. {x} more is {c(r)} {s}.”', w=(c(w), f'only put the digits {n} and {x} together') if w != r else (c(m), f'did not add the {x} {S(k, x)}'), fix='Change the big unit first.')
def mixu(k, n, x):
    """6,450 m in km and m"""
    f = U[k][4]; m = n * f; r = m + x; a = f'{n} {B(k, n)} {x} {S(k, x)}'; s = S(k, 2); T0 = f'{c(r)} {s}'
    if not 0 < x < f: return None
    return G(title='Change 1 unit to 2 units', e=T0, k=('mu', k, n, x), t=f'Write {T0} in {U[k][1]} and {s}.', S=f'{T0} in {U[k][1]} and {s}', a=a, A=str(n) if 0 else c(x), F=f'{T0} = {a}', q=False, h=[f'Find the {U[k][1]}: {c(m)} {s} = [[{n}]] {B(k, n)}', f'Find the rest: {c(r)} {M} {c(m)} = [[{c(x)}]]', f'Write 2 units: [[{a}]]'], T=[bar('-', r, m), pw(r, [m, '?'], x), jump('-', r, m)], f=(barn([m, x], r, 1), barn([m, x], r).replace(f'>{c(m)}<', f'>{n} {B(k, n)}<').replace(f'>{c(x)}<', f'>{x} {S(k, x)}<') if len(U[k][0]) < 3 or x > r * .15 else barn([m, x], r)), Q=f'{r} {M} {m} = ?',
             y=f'I take out the groups of {c(f)}. / The rest stays in {s}.', v=([f'Make {c(r)} with place value counters.', f'Take out groups of {c(f)}. Each one is 1 {U[k][0]}.', 'Read what is left.'], [f'Draw a bar: {c(r)}.', f'Cut off {c(m)}.', 'Write the 2 units.']),
             C=[(f'Find the {U[k][1]}', f'{{b:{c(m)} {s}}} = {{b:{n} {B(k, n)}}}.' + ('' if ten(f) else f' {n + 1} × {f} = {(n + 1) * f} is too many.'), barn([m, x], r, 1)), ('Find the rest', f'{c(r)} {M} {{b:{c(m)}}} = {{o:{c(x)}}}.', L3(f'{c(r)} {M} {c(m)}', (f'= {c(x)}', OR, 1))), ('Write 2 units', f'{T0} = {{y:{a}}}. {{g:✓}}', L3(T0, (f'= {a}', '#111', 1)))], bad=f'The rest must be less than {c(f)} {s}.', si=f'“{c(m)} {s} is {n} {B(k, n)}. {c(x)} {S(k, x)} {"is" if x == 1 else "are"} left.”')
def cmpu(k, n, y):
    """4 minutes ___ 250 seconds"""
    f = U[k][4]; r = n * f
    if y <= 0 : return None
    G_ = '<' if r < y else '>' if r > y else '='; g = G_.replace('<', '&lt;').replace('>', '&gt;'); e1, e2 = f'{c(n)} {B(k, n)}', f'{c(y)} {S(k, y)}'; word = {'<': 'less', '>': 'greater', '=': 'equal'}[G_]
    pic = lambda q: tx(110, 36, e1, fit(e1, 200, 23), BL) + (tx(110, 64, f'= {c(r)} {S(k, 2)}', 17, BL) if not q else '') + tx(110, 88, '○' if q else g, 28, RE) + tx(110, 120, e2, fit(e2, 200, 23), OR)
    x = G(title='Compare 2 amounts', e=f'{e1} and {e2}', k=('c', k, n, y), t=f'Write <, > or =. <br>{e1} ___ {e2}', S=f'{e1} and {e2}', a=f'{e1} {G_} {e2}', q=False, h=[f'Same units: {e1} = [[{c(r)}]] {S(k, 2)}', f'Compare: {c(r)} [[{G_}]] {c(y)}', f'Write the sign: {e1} [[{G_}]] {e2}'], T=[dict(k='compare', a=r, b=y, towers=False), conv(k, [1, 2, n] if n > 2 else [1, 2, 3])] + ([dict(k='pvslide', n=str(n), op='×', by=f)] if ten(f) else [dict(k='column', op='×', a=n, b=f, mode='steps')] if 0 else []), f=(pic(1), pic(0)), Q=f'Compare {c(r)} and {c(y)}.', A=f'{c(r)} {G_} {c(y)}', F=f'{e1} {G_} {e2}',
             y=f'The units are different. / I change {U[k][1]} to {S(k, 2)} first.', v=([f'Write {e1} and {e2} on cards.', f'Change {e1} to {S(k, 2)}.', 'Compare the 2 numbers.'], [f'Draw 2 bars.', f'Write {c(r)} and {c(y)} on them.', 'Find the longer bar.']),
             C=[('Same units', f'{{b:{e1}}} = {{b:{c(r)} {S(k, 2)}}}.', L3((e1, BL), (f'= {c(r)} {S(k, 2)}', BL))), ('Compare', f'{{b:{c(r)}}} is {word}{" to" if G_ == "=" else " than"} {{o:{c(y)}}}.', L3((f'{c(r)} {g} {c(y)}', '#111'))), ('Write the sign', f'Use {{y:{g}}} between the 2 amounts. {{g:✓}}', pic(0))], bad='Do not compare the numbers first. The <b>units</b> are different.', si=f'“{e1} is {c(r)} {S(k, 2)}. That is {word}{" to" if G_ == "=" else " than"} {e2}.”')
    x.sy2 = (x.y, f'{e1} is [{word}] {"to" if G_ == "=" else "than"} {e2}.'); return x


# ------------------------------------------------------------------ stories: change the unit, then subtract, add or share
def cut(k, t, q, u, n, x, A, o='-'):
    """n big units, then take away (or add) x small units"""
    f = U[k][4]; m = n * f; r = val(m, o, x)
    if r <= 0: return None
    return st2('Change the unit, then ' + ('subtract' if o == '-' else 'add'), t.replace('{A}', A).replace('{n}', f'{{b:{n} {B(k, n)}}}').replace('{x}', f'{{o:{x} {S(k, x)}}}') + ' {y:' + q.replace('{A}', A) + '}', [('change the unit', n, '×', f), ('+ or −?', m, o, x)], u or S(k, 2), ((barn([x, r], m, 1, C=(LO, LB), K_=(OR, BL), names=[S(k, x), '']) if o == '-' else barn([m, x], r, 'w', names=['', S(k, x)])).replace(f'>{c(m)}<', f'>{n} {B(k, n)}<'), barn([x, r], m, C=(LO, LB), K_=(OR, BL)) if o == '-' else barn([m, x], r)), [bar(o, m, x), jump(o, m, x), col(o, m, x)], f'The units are different. / First I change {U[k][1]} to {S(k, 2)}.', ([f'Change {n} {B(k, n)}: write {c(m)} {S(k, 2)}.', f'{"Take away" if o == "-" else "Add"} {x}.', 'Read the answer with its unit.'], [f'Draw a bar: {c(m)} {S(k, 2)}.', f'{"Cut off" if o == "-" else "Add a part of"} {x}.', 'Find the answer.']), f'Do not use {n} and {x} together. The units are different.', f'{n} {B(k, n)} = {n} × {c(f)} = {{y:{c(m)}}} {S(k, 2)}.')
CUT = dict(kmm=[('{A} walks {n}. Then {A} walks {x} more.', 'How many meters does {A} walk in all?', '+'), ('A race is {n} long. {A} has run {x}.', 'How many meters are left?', '-'), ('A road is {n} long. Workers fix {x} of it.', 'How many meters are left to fix?', '-'), ('A bus drives {n} and then {x} more.', 'How many meters does it drive?', '+')],
           kgg=[('A bag of flour has {n}. {A} uses {x}.', 'How many grams are left?', '-'), ('A box holds {n} of dates. {A} adds {x}.', 'How many grams are in the box now?', '+'), ('A shop has {n} of rice. It sells {x}.', 'How many grams are left?', '-')],
           lml=[('A pitcher has {n} of juice. {A} pours out {x}.', 'How much juice is left?', '-'), ('A bucket has {n} of water. {A} adds {x}.', 'How much water is in it now?', '+'), ('A pot has {n} of soup. The family eats {x}.', 'How much soup is left?', '-'), ('A tank has {n} of water. A plant gets {x}.', 'How much water is left?', '-')],
           mmm=[('A board is {n} long. {A} cuts off {x}.', 'How long is the board now?', '-'), ('A wire is {n} long. {A} joins {x} more.', 'How long is the wire now?', '+'), ('A shelf is {n} long. {A} cuts off {x}.', 'How long is the shelf now?', '-')],
           mcm=[('A ribbon is {n} long. {A} cuts off {x}.', 'How long is the ribbon now?', '-'), ('A rope is {n} long. {A} joins {x} more.', 'How long is the rope now?', '+'), ('A wall is {n} high. {A} paints the first {x}.', 'How much is not painted?', '-'), ('A path is {n} long. Tiles cover {x} of it.', 'How much has no tiles?', '-')],
           cmm=[('A pencil is {n} long. {A} uses it and {x} is gone.', 'How long is the pencil now?', '-')],
           hmin=[('A movie lasts {n}. {A} has watched {x}.', 'How many minutes are left?', '-'), ('{A} reads for {n}. Then {A} reads {x} more.', 'How many minutes does {A} read in all?', '+'), ('A trip takes {n}. The bus has driven for {x}.', 'How many minutes are left?', '-')],
           mins=[('A song lasts {n}. {A} has heard {x}.', 'How many seconds are left?', '-'), ('{A} jumps rope for {n} and then {x} more.', 'How many seconds does {A} jump in all?', '+')],
           dh=[('A trip lasts {n} and {x} more.', 'How many hours does the trip last?', '+')], wd=[('A holiday lasts {n}. {A} has been away for {x}.', 'How many days are left?', '-'), ('A course lasts {n} and {x} more.', 'How many days does the course last?', '+')],
           ftin=[('A board is {n} long. {A} cuts off {x}.', 'How many inches are left?', '-'), ('A plant was {n} tall. It grows {x}.', 'Find how many inches tall it is now.', '+'), ('A ribbon is {n} long. {A} uses {x}.', 'How many inches are left?', '-')], ydft=[('A rope is {n} long. {A} cuts off {x}.', 'How many feet are left?', '-'), ('A path is {n} long. Workers add {x}.', 'How many feet long is it now?', '+')],
           lboz=[('A bag has {n} of rice. {A} uses {x}.', 'How many ounces are left?', '-'), ('A box has {n} of nuts. {A} adds {x}.', 'How many ounces are in the box now?', '+')], galqt=[('A tank has {n} of water. {A} uses {x}.', 'How many quarts are left?', '-'), ('A shop has {n} of milk. It gets {x} more.', 'How many quarts does the shop have now?', '+')],
           qtpt=[('{A} has {n} of milk and uses {x}.', 'How many pints are left?', '-'), ('A pitcher has {n} of juice. {A} adds {x}.', 'How many pints are in the pitcher now?', '+')], ptc=[('A pot has {n} of soup. The family eats {x}.', 'How many cups are left?', '-'), ('A bowl has {n} of water. {A} adds {x}.', 'How many cups are in the bowl now?', '+')])


# ------------------------------------------------------------------ about: inches and cm, kg and pounds, miles and km
AB = dict(incm=('inch', 'inches', 'cm', 2, 5, '1 inch ≈ 2.5 cm'), kglb=('kg', 'kg', 'pounds', 5, 11, '1 kg ≈ 2.2 pounds'), mikm=('mile', 'miles', 'km', 5, 8, '5 miles ≈ 8 km'))
def about(k, g, back=False):
    """groups of the fact: 2 inches is about 5 cm, 5 kg is about 11 pounds, 5 miles is about 8 km"""
    o1, o2, s, p, q, F0 = AB[k]; n, r = g * p, g * q; x, y = (r, n) if back else (n, r); ux, uy = (s, o2) if back else (o2, s); px, py = (q, p) if back else (p, q); fa = f'{px} {ux} ≈ {py} {uy}'
    f = lambda z: ''.join(rect(10 + i * 200 / g, 200 / g, 24, 32, LB, str(px), BL, fit(str(px), 200 / g - 2, 18)) + rect(10 + i * 200 / g, 200 / g, 58, 32, LO, str(py), OR, fit(str(py), 200 / g - 2, 18)) for i in range(g)) + tx(110, 18, f'{x} {ux}', 16, BL) + (hl(50, 97, 120, 26) + tx(110, 117, f'? {uy}' if z else f'{y} {uy}', 18))
    return G(title=f'Change {ux} to {uy}', e=f'{x} {ux}', k=('a', k, g, back), t=f'{fa}.<br>Find about how many {uy} are in {x} {ux}.', S=f'{fa}, so {x} {ux} ≈ ? {uy}', a=str(y), F=f'{x} {ux} is about {y} {uy}', q=False, h=[f'Read the fact: {px} {ux} ≈ [[{py}]] {uy}', f'Count the groups: {x} ÷ {px} = [[{g}]]', f'Multiply: {g} × {py} = [[{y} {uy}]]'], T=[dict(k='barmodel', mode='equal', groups=g, each=py, total='?', answer=y), nl(0, y, py, jumps=[[i * py, i * py + py, f'+{py}'] for i in range(g)]), dict(k='array', rows=g, cols=py)], f=(f(1), f(0)), Q=f'{g} × {py} = ?', A=str(y),
             y=f'{px} {ux} is about {py} {uy}. / I count the groups of {px}.', v=([f'Write the fact on {g} cards.', f'Count the {ux}: {x}.', f'Count the {uy}.'], ['Draw 2 rows of boxes.', f'Write {px} on top and {py} under it.', f'Stop at {x} {ux}. Add the second row.']),
             C=[('Read the fact', f'{{b:{px} {ux}}} is about {{o:{py} {uy}}}.', L3((f'{px} {ux}', BL), (f'≈ {py} {uy}', OR))), ('Count the groups', f'{{b:{x}}} ÷ {{b:{px}}} = {{y:{g}}} groups.', f(1)), ('Multiply', f'{g} × {{o:{py}}} = {{y:{y}}}. It is about {y} {uy}. {{g:✓}}', f(0))], bad=f'≈ means <b>about</b>. The answer is close, not exact.', si=f'“{px} {ux} is about {py} {uy}. {g} groups is about {y} {uy}.”')


# ------------------------------------------------------------------ one-step and two-step measure stories (Grade 4)
def meas(i, r, A):
    R = r.randrange
    if i == 0: n, x, y = R(2, 6), R(2, 5), R(1, 9) * 50; return cutk('lml', n, x, y, 'A pitcher has {n} of juice. {A} fills {k} cups. Each cup holds {x}.', 'How much juice is left?', A)
    if i == 1: n, x, y = R(1, 4), R(2, 6), R(1, 9) * 50; return cutk('kgg', n, x, y, 'A bag has {n} of nuts. {A} fills {k} small bags. Each one has {x}.', 'How many grams are left?', A)
    if i == 2: n, x, y = R(2, 6), R(2, 6), R(3, 15) * 5; return cutk('mcm', n, x, y, 'A ribbon is {n} long. {A} cuts {k} pieces. Each piece is {x} long.', 'How much ribbon is left?', A)
    if i == 3: n, x, y = R(2, 5), R(2, 6), R(2, 8) * 5; return cutk('hmin', n, x, y, '{A} has {n} to study. {A} studies {k} subjects for {x} each.', 'How many minutes are left?', A)
    if i == 4: n, x, y = R(2, 7), R(2, 6), R(2, 12) * 50; return cutk('kmm', n, x, y, 'A path is {n} long. {A} has walked {k} parts. Each part is {x}.', 'How many meters are left?', A)
def cutk(k, n, m_, x, t, q, A):
    f = U[k][4]; w = n * f; p = m_ * x; r = w - p
    if r <= 0 or p < w * .2 or x == f: return None
    s = S(k, 2); W = f'{n} {B(k, n)}'
    g = st2('Multiply and subtract', t.replace('{A}', A).replace('{n}', f'{{r:{W}}}').replace('{k}', f'{{o:{m_}}}').replace('{x}', f'{{b:{x} {s}}}') + ' {y:' + q + '}', [('multiply', m_, '×', x), ('subtract', w, '-', p)], s, (relab(barn([p, r], w, 1), c(p), f'{m_} × {x}').replace(f'>{c(w)}<', f'>{W}<'), barn([p, r], w)), [bar('-', w, p), jump('-', w, p), col('-', w, p)], f'I change {W} to {c(w)} {s}. / Then I multiply and subtract.', ([f'Write {W} as {c(w)} {s}.', f'Take away {x}. Do it {m_} times.', 'Read what is left.'], [f'Draw a bar: {c(w)} {s}.', f'Color {m_} parts of {x}.', 'The rest is what is left.']), f'Change {W} to {c(w)} {s} first. The units must match.')
    g.h[0] = f'Change: {W} = [[{c(w)}]] {s}'; g.C[0] = ('Change', f'{{r:{W}}} = {{r:{c(w)} {s}}}. Draw a bar model.', relab(barn([p, r], w, 1), c(p), f'{m_} × {x}').replace(f'>{c(w)}<', f'>{c(w)} {s}<')); return g
ONE = [('1 apple has a mass of {a} g.', 'Find the mass of {b} apples.', 'g', (110, 190, 10), 3), ('1 notebook costs QR {a}.', 'Find the cost of {b} notebooks.', 'QR', (3, 15, 1), 3), ('A bus drives {a} km each day.', 'How far does it drive in {b} days?', 'km', (15, 90, 1), 3), ('1 bottle holds {a} mL.', 'Find how much {b} bottles hold.', 'mL', (150, 500, 50), 3), ('1 lesson lasts {a} minutes.', 'Find how long {b} lessons last.', 'minutes', (35, 55, 5), 2), ('1 box has a mass of {a} kg.', 'Find the mass of {b} boxes.', 'kg', (12, 30, 1), 3), ('{A} swims {a} m each day.', 'How far does {A} swim in {b} days?', 'm', (150, 500, 50), 3), ('1 plank is {a} cm long.', 'Find how long {b} planks are in one line.', 'cm', (65, 150, 5), 3)]
def one(i, r, A):
    t, q, u, (lo, hi, st), k0 = ONE[i]; a = r.randrange(lo, hi, st); b = r.randrange(k0, 8); R = a * b
    if a == b: return None
    U_ = f'QR {c(R)}' if u == 'QR' else f'{c(R)} {u}'; Z = lambda s: s.replace('{A}', A).replace('{a}', f'{{b:{a}}}').replace('{b}', f'{{o:{b}}}'); q1 = plain(Z(q)); e = f'{a} × {b}'
    return G(title='Multiply a measure', e=e, k=(a, b), t=Z(t) + ' {y:' + q1 + '}', a=U_, A=c(R), F=f'{e} = {c(R)}', u=1, q=True, h=['Read and draw', f'Multiply: {e} = [[{c(R)}]]', f'Write the unit: [[{U_}]]'], T=[dict(k='barmodel', mode='equal', groups=b, each=a, total='?', answer=R), dict(k='column', op='×', a=a, b=b, mode='steps'), nl(0, R, a, labels='ends', jumps=[[j * a, j * a + a, f'+{a}'] for j in range(b)])], f=(eqb(b, a, R, 'w'), eqb(b, a, R)), Q=f'{a} × {b} = ?',
             y='The amounts are equal, / so I multiply.', v=([f'Make {b} equal groups of {a}.', 'Put the groups together.', 'Say the total with its unit.'], [f'Draw a bar with {b} equal parts.', f'Write {a} in each part.', 'Find the whole.']), C=[('Read and draw', f'Draw {{o:{b}}} equal parts. Each part is {{b:{a}}}.', eqb(b, a, R, 'w')), ('Multiply', f'{{b:{a}}} × {{o:{b}}} = {{y:{c(R)}}}.', L3(e, (f'= {c(R)}', '#111', 1))), ('Write the unit', f'The answer is {{y:{U_}}}. {{g:✓}}', eqb(b, a, R))], bad=f'Do not write only {c(R)}. Write the unit: {U_}.', si=f'“{a} times {b} is {c(R)}. The answer is {U_}.”')
def tstr(h, m, ap=True): return f'{(h - 1) % 12 + 1}:{m:02d}' + ((' a.m.' if h < 12 else ' p.m.') if ap else '')
LA = [('Lunch', 11, 12), ('A class', 8, 10), ('A movie', 16, 18), ('A soccer game', 15, 17), ('A bus trip', 9, 14), ('A party', 14, 16), ('A visit to the museum', 9, 12), ('A swimming lesson', 13, 16)]
def howlong(i, r):
    nm, lo, hi = LA[i]; h = r.randrange(lo, hi + 1); m = r.randrange(5, 60, 5); d = r.randrange(25, 100, 5); x = 60 - m; y = d - x
    if y <= 0 or m == 0 or y > 60: return None
    H, E = h + 1, (h + 1) * 60 + y; e = f'{x} + {y}'; t1, t2, tm = tstr(h, m), tstr(E // 60, E % 60), tstr(H, 0); T_ = lambda q: (lambda L: '<path d="M8 78H212" stroke="#222" stroke-width="2.2"/>' + ''.join(f'<path d="M{X} 71v14" stroke="#222" stroke-width="2.2"/>' + tx(X, 108, s, 17) for X, s in L) + arc(26, 110, 70, True, '?' if q == 1 else f'{x} min', OR) + arc(110, 194, 70, True, '?' if q else f'{y} min', OR))([(26, tstr(h, m, False)), (110, tstr(H, 0, False)), (194, tstr(E // 60, E % 60, False))])
    if y == 60: return None
    return G(title='Find how long it lasts', e=e, k=(nm, h, m, d), t=f'{nm} starts at {{b:{t1}}} It ends at {{o:{t2}}} {{y:How many minutes does it last?}}', a=f'{d} minutes', A=str(d), F=f'{e} = {d}', u=1, q=True, h=[f'Jump to {tstr(H, 0, False)}: [[{x} min]]', f'Jump to {tstr(E // 60, E % 60, False)}: [[{y} min]]', f'Add: {x} + {y} = [[{d}]] minutes'], T=[jump('+', x, y), bar('+', x, y), col('+', x, y)], f=(T_(1), T_(0)), Q=f'{x} + {y} = ?', y='I jump to the next hour. / Then I jump to the end.', v=([f'Set a clock to {tstr(h, m, False)}.', f'Turn it to {tstr(H, 0, False)}. Count the minutes.', f'Turn it to {tstr(E // 60, E % 60, False)}. Add the minutes.'], ['Draw a time line.', f'Mark {tstr(h, m, False)}, {tstr(H, 0, False)} and {tstr(E // 60, E % 60, False)}.', 'Write the 2 jumps. Add them.']),
             C=[(f'Jump to {tstr(H, 0, False)}', f'From {{b:{tstr(h, m, False)}}} to {{y:{tstr(H, 0, False)}}} is {{o:{x} minutes}}.', T_(2)), (f'Jump to {tstr(E // 60, E % 60, False)}', f'From {{y:{tstr(H, 0, False)}}} to {{b:{tstr(E // 60, E % 60, False)}}} is {{o:{y} minutes}}.', T_(0)), ('Add', f'{{o:{x}}} + {{o:{y}}} = {{y:{d}}} minutes. {{g:✓}}', L3(e, (f'= {d} minutes', '#111', 1)))], bad='1 hour is 60 minutes, <b>not</b> 100 minutes.', si=f'“{x} minutes to the hour. {y} more. It lasts {d} minutes.”')


def lesson(slug):
    m = Mk(slug); r, R = m.r, m.R; A = lambda: r.choice(m.who)
    def sty(ks, mx=6):
        L = [(k, i) for k in ks for i in range(len(CUT[k]))]; r.shuffle(L); used = []
        def g():
            F = [z for z in L if z not in used]; F = F or L; k, i = F[0]; f = U[k][4]; n = R(2, mx); x = R(2, 19) * 50 if f == 1000 else R(3, 19) * 5 if f == 100 else R(3, f * 2 + 3 if f < 13 else f - 2) if f < 30 else R(2, 11) * 5; t, q, o = CUT[k][i]; g_ = cut(k, t, q, None, n, x, A(), o)
            if g_ and x != f: used.append((k, i)); return g_
        return g
    ex2 = lambda a, b: [prob(m.pick(a)), prob(m.pick(b))]
    def mixx(k, C):
        f = U[k][4]; return lambda: C(k, R(1, 10 if f > 60 else 7), (R(1, 20) * 50 if r.random() < .6 else R(1, 10) * 5) if f == 1000 else R(1, 20) * 5 if f == 100 else R(1, f))
    n_ = lambda lo, hi: R(lo, hi)
    if 'equivalent-lengths' in slug:
        d, u = lambda: md_(down('kmm', n_(2, 10))), lambda: md_(up('kmm', n_(2, 10))); t = [m.three([d, u, d, u, lambda: down('kmm', n_(11, 30)), lambda: up('kmm', n_(11, 30))], name='Change km and m'), m.three([mixx('kmm', mixd)] * 2 + [mixx('kmm', mixu)] * 2 + [mixx('kmm', mixd), mixx('kmm', mixu)], name='Change 2 units'), m.rt([d, mixx('kmm', mixd), u, mixx('kmm', mixd), lambda: down('kmm', n_(11, 20)), mixx('kmm', mixd)])]; return m.out(t, ex2(d, mixx('kmm', mixu)))
    if slug == 'g3-hours-minutes-and-seconds':
        P_ = ['mins', 'hmin', 'dh']; d = lambda k, lo=2, hi=6: lambda: down(k, n_(lo, hi)); u = lambda k, lo=2, hi=7: lambda: up(k, n_(lo, hi)); cu = lambda k: lambda: cmpu(k, n_(2, 7), 60 * n_(2, 7) + r.choice([0, 10, -10, 20, 30]))
        t = [m.three([d('mins'), d('hmin'), d('hmin'), d('mins', 5, 10), d('dh', 2, 4), d('mins', 3, 11)], name='Change to a smaller unit'), m.three([u('mins'), u('hmin'), u('mins'), u('hmin'), u('mins', 5, 10), u('hmin', 5, 10)], name='Change to a bigger unit'), m.three([cu('mins'), cu('hmin')] * 3, name='Compare times')]; return m.out(t, ex2(d('mins'), u('hmin')))
    if 'metric-and-imperial' in slug:
        i1, i2 = lambda b=False, hi=7: lambda: about('incm', n_(2, hi), b), None; kg = lambda b=False: lambda: about('kglb', n_(2, 6), b); mi = lambda b=False: lambda: about('mikm', n_(2, 8), b)
        t = [m.three([i1(), i1(), i1(), i1(True), i1(True), i1(True)], name='Inches and centimeters'), m.three([mi(), kg(), mi(), mi(True), kg(), kg(True)], name='Miles and km, kg and pounds'), m.three([lambda: down('ftin', n_(2, 11))] * 2 + [lambda: down('ftin', n_(2, 11)), lambda: up('ftin', n_(2, 9)), mixx('ftin', mixd), mixx('ftin', mixd)], name='Feet and inches')]; return m.out(t, ex2(i1(), kg()))
    if 'convert-units-of-length' in slug:
        d = lambda k, lo=2, hi=20: lambda: down(k, n_(lo, hi)); u = lambda k, lo=2, hi=20: lambda: up(k, n_(lo, hi)); t = [m.three([d('mcm', 2, 10), d('cmm'), d('mmm', 2, 10), d('mcm', 11, 40), d('kmm'), d('mmm')], name='Change to a smaller unit'), m.three([u('mcm', 2, 10), u('cmm'), u('mmm', 2, 10), u('kmm', 2, 10), u('mcm', 11, 40), u('mmm', 11, 60)], name='Change to a bigger unit'), m.three(sty(['mcm', 'mmm', 'kmm']), None, None, 'Solve a word problem')]; return m.out(t, ex2(d('mcm', 11, 30), u('mmm')))
    if 'convert-units-of-time' in slug:
        d = lambda k, lo=2, hi=8: lambda: down(k, n_(lo, hi)); u = lambda k, lo=2, hi=8: lambda: up(k, n_(lo, hi)); t = [m.three([d('dh', 2, 4), d('wd'), d('hmin'), d('mins'), d('wd', 5, 12), d('dh', 3, 8)], name='Change to a smaller unit'), m.three([u('mins'), u('wd'), u('hmin'), u('dh', 2, 5), u('wd', 6, 12), u('mins', 6, 12)], name='Change to a bigger unit'), m.three([mixx('wd', mixu), mixx('wd', mixu), mixx('hmin', mixu), mixx('mins', mixu), mixx('dh', mixu), mixx('wd', mixu)])]; return m.out(t, ex2(d('mins'), mixx('wd', mixu)))
    if 'customary-capacity' in slug:
        P_ = ['galqt', 'qtpt', 'ptc']; d = lambda k, lo=2, hi=10: lambda: down(k, n_(lo, hi)); cu = lambda k: lambda: (lambda n: cmpu(k, n, n * U[k][4] + r.choice([-2, -1, 0, 1, 2, 3])))(n_(2, 9)); t = [m.three([d(k) for k in P_ * 2], name='Change to a smaller unit'), m.three([cu(k) for k in ['qtpt', 'galqt', 'ptc'] * 2]), m.three(sty(P_, 7), None, None, 'Solve a word problem')]; return m.out(t, ex2(d('qtpt'), cu('galqt')))
    if 'customary-length' in slug:
        d = lambda k, lo=2, hi=9: lambda: down(k, n_(lo, hi)); cu = lambda k: lambda: (lambda n: cmpu(k, n, n * U[k][4] + r.choice([-2, -1, 0, 1, 2, 3])))(n_(2, 7)); t = [m.three([d('ftin'), d('ydft'), d('lboz', 2, 6), d('ftin'), d('lboz', 2, 7), d('ydft', 6, 13)], name='Change to a smaller unit'), m.three([cu(k) for k in ['ydft', 'ftin', 'lboz'] * 2]), m.three(sty(['ftin', 'ydft', 'lboz'], 6), None, None, 'Solve a word problem')]; return m.out(t, ex2(d('ftin'), cu('lboz')))
    if 'kilograms-and' in slug or 'millimetres-and' in slug:
        a, b = ('kgg', 'kmm') if 'kilo' in slug else ('lml', 'mmm'); d = lambda k, lo=2, hi=10: lambda: md_(down(k, n_(lo, hi))); u = lambda k, lo=2, hi=10: lambda: md_(up(k, n_(lo, hi))); t = [m.three([d(a), u(b), d(b), u(a), d(a, 11, 30), u(b, 11, 30)], name=f'Change {U[a][1]} and {S(a, 2)}, {U[b][1]} and {S(b, 2)}'), m.three([mixx(a, mixd), mixx(b, mixd), mixx(b, mixu), mixx(a, mixd), mixx(a, mixu), mixx(b, mixu)], name='Change 2 units'), m.three(sty([a, b]), None, None, 'Solve a word problem')]; return m.out(t, ex2(d(b), mixx(a, mixu)))
    if 'measurement-word' in slug:
        L1 = r.sample(range(8), 8); L2 = [i % 5 for i in r.sample(range(5), 5)] * 2; L3_ = r.sample(range(8), 8); i1, i2, i3 = iter(L1), iter(L2), iter(L3_)
        def it(I, F):
            i = next(I)
            def g(): return F(i)
            return g
        t = [m.three([it(i1, lambda i: one(i, r, A())) for _ in range(6)]), m.three([it(i2, lambda i: meas(i, r, A())) for _ in range(6)]), m.three([it(i3, lambda i: howlong(i, r)) for _ in range(6)])]; return m.out(t, [prob(m.pick(it(i1, lambda i: one(i, r, A())))), prob(m.pick(it(i3, lambda i: howlong(i, r))))])


LIST = ['g3-equivalent-lengths-kilometres-and-metres', 'g3-hours-minutes-and-seconds', 'g4-convert-between-metric-and-imperial-units', 'g4-convert-units-of-length', 'g4-convert-units-of-time', 'g4-customary-capacity-cups-pints-quarts-and-gallons', 'g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds', 'g4-kilograms-and-kilometres', 'g4-millimetres-and-millilitres', 'g4-measurement-word-problems-distance-time-mass-money-and-capacity']
def lessons(): return {s: lesson(s) for s in LIST}
