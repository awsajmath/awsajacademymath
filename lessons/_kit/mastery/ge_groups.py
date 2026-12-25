"""Mastery Practice, Grade 1: equal groups, × and ÷, the 2, 5 and 10 times tables, doubles and halves. See ge_core.py."""
from ge_core import *
from ge_core import L as Les
from decops import equal_bar

gr = lambda k: s_(k, 'group')
def plus(k, n): return ' + '.join([str(n)] * k)
def steps_(k, n): return ', '.join(str(n * i) for i in range(1, k + 1))
def mt(k, n): return [eg(k, n), dict(k='array', rows=k, cols=n), bar(mode='equal', groups=k, each=n, total='?', answer=k * n)]


# ------------------------------------------------------------------ k groups of n
class Eq(G):
    """k groups of n. f: sum n + n =, mul k × n =, mA ___ × n = t, mB k × ___ = t, toM / toA write as × or +, gA / gM a group phrase as + or ×, desc a story, st a story as a sentence"""
    def __init__(s, k, n, f, t=None):
        s.k, s.n, s.f, s.st = k, n, f, t; s.t = k * n; s.x = f'{k} × {n}'; s.p = plus(k, n); s.g = f'{gr(k)} of {n}'
        s.r = {'mA': k, 'mB': n}.get(f, s.t); s.a = {'toM': s.x, 'gM': s.x, 'toA': s.p, 'gA': s.p, 'desc': f'{k} equal {"group" if k == 1 else "groups"} of {n}', 'st': f'{s.x} = {s.t}'}.get(f, str(s.r)); s.e = {'sum': s.p, 'mul': s.x}.get(f, ''); s.blank = f in ('mA', 'mB'); s.q = True if f in ('desc', 'st') else 'm' if f == 'sum' and k > 6 else False
        s.title = {'sum': 'Add equal groups', 'mul': 'Multiply', 'mA': 'Find how many groups', 'mB': 'Find how many in each group', 'toM': 'Write a multiplication', 'gM': 'Write a multiplication', 'toA': 'Write an addition', 'gA': 'Write an addition', 'desc': 'Say the equal groups', 'st': 'Write the multiplication'}[f]
    def ok(s): return s.k > 1 and s.n > 1 or s.f in ('mul', 'mA') and s.n > 1
    def key(s): return s.k, s.n, s.f
    def lv(s): return s.t
    def fill(s, v): return {'mA': f'{v} × {s.n} = {s.t}', 'mB': f'{s.k} × {v} = {s.t}', 'sum': f'{s.p} = {v}', 'mul': f'{s.x} = {v}', 'toM': f'{s.p} = {v}', 'toA': f'{s.x} = {v}', 'gA': f'{s.g} = {v}', 'gM': f'{s.g} = {v}'}[s.f]
    def text(s):
        f = s.f; return f'{s.e} =' if s.e else s.fill('___') if s.blank else {'toM': f'Write {s.p} as a multiplication.', 'toA': f'Write {s.x} as an addition.', 'gA': f'Write {s.g} as an addition.', 'gM': f'Write {s.g} as a multiplication.', 'desc': f'{s.word()} Write the equal groups.', 'st': f'{s.word()} Write the multiplication.'}[f]
    def word(s, c=False): return s.st.replace('{b}', '{o:%d}' % s.k if c else str(s.k)).replace('{a}', '{b:%d}' % s.n if c else str(s.n)) if s.st else ''
    def show(s): return s.e or (s.fill('?') if s.blank else {'toM': s.p, 'toA': s.x, 'gA': s.g, 'gM': s.g, 'desc': s.word(True), 'st': s.word(True)}[s.f])
    def sq(s): return f'{s.e} = ?' if s.e else s.fill('?') if s.blank else f'{s.x} = ?'
    sa = property(lambda s: str(s.t) if s.f in ('toM', 'toA') else s.a)
    def fin(s): return {'desc': f'So there are {s.a}', 'st': f'So {s.a}', 'toM': f'So {s.p} = {s.a}', 'toA': f'So {s.x} = {s.a}', 'gA': f'So {s.g} is {s.a}', 'gM': f'So {s.g} is {s.a}'}.get(s.f) or s.fill(s.a)
    def how(s):
        k, n, t = s.k, s.n, s.t; f = s.f; w = f'Count by {n}s, {k} times: [[{t}]]'; one = f'{gr(k)} of [[{n}]]'
        if f == 'sum': return [f'Look for the groups: {one}', w, f'Write the total: {s.p} = [[{t}]]' if k < 6 else f'Write the total: [[{t}]]']
        if f == 'mul': return [f'Look for the groups: {one}', w, f'Write the total: {s.x} = [[{t}]]']
        if f == 'mA': return [f'Say the question: how many {n}s make {t}?', f'Make the groups: put [[{n}]] in each group', f'Count the groups: [[{k}]] × {n} = {t}']
        if f == 'mB': return [f'Say the question: {gr(k)} of what make {t}?', f'Share equally: put {t} into [[{k}]] groups', f'Count 1 group: {k} × [[{n}]] = {t}']
        c = {'toM': [f'Count the numbers: I see {n} [[{k}]] times', f'Say the groups: {one}', f'Write ×: [[{s.x}]]'], 'gM': [f'Count the groups: [[{k}]]', f'Look in 1 group: [[{n}]]', f'Write ×: [[{s.x}]]'],
             'toA': [f'Read the groups: {one}', f'Write each group: {n}, [[{k}]] times', f'Put + between them: [[{s.p}]]'], 'gA': [f'Read the groups: {one}', f'Write each group: {n}, [[{k}]] times', f'Put + between them: [[{s.p}]]'],
             'desc': [f'Count the groups: [[{k}]]', f'Look in 1 group: [[{n}]]', f'Write the equal groups: [[{s.a}]]'], 'st': [f'Count the groups: [[{k}]] groups of [[{n}]]', f'Write ×: [[{s.x}]]', f'Find the total: {s.x} = [[{t}]]']}[f]; return c
    def say(s):
        k, n = s.k, s.n; return {'mA': f'{s.t} is how many groups of {n}? / I count by {n}s.', 'mB': f'{s.t} is {k} equal groups. / I find how many are in 1 group.', 'desc': f'I count the groups first. / Then I count how many are in 1 group.'}.get(s.f, f'There are {k} equal {"group" if k == 1 else "groups"} of {n}. / So I count by {n}s.' if s.e else f'× means “groups of”. / {s.x} means {s.g}.' if s.f in ('toM', 'gM', 'st', 'toA') else f'Each group has {n}. / So I write {n} for each group.')
    def cv(s):
        k, n = s.k, s.n
        if s.f == 'mA': return ([f'Take {s.t} counters.', f'Make groups of {n}.', 'Count the groups.'], [f'Draw {n} dots in a ring.', f'Draw more rings. Stop at {s.t} dots.', 'Count the rings.'])
        if s.f == 'mB': return ([f'Take {s.t} counters.', f'Share them into {k} groups.', 'Count 1 group.'], [f'Draw {k} rings.', f'Share {s.t} dots into the rings.', 'Count the dots in 1 ring.'])
        return ([f'Make {k} equal {"group" if k == 1 else "groups"} of {n}.', 'Check that each group has the same number.', f'Count by {n}s.' if s.f not in ('desc',) else 'Say how many groups and how many in each group.'], [f'Draw {s_(k, "ring")}.', f'Draw {n} dots in each ring.', f'Count by {n}s.' if s.f != 'desc' else 'Count the rings. Count the dots in 1 ring.'])
    def tools(s):
        k, n, t = s.k, s.n, s.t
        if s.f == 'mA': return [eg('?', n, total=t, answer=k), bar(mode='group', total=t, each=n, groups='?', answer=k), dict(k='sharemat', mode='group', total=t, each=n)]
        if s.f == 'mB': return [bar(mode='share', total=t, groups=k, each='?', answer=n), eg(k, '?', total=t, answer=n), dict(k='sharemat', total=t, groups=k)]
        return mt(k, n)
    def pc(s, y=6, H=98): return groups(s.k, s.n, y, H)
    def cap(s, t): return tx(110, 124, t, min(21, 210 / len(t) / .54))
    def figs(s):
        k, n, t = s.k, s.n, s.t; cap = s.cap
        if s.f == 'mA': return big(f'{t}', 60, 40) + cap(f'groups of {n}'), s.pc() + cap(s.fin())
        if s.f == 'mB': return groups(k, 0, 6, 98, None, None) + cap(f'share {t}'), s.pc() + cap(s.fin())
        a = {'sum': s.fin(), 'mul': s.fin(), 'desc': s.a, 'st': s.a}.get(s.f, s.a); return s.pc(), s.pc() + cap(a)
    def cards(s):
        k, n, t, f = s.k, s.n, s.t, s.f; gs = f'{{o:{gr(k)}}}'; ln = lambda *a, z=26: lines(*a, z=z, y=56, g=50)
        if f in ('sum', 'mul'):
            c1 = ('Look for the groups', f'{{b:{n}}} is there {{o:{k} times}}. So there are {gs} of {{b:{n}}}.' if f == 'sum' else f'{{o:{k}}} × {{b:{n}}} means {gs} of {{b:{n}}}.', s.pc(10, 112))
            return [c1, (f'Count by {n}s', f'Say {k} numbers: {steps_(k, n)}.', hop(k, n)), ('Write the total', f'{s.e} = {{y:{t}}}. {{g:✓}}', ln((s.e, '#111'), (f'= {t}', '#111', 1)))], (f'Add all {k} numbers. Do not stop at {n * (k - 1)}.' if f == 'sum' else f'{s.x} is <b>not</b> {k + n}. × does not mean +.'), f'“{gr(k)} of {n} is {t}.”'
        if f == 'mA': return [('Say the question', f'How many groups of {{b:{n}}} make {{y:{t}}}?', big(f'? × {n} = {t}', 78, 30)), ('Make the groups', f'Make groups of {{b:{n}}} until you have {t}.', s.pc(10, 112)), ('Count the groups', f'There are {gs}. So {{y:{k}}} × {n} = {t}. {{g:✓}}', ln((gr(k), OR), (f'{k} × {n} = {t}', '#111', 1)))], f'The missing number is <b>not</b> {t - n}. We count groups, we do not subtract.', f'“{t} is {gr(k)} of {n}. So {s.x} = {t}.”'
        if f == 'mB': return [('Say the question', f'{gs} make {{y:{t}}}. How many are in each group?', big(f'{k} × ? = {t}', 78, 30)), ('Share equally', f'Share {t} into {gs}.', s.pc(10, 112)), ('Count 1 group', f'Each group has {{b:{n}}}. So {k} × {{y:{n}}} = {t}. {{g:✓}}', ln((f'{k} × {n}', '#111'), (f'= {t}', '#111', 1)))], f'All the groups must be the same size.', f'“{t} shared into {gr(k)} is {n} in each group.”'
        c1 = ('Count the groups', f'There are {gs}.', s.pc(10, 112)); c2 = ('Look in 1 group', f'Each group has {{b:{n}}}.', groups(k, n, 10, 112, lit=0))
        if f == 'desc': return [c1, c2, ('Write the equal groups', f'{{o:{k}}} equal groups of {{b:{n}}}. {{g:✓}}', ln((f'{k} equal groups', OR), (f'of {n}', BL), z=26))], f'Say the number of groups first. This is <b>not</b> {n} groups of {k}.' if k != n else 'Count the groups. Then count 1 group.', f'“There are {k} equal groups of {n}.”'
        if f == 'st': return [('Count the groups', f'There are {gs}. Each group has {{b:{n}}}.', s.pc(10, 112)), ('Write ×', f'× means “groups of”. {gs} of {{b:{n}}} is {{o:{k}}} × {{b:{n}}}.', ln((s.g, '#111'), (s.x, '#111', 1))), ('Find the total', f'Count by {n}s: {steps_(k, n)}. So {s.x} = {{y:{t}}}. {{g:✓}}', ln((s.x, '#111'), (f'= {t}', '#111', 1)))], f'Do not write {k} + {n}. We have {k} groups, not {k} more.', f'“{gr(k)} of {n}. {s.x} = {t}.”'
        if f in ('toM', 'gM'): return [(('Count the numbers', f'I see {{b:{n}}} {{o:{k} times}}.', ln((s.p, BL), z=28)) if f == 'toM' else c1), ('Say the groups', f'That is {gs} of {{b:{n}}}.' if f == 'toM' else f'Each group has {{b:{n}}}.', s.pc(10, 112) if f == 'toM' else groups(k, n, 10, 112, lit=0)), ('Write ×', f'× means “groups of”. Write {{o:{k}}} × {{b:{n}}}. {{g:✓}}', ln((s.g, '#111'), (s.x, '#111', 1)))], f'{s.p if f == "toM" else s.g} is <b>not</b> {n} × {n}. Count the groups.' if k != n else 'The first number is the number of groups.', f'“{gr(k)} of {n} is {k} times {n}.”'
        return [('Read the groups', f'{s.x} means {gs} of {{b:{n}}}.' if f == 'toA' else f'There are {gs}. Each group has {{b:{n}}}.', s.pc(10, 112)), ('Write each group', f'Write {{b:{n}}} {{o:{k} times}}.', groups(k, n, 10, 112, num=True)), ('Put + between them', f'{{y:{s.p}}}. {{g:✓}}', ln((s.x if f == 'toA' else s.g, '#111'), (s.p, '#111', 1), z=28))], f'{s.x if f == "toA" else s.g} is <b>not</b> {k} + {n}. Write {n} for each group.', f'“{gr(k)} of {n} is {plus(k, n).replace("+", "plus")}.”'
    fix = 'Count the groups again.'
    def wrong(s):
        k, n = s.k, s.n
        if s.f == 'toM': return (f'{n} × {n}', 'did not count the groups') if k != n else ('', '')
        if s.f == 'mul': return (str(k + n), 'added, but the sign is ×') if k + n != s.t else ('', '')
        return str(s.t - n), 'forgot 1 group'
