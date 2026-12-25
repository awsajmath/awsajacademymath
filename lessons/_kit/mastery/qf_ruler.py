"""Mastery Practice: read a ruler and draw a line (centimeters, millimeters, inches, half and quarter inches). K to Grade 3.
Lengths are whole numbers of the smallest part: sub = parts in each 1 (10: mm, 2 and 4: parts of an inch)."""
from qf_base import *
from fractions import Fraction as F
from pics import squares

class Ruler(Dev):
    """fmt: cm, mm, both (cm and mm), in, frac (half and quarter inches), near (to the nearest whole one)"""
    def __init__(s, u='cm', L=10, fmt='cm', sub=1, kinds=('pencil', 'crayon', 'line', 'ribbon', 'stick'), off=(), first=''):
        s.u, s.L, s.fmt, s.sub, s.kinds, s.off = u, L, fmt, sub, kinds, off
    def n(s, v): return kindof(s, v)
    def st(s, v): return s.off[(v * 7 + v // 3) % len(s.off)] if s.off else 0
    @property
    def ref(s): return 'The length'
    def num(s, v):
        q = F(v, s.sub); w = int(q); f = q - w; return f'{w} {f}' if w and f else str(q)
    def say(s, v):
        if s.fmt == 'mm': return f'{v} mm'
        if s.fmt == 'both': return f'{v // 10} cm and {v % 10} mm' if v % 10 else f'{v // 10} cm'
        if s.fmt == 'near': q = round(v / s.sub); return f'{q} {s.u}' if s.u == 'cm' else pl(q, 'inch').replace('inchs', 'inches')
        return f'{s.num(v)} {"cm" if s.u == "cm" else "inch" if v <= s.sub else "inches"}'
    def q(s): return {'mm': ' in millimeters', 'both': '', 'near': f' to the nearest {"centimeter" if s.u == "cm" else "inch"}'}.get(s.fmt, '')
    def ask(s, v): return f'How long is the {s.n(v)}{s.q()}?' + (' Write cm and mm.' if s.fmt == 'both' else '')
    def askd(s, v): a = s.st(v); return f'Draw a line {s.say(v)} long.' + (f' Start at {a}.' if a else '')
    def r(s, objs=(), **k): return ruler(s.u if s.u == 'cm' else 'in', s.L, objs, s.sub, **k)
    def obj(s, v, k=None): a = s.st(v); return (a, a + v / s.sub, k or s.n(v), '')
    def pic(s, v, col=False, hint=False, k=None):
        a = s.st(v); b = a + v / s.sub
        return s.r([s.obj(v, k)], col=col, lit=() if not hint else [a, int(b)] if s.fmt != 'near' else [a + round(v / s.sub)], hops=[(a, b, f'{s.num(v)} spaces' if s.sub == 1 and v > 1 else s.say(v))] if hint and s.fmt != 'near' else None)
    def blank(s): return s.r(H=88)
    def key(s, v): return s.pic(v, True)
    def figd(s, v): return [s.blank(), s.pic(v, True, True, 'line')]
    def draw(s, v, done=0): p = super().draw(v, done); p['key'] = s.pic(v, True, k='line'); return p
    def ends(s, v): a = s.st(v); b = a + F(v, s.sub); return a, (f'{int(b)} {b - int(b)}' if int(b) and b != int(b) else str(b))
    def how(s, v):
        a, b = s.ends(v); A = s.say(v); n = s.n(v); w = v // 10
        if s.fmt == 'mm': return [f'Read the big marks: {w} cm = [[{w * 10}]] mm', f'Count the small marks: [[{v % 10}]] mm', f'Put them together: [[{A}]]']
        if s.fmt == 'both': return [f'Read the big marks: [[{w}]] cm', f'Count the small marks: [[{v % 10}]] mm', f'Put them together: [[{A}]]']
        if s.fmt == 'near': l = v // s.sub; return ['Start at 0', f'Look at the end: between {l} and [[{l + 1}]]', f'Pick the closer one: [[{A}]]']
        if s.fmt == 'frac': l = v // s.sub; k = s.sub; return [f'Read the whole inches: [[{l}]]', f'Look at 1 inch: [[{k}]] equal parts', f'Count the parts: [[{v % k}]]. It is [[{A}]]']
        if a: return [f'Find the start: [[{a}]]', f'Find the end: [[{b}]]', f'Find the spaces: {b} − {a} = [[{A}]]']
        return ['Start at 0', f'Look at the end: [[{b}]]', f'Write the length: [[{A}]]']
    def howd(s, v):
        a, b = s.ends(v); A = s.say(v)
        if s.fmt == 'near': q = round(v / s.sub); return [f'Put your pencil at [[0]]', f'Draw to [[{q}]]', f'Check: it is [[{A}]] long']
        if s.fmt in ('mm', 'both') and v % 10: return [f'Start at 0. Go to [[{v // 10}]] cm', f'Go on [[{v % 10}]] small marks', f'Check: it is [[{A}]] long']
        if a: return [f'Start at [[{a}]]', f'Add: {a} + {s.num(v)} = [[{b}]]. Draw to {b}', f'Check: it is [[{A}]] long']
        if s.fmt == 'mm': return [f'{v} mm = [[{v // 10}]] cm', f'Draw from 0 to [[{v // 10}]]', f'Check: it is [[{A}]] long']
        return ['Put your pencil at [[0]]', f'Draw to [[{b}]]', f'Check: it is [[{A}]] long']
    def first(s, v): a, b = s.ends(v); return f'I look at where it starts and ends. / It goes from {a} to {b}.' if s.fmt in ('cm', 'in') else f'I start at 0. / I look at the marks near the end.'
    def firstd(s, v): return f'I start at {s.st(v)}. / I draw a straight line.'
    def nl(s, v, draw=False):
        a, b = s.st(v), s.st(v) + v; A = s.say(v); u = 'cm' if s.u == 'cm' else 'inches'
        return nline(0, s.L, 1, [[a, str(a), 'start', 'o'], [b, str(b), 'end', 'g']], [[a, b, A, 'a']], [(f'The line starts at [o:{a}].', 1, 0), ((f'Go on {A}: {a} + {v} = [g:{b}].' if a else f'Go on {A}. Stop at [g:{b}].') if draw else f'It ends at [g:{b}].', 2, 0) if not draw else (f'Go on {A}: {a} + {v} = [g:{b}].', 2, 1), (f'Draw from {a} to {b}. The line is [a:{A}] long.' if draw else f'{b} − {a} = {v}. The length is [a:{A}].', 2, 1, 'We count the spaces from the start to the end.', f'From {a} to {b} is *{A}*.')], A, 'The line:' if draw else 'Length:')
    def tools(s, v, draw=False, right=False):
        a = s.st(v); e = a + v / s.sub; j = dict(k='ruler', unit=s.u, length=max(s.L, 4), start=a, end=e, object=s.n(v) if s.n(v) in ('pencil', 'crayon', 'ribbon', 'stick') else 'stick')
        if s.sub == 10: j['mm'] = True
        if s.sub in (2, 4): j['marks'] = s.sub
        c = lambda w: dict(k='convert', pair='cm-mm', rows=[1, 2, 10], job=dict(t='measure', v=v, want=w, th='line' if draw else s.n(v)))
        if s.fmt == 'mm': return [c('small')] if right else [j, c('small')]
        if s.fmt == 'both': return [c('both')] if right else [j, c('both')]
        if s.fmt == 'frac': return [dict(k='unitmeasure', mode='length', items=[dict(name='line', len=v / s.sub, color='green')], unit='cubes', units=True, job=dict(t='part', L=[['line', v / s.sub]], den=s.sub, ok=1))] if right or draw else [j]
        if s.fmt == 'near': return [j]
        if draw: return ([j] if s.u == 'cm' and not a else []) + ([s.nl(v, True)])
        return [j] + ([s.nl(v)] if a else [])
    def toold(s, v): return s.tools(v, True)
    def right(s, v, who, ok, done=0): p = super().right(v, who, ok, done); p['tools'] = s.tools(v, right=True); return p
    def cv(s, v):
        u = 'cubes in a row' if s.u == 'cm' else '1-inch tiles in a row'
        return ([f'Take a real ruler. Put 0 at the start.', 'Hold the ruler still.', f'Read the number at the end: {s.say(v)}.'], ['Look for 0 on the ruler.', 'Put a finger at the start and at the end.', f'Read the length: {s.say(v)}.']) if not s.st(v) else (
            ['Take a real ruler.', f'Start at {s.st(v)}. Count the spaces, not the marks.', f'The length is {s.say(v)}.'], ['Look where it starts and where it ends.', 'Count the spaces in between.', f'Write {s.say(v)}.'])
    # ---- a wrong answer that students give
    def wrong(s, v):
        a, b = s.ends(v); q = v // s.sub; m = v % s.sub
        if s.fmt == 'mm': return (f'{q} mm', f'WHO read cm. {q} cm is {q * 10} mm.') if not m else (f'{q + m} mm', f'WHO added {q} and {m}. {q} cm is {q * 10} mm.')
        if s.fmt == 'both': return (f'{q} cm and {m - 1} mm', f'WHO missed 1 small mark.') if m > 1 else None
        if s.fmt == 'near': lo = int(v / s.sub); r_ = round(v / s.sub); w = lo if r_ > lo else lo + 1; return s.say(w * s.sub), f'WHO went to {w}. The end is closer to {r_}.'
        if s.fmt == 'frac':
            if not m: return None
            return (f'{q}.{m} inches', f'WHO wrote the {m} marks as a decimal.') if 0 else (s.say(v + (1 if m < s.sub - 1 else -1)) if s.sub == 4 else pl(q + 1, 'inch').replace('inchs', 'inches'), 'WHO counted the small marks wrong.' if s.sub == 4 else f'WHO read the next number. The end is halfway.')
        if a: return s.say(int(b) * s.sub), f'WHO read only the end. It does not start at 0.'
        return s.say(v + 1), f'WHO counted the marks. We count the spaces.'
    def good(s, v): return 'I read the end the same way.' if not s.st(v) else 'I counted the spaces.'
    def bad(s, v): return v + (2 if s.sub == 1 else s.sub) if s.st(v) + v / s.sub + 2 <= s.L and v % 2 else v - (2 if s.sub == 1 else s.sub)
    def askf(s, v, who): return f'{who} wants a line {s.say(v)} long. This line is wrong. Draw the right line under it.'
    def wpic(s, w, v): a = 0; return s.r([(a, w / s.sub, 'line', ''), (0, 0, 'none', '')])
    def fix(s, v, who, done=0):
        p = super().fix(v, who, done); w = s.bad(v); p['key'] = s.r([(0, w / s.sub, 'line', '✗'), (0, v / s.sub, 'line', '✓')], col=True, labs=False); p['fig'] = [s.wpic(w, v), p['key']]; h = p['how']
        p['how'] = [f'The wrong line is [[{s.say(w)}]] long', f'The right line starts at 0 and ends at [[{s.say(v) if s.num(v).count("/") and "mm" in s.say(v) else s.num(v)}]]', f'Check: it is [[{s.say(v)}]] long']; p['tools'] = s.tools(v, True, True); return p
    def whypic(s, v): return s.pic(v, True, True)
    # ---- the chart
    def chart(s, v):
        a, b = s.ends(v); n = s.n(v); A = s.say(v); q = v // s.sub; m = v % s.sub
        def P_(lit, hops=None, dash=True): return s.r([s.obj(v)], col=True, lit=lit, hops=hops, labs=dash)
        ex = s.ask(v).split(' Write')[0]
        if s.fmt == 'near':
            r_ = round(v / s.sub); c = [('Start at 0', f'The {n} starts at {{b:0}}.', P_([0])), ('Look at the end', f'It ends between {{o:{q}}} and {{o:{q + 1}}}. It is not on a number.', P_([q, q + 1])), ('Pick the closer one', f'It is closer to {{y:{r_}}}. About {{y:{A}}} {{g:✓}}', svg(130, big(A, 30, 40)))]
            return chart('Measure to the nearest one', ex, c, 'Do not always go up. Look at which number is <b>closer</b>.', f'“The end is closer to {r_}. It is about {A}.”')
        if s.fmt == 'frac':
            nm = {2: 'half', 4: 'quarter'}[s.sub]; c = [('Read the whole inches', f'The {n} goes past {{b:{q}}}.', P_([q])), ('Look at 1 inch', f'Each inch has {{o:{s.sub} equal parts}}. Each part is {{o:1/{s.sub} inch}}.', zoom(q, m, s.sub)), ('Count the parts', f'{{b:{q}}} and {{o:{m} of {s.sub} parts}}. It is {{y:{A}}}. {{g:✓}}', svg(130, tx(110, 78, '', 10) + mixbig(q, F(m, s.sub))))]
            return chart(f'Measure to the {nm} inch', ex, c, 'Count the <b>spaces</b> after the number, not the marks.' if s.sub == 4 else f'The end is past {q} but not at {q + 1}. Do not write {q + 1}.', f'“It is {q} whole inches and {m} of {s.sub} parts.”')
        if s.fmt in ('mm', 'both'):
            z = s.r([(q, q + m / 10, 'line', '')], col=True, labs=False); c = [('Read the big marks', f'The {n} goes past {{b:{q} cm}}.' + (f' {q} cm = {{b:{q * 10} mm}}.' if s.fmt == 'mm' else ''), P_([q])), ('Count the small marks', f'Each small space is {{o:1 mm}}. Count on: {{o:{m} mm}}.', zoom(q, m)), ('Put them together', f'{{b:{q * 10}}} + {{o:{m}}} = {{y:{v} mm}}. {{g:✓}}' if s.fmt == 'mm' else f'{{b:{q} cm}} and {{o:{m} mm}}. {{g:✓}}', svg(130, big(A, 30, 44)))]
            return chart('Measure in millimeters' if s.fmt == 'mm' else 'Measure in cm and mm', ex, c, f'1 cm = 10 mm. {q} cm is <b>not</b> {q} mm.' if s.fmt == 'mm' else 'The small marks are mm, not cm. Write both units.', f'“{q} centimeters is {q * 10} millimeters. {m} more makes {v}.”' if s.fmt == 'mm' else f'“{q} whole centimeters and {m} millimeters more.”')
        if a: c = [('Find the start', f'The {n} starts at {{b:{a}}}, not at 0.', P_([a])), ('Find the end', f'It ends at {{o:{b}}}.', P_([a, int(b)])), ('Find the spaces', f'{{o:{b}}} − {{b:{a}}} = {{y:{s.num(v)}}}. It is {{y:{A}}}. {{g:✓}}', P_([a, int(b)], [(a, int(b), f'{s.num(v)} spaces')]))]; return chart('It does not start at 0', ex, c, f'Do not read only the end. It ends at {b}, but it is <b>not</b> {b} long.', f'“It goes from {a} to {b}. {b} take away {a} is {s.num(v)}.”')
        c = [('Start at 0', f'The {n} starts at {{b:0}}.', P_([0])), ('Look at the end', f'Go straight down. The {n} ends at {{o:{b}}}.', P_([0, int(b)])), ('Write the length', f'{{o:{b}}} spaces. Write the {{y:unit}} too: {{y:{A}}}. {{g:✓}}', P_([0, int(b)], [(0, int(b), A)]))]
        return chart('Read the ruler', ex, c, 'Start at 0, not at 1 and not at the edge of the ruler.', f'“It starts at 0. It ends at {b}. It is {A} long.”')

def mixbig(w, f): return hl(66, 34, 88, 62) + mx(110, 65, w, f.numerator, f.denominator, 34)
def zoom(q, m, n=10):
    """1 cm made big: 10 small spaces, m of them counted"""
    o = rect_(8, 60, 204, 44, '#FFF6D6', r=2) + ln(14, 46, 14 + m * 192 / n, 46, OR, 6)
    for i in range(n + 1): x = 14 + i * 192 / n; o += ln(x, 60, x, 60 + (22 if i % n == 0 else 17 if i == n / 2 else 12), '#222', 1.6) + (tx(round(x - 96 / n, 1), 36, str(i), 13, OR) if 0 < i <= m else '')
    return svg(130, o + tx(18, 98, str(q), 15, '#111', 'start') + tx(206, 98, str(q + 1), 15, '#111', 'end'))
def kindof(s, v): return s.kinds[(v * 5 + v // 7) % len(s.kinds)]

# ------------------------------------------------------------------ 2 lines: how much longer, draw one longer or shorter
class Two:
    def __init__(s, d, word='line'): s.d = d
    def pic(s, a, b, col=False, one=False, hint=False):
        k = s.d.sub; O = [(0, a / k, 'line', 'A'), (0, b / k, 'line', 'B')] if not one else [(0, a / k, 'line', 'A'), (0, 0, 'none', '')]
        return s.d.r(O, col=col, labs=not one, hops=[(min(a, b) / k, max(a, b) / k, s.d.say(abs(a - b)))] if hint else None)
    def cv(s): return (['Take 2 strips of paper. Put them on a ruler at 0.', 'Read each end.', 'Fold back the extra part. Measure it.'], ['Draw 2 lines from the same start.', 'Mark the extra part.', 'Count the spaces in the extra part.'])
    def tools(s, a, b, lab='−'): D = s.d; m, n = max(a, b), min(a, b); return [dict(k='barmodel', mode='partwhole', whole=m, parts=[n, '?'], answer=m - n) if lab == '−' else dict(k='barmodel', mode='partwhole', whole='?', parts=[n, m - n], answer=m), dict(k='numberline', **{'from': 0}, to=(m // 10 + 1) * 10 if m > 12 else 12, step=10 if m > 20 else 1, jumps=[[n, m, '?', m - n]] if lab == '−' else [[0, n, str(n)], [n, m, f'+{m - n}']])]
    def diff(s, a, b, done=0):
        D = s.d; u = D.say(max(a, b)).split(' ')[-1]; x, y = ('A', 'B') if a > b else ('B', 'A'); m, n = max(a, b), min(a, b); A = D.say(m - n); w = lambda v: str(v) if D.fmt == 'mm' else D.num(v)
        return make(f'How much longer is line {x} than line {y}?' + (' Write mm.' if D.fmt == 'mm' else ''), [f'Read both lines: A is [[{D.say(a)}]], B is [[{D.say(b)}]]', f'Find the extra part: from {w(n)} to [[{w(m)}]]', f'Subtract: {w(m)} − {w(n)} = [[{A}]]'], f'{A} longer', s.tools(a, b), (f'I read both lines. / I take the short one from the long one.', f'Line {x} is [{A}] longer.'), s.cv(), done, s.pic(a, b), s.pic(a, b, True, hint=True), A, [s.pic(a, b, True), s.pic(a, b, True, hint=True)], sum=(f'{w(m)} − {w(n)} =', w(m - n), f'Line {x} is {A} longer.'))
    def draw(s, a, b, done=0):
        D = s.d; more = b > a; k = abs(a - b); A = D.say(b); w = lambda v: str(v) if D.fmt == 'mm' else D.num(v)
        p = make(f'Draw line B under line A. Line B is {D.say(k)} {"longer" if more else "shorter"} than line A. How long is line B?', [f'Line A is [[{D.say(a)}]]', f'{"Add" if more else "Subtract"}: {w(a)} {"+" if more else "−"} {w(k)} = [[{w(b)}]]', f'Draw line B. It is [[{A}]]'], A, s.tools(a, b, '+' if more else '−')[:0] or s.t2(a, b), (f'I read line A. / Then I go {"on" if more else "back"} {D.say(k)}.', f'Line B is [{A}].'), s.cv(), done, s.pic(a, b, one=True), s.pic(a, b, True), A, [s.pic(a, b, True, one=True), s.pic(a, b, True, hint=True)], sum=(f'{w(a)} {"+" if more else "−"} {w(k)} =', w(b), f'Line B is {A} long.'))
        return p
    def t2(s, a, b): k = abs(a - b); m = max(a, b); return [dict(k='barmodel', mode='partwhole', whole='?', parts=[a, k], answer=b) if b > a else dict(k='barmodel', mode='partwhole', whole=a, parts=[k, '?'], answer=b), dict(k='numberline', **{'from': 0}, to=(m // 10 + 1) * 10 if m > 12 else 12, step=10 if m > 20 else 1, jumps=[[a, b, f'{"+" if b > a else "−"}{k}']])]
    def chart(s, a, b):
        D = s.d; m, n = max(a, b), min(a, b); w = lambda v: str(v) if D.fmt == 'mm' else D.num(v); x, y = ('A', 'B') if a > b else ('B', 'A'); A = D.say(m - n)
        c = [('Read both lines', f'Both start at 0. A is {{b:{D.say(a)}}}. B is {{o:{D.say(b)}}}.', s.pic(a, b, True)), ('Find the extra part', f'Line {x} goes {{r:farther}}. Look at the red part.', s.pic(a, b, True, hint=True)), ('Subtract', f'{w(m)} − {w(n)} = {{y:{w(m - n)}}}. Line {x} is {{y:{A}}} longer. {{g:✓}}', svg(130, tx(110, 48, f'{w(m)} − {w(n)}', 30) + big(f'= {A}', 28, 66)))]
        return chart('How much longer?', f'How much longer is line {x} than line {y}?', c, 'Do not add the 2 lengths. “How much longer” means find the <b>difference</b>.', f'“{D.say(m)} take away {D.say(n)} is {A}.”')
def twoT(d, r, lens):
    T_ = Two(d); U = set(); q = []
    while len(q) < 9:
        a, b = r.sample(lens, 2); k = abs(a - b)
        if k < max(2 if max(lens) > 6 else 1, d.sub // 2) or (min(a, b), max(a, b)) in U or k in (a, b): continue
        U.add((min(a, b), max(a, b))); q.append((a, b))
    return typ('Compare 2 lines', T_.chart(*q[0]), [T_.diff(*q[1], 1), T_.diff(*q[2]), T_.diff(*q[3]), T_.diff(*q[4]), T_.draw(*q[5]), T_.draw(*q[6])], [T_.diff(*q[7]), T_.draw(*q[8])])

# ------------------------------------------------------------------ longer than 1 meter: a tape in 10 cm steps
class Tape(Ruler):
    """v in tens of cm; the picture is a 2 or 3 m tape with a mark every 10 cm"""
    def __init__(s, L=2): s.u, s.L, s.fmt, s.sub, s.kinds, s.off = 'm', L, 'tape', 10, ('table', 'rug', 'bench', 'shelf', 'bed'), ()
    def say(s, v): return f'{v // 10} m and {v % 10 * 10} cm'
    def ask(s, v): return f'How long is the {s.n(v)}? Write m and cm.'
    def r(s, objs=(), **k): return ruler('m', s.L, objs, 10, **k)
    def how(s, v): return [f'Read the whole meters: [[{v // 10}]] m', f'Count by 10s: [[{v % 10 * 10}]] cm', f'Write both units: [[{s.say(v)}]]']
    def howd(s, v): return [f'Draw from 0 to [[{v // 10}]] m', f'Go on {v % 10 * 10} cm. That is [[{v % 10}]] small spaces', f'Check: it is [[{s.say(v)}]] long']
    def tools(s, v, draw=False, right=False): return [dict(k='convert', pair='m-cm', rows=[1, 2, 3], job=dict(t='measure', u=['m', 'cm'], v=v * 10, want='both', th='line' if draw else s.n(v)))]
    def cv(s, v): return ['Take a meter stick or a tape.', 'Count the whole meters first.', 'Then count on by 10s for the centimeters.'], ['Draw a long bar. Mark 1 m.', 'Mark every 10 cm.', f'Count to {s.say(v)}.']
    def chart(s, v):
        m, c = v // 10, v % 10; P_ = lambda lit, h=None: s.r([(0, v / 10, s.n(v), '')], col=True, lit=lit, hops=h)
        return chart('Read m and cm', f'How long is the {s.n(v)}?', [('Read the whole meters', f'It goes past {{b:{pl(m, "meter")}}}.', P_([m])), ('Count by 10s', f'Each small space is {{o:10 cm}}. Count: {{o:{", ".join(str(i * 10) for i in range(1, c + 1)) if c < 6 else "10, 20 ... " + str(c * 10)}}}.', P_([m], [(m, v / 10, f'{c * 10} cm')])), ('Write both units', f'{{b:{m} m}} and {{o:{c * 10} cm}}. {{g:✓}}', svg(130, big(s.say(v), 28, 44)))], f'Count the <b>small spaces</b> by 10s: {c} spaces is {c * 10} cm, not {c} cm.', f'“{m} meter{"s" if m > 1 else ""} and {c * 10} centimeters.”')

# ------------------------------------------------------------------ a rectangle on 1 cm squares
def rectP(l, w, draw, done=0):
    G = 12; H_ = 7; sq = lambda col, on: svg(130, squares(G, H_, H=130, s=17) + (f'<rect x="{8 + 17}" y="{5.5 + 17}" width="{l * 17}" height="{w * 17}" fill="{LB if col else "#fff"}" fill-opacity=".5" stroke="{BL if col else "#111"}" stroke-width="3.5"/>' if on else '') + (tx(25 + l * 8.5, 19, f'{l} cm', 15, BL) + tx(29 + l * 17, 26 + w * 8.5, f'{w} cm', 15, OR, 'start') if on and col else ''))
    A = f'{l} cm long and {w} cm wide'; cv = (['Take squared paper. Each square is 1 cm.', f'Count {l} squares along and {w} squares down.', 'Draw the 4 straight sides.'], ['Look at the long side. Count the squares.', 'Look at the short side. Count the squares.', f'Write {A}.'])
    T_ = [nline(0, 12, 1, [[l, str(l), None, 'o', 0, 0], [w, str(w), None, 'g', 0, 1]], [[0, l, f'{l} cm', 'o', 0], [0, w, f'{w} cm', 'g', 1]], [(f'The long side: count [o:{l}] squares. It is [o:{l} cm].', 1, 1), (f'The short side: count [g:{w}] squares. It is [g:{w} cm].', 2, 2), (f'The rectangle is [a:{A}].', 2, 2, 'Each square is 1 cm.', f'*{l} cm* and *{w} cm*.')], A, 'Rectangle:', rows=['long', 'wide'])]
    if draw: return make(f'Draw a rectangle {A}. Each square is 1 cm.', [f'Count the long side: [[{l}]] squares', f'Count the short side: [[{w}]] squares', f'Draw all 4 sides: [[{A}]]'], A, T_, ('I count the squares. / I draw straight sides.', f'My rectangle is [{A}].'), cv, done, sq(0, 0), sq(1, 1), A, [sq(0, 0), sq(1, 1)])
    return make('How long and how wide is the rectangle? Each square is 1 cm.', [f'Count the long side: [[{l}]] squares', f'Count the short side: [[{w}]] squares', f'Write both: [[{A}]]'], A, T_, ('I count the squares on the long side. / Then I count the short side.', f'The rectangle is [{A}].'), cv, done, sq(0, 1), sq(1, 1), A, [sq(0, 1), sq(1, 1)])

L_ = {
    'k-measure-length-in-centimetres': lambda r, w: [readT(Ruler(L=10), supply(r, range(2, 11)), 'Read the ruler'), twoT(Ruler(L=8), r, list(range(2, 9))), rightT(Ruler(L=10), supply(r, range(3, 9)), w, r)],
    'g2-measure-in-millimetres': lambda r, w: [readT(Ruler(L=7, fmt='mm', sub=10), supply(r, [v for v in range(23, 69) if v % 10 > 1]), 'Measure in millimeters'), twoT(Ruler(L=7, fmt='mm', sub=10), r, list(range(20, 70, 5))), rightT(Ruler(L=7, fmt='mm', sub=10), supply(r, [v for v in range(21, 60) if v % 10 > 2]), w, r)],
    'g2-measure-in-centimetres-and-millimetres': lambda r, w: [readT(Ruler(L=8, fmt='both', sub=10), supply(r, [v for v in range(22, 79) if v % 10 > 1]), 'Measure in cm and mm'), twoT(Ruler(L=7, fmt='mm', sub=10), r, list(range(20, 70, 5))), rightT(Ruler(L=8, fmt='both', sub=10), supply(r, [v for v in range(23, 69) if v % 10 > 2]), w, r)],
    'g2-measure-in-metres-and-centimetres': lambda r, w: [readT(Ruler(L=12), supply(r, range(4, 13)), 'Read the ruler'), readT(Tape(2), supply(r, [v for v in range(11, 20)]), 'Read m and cm'), readT(Ruler(L=12, off=(1, 2, 3)), supply(r, range(3, 10)), 'It does not start at 0')],
    'g2-measure-and-draw-accurately': lambda r, w: [readT(Ruler(L=12, kinds=('line',)), supply(r, range(4, 13)), 'Read the ruler'), readT(Ruler(L=7, fmt='mm', sub=10, kinds=('line',)), supply(r, [v for v in range(23, 69) if v % 10 > 1]), 'Measure in millimeters'), rectT(r)],
    'g2-measure-and-estimate-in-inches-and-feet': lambda r, w: [readT(Ruler('in', 10, 'in'), supply(r, range(2, 11)), 'Read the ruler'), readT(Ruler('in', 10, 'in', off=(1, 2, 3)), supply(r, range(2, 8)), 'It does not start at 0'), None],
    'g2-measure-lengths-of-a-set-of-objects-to-the-nearest-whole-unit': lambda r, w: [readT(Near('cm'), supply(r, NEAR(8)), 'Measure to the nearest centimeter'), readT(Near('in'), supply(r, NEAR(8)), 'Measure to the nearest inch'), plotT(r)],
    'g3-measure-to-the-half-and-quarter-inch': lambda r, w: [readT(Ruler('in', 10, 'frac', 2), supply(r, range(3, 20, 2)), 'Measure to the half inch'), readT(Ruler('in', 6, 'frac', 4), supply(r, [v for v in range(5, 24) if v % 4 in (1, 3)]), 'Measure to the quarter inch'), rightT(Ruler('in', 5, 'frac', 4), supply(r, [v for v in range(5, 20) if v % 2]), w, r)],
}
NEAR = lambda L: [v for v in range(22, L * 10 - 1) if v % 10 in (2, 3, 7, 8)]
class Near(Ruler):
    """the end is between 2 numbers; the ruler has no small marks"""
    def __init__(s, u): Ruler.__init__(s, u, 8, 'near', 10, ('pencil', 'crayon', 'ribbon', 'stick'))
    def r(s, objs=(), **k): return ruler(s.u, s.L, objs, 1, **k)
    def askd(s, v): return f'Draw a line {s.say(v)} long.'
    def pic(s, v, col=False, hint=False, k=None): return Ruler.pic(s, v if k != 'line' else round(v / 10) * 10, col, hint, k)
    def toold(s, v): w = round(v / 10); return [dict(k='ruler', unit=s.u, length=8, start=0, end=w, object='stick')] if s.u == 'cm' else [Ruler('in', 8, 'in').nl(w, True)]
def rectT(r):
    L = [(l, w) for l in range(3, 10) for w in range(2, 6) if l > w]; r.shuffle(L); q = L[:9]; l, w = q[0]
    sq = lambda t: svg(130, squares(12, 7, H=130, s=17) + f'<rect x="25" y="22.5" width="{l * 17}" height="{w * 17}" fill="{LB}" fill-opacity=".5" stroke="#111" stroke-width="2.5"/>' + ln(25, 22.5, 25 + l * 17, 22.5, BL, 5) + f'<rect x="{l * 8.5 + 3}" y="6" width="44" height="14" fill="#fff"/>' + tx(25 + l * 8.5, 19, f'{l} cm', 15, BL) + (ln(25 + l * 17, 22.5, 25 + l * 17, 22.5 + w * 17, OR, 5) + f'<rect x="{28 + l * 17}" y="{13 + w * 8.5}" width="38" height="16" fill="#fff"/>' + tx(29 + l * 17, 26 + w * 8.5, f'{w} cm', 15, OR, 'start') if t else ''))
    ch = chart('The sides of a rectangle', 'How long and how wide is the rectangle? Each square is 1 cm.', [('Count the long side', f'Count {{b:{l} squares}}. It is {{b:{l} cm}} long.', sq(0)), ('Count the short side', f'Count {{o:{w} squares}}. It is {{o:{w} cm}} wide.', sq(1)), ('Write both', f'It is {{y:{l} cm long}} and {{y:{w} cm wide}}. {{g:✓}}', svg(130, big(f'{l} cm long', 26, 22) + big(f'{w} cm wide', 26, 72)))], 'Count the <b>squares</b>, not the lines. Do the same when you draw.', f'“It is {l} centimeters long and {w} centimeters wide.”')
    return typ('Rectangles', ch, [rectP(*q[1], 0, 1), rectP(*q[2], 0), rectP(*q[3], 0), rectP(*q[4], 0), rectP(*q[5], 1), rectP(*q[6], 1)], [rectP(*q[7], 0), rectP(*q[8], 1)])
def lplot(C, lo, hi, u, col=False, marks=True, lit=None):
    s = 180 / (hi - lo); o = ln(12, 100, 208, 100, '#111', 2.5)
    for v in range(lo, hi + 1): x = 20 + (v - lo) * s; o += ln(x, 94, x, 106) + (hl(x - 11, 107, 22, 19) if v == lit else '') + tx(round(x, 1), 122, str(v), 16) + (''.join(tx(round(x, 1), 88 - i * 19, '✕', 17, (OR if v == lit else BL) if col else '#111') for i in range(C.count(v))) if marks else '')
    return svg(144, o + tx(110, 140, u, 13, '#333', 'middle', 400))
def plotT(r):
    seen = set()
    def D(n=6):
        while True:
            lo = r.randint(2, 5); C = sorted(r.choices(range(lo, lo + 5), k=n)); m = max(C.count(v) for v in C)
            if len(set(C)) >= 3 and m < 5 and sum(C.count(v) == m for v in set(C)) == 1 and tuple(C) not in seen: seen.add(tuple(C)); r.shuffle(C); return lo, C
    U = 'inches'; mode = lambda C: max(set(C), key=C.count); tb = lambda C: (['Write each length on a card.', 'Put the same lengths in 1 tower.', 'Look for the tallest tower.'], ['Draw a line with the numbers.', 'Make 1 X for each length.', 'Count the Xs above each number.'])
    tl = lambda C, a: [dict(k='tally', items=[[str(v), C.count(v)] for v in sorted(set(C))])] if 0 else [dict(k='lineplot', **{'from': min(C) - 1}, to=max(C) + 1, den=1, data=C)]
    def rd(done=0):
        lo, C = D(); m = mode(C); A = f'{m} inches'; pic = lplot(C, lo, lo + 4, 'length of the pencils in ' + U); k = lplot(C, lo, lo + 4, 'length of the pencils in ' + U, True, lit=m)
        return make('What is the most common length in inches?', [f'1 X for each: [[{len(C)}]] pencils', f'Find the tallest tower: [[{C.count(m)}]] Xs', f'Read the number: [[{A}]]'], A, tl(C, A), ('Each X is 1 pencil. / I look for the most Xs.', f'The most common length is [{A}].'), tb(C), done, pic, k, A, [pic, k])
    def dr(done=0):
        lo, C = D(); m = mode(C); A = f'{m} inches'; pic = lplot(C, lo, lo + 4, 'length of the crayons in ' + U, marks=False); k = lplot(C, lo, lo + 4, 'length of the crayons in ' + U, True)
        return make(f'The crayons are {", ".join(map(str, C))} inches long. Make 1 X for each crayon. What is the most common length?', [f'1 X for each: draw [[{len(C)}]] Xs', f'Find the tallest tower: [[{C.count(m)}]] Xs', f'Read the number: [[{A}]]'], A, tl(C, A), ('I draw 1 X for each crayon. / I count my Xs.', f'The most common length is [{A}].'), tb(C), done, pic, k, A, [pic, k])
    lo, C = D(); m = mode(C); srt = sorted(C); cap_ = 'length of the pencils in ' + U
    ch = chart('Show lengths on a line plot', f'The pencils are {", ".join(map(str, C))} inches long. What is the most common length?', [('1 X for each', f'Put 1 {{b:X}} above the number for each pencil. {len(C)} pencils, {{b:{len(C)} Xs}}.', lplot(C, lo, lo + 4, cap_, True)), ('Find the tallest tower', f'This tower has {{o:{C.count(m)} Xs}}. It has the most.', lplot(C, lo, lo + 4, cap_, True, lit=m)), ('Read the number', f'Look under the tower: {{y:{m} inches}}. {{g:✓}}', svg(144, big(f'{m} inches', 30, 48)))], 'Same length again? Draw <b>another</b> X on top. Do not skip it.', f'“Each X is 1 pencil. The most pencils are {m} inches long.”')
    return typ('Line plots', ch, [rd(1), rd(), rd(), rd(), dr(), dr()], [rd(), dr()])

def feetT(r): return None
def lessons():
    I = index(); O = {}
    for g, f in L_.items():
        r = random.Random(g); T = f(r, names(r))
        if None in T: from qf_best import unitT; T[T.index(None)] = unitT('inches', r)
        O[g] = lesson(g, I[g], T)
    return O
