"""Mastery Practice: parts and wholes (Kindergarten, Grade 1): counters in 2 parts, the part-whole model, the parts of a thing."""
from qe_kit import *
from qe_group import dots

def boxes(a=None, b=None, col=False, w=None, H=130):
    """2 parts side by side in 1 frame; dark and white counters"""
    o = ''; ca, cb = (B5, O5) if col else ('#444', '#fff'); r = min([12] + [min(88 / min(c, 5), 78 / -(-c // 5)) / 2 * .86 for c in (a, b) if c])
    for i, c in enumerate((a, b)):
        x = 6 + i * 107; o += f'<rect x="{x}" y="8" width="101" height="{H - 42 if col else H - 14}" rx="10" fill="#fff" stroke="#222" stroke-width="2.4"/>'
        if c: o += dots(c, x + 4, 12, 93, H - (50 if col else 22), (ca, cb)[i], r, 5)
        if col and c is not None: o += tx(x + 50, H - 12, c, 22, (BL, OR)[i])
    return svg(H, o)
def model(W, A, col=False, H=140, q=None, sw=(), names=False):
    """the part-whole model; None = an empty circle"""
    n = len(A); r = 24; X = [110] if n == 1 else [58, 162] if n == 2 else [40, 110, 180]; o = ''.join(f'<path d="M110 32L{x} 106" stroke="#222" stroke-width="2.6"/>' for x in X); C = [BL, OR, GR]
    for x, y, t, c, f in [(110, 32, W, '#111', YE)] + [(x, 106, a, C[i], [LB, LO, '#D6ECD0'][i]) for i, (x, a) in enumerate(zip(X, A))]:
        o += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f if col else "#fff"}" stroke="{RE if (x, y) in sw else "#222"}" stroke-width="{4 if (x, y) in sw else 2.4}"/>'
        if t is not None: o += tx(x, y + 9, t, 25, c if col else '#111')
    if names: o += tx(166, 26, 'whole', 16) + tx(110, 112, 'parts', 16)
    return svg(H, o)
def cards(L, good=(), col=False):
    o = ''
    for i, w in enumerate(L):
        x, y = 6 + (i % 2) * 107, 8 + (i // 2) * 58; g = i in good; o += f'<rect x="{x}" y="{y}" width="101" height="48" rx="8" fill="{"#EAF6EA" if col and g else "#fff"}" stroke="{GR if col and g else "#222"}" stroke-width="{3.4 if col and g else 2}"/>' + tx(x + 50, y + 31, w, 21)
        if col and not g: o += f'<path d="M{x + 14} {y + 40}L{x + 87} {y + 8}" stroke="{RE}" stroke-width="3.4"/>'
    return svg(124, o)
HOUSE = '<path d="M50 62H170V136H50Z" fill="#FFF2D6" stroke="#222" stroke-width="2.4"/><path d="M38 64L110 14L182 64Z" fill="#F2A45C" stroke="#222" stroke-width="2.4"/><path d="M96 136V96H124V136" fill="#5AA2E8" stroke="#222" stroke-width="2.4"/><path d="M64 78H86V98H64ZM134 78H156V98H134Z" fill="#CFE3FA" stroke="#222" stroke-width="2.4"/>'
FLOWER = '<path d="M110 60V138" stroke="#2E7D32" stroke-width="6"/><path d="M110 112Q142 92 150 112Q134 128 110 112Z" fill="#9BD0A0" stroke="#222" stroke-width="2"/>' + ''.join(f'<ellipse cx="110" cy="20" rx="13" ry="19" transform="rotate({a} 110 44)" fill="#F2A45C" stroke="#222" stroke-width="2"/>' for a in range(0, 360, 60)) + '<circle cx="110" cy="44" r="12" fill="#FFE45C" stroke="#222" stroke-width="2"/>'
CAR = '<path d="M62 74L82 38H146L168 74Z" fill="#CFE3FA" stroke="#222" stroke-width="2.4"/><path d="M34 74H192V108H34Z" fill="#5AA2E8" stroke="#222" stroke-width="2.4"/><path d="M98 74H132V108H98Z" fill="#8fbcf2" stroke="#222" stroke-width="2.4"/><circle cx="68" cy="110" r="17" fill="#444" stroke="#222" stroke-width="2.4"/><circle cx="160" cy="110" r="17" fill="#444" stroke="#222" stroke-width="2.4"/>'
THING = [('tree', ['leaf', 'trunk', 'branch'], 'shoe'), ('car', ['wheel', 'seat', 'door'], 'cloud'), ('hand', ['finger', 'thumb', 'nail'], 'cup'), ('bird', ['wing', 'beak', 'tail'], 'spoon'), ('bike', ['wheel', 'pedal', 'seat'], 'fish'), ('book', ['page', 'cover', 'word'], 'chair'), ('face', ['nose', 'eye', 'mouth'], 'tree')]
DRAWN = [('house', ['door', 'window', 'roof'], HOUSE), ('flower', ['petal', 'stem', 'leaf'], FLOWER), ('car', ['wheel', 'door', 'window'], CAR)]

class Pt:
    def __init__(s, slug): s.K = slug[0] == 'k'; s.r = random.Random(slug); s.who = [w for w in WHO if w != 'Omar']; s.r.shuffle(s.who)
    def w(s): return s.who.pop()
    def T(s, A):
        W = sum(A); ks = [dict(k='partwhole', whole='?', parts=A, answer=W)] + ([dict(k='tenframe', count=A[0], count2=A[1])] if len(A) == 2 and W <= 10 else [])
        return ks + [tab(['Look at', 'How many'], [[f'Part {i + 1}', f'{a}@{0 if i == 0 else 1}'] for i, a in enumerate(A)] + [['The whole', f'{W}@2']], [f'1 part is {{{A[0]}}}.', f'The other part is |{A[1]}|.' if len(A) == 2 else f'The other parts are |{A[1]}| and |{A[2]}|.', f'Put the parts together: {" + ".join(map(str, A))} = [{W}]. // The whole is all of it. // The whole is *{W}*.'], ['The whole:', str(W)], W, hl=[0, 1 if len(A) == 2 else [1, 2], len(A)])]
    def cv(s, A): return ([f'Take {ands([str(a) for a in A])} counters.', 'Put each part in its own group.', 'Put the groups together. Count all.'], [f'Draw {ands([str(a) for a in A])} dots.', 'Draw a ring around all of them.', 'Count all the dots.'])
    def sm(s, A): return [' + '.join(map(str, A)) + ' =', str(sum(A)), '']
    def sy(s, A): return (f'The parts are {ands([str(a) for a in A])}. / I put them together.', f'The whole is [{sum(A)}].')
    def see(s, a, b, done=0, draw=False):
        W = a + b; k = boxes(a, b, True); e = boxes(); A = f'The parts are {a} and {b}. The whole is {W}.'
        q = f'Draw {pl(a, "dot")} in 1 box. Draw {pl(b, "dot")} in the other box. What is the whole?' if draw else 'Write the 2 parts. Then write the whole.'
        return mk(q, [f'Count part 1: [[{a}]]', f'Count part 2: [[{b}]]', f'Count all: [[{W}]]'], A, W, s.T([a, b]), s.sy([a, b]), s.cv([a, b]), e if draw else boxes(a, b), k, (e if draw else boxes(a, b), k), done, sm=s.sm([a, b]))
    def mod(s, A, done=0, draw=False):
        W = sum(A); e = model(None, [None] * len(A)); k = model(W, A, True, names=len(A) == 2); L = ands([str(a) for a in A])
        q = f'The parts are {L}. Write the parts and the whole in the model.' if draw else 'Which number is the whole?'
        return mk(q, [f'Write the parts: [[{L}]]', f'Add the parts: {" + ".join(map(str, A))} = [[{W}]]', f'Write the whole: [[{W}]]'], f'The whole is {W}. The parts are {L}.', W, s.T(A), s.sy(A), s.cv(A), e if draw else model(W, A), k, (e if draw else model(W, A), k), done, sm=s.sm(A))
    def right(s, A, ok, done=0):
        who = s.w(); W = sum(A); w = W if ok else max(A); p = s.mod(A, done); p['prompt'] = f'{who} says, “The whole is {w}.” Is {who} right?'; p['how'] = [f'Find the parts: [[{ands([str(a) for a in A])}]]', f'Add the parts: {" + ".join(map(str, A))} = [[{W}]]', f'Is {who} right? [[{yn(ok)}]]']; p['ans'] = f'{yn(ok)}. The whole is {W}.' + ('' if ok else f' {w} is a part.'); p['say'] = (p['say'][0], f'The whole is [{W}]. / {who} is [{"right" if ok else "not right"}].'); return p
    def fix(s, A):
        W = sum(A); p = s.mod(A, draw=True); sub = lambda v, x: f'<g transform="translate({x} 0) scale(.62)">' + re.sub(r'^<svg[^>]*>|</svg>$', '', v) + '</g>'; pr = lambda v, t: svg(112, sub(model(A[0], [A[1], W]), -14) + sub(v, 97) + tx(54, 106, 'not right', 14) + tx(166, 106, t, 14))
        p['prompt'] = f'The parts are {A[0]} and {A[1]}. The first model is not right. Write the numbers the right way.'; p['art'] = pr(model(None, [None, None]), 'right'); p['fig'] = [p['art'], pr(model(W, A, True), 'right')]; p.pop('big', None); return p
    # ---- the parts of a thing
    def Tt(s, W, P_, no=None):
        A = ands(P_); L = P_ + ([no] if no else [])
        return [tab(['Word', f'Is it in the {W}?', 'So'], [[x, 'yes@1', 'a part@1'] for x in P_] + ([[no, 'no@2', 'not a part@2']] if no else [[W, 'all of it@2', 'the whole@2']]), [f'The {{{W}}} is the whole. Ask 1 question for each word.', f'Is it in the {W}? Yes: |{", ".join(P_)}|.', f'A {no} is ~not~ in the {W}.' if no else f'The ~{W}~ is all of it.', (f'The parts are [{A}].' if no else f'The whole is [the {W}].') + f' // A part is 1 piece of the whole. // The *{W}* is the whole.'], ['The parts:' if no else 'The whole:', A if no else W], A if no else W, hl=[-1, list(range(len(P_))), len(P_), -1]),
                dict(k='sorter', items=L, groups=['a part', 'not a part'] if no else ['a part', 'the whole'], work=dict(do='boxes', items=[[f'word {x}', 0, f'A {x} is in the {W}'] if x != 'eye' else ['word eye', 0, 'An eye is in the face'] for x in P_] + [[f'word {no or W}', 1, f'A {no} is not in the {W}' if no else f'The {W} is all of it']], boxes=['a part', 'not a part' if no else 'the whole'], ask=f'The [{W}] is the whole. Is each thing in it?', fin=f'The parts are [{A}].' if no else f'The whole is [the {W}].', why='A part is 1 piece of the whole.', echo=f'The <b>{W}</b> is the whole.', eq=['The parts:' if no else 'The whole:', A if no else W], hot=0 if no else 1, ans=A if no else W))]
    def thing(s, i, done=0):
        W, P_, no = THING[i]; L = P_ + [no]; s.r.shuffle(L); G_ = [x for x in L if x != no]; g = [i for i, x in enumerate(L) if x != no]; A = ands(G_)
        return mk(f'The {W} is the whole. Which words are parts of the {W}?', [f'Look at the whole: [[{W}]]', f'Cross out: [[{no}]]', f'Write the parts: [[w|{A}]]'], A, A, s.Tt(W, G_, no), (f'The {W} is the whole. / Is it in the {W}?', f'The parts are [{A}].'), ([f'Say or show the {W}.', 'Point to each part you see.', f'Is the {no} in it?'], [f'Draw the {W}.', 'Write the names of the parts.', 'Cross out the word that is not a part.']), cards(L), cards(L, g, True), (cards(L), cards(L, g, True)), done)
    def drawn(s, i):
        W, P_, d = DRAWN[i]; A = ands([f'a {x}' for x in P_]); k = svg(142, d)
        return mk(f'Draw a {W}. Draw these parts: {A}. What is the whole?', [f'Draw the parts: [[{P_[0]}]], [[{P_[1]}]], [[{P_[2]}]]', f'The whole is the [[{W}]]'], f'The whole is the {W}. The parts are {A}.', W, s.Tt(W, P_), (f'A {P_[0]}, a {P_[1]} and a {P_[2]} are parts.', f'The [{W}] is the whole.'), ([f'Look at a picture of a {W}.', 'Point to each part.', 'Move your finger around all of it: the whole.'], [f'Draw a {W}.', f'Color each part.', 'Draw a ring around the whole.']), '', k, (svg(142, f'<rect x="20" y="10" width="180" height="122" rx="10" fill="#fff" stroke="#777" stroke-width="2" stroke-dasharray="7 6"/>' + tx(110, 78, f'a {W}?', 24)), k), sm=None)
    # ---- the charts
    def chSee(s, a, b): W = a + b; return chart('Find the parts and the whole', 'What are the parts? What is the whole?', [('Count part 1', f'{{b:{a} blue}} counters. {{b:{a}}} is a part.', boxes(a, None, True)), ('Count part 2', f'{{o:{b} orange}} counters. {{o:{b}}} is a part.', boxes(a, b, True)), ('Count all', f'All of it is {{y:the whole}}: {{y:{W}}}. {{g:✓}}', svg(130, f'<rect x="4" y="8" width="212" height="84" rx="14" fill="#FFF7D1" stroke="{GR}" stroke-width="3.4"/>' + dots(W, 10, 14, 200, 72, [B5] * a + [O5] * b, None, 5) + tx(110, 122, W, 26)))], f'Do not count only 1 part. The whole is <b>all</b> of it.', f'“{a} is a part. {b} is a part. The whole is {W}.”')
    def chMod(s, a, b): W = a + b; return chart('The part-whole model', f'The parts are {{b:{a}}} and {{o:{b}}}. {{y:What is the whole?}}', [('Write the parts', f'The parts go in the 2 bottom circles: {{b:{a}}} and {{o:{b}}}.', re.sub('#FFE45C', '#fff', model(None, [a, b], True))), ('Add the parts', f'{{b:{a}}} + {{o:{b}}} = {{y:{W}}}.', svg(140, eqn(a, b, W))), ('Write the whole', f'The whole goes on top: {{y:{W}}}. {{g:✓}}', model(W, [a, b], True))], f'The whole is the <b>biggest</b> number here. {max(a, b)} is only a part.', f'“{a} and {b} are the parts. {W} is the whole.”')
    def chRt(s, a, b): W = a + b; m = max(a, b); return chart('Is it right?', f'Omar says, “The whole is {m}.”', [('Find the parts', f'The parts are {{b:{a}}} and {{o:{b}}}.', re.sub('#FFE45C', '#fff', model(W, [a, b], True))), ('Add the parts', f'{a} + {b} = {{y:{W}}}. The whole is {{y:{W}}}.', model(W, [a, b], True)), ('Is Omar right?', f'{{r:No.}} {m} is only a {{r:part}}.', svg(140, tx(110, 52, 'No.', 32, RE) + hl(38, 72, 144, 42) + tx(110, 102, f'whole: {W}', 24)))], 'A part is not the whole. The whole is <b>all</b> the parts.', f'“No. {m} is a part. The whole is {W}.”')
    def chThing(s): return chart('The parts of a thing', 'The house is the whole. Which are its parts?', [('Look at the whole', 'The {y:house} is the whole. It is all of it.', svg(140, HOUSE)), ('Cross out', 'Ask: Is it in the house? {r:Fish: no}. Cross it out.', cards(['door', 'roof', 'fish', 'window'], (0, 1, 3), True)), ('Write the parts', 'The parts are {b:door, roof and window}. {g:✓}', svg(124, ''.join(tx(110, 32 + i * 36, w, 23, BL) for i, w in enumerate(('door', 'roof', 'window')))))], 'A fish is not in the house, so it is <b>not</b> a part of the house.', '“The house is the whole. The door is a part.”')
def eqn(a, b, W): return hl(158, 48, 46, 42) + tx(30, 78, a, 29, BL) + tx(62, 78, '+', 26) + tx(96, 78, b, 29, OR) + tx(134, 78, '=', 26) + tx(181, 78, W, 29)

def lessons():
    I = index(); L = {}
    g = 'k-introduce-parts-and-wholes'; s = Pt(g)
    L[g] = lesson(g, [('Parts and the whole', s.chSee(3, 2), [s.see(4, 1, 1), s.see(2, 4)], [s.see(3, 4), s.see(6, 2), s.see(2, 3, draw=True), s.see(5, 4, draw=True)]), ('The part-whole model', s.chMod(4, 2), [s.mod([3, 1], 1), s.mod([2, 5])], [s.mod([4, 4]), s.mod([7, 2]), s.mod([5, 1], draw=True), s.mod([3, 5], draw=True)]),
        ('Is it right?', s.chRt(5, 2), [s.right([3, 3], True, 1), s.right([6, 1], False)], [s.right([2, 7], False), s.right([1, 8], True), s.fix([4, 2]), s.fix([5, 3])])], [s.see(6, 3), s.mod([4, 3], draw=True)], I[g])
    g = 'g1-introduction-to-parts-and-whole'; s = Pt(g); o = list(range(7)); s.r.shuffle(o)
    L[g] = lesson(g, [('The parts of a thing', s.chThing(), [s.thing(o[0], 1), s.thing(o[1])], [s.thing(o[2]), s.thing(o[3]), s.drawn(1), s.drawn(2 if 1 not in o[:5] else 0)]), ('The part-whole model', s.chMod(6, 3), [s.mod([5, 3], 1), s.mod([8, 4])], [s.mod([9, 6]), s.mod([4, 5, 2]), s.mod([7, 5], draw=True), s.mod([10, 8], draw=True)]),
        ('Is it right?', s.chRt(9, 4), [s.right([7, 3], False, 1), s.right([6, 6], True)], [s.right([12, 5], False), s.right([8, 9], True), s.fix([9, 2]), s.fix([13, 6])])], [s.mod([11, 4]), s.mod([6, 8], draw=True)], I[g])
    return L

# ---- the skill pages (skill.py): new problems for each type
def skill_more():
    s, t = Pt('k skill page'), Pt('g1 skill page')
    return {'k-introduce-parts-and-wholes': [[s.see(1, 3), s.see(5, 2), s.see(3, 3), s.see(7, 1), s.see(4, 5), s.see(4, 2, draw=True), s.see(1, 5, draw=True)], [s.mod([2, 2]), s.mod([6, 3]), s.mod([1, 4]), s.mod([5, 5]), s.mod([3, 4]), s.mod([2, 6], draw=True), s.mod([8, 1], draw=True)], [s.right([4, 5], True), s.right([3, 2], False), s.fix([6, 2]), s.right([5, 1], True), s.right([4, 4], False)]],
            'g1-introduction-to-parts-and-whole': [[], [t.mod([6, 5]), t.mod([10, 3]), t.mod([9, 9]), t.mod([12, 4]), t.mod([3, 6, 4]), t.mod([8, 7]), t.mod([5, 9], draw=True), t.mod([13, 5], draw=True)], []]}