class EqC(Eq):
    """Is it right? for n + n + n = k × n"""
    def claim(s, who, v): return f'{who} says {s.p} = {v}.'
    solve = property(lambda s: f'{s.p} = [[{s.x}]]'); eqn = property(lambda s: f'{s.p} = {s.x}'); verd = property(lambda s: f'{s.p} = {s.x}.')
def hop(k, n, y=80):
    """jumps of n on a line from 0"""
    t = k * n; X = lambda i: 14 + 192 * i / k; o = f'<path d="M6 {y}H214" stroke="#222" stroke-width="2.2"/>'
    for i in range(k + 1):
        o += f'<path d="M{X(i):.1f} {y - 6}v12" stroke="#222" stroke-width="2"/>' + (hl(X(i) - 15, y + 9, 30, 22) if i == k else '') + tx(round(X(i), 1), y + 25, n * i, 16 if k < 8 else 11.5)
        if i: o += f'<path d="M{X(i - 1):.1f} {y - 8}Q{(X(i) + X(i - 1)) / 2:.1f} {y - 42} {X(i):.1f} {y - 8}" fill="none" stroke="{RE}" stroke-width="2.2"/>' + (tx(round((X(i) + X(i - 1)) / 2, 1), y - 31, f'+{n}', 14 if k < 8 else 11, RE) if k < 11 else '')
    return o
