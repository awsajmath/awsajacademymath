"""Mastery Practice, Grade 2: place value to 1,000 (9 lessons): hundreds, tens and ones, break apart, words, compare and order.
A class = one kind of problem, like in decops.py."""
from gf_kit import *
from content import P
from place import Sq, nxt, chQ, expand

W1 = ' one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(' ')
WT = '. . twenty thirty forty fifty sixty seventy eighty ninety'.split()
def words(v):
    h, t = divmod(v, 100); o = [W1[h] + ' hundred'] if h else []
    if t: o.append(W1[t] if t < 20 else WT[t // 10] + ('-' + W1[t % 10] if t % 10 else ''))
    return ' '.join(o)
def bits(v): return [(k, d) for k, d in ((2, v // 100), (1, v // 10 % 10), (0, v % 10)) if d]
def three_(v): return [(2, v // 100), (1, v // 10 % 10), (0, v % 10)][0 if v > 99 else 1:]
CC = {e: c for e, c in HTO.items()}


# ------------------------------------------------------------------ parts of a number -> the number
class Num(K):
    """5 hundreds, 2 tens and 8 ones; mix = the parts in another order"""
    q = 'm'; title = 'Write the number'; fix = 'Write a 0 in an empty place.'
    def __init__(s, v, mix=None): s.v = v; s.r = v; s.a = n(v); L = [u(d, k) for k, d in bits(v)]; s.L = [L[i] for i in mix if i < len(L)] if mix else L; s.e = join(s.L); s.Z = [k for k, d in three_(v) if not d]
    def show(s): return s.e
    def key(s): return s.v
    def text(s): return f'Write the number: {s.e}.'
    def fin(s): return f'{s.e} = {s.a}'
    def how(s): d = three_(s.v); return [f'Draw the places: {"H, T, O" if s.v > 99 else "T, O"}', 'Put the digits in: ' + ', '.join(f'{"OTH"[k]} [[{x}]]' for k, x in d), f'Write the number: [[{s.a}]]']
    def say(s): return 'Each digit has its own place.' + (f' / There are no {pn(s.Z[0])}, so I write 0.' if s.Z else ' / Hundreds, then tens, then ones.' if s.v > 99 else ' / Tens first, then ones.')
    def cv(s): return (['Take the blocks: ' + s.e + '.', 'Put them in their places.', 'Write how many in each place.'], [f'Draw a place value chart with {"H, T and O" if s.v > 99 else "T and O"}.', 'Write each digit in its place.', 'Write 0 in an empty place.' if s.Z else 'Read the number.'])
    def tools(s): return [pv(s.v), dict(k='arrowcards', n=s.v)] + ([dict(k='bundles', tens=s.v // 10, ones=s.v % 10)] if s.v < 100 else [pw('?', [d * 10 ** k for k, d in bits(s.v)], s.v)] if len(bits(s.v)) > 1 else [])
    def pic0(s): return pc(s.v, 22, h=44, blank=range(3))
    def figs(s): return blocks(s.v, 24), blocks(s.v, 6, 26) + pc(s.v, 84, tuple(s.Z), CC, 36)
    def cards(s):
        z = s.Z; return [('Draw the places', 'Write ' + ('{b:H}, {o:T} and {r:O}' if s.v > 99 else '{o:T} and {r:O}') + '. Each digit has a place.', pc(s.v, 44, blank=range(3))), ('Put the digits in', ', '.join(f'{{{"rob"[k]}:{u(d, k)}}}' for k, d in bits(s.v)) + '.', pc(s.v, 44, C=CC, blank=z)),
            ('Write the number', (f'No {pn(z[0])}: write {{y:0}}. ' if z else '') + f'The number is {{y:{s.a}}}. {{g:✓}}', pc(s.v, 24, tuple(z), CC, 46) + tx(110, 128, s.a, 30))], (f'It is <b>not</b> {n(int(str(s.v).replace("0", "")))}. The 0 keeps the {pn(z[0])} place.' if z else 'Look at the names. The biggest place goes first.'), f'“{join([u(d, k) for k, d in bits(s.v)]).capitalize()} make {s.a}.”'
    def wrong(s):
        if s.v % 10 == 0 or s.v < 100: return '', ''
        if s.Z: return n(int(str(s.v).replace('0', ''))), f'forgot the 0 {pn(s.Z[0])}'
        h, t, o = dg(s.v); return (n(h * 100 + o * 10 + t), 'mixed up the tens and the ones') if t != o else ('', '')

class HowMany(K):
    """how many hundreds, tens and ones are in v?"""
    q = 'm'; title = 'Say the hundreds, tens and ones'
    def __init__(s, v): s.v = v; s.r = v; s.a = join([u(d, k) for k, d in three_(v)]); s.e = n(v); s.title = 'Say the hundreds, tens and ones' if v > 99 else 'Say the tens and ones'
    def show(s): return s.e
    def key(s): return s.v
    def text(s): return f'How many {"hundreds, " if s.v > 99 else ""}tens and ones are in {s.e}?'.replace('hundreds, tens and', 'hundreds, tens and')
    def sq(s): return s.text()
    def fin(s): return f'{s.e} = {s.a}'
    def sum_(s): return f'Write {s.v} in expanded form.', f'{s.v} = ' + ' + '.join(str(d * 10 ** k) for k, d in bits(s.v)), f'{s.v} is {s.a}.'
    def how(s): return [f'Put the digits in places: {"H, T, O" if s.v > 99 else "T, O"}', 'Read each place: ' + ', '.join(f'[[{d}]] {"OTH"[k]}' for k, d in three_(s.v)), f'Check: {" + ".join(str(d * 10 ** k) for k, d in three_(s.v))} = [[{s.v}]]']
    def say(s): return f'I read the digits from the left. / The first digit is the {pn(three_(s.v)[0][0])}.'
    def cv(s): return ([f'Build {s.e} with base 10 blocks.', 'Put the blocks in their places.', 'Count each place.'], ['Draw a place value chart.', f'Write the digits of {s.e}.', 'Read the name of each place.'])
    def tools(s): return [pv(s.v), dict(k='arrowcards', n=s.v)] + ([dict(k='bundles', tens=s.v // 10, ones=s.v % 10)] if s.v < 100 and s.v % 10 else [])
    def pic0(s): return pc(s.v, 22, h=44, blank=range(3))
    def figs(s): return pc(s.v, 34), pc(s.v, 18, C=CC, h=38) + blocks(s.v, 74, 24)
    def cards(s): z = [k for k, d in three_(s.v) if not d]; return [('Put the digits in places', f'Start on the right: ones, tens{", hundreds" if s.v > 99 else ""}.', pc(s.v, 44, C=CC)), ('Read each place', ', '.join(f'{{{"rob"[k]}:{u(d, k)}}}' for k, d in three_(s.v)) + '.', blocks(s.v, 30)), ('Check', f'The values make {{y:{s.e}}}. {{g:✓}}', lines((' + '.join(str(d * 10 ** k) for k, d in three_(s.v)), '#111'), (f'= {s.e}', '#111', 1), z=26, y=56, g=50))], (f'Do not leave out the 0. There are <b>0 {pn(z[0])}</b>.' if z else f'The {dict(three_(s.v))[1]} is <b>not</b> ones. It is tens.'), f'“{s.e} is {s.a}.”'

class Dig(K):
    """the value of one digit"""
    q = 'm'; title = 'Find the value of a digit'; fix = 'Name the place first.'
    def __init__(s, v, k): s.v, s.k = v, k; s.d = v // 10 ** k % 10; s.r = s.d * 10 ** k; s.a = n(s.r); s.e = f'the {s.d} in {n(v)}'
    def show(s): return s.e
    def key(s): return s.v
    def ok(s): return s.d and str(s.v).count(str(s.d)) == 1
    def text(s): return f'What is the value of {s.e}?'
    def sq(s): return s.text()
    def fin(s): return f'{s.e[0].upper() + s.e[1:]} is worth {s.a}'
    def how(s): return [f'Put the digits in places: {"H, T, O" if s.v > 99 else "T, O"}', f'Name the place: the {s.d} is in the [[{pn(s.k)}]]', f'Write the value: {u(s.d, s.k)} is [[{s.a}]]']
    def say(s): return 'I put each digit in its place. / I read the name of the place.'
    def cv(s): return ([f'Build {n(s.v)} with base 10 blocks.', f'Find the {pn(s.k)}.', 'Say how much they are worth.'], ['Draw a place value chart.', f'Write the digits of {n(s.v)}.', f'Circle the {s.d}. Read its place.'])
    def tools(s): return [pv(s.v), pw(s.v, ['?' if k == s.k else d * 10 ** k for k, d in bits(s.v)], s.r)]
    def pic0(s): return pc(s.v, 22, h=44)
    def figs(s): return pc(s.v, 34), pc(s.v, 24, (s.k,), {s.k: BL}, 44) + tx(110, 116, f'{u(s.d, s.k)} = {s.a}', 19, BL)
    def cards(s): return [('Put the digits in places', 'Start on the right: ones, tens, hundreds.', pc(s.v, 44)), ('Name the place', f'The {{b:{s.d}}} is in the {{y:{pn(s.k)}}} place.', pc(s.v, 28, (s.k,), {s.k: BL}, 48) + tx(110, 126, u(s.d, s.k), 21, BL)), ('Write the value', f'{{b:{u(s.d, s.k)}}} is {{y:{s.a}}}. {{g:✓}}', lines((u(s.d, s.k), BL), (f'= {s.a}', '#111', 1), z=28, y=56, g=52))], f'The value is <b>not</b> {s.d}. The {s.d} is in the {pn(s.k)} place.' if s.k else f'The value is <b>not</b> {s.d * 10}. The {s.d} is in the ones place.', f'“The {s.d} is {u(s.d, s.k)}. Its value is {s.a}.”'


# ------------------------------------------------------------------ v = a + b (+ c) with one part missing, or the whole
class Part(K):
    """parts L of v; i = the part we do not know (None: the whole)"""
    def __init__(s, L, i=None, title='Find the missing part'): s.L, s.i = L, i; s.v = sum(L); s.r = s.v if i is None else L[i]; s.a = n(s.r); s.e = s.fill('___'); s.title = title; s.std = [d * 10 ** k for k, d in bits(s.v)] == L; s.K = [x for j, x in enumerate(L) if j != i]
    def fill(s, v): return ' + '.join(map(str, s.L)) + f' = {v}' if s.i is None else f'{s.v} = ' + ' + '.join(str(v) if j == s.i else str(x) for j, x in enumerate(s.L))
    def show(s): return s.e
    def key(s): return s.v
    def ok(s): return all(s.L) and s.v < 1000 and (s.i is None or len(set(s.L)) == len(s.L))
    def text(s): return s.e if s.i is not None else ' + '.join(map(str, s.L)) + ' ='
    def sq(s): return s.fill('?')
    def fin(s): return s.fill(s.a)
    def how(s):
        L = s.L
        if s.i is None:
            r1 = f'Read the parts: {join(list(map(str, L)))}'
            if sorted(L, reverse=True) == [d * 10 ** k for k, d in bits(s.v)]: return [r1, 'Put each part in its place: ' + ', '.join(f'[[{d}]]' for k, d in three_(s.v)), f'Write the whole: [[{s.a}]]']
            if len(L) < 3: t = sum(x // 10 for x in L); return [r1, f'Add the tens: {L[0] // 10} + {L[1] // 10} = [[{t}]] tens', f'Write the whole: {t * 10} + {s.v - t * 10} = [[{s.a}]]']
            return [r1, f'Add 2 parts first: {L[0]} + {L[1]} = [[{L[0] + L[1]}]]', f'Write the whole: {L[0] + L[1]} + {L[2]} = [[{s.a}]]']
        if s.std: k = len(str(s.r)) - 1; d = s.r // 10 ** k; return ['Read each place: ' + join([f'[[{x}]] {pn(j, x)}' for j, x in bits(s.v)]), f'Find what is missing: the [[{pn(k)}]]', f'Write the value: {u(d, k)} is [[{s.a}]]']
        return ['Draw the parts: we know ' + (f'[[{s.K[0]}]]' if len(s.K) == 1 else f'{s.K[0]} + {s.K[1]} = [[{sum(s.K)}]]'), f'Take away what you know: {s.v} {M} {sum(s.K)} = [[{s.a}]]', f'Check: {sum(s.K)} + {s.a} = [[{s.v}]]']
    def say(s): return 'The parts make the whole. / I put the parts together.' if s.i is None else 'I look at each digit. / I find the part that is missing.' if s.std else 'The parts make the whole. / I take away the part I know.' if len(s.K) == 1 else 'The parts make the whole. / I take away the parts I know.'
    def cv(s):
        if s.i is None: return (['Build each part with base 10 blocks.', 'Put the parts together.', 'Exchange 10 for 1 if you can.' if not s.std else 'Read the number.'], ['Draw a part-whole model.', 'Write the parts.', 'Add to find the whole.'])
        return ([f'Build {s.v} with base 10 blocks.', f'Take away {" and ".join(map(str, s.K))}.', 'Count what is left.'], [f'Draw a part-whole model. The whole is {s.v}.', f'Write the part{"s" * (len(s.K) > 1)} you know.', 'Find the other part.'])
    def tools(s):
        L = ['?' if j == s.i else x for j, x in enumerate(s.L)]; w = '?' if s.i is None else s.v; o = [pw(w, L, s.r), bm(w, L, s.r)]
        if s.i is not None and len(s.L) == 3: return o[:1] + [pv(s.v), dict(k='base10', n=s.v)]
        if s.i is not None and s.v < 100: return o + [] if s.i == 0 and s.L[1] > 9 else o + [dict(k='bundles', tens=s.v // 10, ones=s.v % 10)]
        return o + ([pv(s.v)] if s.i is None and len(s.L) == 3 else [])
    def bd(s, q=True, y=28): return bonds('?' if q and s.i is None else s.v, ['?' if q and j == s.i else x for j, x in enumerate(s.L)], y=y, cols=HC[len(s.L)] if not s.std else [HTO[len(str(x)) - 1] for x in s.L])
    def pic0(s): return bonds('' if s.i is None else s.v, ['' if j == s.i else x for j, x in enumerate(s.L)], y=22, cols=['#111'] * 3)
    def figs(s): return s.bd(), s.bd(False)
    def cards(s):
        L = s.L; c = 'bor'; col_ = lambda j: f'{{{c[j] if not s.std else "rob"[len(str(L[j])) - 1]}:{L[j]}}}'
        if s.i is None:
            z = sorted(L, reverse=True); std = z == [d * 10 ** k for k, d in bits(s.v)]; Z = [k for k, d in three_(s.v) if not d]
            c2 = ('Put each part in its place', ', '.join(f'{{{"rob"[k]}:{u(d, k)}}}' for k, d in bits(s.v)) + '.' + (f' No {pn(Z[0])}: {{y:0}}.' if Z else ''), pc(s.v, 44, tuple(Z), CC)) if std else ('Add 2 parts first', f'{{b:{L[0]}}} + {{o:{L[1]}}} = {{y:{L[0] + L[1]}}}.', lines((f'{L[0]} + {L[1]}', '#111'), (f'= {L[0] + L[1]}', '#111', 1), z=28, y=56, g=50)) if len(L) > 2 else ('Add the tens', f'{{b:{L[0]}}} is {L[0] // 10} tens. {{o:{L[1]}}} is {u(L[1] // 10, 1)} and {L[1] % 10} ones.', blocks(s.v, 24, show=[0, s.v // 10, s.v % 10]))
            return [('Read the parts', f'The parts are {join([col_(j) for j in range(len(L))])}.', s.bd()), c2, ('Write the whole', f'The whole is {{y:{s.a}}}. {{g:✓}}', s.bd(False))], (f'It is <b>not</b> {"".join(map(str, L))}. Put each part in its place.' if std else 'Do not only put the digits side by side. Add the parts.'), f'“{join(list(map(str, L)))} make {s.a}.”'
        if s.std: k = len(str(s.r)) - 1; d = s.r // 10 ** k; return [('Read each place', f'{s.v} has ' + join([f'{{{"rob"[j]}:{u(x, j)}}}' for j, x in bits(s.v)]) + '.', pc(s.v, 44, C=CC)), ('Find what is missing', f'We do not see the {{y:{pn(k)}}}.', s.bd()), ('Write the value', f'{u(d, k)} is {{y:{s.a}}}. {{g:✓}}', s.bd(False))], f'Do not write {d}. {u(d, k)} is {s.a}.' if k else f'Do not write {d * 10}. The {d} is ones.', f'“{s.v} is {join(list(map(str, L)))}.”'
        kn = s.K; return [('Draw the parts', f'The whole is {s.v}. We know ' + join([col_(j) for j in range(len(L)) if j != s.i]) + '.', s.bd()), ('Take away what you know', (f'{kn[0]} + {kn[1]} = {sum(kn)}. ' if len(kn) > 1 else '') + f'{s.v} {M} {sum(kn)} = {{y:{s.a}}}.', lines((f'{s.v} {M} {sum(kn)}', '#111'), (f'= {s.a}', '#111', 1), z=28, y=56, g=50)), ('Check', f'{" + ".join(map(str, L))} = {s.v}. {{g:✓}}', s.bd(False))], s.w_(), f'“{join(list(map(str, L)))} make {s.v}.”'
    def w_(s):
        k = 2 if s.v > 99 else 1; std = [x for x in (s.v // 100 * 100, s.v // 10 % 10 * 10, s.v % 10) if x][s.i if len(s.L) == 3 else -1]
        return f'It is <b>not</b> {std}. The parts must make {s.v}.' if std != s.r else f'The parts must make {s.v}.'
HC = {2: (BL, OR), 3: (BL, OR, RE)}

class Exch(K):
    """v = t tens and ___ ones"""
    title = 'Exchange 1 ten'
    def __init__(s, v, k=1): s.v, s.k = v, k; s.t = v // 10 - k; s.r = v - s.t * 10; s.a = n(s.r); s.e = s.fill('___')
    def fill(s, x): return f'{s.v} = {u(s.t, 1)} and {x} ones'
    def show(s): return s.e
    def key(s): return s.v, s.k
    def ok(s): return s.t > 0 and s.v % 10
    def text(s): return s.e
    def sq(s): return f'{s.v} {M} {s.t * 10} = ?'
    def fin(s): return s.fill(s.a)
    def how(s): return [f'Build the number: [[{s.v // 10}]] tens and [[{s.v % 10}]] {pn(0, s.v % 10)}', f'Exchange: {u(s.k, 1)} is [[{s.k * 10}]] ones', f'Count the ones: {s.k * 10} + {s.v % 10} = [[{s.a}]]']
    def say(s): return f'{s.k * 10} ones is the same as {u(s.k, 1)}. / The number does not change.'
    def cv(s): return ([f'Build {s.v}: {u(s.v // 10, 1)} and {u(s.v % 10, 0)}.', f'Exchange {u(s.k, 1)} for {s.k * 10} ones.', 'Count the ones.'], [f'Draw {s.v} with lines and dots.', f'Cross out {u(s.k, 1)}. Draw {s.k * 10} dots.', 'Count the dots.'])
    def tools(s): return [dict(k='bundles', tens=s.v // 10, ones=s.v % 10), pw(s.v, [s.t * 10, '?'], s.r), dict(k='base10', n=s.v)]
    def pic0(s): return blocks(s.v, 8, 30)
    def figs(s): return blocks(s.v, 24), blocks(s.v, 24, show=[0, s.t, s.r])
    def cards(s): return [('Build the number', f'{s.v} is {{o:{u(s.v // 10, 1)}}} and {{r:{u(s.v % 10, 0)}}}.', blocks(s.v, 20)), ('Exchange', f'{{y:{u(s.k, 1)}}} is the same as {{y:{s.k * 10} ones}}.', blocks(s.v, 20, show=[0, s.t, s.r])), ('Count the ones', f'{s.k * 10} + {s.v % 10} = {{y:{s.a}}} ones. {{g:✓}}', lines((f'{s.v} = {s.t * 10} + {s.a}', '#111', 1), z=28, y=80))], f'It is <b>not</b> {s.v % 10} ones. {u(s.t, 1)} and {s.v % 10} ones is only {s.t * 10 + s.v % 10}.', f'“1 ten is 10 ones. The number is still {s.v}.”'


# ------------------------------------------------------------------ hundreds and tens
class Ht(K):
    """600 = ___ tens; back: 60 tens = ___"""
    title = 'Hundreds and tens'
    def __init__(s, h, back=False): s.h, s.back = h, back; s.v = h * 100; s.r = s.v if back else h * 10; s.a = n(s.r); s.e = s.fill('___')
    def fill(s, x): return f'{s.h * 10} tens = {x}' if s.back else f'{n(s.v)} = {x} tens'
    def show(s): return s.e
    def key(s): return s.h, s.back
    def text(s): return s.e
    def sq(s): return s.fill('?')
    def fin(s): return s.fill(s.a)
    def how(s): return ['Know 1 hundred: it is [[10]] tens', f'See the hundreds: {f"{s.h * 10} tens" if s.back else n(s.v)} is [[{s.h}]] {pn(2, s.h)}', f'Write the answer: {s.fill("[[" + s.a + "]]")}']
    def say(s): return '1 hundred is 10 tens. / I count by 10s, one time for each hundred.'
    def cv(s): return ([f'Take {u(s.h, 2)} in base 10 flats.', 'Each flat is 10 rods.', 'Count the rods by 10s.'], [f'Draw {s.h} big square{"s" * (s.h > 1)}.', 'Write 10 tens in each one.', 'Count by 10s.'])
    def tools(s): return [pv(s.v)] + ([dict(k='base10', n=s.v)] if s.back else [])
    def sqs(s, lab, y=20):
        z = 36; c = min(s.h, 5); o = ''
        for i in range(s.h):
            x = 110 - (min(s.h, 5) * 42 - 6) / 2 + (i % 5) * 42; Y = y + i // 5 * 46; o += f'<rect x="{x:.1f}" y="{Y}" width="{z}" height="{z}" rx="3" fill="{LB}" stroke="#123" stroke-width="1.6"/>' + tx(round(x + z / 2, 1), Y + 24, lab, 15, BL)
        return o
    def figs(s): return s.sqs('100', 8), s.sqs('10', 4) + tx(110, 118, f'{s.h * 10} tens = {n(s.v)}', 20, BL)
    def cards(s): return [('Know 1 hundred', '{b:1 hundred} is {o:10 tens}.', f'<rect x="62" y="22" width="96" height="96" fill="{LB}" stroke="#123" stroke-width="1.8"/>' + ''.join(f'<path d="M{62 + 9.6 * i:.1f} 22v96" stroke="#567" stroke-width="1"/>' for i in range(1, 10)) + hl(62, 22, 9.6, 96, O5)), ('See the hundreds', f'{n(s.v)} is {{b:{u(s.h, 2)}}}. Write {{o:10 tens}} for each one.', s.sqs('10', 28)), ('Write the answer', f'{s.h} hundreds is {{y:{s.h * 10} tens}}. {{g:✓}}', lines((n(s.v), BL), (f'= {s.h * 10} tens', '#111', 1), z=30, y=56, g=52))], f'{n(s.v)} is <b>not</b> {s.h} tens. {s.h} tens is only {s.h * 10}.', f'“{u(s.h, 2).capitalize()} is {s.h * 10} tens.”'

class Grp(K):
    """23 tens = 2 hundreds and ___ tens"""
    title = 'Make hundreds from tens'
    def __init__(s, t): s.t = t; s.h, s.o = divmod(t, 10); s.r = s.o; s.a = n(s.o); s.v = t * 10; s.e = s.fill('___')
    def fill(s, x): return f'{s.t} tens = {u(s.h, 2)} and {x} {"ten" if s.o == 1 else "tens"}'
    def show(s): return s.e
    def key(s): return s.t
    def ok(s): return s.o > 1 and s.h
    def text(s): return s.e
    def sq(s): return s.fill('?')
    def fin(s): return s.fill(s.a)
    def how(s): return [f'Look at the tens: we have [[{s.t}]] tens', f'Make groups of 10: [[{s.h}]] {pn(2, s.h)}', f'Count what is left: {s.t} {M} {s.h * 10} = [[{s.a}]]']
    def say(s): return '10 tens make 1 hundred. / I count the tens that are left.'
    def cv(s): return ([f'Take {s.t} rods.', 'Put 10 rods together. That is 1 hundred.', 'Count the rods that are left.'], [f'Draw {s.t} lines.', 'Circle groups of 10 lines.', 'Count the lines that are left.'])
    def tools(s): return [dict(k='base10', n=s.v), pv(s.v)] + ([dict(k='bundles', tens=s.t, ones=0)] if s.t < 20 else [])
    def rods(s, ring, y=22):
        o = ''; g = 5.6; row = 20
        for i in range(s.t): x = 14 + (i % row) * 9.4 + (i % row // 10) * 10; Y = y + i // row * 34; o += f'<rect x="{x:.1f}" y="{Y}" width="6" height="26" fill="{O5 if not ring or i >= s.h * 10 else B5}" stroke="#321" stroke-width=".9"/>'
        if ring: o = ''.join(f'<rect x="{9 + j % 2 * 104}" y="{y - 5 + j // 2 * 34}" width="100" height="35" rx="8" fill="{LB}" stroke="{BL}" stroke-width="1.8"/>' for j in range(s.h)) + o
        return o
    def figs(s): return s.rods(False), s.rods(True)
    def cards(s): return [('Look at the tens', f'We have {{o:{s.t} tens}}.', s.rods(False, 30)), ('Make groups of 10', f'10 tens is {{b:1 hundred}}. We make {{b:{u(s.h, 2)}}}.', s.rods(True, 30)), ('Count what is left', f'{s.t} {M} {s.h * 10} = {{y:{u(s.o, 1)}}} left. {{g:✓}}', lines((f'{s.t} tens', OR), (f'= {u(s.h, 2)}', BL), (f'and {u(s.o, 1)}', '#111', 1), z=26, y=36, g=42))], f'{s.t} tens is <b>not</b> {s.t}. It is {n(s.v)}.', f'“10 tens make 1 hundred. {s.t} tens is {n(s.v)}.”'


# ------------------------------------------------------------------ words
class Wd(K):
    """back: the words are given"""
    q = 'm'
    def __init__(s, v, back): s.v, s.back = v, back; s.w = words(v); s.r = v; s.a = n(v) if back else s.w; s.e = s.w if back else n(v); s.title = 'Words to numbers' if back else 'Write the words'; s.Z = [k for k, d in three_(v) if not d]
    def show(s): return s.e
    def key(s): return s.v
    def text(s): return f'Write the number: {s.w}.' if s.back else f'Write {n(s.v)} in words.'
    def sq(s): return s.text()
    def fin(s): return f'{s.w} = {s.a}' if s.back else f'{n(s.v)} = {s.w}'
    def how(s):
        h, r_ = divmod(s.v, 100)
        if s.back: return [f'Find the hundreds: [[{h}]]', f'Find the tens and ones: [[{r_ // 10}]] and [[{r_ % 10}]]', f'Write the number: [[{s.a}]]']
        return [f'Say the hundreds: [[w|{W1[h]} hundred]]', f'Say the last 2 digits: {r_:02d} is [[w|{words(r_)}]]', f'Write the words: [[w|{s.a}]]']
    def say(s): return ('I hear the hundreds first. / Then the tens and ones.' + (' / I write 0 in an empty place.' if s.Z else '')) if s.back else 'I say the hundreds first. / Then I say the last 2 digits.'
    def cv(s): return (['Read the words. Take the blocks you hear.', 'Put them in their places.', 'Write how many in each place.'], ['Draw a place value chart.', 'Write a digit for each word you hear.', 'Write 0 in an empty place.' if s.Z else 'Read the number again.']) if s.back else ([f'Build {n(s.v)} with base 10 blocks.', 'Say how many hundreds.', 'Say the tens and ones.'], [f'Write {n(s.v)} on a place value chart.', 'Say each place.', 'Write the words you say.'])
    def tools(s): return [pv(s.v), dict(k='arrowcards', n=s.v)]
    def pic0(s): return pc(s.v, 22, h=44, blank=range(3) if s.back else ())
    def figs(s): return pc(s.v, 34, blank=range(3) if s.back else ()), pc(s.v, 24, tuple(s.Z), CC, 44) + tx(110, 116, s.w, min(17, 390 / len(s.w)), BL)
    def cards(s):
        h, r_ = divmod(s.v, 100); T_, O_ = r_ // 10, r_ % 10
        if s.back: return [('Find the hundreds', f'{{b:{W1[h].capitalize()} hundred}} means {{b:{h}}} in the hundreds place.', pc(s.v, 44, (2,), CC, blank=(0, 1))), ('Find the tens and ones', f'{{o:{words(r_).capitalize()}}} is {{o:{r_}}}. ' + (f'No {pn(s.Z[0])}: {{y:0}}.' if s.Z else f'{T_} tens and {O_} ones.'), pc(s.v, 44, tuple(s.Z), CC)), ('Write the number', f'The number is {{y:{s.a}}}. {{g:✓}}', lines((s.a, '#111', 1), z=42, y=92))], f'It is <b>not</b> {h}00{r_}. The number has 3 digits.' , f'“{s.w.capitalize()} is {s.a}.”'
        return [('Say the hundreds', f'{{b:{h}}} in the hundreds place is {{b:{W1[h]} hundred}}.', pc(s.v, 44, C=CC)), ('Say the last 2 digits', f'{{o:{r_}}} is {{o:{words(r_)}}}.', lines((str(r_), OR), (words(r_), OR), z=30, y=54, g=52)), ('Write the words', 'Put the {b:hundreds} first. Then the {o:last 2 digits}. {g:✓}', lines((n(s.v), '#111', 1), (f'{W1[h]} hundred', BL), (words(r_), OR), z=26, y=38, g=42))], (f'Write a line between the words: {words(r_)}.' if '-' in s.w else f'There are no {pn(s.Z[0])}. Do not say “zero”.' if s.Z else 'Say the hundreds first.'), f'“{n(s.v)} is {s.w}.”'


# ------------------------------------------------------------------ compare and order
def two_rows(L, hi=None, y=18, h=34, cols_=(BL, OR, GR, RE)): return place.places([(v, 0) for v in L], y, (hi,) if hi is not None else (), list(cols_[:len(L)]), h)
def cmp_(a, b): return '<' if a < b else '>' if a > b else '='
def first(L): return next((k for k in (2, 1, 0) if len({v // 10 ** k % 10 for v in L}) > 1), 0)
def ccv(L): return (['Build each number with base 10 blocks.', 'Look at the hundreds first.', 'The same? Look at the tens, then the ones.'], ['Write the numbers in a place value chart, one under the other.', 'Look at the hundreds first.', 'The same? Look at the next place.'])
CS = 'I look at the biggest place first. / The same? I look at the next place.'
class Cmp(K):
    title = 'Compare 2 numbers'; q = False
    def __init__(s, a, b): s.A, s.B = a, b; s.s = cmp_(a, b); s.a = f'{a} {s.s} {b}'; s.r = a; s.e = f'{a} ___ {b}'; s.k = first([a, b])
    def key(s): return min(s.A, s.B), max(s.A, s.B)
    def ok(s): return s.A != s.B
    def show(s): return s.e
    def how(s): return [f'Line up the numbers: {s.A} and {s.B}', f'Look from the left: the [[{pn(s.k)}]] are different', f'Write the sign: {s.A} [[{s.s}]] {s.B}']
    def fig0(s, hi=None): return two_rows([s.A, s.B], hi, 24, 42)
    def cards(s):
        k = s.k; x, y = s.A // 10 ** k % 10, s.B // 10 ** k % 10; same = [pn(j) for j in range(2, k, -1)]
        return [('Line up the numbers', 'Hundreds under hundreds, tens under tens, ones under ones.', s.fig0()), ('Look from the left', (f'The {join(same)} are the same. ' if same else '') + f'The {{y:{pn(k)}}} are different: {{b:{x}}} and {{o:{y}}}.', s.fig0(k)), ('Write the sign', f'{{b:{x}}} is {"less" if x < y else "more"} than {{o:{y}}}. So {{b:{s.A}}} {{y:{s.s}}} {{o:{s.B}}}. {{g:✓}}', hl(92, 44, 36, 46) + tx(48, 80, s.A, 32, BL) + tx(110, 81, s.s.replace('<', '&lt;').replace('>', '&gt;'), 38) + tx(172, 80, s.B, 32, OR))], 'Do not start with the ones. Start with the <b>biggest place</b>.', f'“{s.A} is {"less" if s.s == "<" else "greater"} than {s.B}.”'
def cprob(s, done=0, pic=False):
    return fig(summed(P(s.e, s.how(), s.a, [dict(k='compare', a=s.A, b=s.B), pv(s.A), nl(min(s.A, s.B) // 100 * 100, (max(s.A, s.B) // 100 + 1) * 100, 10 if s.A // 100 == s.B // 100 else 100, marks=[s.A, s.B])], (CS, f'{s.A} is [{"less" if s.s == "<" else "greater"}] than {s.B}.'), ccv(0), done=done, pic=svg(130, s.fig0()) if done else svg(100, two_rows([s.A, s.B], None, 16, 36, ('#111', '#111'))) if pic else ''), f'Compare {s.A} and {s.B}.', s.a), s.fig0(), s.fig0(s.k))

class Ord(K):
    def __init__(s, L, up): s.L, s.up = L, up; s.S = sorted(L, reverse=not up); s.a = ', '.join(map(str, s.S)); s.W = 'smallest to greatest' if up else 'greatest to smallest'; s.title = f'Order from {s.W}'; s.e = ', '.join(map(str, L))
    def key(s): return tuple(sorted(s.L))
    def ok(s): return len({v // 10 for v in s.L}) == len(s.L) and s.L != s.S and s.L != s.S[::-1]
    def show(s): return s.e
    def tab(s, L=None, hi=None, y=16): L = L or s.L; return two_rows(L, hi, y, 96 // len(L) if len(L) > 3 else 34)
    def row(s, y=70): k = len(s.S); w = 200 / k; o = ''; g = '&lt;' if s.up else '&gt;'; return ''.join(hl(10 + i * w + 4, y - 24, w - 14, 34) + tx(10 + i * w + w / 2 - 3, y, v, 19 if k > 3 else 23) + (tx(10 + (i + 1) * w - 2, y, g, 17, RE) if i < k - 1 else '') for i, v in enumerate(s.S))
    def cards(s):
        w = 'smallest' if s.up else 'greatest'; k = first(s.L); T3 = 'Start with the {y:smallest}.' if s.up else 'Start with the {y:greatest}.'
        d = [f'{v // 10 ** k % 10}' for v in s.L]; return [('Line up the numbers', 'Hundreds under hundreds, tens under tens, ones under ones.', s.tab()), ('Look from the left', f'Compare the {{y:{pn(k)}}} first: {", ".join(d)}. The same? Look at the next place.', s.tab(None, k)), ('Write them in order', f'{T3} Then find the next one. {{g:✓}}', s.row(74))], f'Read the question. It asks for <b>{w}</b> first.', f'“{s.S[0]} is the {w}. {s.S[-1]} is the {"greatest" if s.up else "smallest"}.”'
def oprob(s, done=0, pic=False):
    w = 'smallest' if s.up else 'greatest'; lo, hi = min(s.L) // 100 * 100, (max(s.L) // 100 + 1) * 100
    return fig(summed(P(f'Order from {s.W}: {s.e}', ['Line up the numbers: H, T, O', f'Look from the left: [[{s.S[0]}]] is the {w}', f'Write them in order: [[{s.a}]]'], s.a, [pv(s.L[0]), nl(lo, hi, 100 if hi - lo > 100 else 10, marks=s.L)], (CS, f'In order: [{s.a}].'), ccv(0), q=True, done=done, pic=svg(130, s.tab()) if done else svg(120, two_rows(s.L, None, 14, 32 if len(s.L) < 4 else 24, ('#111',) * 4)) if pic else ''), f'Order from {s.W}: {s.e}.', s.a, f'In order: {s.a}.'), s.tab(), s.tab(y=12) + '' if len(s.L) > 3 else two_rows(s.S, first(s.L), 16, 34))

class Best(K):
    """the greatest or the smallest of 4 numbers"""
    def __init__(s, L, up): s.L, s.up = L, up; s.w = 'greatest' if up else 'smallest'; s.r = max(L) if up else min(L); s.a = str(s.r); s.e = ', '.join(map(str, L)); s.title = 'Find the greatest or smallest'
    def key(s): return tuple(sorted(s.L))
    def ok(s): return len(set(s.L)) == 4 and len({v // 100 for v in s.L}) < 4 and sorted(s.L)[-2 if s.up else 1] // 100 == s.r // 100
    def show(s): return f'Which is the {s.w}? {s.e}'
    def cards(s):
        H = s.r // 100; two = [v for v in s.L if v // 100 == H]; k = first(two); return [('Line up the numbers', 'Hundreds under hundreds, tens under tens, ones under ones.', two_rows(s.L, None, 16, 26)), ('Look at the hundreds', f'{join([str(v) for v in two])} have the {"most" if s.up else "fewest"} {{y:hundreds}}: {H}.', two_rows(s.L, 2, 16, 26)), ('Look at the next place', f'{{y:{s.r}}} has {"more" if s.up else "fewer"} {pn(k)}. It is the {s.w}. {{g:✓}}', two_rows(two, k, 26, 40))], 'The biggest ones digit does <b>not</b> make the greatest number. Look at the hundreds first.', f'“{s.r} is the {s.w}.”'
def bprob(s, done=0, pic=False):
    H = s.r // 100; two = [str(v) for v in s.L if v // 100 == H]
    return fig(summed(P(f'Which number is the {s.w}? {s.e}', ['Line up the numbers: H, T, O', f'Look at the hundreds: {join(["[[" + v + "]]" for v in two])}', f'Look at the next place: [[{s.a}]]'], s.a, [pv(s.L[0]), nl(min(s.L) // 100 * 100, (max(s.L) // 100 + 1) * 100, 100, marks=s.L)], (CS, f'The {s.w} number is [{s.a}].'), ccv(0), q=True, done=done, pic=svg(130, two_rows(s.L, None, 16, 26)) if done else svg(120, two_rows(s.L, None, 14, 24, ('#111',) * 4)) if pic else ''), f'Order from {"greatest to smallest" if s.up else "smallest to greatest"}: {s.e}.', s.a, f'The {s.w} number is {s.a}.'), two_rows(s.L, None, 16, 26), two_rows(s.L, 2, 16, 26))

CST = [('Road A is {a} km long. Road B is {b} km long.', 'Which road is longer?', ('Road A', 'Road B'), 1), ('Team A has {a} points. Team B has {b} points.', 'Which team has more points?', ('Team A', 'Team B'), 1), ('Rope A is {a} cm long. Rope B is {b} cm long.', 'Which rope is shorter?', ('Rope A', 'Rope B'), 0), ('Shop A sells {a} pens. Shop B sells {b} pens.', 'Which shop sells more pens?', ('Shop A', 'Shop B'), 1),
       ('Bike A costs QR {a}. Bike B costs QR {b}.', 'Which bike costs less?', ('Bike A', 'Bike B'), 0), ('Book A has {a} pages. Book B has {b} pages.', 'Which book has fewer pages?', ('Book A', 'Book B'), 0), ('Farm A has {a} hens. Farm B has {b} hens.', 'Which farm has more hens?', ('Farm A', 'Farm B'), 1), ('Bus A drives {a} km. Bus B drives {b} km.', 'Which bus drives farther?', ('Bus A', 'Bus B'), 1)]
class Cw(Cmp):
    q = True
    def __init__(s, a, b, t): Cmp.__init__(s, a, b); s.t = t; s.win = t[2][(a < b) if t[3] else (a > b)]; s.W = s.win if s.win[0].isupper() else 'the ' + s.win
    def words(s, c): f = lambda x: re.sub(r'(QR )?\{([ab])\}( cm| km)?', lambda m: (lambda v: '{' + 'bo'[m[2] == 'b'] + ':' + v + '}' if c else v)((m[1] or '') + str(s.A if m[2] == 'a' else s.B) + (m[3] or '')), x); return f(s.t[0]) + ' ' + ('{y:' + s.t[1] + '}' if c else s.t[1])
    def chart(s, name): c = Cmp.cards(s); return chart(name, s.words(True), [(c[0][0][0], 'Color the numbers. Write one under the other.', svg(130, s.fig0())), ('Compare', c[0][1][1].replace('. The', '. The'), svg(130, s.fig0(s.k))), ('Answer the question', f'{s.A} {s.s.replace("<", "&lt;").replace(">", "&gt;")} {s.B}. The question asks for {{y:{["less", "more"][s.t[3]]}}}. The answer is {{y:{s.W}}}. {{g:✓}}', svg(130, lines((s.a.replace('<', '&lt;').replace('>', '&gt;'), '#111'), (s.win, '#111', 1), z=26, y=50, g=50)))], 'Read the question again. Does it ask for <b>more</b> or <b>less</b>?', f'“{s.A} is {"less" if s.s == "<" else "greater"} than {s.B}. The answer is {s.W}.”')
def cword(s, done=0):
    return fig(summed(P(s.words(bool(done)), [f'Line up the numbers: {s.A} and {s.B}', f'Compare: {s.A} [[{s.s}]] {s.B}', f'Answer the question: [[w|{s.W}]]'], f'{s.win[0].upper() + s.win[1:]}. {s.a}', [dict(k='compare', a=s.A, b=s.B), pv(s.A)], (CS, f'{s.A} is [{"less" if s.s == "<" else "greater"}] than {s.B}. / The answer is [{s.W}].'), ccv(0), q=True, done=done, pic=svg(130, s.fig0()) if done else ''), f'Compare {s.A} and {s.B}.', s.a, f'The answer is {s.win[0].upper() + s.win[1:]}.'), s.fig0(), s.fig0(s.k))
import re


def chE(x):
    """the chart of place.py with a watch out that is true for whole numbers"""
    v = x[0]; k, d = bits(v)[0]; w = f'The {d} is <b>not</b> worth {d}. It is worth {d * 10 ** k}.'; return place.chE(x) if '0' in str(v) else re.sub(r'(Watch out:</b> ).*?</div>', lambda m: m[1] + w + '</div>', place.chE(x))


LIST = ['g2-hundreds', 'g2-hundreds-tens-and-ones', 'g2-represent-numbers-to-100', 'g2-represent-numbers-to-1000', 'g2-partition-numbers-to-100', 'g2-partition-numbers-to-1000', 'g2-flexible-partitioning-of-numbers-to-1000',
        'g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form', 'g2-compare-numbers-to-1000', 'g2-order-numbers-to-1000']


def lesson(slug, info):
    m = Maker(slug, info); r = m.r; R = r.randrange; mixd = lambda: r.sample([0, 1, 2], 3)
    three = lambda: R(1, 10) * 100 + R(1, 10) * 10 + R(1, 10)
    def zero(): h = R(1, 10) * 100; return h + R(1, 10) * (10 if r.random() < .5 else 1)
    d3 = lambda s: len(set(str(s.v))) == 3; tens0 = lambda s: s.v // 10 % 10 == 0 and s.v % 10; own = lambda f: (lambda i: f(i))
    def T(name, c, fs, w):          # fs = 6 ways to make a problem
        return m.T(name, c, lambda i: w(m.pick(*fs[i]), 1 - i, True), lambda i: w(m.pick(*fs[i + 2])))
    if slug == 'g2-hundreds':
        seen = set()
        def sq(up): 
            for _ in range(999):
                a = R(1, 5) * 100 if up else R(7, 11) * 100; s = Sq(a, 100 if up else -100, 0); s.wrong = lambda up=up: f'{"Add" if up else "Subtract"} <b>100</b> each time, not 10. Only the hundreds change.'
                if (a, up) not in seen and s.t[-1] > 0: seen.add((a, up)); return s
        U = [True, False, True, False, True, False]; c = chQ(sq(True)); L = [sq(x) for x in U]
        ty = [m.three([lambda: Ht(R(2, 10)), lambda: Ht(R(2, 10), True)] * 3, lambda s: s.h == 4), m.T('Count by 100s', c.replace('Count on: the next numbers', 'Count by 100s'), lambda i: nxt(L[i], 1 - i, True), lambda i: nxt(L[i + 2])), m.three([lambda: Grp(R(11, 20))] * 2 + [lambda: Grp(R(11, 40))] * 4, lambda s: 12 < s.t < 18)]
        ex = [m.one(lambda: Ht(R(2, 10))), m.one(lambda: Grp(R(12, 40)))]
    elif slug == 'g2-hundreds-tens-and-ones':
        A = [lambda: Num(three()), lambda: Num(zero())]; dgt = lambda: Dig(three() if r.random() < .7 else zero(), len(m.seen) % 3)
        ty = [m.three(A * 3, d3), m.three(dgt, lambda s: d3(s) and s.k == 1), m.rt(lambda: Num(zero() if r.random() < .5 else three()), lambda s: tens0(s))]; ex = [m.one(lambda: Num(R(1, 10) * 100 + R(1, 10)), tens0), m.one(dgt)]
    elif slug == 'g2-represent-numbers-to-100':
        g = lambda: R(21, 100); ones = lambda s: s.v % 10 and s.v // 10 != s.v % 10
        ty = [m.three([lambda: Num(g()), lambda: Num(g()), lambda: Num(g(), [0, 1]), lambda: Num(g(), [1, 0]), lambda: Num(g(), [1, 0]), lambda: Num(R(3, 10) * 10)], ones, lambda s: True), m.three([lambda: HowMany(g())] * 5 + [lambda: HowMany(R(2, 10) * 10)], ones), m.three([lambda: Exch(g())] * 4 + [lambda: Exch(R(41, 100), 2)] * 2, lambda s: 30 < s.v < 60 and s.v % 10 < 6)]
        ex = [m.one(lambda: Num(g(), [1, 0]), ones), m.one(lambda: Exch(g()))]
    elif slug == 'g2-represent-numbers-to-1000':
        mx_ = lambda: Num(three(), mixd()); nat = lambda s: s.L != [u(d, k) for k, d in bits(s.v)]
        ty = [m.T('Write the number', chA(m.pick(lambda: Num(three(), [2, 0, 1]), d3)), lambda i: prob(m.pick([lambda: Num(three()), lambda: Num(three(), [1, 0, 2])][i]), 1 - i, True), lambda i: prob(m.pick([mx_, lambda: Num(zero(), [1, 0]), mx_, lambda: Num(zero(), [1, 0])][i], nat))),
              m.three([lambda: HowMany(three()), lambda: HowMany(zero())] * 3, lambda s: d3(s)), m.rt(lambda: Num(zero() if r.random() < .5 else three()), lambda s: tens0(s))]; ex = [m.one(mx_, nat), m.one(lambda: HowMany(zero()))]
    elif slug == 'g2-partition-numbers-to-100':
        g = lambda: R(21, 99); st = lambda i: lambda: (lambda v: Part([v // 10 * 10, v % 10], i, 'Break into tens and ones') if v % 10 and v // 10 * 10 != v % 10 else None)(g())
        def way(k, i): return lambda: (lambda v: Part([v // 10 * 10 - k * 10, v % 10 + k * 10], i, 'Break apart another way') if v % 10 and v // 10 > k else None)(g())
        ty = [m.three([st(1), st(0)] * 3, lambda s: s.i == 0 or True), m.three([way(1, 1), way(1, 1), way(1, 1), way(2, 1), way(1, 0), way(3, 0)], lambda s: 40 < s.v < 90), m.three([lambda f=f: (lambda p: p and Part(p.L, None, 'Find the whole'))(f()) for f in [st(1), st(1), way(1, 1), st(0), way(2, 1), way(2, 0)]])]
        ex = [m.one(st(0)), m.one(way(1, 1))]
    elif slug == 'g2-partition-numbers-to-1000':
        full = lambda s: d3(s); ex_ = lambda v: (v, 0); used = set()
        def nv(f):
            while True:
                v = f()
                if v not in used and (v, ) not in m.seen: used.add(v); m.seen.add(v); return v
        V = [three, three, three, zero, three, zero]; c = nv(three)
        def whole(z, mix): return lambda: (lambda v: (lambda L: Part([L[i] for i in mix if i < len(L)], None, 'Find the whole'))([d * 10 ** k for k, d in bits(v)]))(zero() if z else three())
        dgt = lambda: Dig(three() if r.random() < .7 else zero(), len(m.seen) % 3)
        ty = [m.T('Write in expanded form', chE((c, 0)), lambda i: ex2(expand((nv(V[i]), 0), False, 1 - i, True)), lambda i: ex2(expand((nv(V[i + 2]), 0)))), m.three(dgt, lambda s: d3(s) and s.k == 1), m.three([whole(0, [0, 1, 2]), whole(1, [0, 1]), whole(0, [0, 1, 2]), whole(1, [0, 1]), whole(0, [1, 2, 0]), whole(1, [1, 0])], d3)]
        ex = [ex2(expand((nv(three), 0))), m.one(whole(1, [0, 1]))]
    elif 'flexible' in slug:
        def fl_(i, h=False):
            def g():
                H, t, o = R(2, 10), R(2, 10), R(1, 10)
                if h: return Part([H * 100, t * 10 - 10, 10 + o], i, 'Move 1 ten to the ones')            # 427 = 400 + 10 + 17
                k = R(1, H); return Part([H * 100 - k * 100, t * 10 + k * 100, o], i, 'Move hundreds to the tens')
            return g
        wh = lambda h: lambda: (lambda p: Part(p.L, None, 'Find the whole'))(fl_(None, h)())
        ty = [m.three([fl_(1), fl_(1), fl_(1), fl_(1), fl_(0), fl_(0)], lambda s: s.L[0] > s.L[1]), m.three([fl_(2, True)] * 4 + [fl_(1, True)] * 2, lambda s: s.L[1] > 10), m.three([wh(False), wh(True)] * 3, lambda s: s.L[0] > s.L[1])]; ex = [m.one(fl_(1)), m.one(wh(True))]
    elif 'read-and-write' in slug:
        used = m.seen
        def nv(f):
            while True:
                v = f()
                if v not in used: used.add(v); return v
        ln = lambda s: len(s.w) < 27; tz = lambda: R(1, 10) * 100 + R(1, 10); te = lambda: R(1, 10) * 100 + R(11, 20); V = [three, zero, three, three, zero, three]
        ty = [m.three([lambda: Wd(three(), True), lambda: Wd(tz(), True), lambda: Wd(three(), True), lambda: Wd(tz(), True), lambda: Wd(R(1, 10) * 100 + R(2, 10) * 10, True), lambda: Wd(te(), True)], lambda s: d3(s) and s.v % 100 > 20 and ln(s), lambda s: s.v < 1000), m.three([lambda: Wd(three(), False), lambda: Wd(tz(), False), lambda: Wd(three(), False), lambda: Wd(tz(), False), lambda: Wd(R(1, 10) * 100 + R(2, 10) * 10, False), lambda: Wd(te(), False)], lambda s: d3(s) and s.v % 100 > 20 and ln(s)),
              m.T('Write in expanded form', chE((nv(three), 0)), lambda i: ex2(expand((nv(V[i]), 0), False, 1 - i, True)), lambda i: ex2(expand((nv(V[i + 2]), 0))))]; ex = [m.one(lambda: Wd(three(), True)), ex2(expand((nv(three), 0)))]
    else:
        def near(k):          # 2 numbers that are the same up to place k
            def g(): a = R(111, 990); w = 10 ** (k + 1); b = a // w * w + R(0, w); return (a, b) if b > 99 and first([a, b]) == k and a // 10 ** k % 10 != b // 10 ** k % 10 else None
            return g
        def pr(k, C=Cmp, *t):
            def g(): x = near(k)(); return C(*x, *t) if x else None
            return g
        def many(c, C, up):
            def g():
                a = R(1, 9); L = [a * 100 + R(1, 100), a * 100 + R(1, 100), R(1, 10) * 100 + R(1, 100), (a if c > 3 and r.random() < .5 else R(1, 10)) * 100 + R(1, 100)][:c]; r.shuffle(L); return C(L, up)
            return g
        if 'compare' in slug:
            clash = lambda s: (s.A - s.B) * (s.A % 10 - s.B % 10) < 0
            ty = [T('Compare 2 numbers', chA(m.pick(pr(1), clash)), [(pr(2),), (pr(1),), (pr(2), clash), (pr(1), clash), (pr(0),), (pr(1), lambda s: sorted(str(s.A)) == sorted(str(s.B)))], cprob),
                  T('Find the greatest or smallest', chA(m.pick(many(4, Best, True), lambda s: len({v // 100 for v in s.L}) == 3 and sum(v // 100 == s.r // 100 for v in s.L) == 2)), [(many(4, Best, i % 2 == 0), lambda s: sum(v // 100 == s.r // 100 for v in s.L) == 2) for i in range(6)], bprob),
                  m.stories('Solve a word problem', CST[:7], lambda t: pr(1 if r.random() < .6 else 2, Cw, t)(), lambda s: s.k == 1, cword)]; ex = [cprob(m.pick(pr(1))), cword(m.pick(pr(1, Cw, CST[7])))]
        else:
            perm = lambda up: lambda: (lambda d: Ord(r.sample([int(''.join(p)) for p in __import__('itertools').permutations(d)], 3), up) if '0' not in d else None)([str(x) for x in r.sample(range(1, 10), 3)]); o3 = lambda up: many(3, Ord, up); o4 = lambda up: many(4, Ord, up)
            def small(up): return lambda: (lambda a: Ord(r.sample([a * 11, a * 100 + a, a * 110, a * 100 + 30 + a], 4), up))(R(4, 10))          # 99, 909, 990, 939
            ty = [T(f'Order from {"smallest to greatest" if up else "greatest to smallest"}', chA(m.pick(o3(up), lambda s: len({v // 100 for v in s.L}) == 2)), [(f,) for f in [o3(up), o3(up), o3(up), perm(up), o3(up), perm(up)]], oprob) for up in (True, False)]
            c = m.pick(o4(True), lambda s: len({v // 100 for v in s.L}) == 3); ty.append(T('Order 4 numbers', chA(c), [(f,) for f in [o4(True), o4(False), o4(True), o4(False), small(True), small(False)]], oprob)); ex = [oprob(m.pick(perm(True))), oprob(m.pick(o4(False)))]
    return m.lesson(ty, ex)
def ex2(p):
    """expanded form: the 3 tools that can show it"""
    v = int(re.search(r'\d+', p['prompt'])[0]); p['tools'] = [pv(v), dict(k='arrowcards', n=v), pw(v, [d * 10 ** k for k, d in bits(v)], v)]; return p


def lessons(): I_ = index(); return {s: lesson(s, I_[s]) for s in LIST}