class Link(G):
    """k × 10 = 2k × 5"""
    title = 'Link the 5s and the 10s'
    def __init__(s, k, back=False): s.k = k; s.b = back; s.t = 10 * k; s.r = k if back else 2 * k; s.a = str(s.r); s.e = ''; s.l = f'{2 * k} × 5' if back else f'{k} × 10'; s.m = 10 if back else 5
    def ok(s): return 0 < s.k
    def key(s): return s.k, s.b
    def lv(s): return s.k
    def fill(s, v): return f'{s.l} = {v} × {s.m}'
    def text(s): return s.fill('___')
    def show(s): return s.fill('?')
    def sq(s): return f'{s.t} ÷ {s.m} = ?'
    def fin(s): return f'So {s.fill(s.a)}'
    def how(s): return [f'Find the side you know: {s.l} = [[{s.t}]]', 'Change 10s and 5s: 1 ten is [[2]] fives', f'Count the groups: {s.l} = [[{s.r}]] × {s.m}']
    def say(s): return '1 ten is the same as 2 fives. / ' + (f'So {2 * s.k} fives is {s_(s.k, "ten")}.' if s.b else f'So {s_(s.k, "ten")} is {2 * s.k} fives.')
    def cv(s): return ([f'Take {s.k} of the 10 dh coins.', 'Change each 10 dh coin for 2 coins of 5 dh.', 'Count the 5 dh coins.'], [f'Draw a bar with {s_(s.k, "part")} of 10.', 'Cut each part into 2 fives.', 'Count the fives.'])
    def tools(s): return [eg('?', s.m, total=s.t, answer=s.r), bar(mode='group', total=s.t, each=s.m, groups='?', answer=s.r), dict(k='array', rows=s.r, cols=s.m)]
    def bars(s, n=2, y=20):
        k = s.k; w = 200 / k; o = ''.join(rect(10 + i * w, w, y, 38, LB, 10, BL, min(19, w * .6)) for i in range(k))
        return o + (''.join(rect(10 + i * w / 2, w / 2, y + 46, 38, LO if n > 1 else YE, 5, OR, min(19, w * .45)) for i in range(2 * k)) if n else '')
    def figs(s): return s.bars(0), s.bars() + tx(110, 128, s.fill(s.a), 21)
    def cards(s):
        k = s.k; return [('Find the side you know', f'{{b:{s.l}}} = {{y:{s.t}}}.', lines((s.l, BL), (f'= {s.t}', '#111', 1), z=30, y=54, g=50)), ('Change 10s and 5s', '{b:1 ten} is the same as {o:2 fives}.', s.bars(y=26)), ('Count the groups', f'{s.t} is {{y:{s.r}}} {"group" if s.r == 1 else "groups"} of {s.m}. So {s.l} = {s.a} × {s.m}. {{g:✓}}', lines((s.l, BL), (f'= {s.a} × {s.m}', '#111', 1), z=30, y=54, g=50))], f'The missing number is <b>not</b> {s.t}. {s.t} is the total.', f'“{s_(k, "ten")} is the same as {2 * k} fives.”'


# ------------------------------------------------------------------ sharing and grouping
class Dv(G):
    """a ÷ b. f: div a ÷ b =, st ___ ÷ b = r, grp how many groups of b, sh share into b groups. g = think of groups (else share)"""
    def __init__(s, r_, b, f, g=True):
        s.A, s.b, s.r_, s.f, s.g = r_ * b, b, r_, f, g and f != 'sh'; s.r = s.A if f == 'st' else r_; s.a = str(s.r); s.x = f'{s.A} ÷ {b}'; s.e = s.x if f == 'div' else ''; s.blank = f == 'st'; s.q = f in ('grp', 'sh'); s.title = {'div': 'Divide', 'st': 'Find the total', 'grp': 'Make equal groups', 'sh': 'Share equally'}[f]
    def ok(s): return s.r_ > 0 and s.b > 1 and s.A <= 120
    def key(s): return s.r_, s.b, s.f
    def lv(s): return s.A
    def fill(s, v): return f'{v} ÷ {s.b} = {s.r_}' if s.f == 'st' else f'{s.x} = {v}'
    def text(s): return {'div': f'{s.x} =', 'st': s.fill('___'), 'grp': f'How many groups of {s.b} are in {s.A}?', 'sh': f'Share {s.A} counters into {s.b} equal groups. How many are in each group?'}[s.f]
    def show(s): return {'div': s.x, 'st': s.fill('?'), 'grp': s.text(), 'sh': f'Share {s.A} into {s.b} equal groups.'}[s.f]
    def sq(s): return f'{s.r_} × {s.b} = ?' if s.f == 'st' else f'{s.x} = ?'
    def fin(s): return s.fill(s.a)
    def how(s):
        A, b, r = s.A, s.b, s.r_
        if s.f == 'st': return [f'Read the groups: {gr(r)} of [[{b}]]', f'Put them together: count by {b}s to [[{A}]]', f'Write the total: [[{A}]] ÷ {b} = {r}']
        if s.g: return [f'Take the total: [[{A}]]', f'Make groups of [[{b}]]', f'Count the groups: {s.x} = [[{r}]]']
        return [f'Take the total: [[{A}]]', f'Share equally: into [[{b}]] groups', f'Count 1 group: {s.x} = [[{r}]]']
    def say(s): return f'I put the groups back together. / {gr(s.r_)} of {s.b} is {s.A}.' if s.f == 'st' else f'I make groups of {s.b}. / I count the groups.' if s.g else f'I share {s.A} equally. / I put the same number in each group.'
    def cv(s):
        A, b, r = s.A, s.b, s.r_
        if s.f == 'st': return ([f'Make {gr(r)} of {b}.', 'Put them together.', 'Count all.'], [f'Draw {s_(r, "ring")}.', f'Draw {b} dots in each ring.', f'Count by {b}s.'])
        return ([f'Take {A} counters.', f'Make groups of {b}.', 'Count the groups.'], [f'Draw {b} dots in a ring.', f'Draw more rings. Stop at {A} dots.', 'Count the rings.']) if s.g else ([f'Take {A} counters.', f'Share them into {b} groups. Put 1 in each group, again and again.', 'Count 1 group.'], [f'Draw {b} rings.', f'Share {A} dots into the rings.', 'Count the dots in 1 ring.'])
    def tools(s):
        A, b, r = s.A, s.b, s.r_
        if s.f == 'st': return mt(r, b)
        return [eg('?', b, total=A, answer=r), bar(mode='group', total=A, each=b, groups='?', answer=r), dict(k='sharemat', mode='group', total=A, each=b)] if s.g else [eg(b, '?', total=A, answer=r), bar(mode='share', total=A, groups=b, each='?', answer=r), dict(k='sharemat', total=A, groups=b)]
    def loose(s, y=8):
        A = s.A
        if A > 50: return big(str(A), 66, 44)
        c = 10; o = ''
        for i in range(A): m = min(c, A - i // c * c); o += f'<circle cx="{110 + (i % c - (m - 1) / 2) * 20:.1f}" cy="{y + 12 + i // c * 22}" r="7.5" fill="{B5}" stroke="#222" stroke-width="1.2"/>'
        return o
    def pc(s, y=6, H=98): return groups(s.r_, s.b, y, H) if s.g else groups(s.b, s.r_, y, H)
    def figs(s):
        c = lambda t: tx(110, 124, t, 21)
        if s.f == 'st': return groups(s.r_, s.b, 6, 98), groups(s.r_, s.b, 6, 98) + c(s.fin())
        return s.loose() + c(f'{s.A} in groups of {s.b}' if s.g else f'{s.A} into {s.b} groups'), s.pc() + c(s.fin())
    def cards(s):
        A, b, r = s.A, s.b, s.r_; L_ = lambda: lines((s.x, '#111'), (f'= {r}', '#111', 1), z=30, y=56, g=50)
        if s.f == 'st': return [('Read the groups', f'{{o:{r} groups}} of {{b:{b}}} came from the total.', groups(r, b, 10, 112)), ('Put them together', f'Count by {b}s, {r} times: {steps_(r, b)}.', hop(r, b)), ('Write the total', f'{{y:{A}}} ÷ {b} = {r}. {{g:✓}}', lines((f'{r} × {b} = {A}', '#111'), (s.fin(), '#111', 1), z=26, y=54, g=52))], f'The missing number is the total. It is the greatest number here, <b>not</b> {r}.', f'“{r} groups of {b} is {A}. So {A} divided by {b} is {r}.”'
        if s.g: return [('Take the total', f'Start with {{b:{A}}}.', s.loose(16)), ('Make groups', f'Put {{b:{b}}} in each group until you have none left.', groups(r, b, 10, 112)), ('Count the groups', f'There are {{y:{r} groups}}. {s.x} = {{y:{r}}}. {{g:✓}}', L_())], f'Each group must have {b}. Count the <b>groups</b>, not the counters.', f'“{A} is {gr(r)} of {b}. So {A} divided by {b} is {r}.”'
        return [('Take the total', f'Start with {{b:{A}}}.', s.loose(16)), ('Share equally', f'Share them into {{o:{b} groups}}. Put 1 in each group, again and again.', groups(b, r, 10, 112)), ('Count 1 group', f'Each group has {{y:{r}}}. {s.x} = {{y:{r}}}. {{g:✓}}', L_())], 'Each group must have the same number.', f'“{A} shared into {b} equal groups is {r} in each group.”'
    fix = 'Make the groups again.'
    def wrong(s): return str(s.r_ + 1), 'counted 1 too many'


# ------------------------------------------------------------------ doubles and halves
class Db(G):
    def __init__(s, n, half=False): s.n, s.h = n, half; s.r = n if half else 2 * n; s.v = 2 * n if half else n; s.a = str(s.r); s.w = 'Half of' if half else 'Double'; s.e = f'{s.w} {s.v}'; s.title = 'Halve a number' if half else 'Double a number'; s.verb = 'is'
    def ok(s): return s.n > 1
    def key(s): return s.n, s.h
    def lv(s): return s.n
    def text(s): return f'What is {s.e[0].lower() + s.e[1:]}?'
    def show(s): return s.e
    def fill(s, v): return f'{s.e} is {v}'
    def claim(s, who, v): return f'{who} says {s.e[0].lower() + s.e[1:]} is {v}.'
    solve = property(lambda s: f'{s.v} ÷ 2 = [[{s.r}]]' if s.h else f'{s.n} + {s.n} = [[{s.r}]]'); eqn = property(lambda s: s.solve.replace('[[', '').replace(']]', ''))
    def sq(s): return f'{s.v} ÷ 2 = ?' if s.h else f'{s.n} + {s.n} = ?'
    def how(s): return [f'Take the number: [[{s.v}]]', f'Make 2 equal groups: [[{s.n}]] and [[{s.n}]]', f'Count 1 group: half of {s.v} is [[{s.a}]]'] if s.h else [f'Take the number: draw [[{s.n}]] dots', f'Draw the same again: {s.n} and [[{s.n}]]', f'Add them: {s.n} + {s.n} = [[{s.a}]]']
    def say(s): return f'Half means 1 of 2 equal groups. / {s.n} and {s.n} make {s.v}.' if s.h else f'Double means 2 times the number. / {s.n} and {s.n} make {s.r}.'
    def cv(s): return ([f'Take {s.v} cubes.', 'Share them into 2 equal towers.', 'Count 1 tower.'], [f'Draw {s.v} dots in 2 equal rows.', 'Put a ring around 1 row.', 'Count the ring.']) if s.h else ([f'Make a tower of {s.n} cubes.', 'Make 1 more tower the same.', 'Count all the cubes.'], [f'Draw {s.n} dots.', f'Draw {s.n} more dots under them.', 'Count all the dots.'])
    def tools(s): return [bar(mode='share', total=s.v, groups=2, each='?', answer=s.n), eg(2, '?', total=s.v, answer=s.n), dict(k='sharemat', total=s.v, groups=2)] if s.h else [dict(k='tenframe', count=s.n, count2=s.n) if s.n < 11 else b10(s.n, s.n, '+'), eg(2, s.n), bar(mode='equal', groups=2, each=s.n, total='?', answer=s.r)]
    def dots(s, two=True, y=34, ring=False):
        n = s.n; g = min(19, 196 / n); x = 110 - g * (n - 1) / 2; o = ''
        for j in range(2 if two else 1): o += (f'<rect x="{x - g * .55:.1f}" y="{y - 13 + 34 * j}" width="{g * (n + .1):.1f}" height="26" rx="9" fill="{YE if ring and not j else "none"}" stroke="#555" stroke-width="1.6"/>' if two else '') + ''.join(f'<circle cx="{x + g * i:.1f}" cy="{y + 34 * j}" r="{min(7.5, g * .4):.1f}" fill="{B5 if not j else O5}" stroke="#222" stroke-width="1.2"/>' for i in range(n))
        return o
    def figs(s): c = lambda t: tx(110, 116, t, 22); return (big(str(s.v), 60, 44) + c('2 equal groups') if s.h else s.dots(False, 48) + c(str(s.n))), s.dots(ring=s.h) + c(f'{s.v} ÷ 2 = {s.n}' if s.h else f'{s.n} + {s.n} = {s.r}')
    def cards(s):
        n, t = s.n, 2 * s.n
        if s.h: return [('Take the number', f'Start with {{b:{t}}}.', big(str(t), 84, 50, BL)), ('Make 2 equal groups', f'Share {t} into {{o:2 equal groups}}.', s.dots()), ('Count 1 group', f'Each group has {n}. Half of {t} is {{y:{n}}}. {{g:✓}}', lines((f'{t} ÷ 2', '#111'), (f'= {n}', '#111', 1), z=30, y=56, g=50))], f'Half of {t} is <b>not</b> {t - 2}. Do not take away 2.' if t != 4 else 'The 2 groups must be equal.', f'“{n} and {n} make {t}. So half of {t} is {n}.”'
        return [('Take the number', f'Draw {{b:{n}}} dots.', s.dots(False, 60)), ('Draw the same again', f'Draw {{o:{n} more}}. Now there are 2 equal groups.', s.dots(y=46)), ('Add them', f'{{b:{n}}} + {{o:{n}}} = {{y:{t}}}. {{g:✓}}', lines((f'{n} + {n}', '#111'), (f'= {t}', '#111', 1), z=30, y=56, g=50))], f'Double {n} is <b>not</b> {n + 2}. Do not add 2.', f'“Double {n} is {n} and {n}. That is {t}.”'
    fix = 'Use 2 equal groups.'
    def wrong(s): return (str(s.v - 2), 'took away 2') if s.h and s.v - 2 != s.n else (str(s.n + 2), 'added 2') if not s.h and s.n != 2 else ('', '')


# ------------------------------------------------------------------ are the groups equal?
SETS = [('Bag', 'dates'), ('Plate', 'cookies'), ('Box', 'pens'), ('Vase', 'flowers'), ('Shelf', 'books'), ('Team', 'players'), ('Table', 'chairs')]
class Same(G):
    title = 'Are the groups equal?'; q = True
    def __init__(s, L_, t): s.L, s.t = L_, t; s.y = len(set(L_)) == 1; s.e = ''; c = max(set(L_), key=L_.count); s.c = c; s.o = next((i for i, v in enumerate(L_) if v != c), 0); s.a = f'Yes. Each {t[0].lower()} has {c} {t[1]}.' if s.y else f'No. {t[0]} {s.o + 1} has {L_[s.o]} {t[1]}.'
    def ok(s): return s.y or sum(v != s.c for v in s.L) == 1 and len(s.L) > 2
    def key(s): return tuple(s.L)
    def text(s): return ' '.join(f'{s.t[0]} {i + 1} has {v}{" " + s.t[1] if not i else ""}.' for i, v in enumerate(s.L)) + ' Are the groups equal?'
    show = text
    def sq(s): return f'{s.c} ___ {s.L[s.o]}'
    sa = property(lambda s: f'{s.c} {"=" if s.y else ">" if s.c > s.L[s.o] else "<"} {s.L[s.o]}')
    def fin(s): return s.a[:-1]
    def how(s): return [f'Count each group: [[{", ".join(map(str, s.L))}]]', f'Compare the numbers: all the same? [[{"Yes" if s.y else "No"}]]', f'Answer: [[{s.a}]]']
    def say(s): return 'Equal groups have the same number in each group. / ' + (f'Each group has {s.c}.' if s.y else f'One group has {s.L[s.o]}, not {s.c}.')
    def cv(s): return (['Make each group with cubes.', 'Put the towers side by side.', 'See if they are the same height.'], [f'Draw {len(s.L)} rings.', 'Draw the dots in each ring.', 'Count each ring.'])
    def tools(s): return [dict(k='compare', a=s.c, b=s.L[s.o]), bar(mode='equal', groups=len(s.L), each=s.c, total='?', answer=len(s.L) * s.c) if s.y else nl0(0, 10)]
    def pic(s, y=8, lab=False, lit=False):
        L_ = s.L; w = 212 / len(L_); r = min(w / 2 - 3, 40); o = ''
        for i, v in enumerate(L_):
            cx = 4 + w * (i + .5); cy = y + 42; o += f'<circle cx="{cx:.1f}" cy="{cy}" r="{r:.1f}" fill="{YE if lit and not s.y and i == s.o else "#fff"}" stroke="#222" stroke-width="1.8"/>'
            P_ = [(j % 3, j // 3) for j in range(v)]; R_ = -(-v // 3)
            for a, b in P_: m = min(3, v - b * 3); o += f'<circle cx="{cx + (a - (m - 1) / 2) * r * .48:.1f}" cy="{cy + (b - (R_ - 1) / 2) * r * .48:.1f}" r="{r * .19:.1f}" fill="{B5}" stroke="#222" stroke-width="1"/>'
            if lab: o += tx(round(cx, 1), cy + 64, v, 20, RE if not s.y and i == s.o else BL)
        return o
    def figs(s): return s.pic(), s.pic(lab=True, lit=True)
    def cards(s): return [('Count each group', f'{", ".join(map(str, s.L[:-1]))} and {s.L[-1]}.', s.pic(10, True)), ('Compare the numbers', f'Equal groups have the {{y:same number}}. {{r:{s.L[s.o]}}} is not {{b:{s.c}}}.' if not s.y else f'Each group has {{y:{s.c}}}.', lines((f'{s.L[s.o]} is not {s.c}' if not s.y else f'all have {s.c}', RE if not s.y else BL), z=30, y=78)), ('Answer', f'{s.a} {{g:✓}}', s.pic(10, True, True))], 'Many groups can still be not equal. Count each group.', '“Equal groups have the same number in each group.”'
nl0 = lambda lo, hi, step=1: dict(k='numberline', **{'from': lo}, to=hi, step=step, jumps=[])

TWO = [('Ali has {b} stickers. Sara has 2 times as many.', 'How many stickers does Sara have?', 'stickers')]
def story(t): return t[0]

def lesson(slug):
    L = Les(slug); R = L.r.randrange; C = L.r.choice; t = slug[3:]
    def spread(f, n, lo, hi, first=None):
        """one maker for each number from lo to hi, so that a table does not repeat"""
        v = list(range(lo, hi + 1)); L.r.shuffle(v); first and (v.remove(first), v.insert(0, first)); return [lambda x=x: f(x) for x in v][:n]
    E = lambda f, K=(2, 7), N=(2, 3, 4, 5, 10): lambda: Eq(R(*K), C(N), f)
    st = lambda f, K=(2, 7), N=(2, 3, 4, 5): (lambda p: [lambda S_=S_: Eq(R(*K), C(N), f, S_[0]) for S_ in p])(L.r.sample([m for m in MUL if 'children' not in m[0]], 7))
    mw = lambda N, lo=2, hi=10: lambda S_: Wd(C(N), R(lo, hi), '×', S_)
    cw = lambda N, lo=2, hi=7: lambda S_: Wc(C(N), R(lo, hi), S_)
    gw = lambda N, lo=2, hi=9, mx=60: lambda S_: (lambda b, r: Wg(b * r, b, S_) if b * r <= mx and b != r else None)(C(N), R(lo, hi)); sw = lambda N, lo=2, hi=9, mx=60: lambda S_: (lambda b, r: Wd(b * r, b, '÷', S_) if b * r <= mx and b != r else None)(C(N), R(lo, hi))
    few = lambda w: int(w.B) in (3, 4, 5)
    ne = lambda s: s.k != s.n
    if t == 'add-equal-groups': a, b = E('sum'), E('gA', (2, 6)); ty = [L.three(a, lambda s: ne(s) and s.k in (3, 4)), L.three(b, lambda s: ne(s) and s.k in (3, 4)), L.words(MUL, cw((2, 3, 4, 5, 10)))]; ex = [prob(L.pick(a)), prob(L.pick(b))]
    elif t == 'recognise-equal-groups':
        q = SETS[:]; L.r.shuffle(q); T_ = lambda same: lambda S_: Same((lambda c, n: [c] * n if same else [c if i != n - 1 else C([v for v in (c - 1, c + 1) if v > 1]) for i in L.r.sample(range(n), n)])(R(2, 7), 3 if q[0] == S_ else R(3, 4)), S_)
        ty = [L.three(st('desc'), lambda s: ne(s) and s.k in (3, 4)), L.three([lambda S_=S_, y=y: T_(y)(S_) for S_, y in zip(q, (0, 0, 1, 1, 0, 1, 0))], lambda s: len(s.L) == 3), L.words(MUL, cw((2, 3, 4, 5)), 'Find how many in all')]; ex = [prob(L.pick(lambda: Eq(R(2, 7), C((2, 3, 4, 5)), 'desc', 'There are {b} trays. Each tray has {a} cakes.'))), prob(L.pick(lambda: T_(0)(('Basket', 'eggs'))))]
    elif t == 'make-equal-groups': a, b = (lambda: Dv(R(2, 7), C((2, 3, 4, 5, 10)), 'grp')), (lambda: Dv(R(2, 7), C((2, 3, 4, 5)), 'sh')); ty = [L.three(st('desc'), lambda s: ne(s) and s.k in (3, 4)), L.three(a, lambda s: s.r_ != s.b and s.A < 25), L.three(b, lambda s: s.r_ != s.b and s.A < 25)]; ex = [prob(L.pick(a)), prob(L.pick(b))]
    elif t == 'make-equal-groups-grouping': a, b = (lambda: Dv(R(2, 9), C((2, 3, 4, 5, 10)), 'grp')), (lambda: Dv(R(2, 11), C((2, 3, 4, 5, 10)), 'div')); g = lambda s: s.r_ != s.b and s.A < 31; ty = [L.three(a, g), L.three(b, g), L.words(GROUP, gw((2, 3, 4, 5, 10)))]; ex = [prob(L.pick(a, g)), prob(L.pick(b, g))]
    elif t == 'make-equal-groups-sharing': a, b = (lambda: Dv(R(2, 9), C((2, 3, 4, 5)), 'sh')), (lambda: Dv(R(2, 11), C((2, 3, 4, 5)), 'div', False)); g = lambda s: s.r_ != s.b and s.A < 31; ty = [L.three(a, g), L.three(b, g), L.words(SHARE, sw((2, 3, 4, 5)))]; ex = [prob(L.pick(a, g)), prob(L.pick(b, g))]
    elif t == 'introduce-the-multiplication-symbol': a, b = E('toM', (2, 6)), E('toA', (2, 6)); g = lambda s: ne(s) and s.k in (3, 4); ty = [L.three(a, g, f=ne), L.three(b, g), L.rt(lambda: (lambda n: EqC(R(2, 5 if n == 10 else 7), n, 'toM'))(C((2, 3, 4, 5, 10))), lambda s: s.k in (3, 4))]; ex = [prob(L.pick(a, ne)), prob(L.pick(b))]
    elif t == 'multiplication-sentences': a, c = E('mul', (2, 9)), E('mA', (2, 9)); g = lambda s: ne(s) and s.k in (3, 4, 5); ty = [L.three(a, g), L.three(st('st'), g), L.three(c, g)]; ex = [prob(L.pick(a)), prob(L.pick(lambda: Eq(R(2, 7), C((2, 3, 5)), 'st', 'There are {b} trays. Each tray has {a} cakes.')))]
    elif t in ('the-2-times-table', 'the-5-times-table', 'the-10-times-table'):
        n = int(t.split('-')[1]); a, b = spread(lambda k: Eq(k, n, 'mul'), 8, 2, 11 if n < 10 else 10, 4), spread(lambda k: Eq(k, n, 'mA'), 8, 2, 11 if n < 10 else 10, 6)
        ty = [L.three(a[:7]), L.three(b[:7]), L.words(MUL, mw((n,), 2, 11), cf=few)]; ex = [prob(L.pick(a[7])), prob(L.pick(b[7]))]
    elif t == 'the-5-and-10-times-tables':
        a = lambda: Eq(R(2, 11), C((5, 10)), 'mul'); v = [(k, b) for k in range(1, 7) for b in (False, True) if k > 1 or not b]; L.r.shuffle(v); v.remove((3, False)); v = [(3, False)] + v
        ty = [L.three(a, lambda s: s.k in (3, 4)), L.three([lambda x=x: Link(*x) for x in v[:7]]), L.words(MUL, mw((5, 10), 2, 10), cf=few)]; ex = [prob(L.pick(a)), prob(Link(*v[7]))]
    elif t in ('divide-by-2', 'divide-by-5', 'divide-by-10'):
        n = int(t.split('-')[2]); hi = 11 if n < 10 else 10; a, b = spread(lambda r: Dv(r, n, 'div'), 8, 2, hi, 4), spread(lambda r: Dv(r, n, 'st'), 8, 2, hi, 3); g_, h = L.r.sample(GROUP, 4), L.r.sample(SHARE, 3); W_ = [(0, x) for x in g_] + [(1, x) for x in h]; W_ = [W_[i] for i in (0, 1, 4, 2, 5, 3, 6)]
        ty = [L.three(a[:7]), L.three(b[:7]), L.words(W_, lambda S_: (sw if S_[0] else gw)((n,), 2, 11, 120)(S_[1]), keep=True, cf=lambda w: int(w.r) < 6)]; ex = [prob(L.pick(a[7])), prob(L.pick(b[7]))]
    elif t == 'doubling-and-halving':
        a, b = spread(lambda k: Db(k), 8, 2, 11, 6), spread(lambda k: Db(k, True), 8, 2, 11, 7)
        ty = [L.three(a[:7]), L.three(b[:7]), L.rt(lambda: Db(R(3, 20), C((False, True))), lambda s: s.h and s.n < 11)]; ex = [prob(L.pick(a[7])), prob(L.pick(b[7]))]
    return L.done(ty, ex)

LIST = ['add-equal-groups', 'divide-by-10', 'divide-by-2', 'divide-by-5', 'doubling-and-halving', 'introduce-the-multiplication-symbol', 'make-equal-groups', 'make-equal-groups-grouping', 'make-equal-groups-sharing', 'multiplication-sentences', 'recognise-equal-groups', 'the-10-times-table', 'the-2-times-table', 'the-5-and-10-times-tables', 'the-5-times-table']
def lessons(): return {'g1-' + t: lesson('g1-' + t) for t in LIST}
