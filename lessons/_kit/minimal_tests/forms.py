"""The questions of the minimal help papers for the Google Form (lessons/student/form-questions.js), from the same early.py and late.py as the papers.

    python3 lessons/_kit/minimal_tests/forms.py [--list]     # lessons/tests/minimal/forms.json and the pictures (tests/form-pictures); --list prints every box

forms.json has the shape of a domain's items.json: { forms: { 'g3-oa-a': { title, items: [{ id, n, ccss, prompt, answer, boxes }] } } }.
boxes = the boxes of the question on a Form, written here: [{ q, type, options, keys, rows, set, alt }]; null = it stays on paper (draw, measure, explain).
A picture only where the paper has one, or for a fraction (it must be stacked). WeasyPrint draws it, no browser."""
import hashlib, html, io, json, os, re, sys
from fractions import Fraction as Fr
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.dirname(H)]
import build, draw
from draw import S
OUT, FP = build.OUT, os.path.join(build.R, 'lessons/tests/form-pictures')
v_ = lambda a, b: (a, b)[S.v]
SVG, TB = r'<svg.*?</svg>', r'<table.*?</table>'
FULL = {('g1-g', 11), ('g3-md', 22)}                                         # the letters A and B beside the drawings are needed
NOPIC = {('g5-g', 9), ('g5-oa', 7), ('g2-g', 7)}
PAPER = {('g3-md', 16), ('g3-md', 17), ('g3-md', 18), ('g4-md', 8), ('g4-md', 9), ('g4-nf', 7), ('g4-nf', 8)}          # a ruler or a protractor on paper; any 2 sums
TEXT = {('k-oa', 2): lambda: f'{v_(4, 5)} + {v_(3, 2)} = ?', ('g2-g', 7): lambda: f'A rectangle has {v_(3, 2)} rows of squares and {v_(4, 5)} columns of squares. How many squares are there?',
        ('k-md', 5): lambda: f'How many {v_("circles", "triangles")} are there?', ('k-md', 6): lambda: f'How many {v_("squares", "circles")} are there?', ('k-md', 7): lambda: f'How many {v_("triangles", "squares")} are there?',
        ('k-md', 8): lambda: 'Which kind of shape has the most?', ('g1-md', 1): lambda: 'Order the bars from shortest to longest. Type the 3 letters in order, with a comma between them.',
        **{('g4-g', k): (lambda: 'How many lines of symmetry does the shape have?') for k in (11, 12, 13)}, ('g4-oa', 8): lambda: f'Type all the factors of {v_(36, 48)}. Put a comma between them.',
        ('g3-oa', 25): lambda: 'What is the rule? Type it like this: + 3 or x 3.', ('g4-md', 17): lambda: 'Read the question in the picture.', ('g5-g', 7): lambda: v_('Each box holds 3 pens. x = boxes, y = pens. Read the table.', 'Each car has 4 wheels. x = cars, y = wheels. Read the table.')}
TEXT.update({('g1-nbt', 5): lambda: 'What number is it?', ('g1-g', 11): lambda: 'The 2 shapes are the same size. Which shaded part is smaller?', ('g3-md', 22): lambda: 'Find the perimeter and the area of each rectangle. Each square is 1 square cm.',
             ('g3-md', 23): lambda: 'Each square is 1 square cm. Which rectangle has the greater area?'})
PICK = {('k-cc', 9): lambda: ('Which group has more?', ['green', 'orange'], v_('green', 'orange')), ('k-md', 3): lambda: ('Which bar is longer?', ['yellow', 'green'], v_('yellow', 'green')),
        ('k-md', 4): lambda: ('Which glass holds more?', ['left', 'right'], v_('left', 'right'))}
OPTS = {'Write the name: line, ray': ['line', 'ray', 'line segment'], 'Parallel or': ['parallel', 'perpendicular'], 'Acute, right': ['acute', 'right', 'obtuse']}
ACCEPT = {('g3-oa', 25): lambda a: [f'{o}{a[2:]}' for o in ('x', 'x ', '×', '*', '* ', 'times ', 'multiply by ', 'multiply ')], ('g5-nbt', 2): lambda a: ['0.1', 'one tenth', '10/100'],
          ('g3-oa', 1): 'flip', ('g3-oa', 2): 'flip', ('g4-oa', 3): 'flip'}


def words(h):          # the words of a piece of html; a stacked fraction is 3/4, a blank is \x01 (its answer is read from the key)
    h = re.sub(f'{SVG}|{TB}', ' ', h, flags=re.S); h = re.sub(r'<sup>(\d)</sup>', lambda m: '⁰¹²³'[int(m[1])], h)
    h = re.sub(r'<span class="fr"><i>([^<]*)</i><i>([^<]*)</i></span>', r' \1/\2', h)
    h = re.sub(r'\s*(<br>\s*)+', '\x02', h); h = re.sub(r'</span>|</i>|<div[^>]*>|</div>', ' ', h); t = html.unescape(re.sub(r'<[^>]+>', '', h)).replace('\xa0', ' ')
    t = re.sub(r'(?<=[\w)\]\x01]) *\x02 *(?=\S)', lambda m: '. ', t).replace('\x02', ' ')
    return re.sub(r'\s+([.,;:?)])', r'\1', re.sub(r'(?<=\() ', '', re.sub(r'\s+', ' ', t))).strip()


LN, FB = r'<span class="ln"[^>]*>(.*?)</span>(?!</i>)', r'<i class="b">(.*?)</i>'
def cut(h, tag, cls):          # the pieces <tag class="cls"...>...</tag>, with nested tags: [(from, to)]
    out = []
    for m in re.finditer(f'<{tag} class="{cls}"[^>]*>', h):
        d, i = 1, m.end()
        for t in re.finditer(f'<(/?){tag}\\b[^>]*>', h[m.end():]):
            d += -1 if t[1] else 1
            if not d: i = m.end() + t.end(); break
        out.append((m.start(), i))
    return out
def blanks(h):          # html -> (html with \x01 for each blank, [the piece of each blank])
    P = [(a, b, 1) for a, b in cut(h, 'span', 'ln')] + [(a, b, 2) for a, b in cut(h, 'span', 'fr') if 'class="b"' in h[a:b]] + [(m.start(), m.end(), 3) for m in re.finditer(r'<td class=""[^>]*>(<b class="k">.*?</b>)?</td>', h) if m[1] or re.search(r'></td>$', m[0])]
    P = [p for p in P if not any(q[0] < p[0] and p[1] < q[1] for q in P)]; P.sort(); out, last, got = '', 0, []
    for a, b, k in P:
        z = h[a:b]
        if k == 2 and z.count('class="b"') == 1: r = re.sub(FB, '<i>\x01</i>', z)          # one part of a fraction is missing
        else: r = '\x01' if k != 3 else re.sub(r'>.*</td>', '>\x01</td>', z)
        out += h[last:a] + r; last = b; got.append(z)
    return out + h[last:], got
def ans(z):          # the answer in a piece of the key
    if z.startswith('<span class="fr"'): return '/'.join(re.sub('<[^>]+>', '', x) for x in re.findall(FB, z))
    return re.sub(r'\s+', ' ', words(re.search(r'<b class="k">(.*)</b>', z, re.S)[1])).strip()


def equal(a):          # every usual way to write a fraction or a mixed number of the same size
    m = re.fullmatch(r'(?:(\d+) )?(\d+)/(\d+)', a); f = Fr(int(m[1] or 0) * int(m[3]) + int(m[2]), int(m[3])); out = []
    for k in range(1, 13):
        p, q = f.numerator * k, f.denominator * k; out.append(f'{p}/{q}') if q > 1 else 0
        if p > q > 1 and p % q: out.append(f'{p // q} {p % q}/{q}')
    return out
def accept(slug, k, std, a):
    A = ACCEPT.get((slug, k)); out = []
    if callable(A): out += A(a)
    if A == 'flip':
        l, r = a.split(' = '); l, r = (l, r) if '×' in l else (r, l); x, y = l.split(' × '); out += [f'{p} × {q} = {r}' for p, q in ((x, y), (y, x))] + [f'{r} = {p} × {q}' for p, q in ((x, y), (y, x))]
    if slug == 'g5-oa' and k in (4, 5):
        m = re.fullmatch(r'\((\d+) ([+−]) (\d+)\) × (\d+)', a)
        if m: ps = [f'({m[1]} {m[2]} {m[3]})'] + ([f'({m[3]} + {m[1]})'] if m[2] == '+' else []); out += [f'{p} × {m[4]}' for p in ps] + [f'{m[4]} × {p}' for p in ps]
        else: x, o, y = re.fullmatch(r'(\d+ [×÷] \d+) ([+−]) (\d+)', a).groups(); xs = [x] + ([' × '.join(x.split(' × ')[::-1])] if '×' in x else []); out += [z for w in xs for z in ([f'{w} {o} {y}', f'({w}) {o} {y}'] + ([f'{y} + {w}', f'{y} + ({w})'] if o == '+' else []))]
    out = [a] + out
    if re.search(r'\d [×÷] |[)] ×|× [(]', a): out += [z.replace('×', t).replace('÷', '/') for z in list(out) for t in ('×', 'x', '*')]; out += [z.replace(' ', '') for z in list(out)]
    if re.fullmatch(r'(\d+ )?\d+/\d+', a) and std[:6] in ('4.NF.B', '5.NF.A', '5.NF.B', '4.NF.C', '5.MD.B', '4.MD.B'): out += equal(a)
    if (slug, k) == ('g3-nf', 5): out += [equal(a)[1]]          # the point past 1: 5/3 or 1 2/3
    if re.fullmatch(r'(QR )?\d+\.\d+', a): out += ([a + '0'] if a[-2] == '.' else []) + ([a[:-1]] if a[-1] == '0' else [])
    m = re.fullmatch(r'(\d) hours? (\d+) minutes', a)
    if m: h, n = m[1], m[2]; out += [f'{h} hours {n} minutes', f'{h} hour {n} minutes', f'{h} hours and {n} minutes', f'{h} hour and {n} minutes', f'{h} hours, {n} minutes', f'{h} hours {n} min', f'{h} hour {n} min', f'{h} h {n} min', f'{h} hr {n} min', f'{h} hrs {n} min', f'{h} hrs {n} mins', f'{h}h {n}m', f'{h} h {n} m', f'{h}h{n}m', f'{h}:{n}', f'{int(h) * 60 + int(n)} minutes', f'{int(h) * 60 + int(n)} min']
    if (slug, k) == ('g1-md', 1): out += [a.replace(', ', x) for x in (' ', '', ',')]
    return list(dict.fromkeys(out))


FRQ = r'\d+/\d+|\x01/|/\x01'
def one(slug, k, b, qb, x, qx):
    """one question -> (item, the html of its picture or ''). b, x = the box and its question on the student page; qb, qx = on the key"""
    std = b['std']; head = words(b['head']); hb = re.sub(r' ?Show (your work|both steps)\.', '', head).strip(); h, _p = blanks(x['h']); K = [ans(z) for z in blanks(qx['h'])[1]]; wk, _w = blanks(b['wk']); W = [ans(z) for z in blanks(qb['wk'])[1]]
    it = dict(id=f'MIN_{slug.upper().replace("-", "_")}-{"ab"[S.v]}-{k}', n=k, ccss=[std], prompt=(head + ' ' + words(re.sub(r'<span class="ch".*', '', x['h'], flags=re.S)).replace('\x01', '___')).strip(), answer='', boxes=None, picture=False)
    if 'class="rl"' in b['wk'] + x['h'] or (slug, k) in PAPER: return it, ''
    P = (slug, k)
    ch = re.search(r'<span class="ch".*?>(<span class="">.*)</span>', h, re.S); hb = re.sub(r'\bCircle\b', 'Choose', re.sub(r'^(Listen\. )?Solve\.$|^Round\.$', '', hb)); hb = hb.replace('Write <', 'Choose <').replace(' Choose.', '') if 'Where' in hb or 'Flat' in hb or 'True or' in hb or 'Odd or' in hb or 'composite' in hb or 'How much is' in hb or 'What new' in hb or 'What do we' in hb else hb.replace('Write <', 'Choose <')
    if P in ((('g2-md', 9)), (('g2-md', 10))): hb = 'Write the time.' if k == 9 else ''
    pics = '' if P == ('g3-md', 23) or P[0] == 'k-md' and k > 4 else ''.join(re.findall(f'{SVG}|{TB}', x['h'], flags=re.S)); box, letters, full = [], 0, P in FULL
    if P in PICK: q, o, a = PICK[P](); box = [dict(q=q, type='choice', options=o, keys=[a])]
    elif S.hit and 'Choose all' in hb: names = [c for c in re.findall(r'font-weight="700">([A-F])</text>', x['h'])]; box = [dict(q=hb, type='many', options=names, keys=list(S.hit))]
    elif P == ('g2-md', 6):
        ks = re.findall(r'fill="#C81E1E"[^>]*>(\d+)<', qx['h']); box = [dict(q=f'What number goes in the {w} box?', type='text', keys=[a]) for w, a in zip(('1st', '2nd'), ks)]
    elif ch:
        o = [words(z) for z in re.findall(r'<span class="">(.*?)</span>(?=<span|$)', ch[1], re.S)]; a = [words(z) for z in re.findall(r'<span class="on">(.*?)</span>', qx['h'], re.S)]
        t = words(re.sub(r'<span class="ch".*', '', h, flags=re.S)); t = TEXT[P]() if P in TEXT else (hb + ' ' + t).strip(); box = [dict(q=t.rstrip(':') if not t.endswith(' is') else t + ' ...', type='choice', options=o, keys=a)]
    elif not K and not W: return it, ''
    else:
        full = full or bool(re.search(FRQ, words(h)) or re.search(r'\d/\d', head)); L = [z for z in K] or W; unit = ''
        if not K:
            u = [re.sub(r'^(square|cubic) ', r'\1 ', words(z)).strip() for z in re.split('\x01', re.sub(r'<div class="how">.*?</div>', '', wk))[1:]]; unit = u[0] if len(W) == 1 else ''
            t = words(h) if len(W) == 1 else words(h) + ' Area: \x01 square m. Perimeter: \x01 m.'
        else:
            t = words(h); m = re.search(r'\x01 ?([a-z][a-zA-Z ]*|°)$', t)
            if len(K) == 1 and m and re.sub(r'\x01.*', '', t).strip() in ('', words(b['head'])): unit = m[1]; t = t[:m.start()]
        if '<table' in x['h'] and '\x01' in re.search(TB, h, re.S)[0]: letters = 1; t = words(re.sub(TB, '', h, flags=re.S))
        m = re.search(r'\? \x01 ([a-z]+)$', t)
        if m and len(L) == 1: unit = m[1]; t = t[:m.start() + 1]
        if not K and re.fullmatch(r'[\d,.+−×÷ ()\[\]]+', t): t += ' = \x01'
        t = re.sub(r'(^|[.?:=] )\x01$', r'\1', t).strip() if len(L) == 1 and not re.search(r'[=:] \x01$', t) else t
        if P in TEXT: t, hh = TEXT[P](), ''
        else: hh = hb
        if hh in ('Use the table.', 'Use the graph.') and b['art'] == '': hh = ''
        if full and P not in FULL: t = 'Read the question in the picture.'; letters = len(L) > 1
        if head == 'Round.': t = 'Round ' + t
        if 'Write an equation' in t: hh = ''
        if hh and hh[-1] not in '.?=:': hh += ':' if hh == 'Tens and ones' else ''
        if hh == '10 more or 10 less': hh = ''
        t = re.sub(r'\. \x01°$', ' = \x01°', t)
        if P == ('g5-oa', 7): hh = 'Both patterns start at 0.'; t = f'x: add {v_(3, 2)}. y: add {v_(6, 8)}. ' + t.replace(') \x01', '), \x01').replace('\x01 \x01', '\x01, \x01').replace('\x01 \x01', '\x01, \x01')
        base = re.sub(r'\bCount on\. Count back\.|\bSolve\.$', '', f'{hh} {t}').strip() if P not in TEXT else t
        unit = {'°': 'degrees', 'hour': 'hours', 'cup': 'cups', 'inch': 'inches'}.get(unit, unit)
        if unit and not unit.startswith(('of ', 'more ')) and unit.split()[-1] not in re.findall(r'\w+', base): base += f' Type the number of {unit}.'
        for i, a in enumerate(L):
            m = re.fullmatch(r'(.*?) \(or (.*)\)', a); alt = [m[2]] if m else []; a = m[1] if m else a; q = base
            if letters: q = f'{base} Type the answer for box {"abcdefghi"[i]}.'
            else:
                j = [0]
                def r(_m): j[0] += 1; return '?' if len(L) == 1 else '( ? )' if j[0] == i + 1 else '___'
                q = re.sub('\x01', r, base)
            o = next((v for z, v in OPTS.items() if head.startswith(z)), None)
            if o: box.append(dict(q=re.sub(r' \?$', '', q), type='choice', options=o, keys=[a])); continue
            if a in '<>=': box.append(dict(q=q, type='choice', options=['<', '>', '='], keys=[a])); continue
            ks = list(dict.fromkeys(accept(slug, k, std, a) + alt)); un = unit if unit and not unit.startswith(('of ', 'more ')) else ''
            if un: ks += [f'{z} {un}' for z in ([a] + alt)] + ([a + '°'] if un == 'degrees' else [])
            fm = re.search(r'\x01/(\d+)|(\d+)/\x01', words(h))
            if fm and re.fullmatch(r'\d+', a): ks.append(f'{a}/{fm[1]}')
            if re.fullmatch(r'\d+/\d+', a): q += ' Type the top number, then /, then the bottom number.'
            elif re.fullmatch(r'\d+ \d+/\d+', a): q += ' Type the whole number, a space, the top number, then /, then the bottom number.'
            elif re.fullmatch(r'\d+:\d\d', a): q += ' Type it like this: 6:15.'
            elif re.fullmatch(r'\(\d+, \d+\)', a): q += ' Type it like this: (2, 5).' if i == 0 else ''
            elif re.search(r'[×÷]', a) and P != ('g3-oa', 25): q += ' Type x for × and / for ÷.' if '÷' in a or slug == 'g5-oa' else ' Type x for ×.'
            box.append(dict(q=re.sub(r'\s+', ' ', q), type='text', keys=ks))
        if P == ('g4-oa', 8): box[0]['set'] = True
        if P in (('k-oa', 5), ('k-oa', 6)):          # any 2 numbers that make the total; the second way is not the first way again
            w = v_(7, 6); R = [(str(i), str(w - i)) for i in range(w + 1)]
            for i in 0, 1: box[i]['rows'] = [[r[i]] for r in R]
            box = [dict(z, q=z['q'].replace(f'Make {w} in 2 ways.', f'Make {w}.' if k == 5 else f'Make {w} in another way.')) for z in box]
            if k == 6: it['not_like'] = 5
    it['boxes'] = box; it['answer'] = '; '.join(' and '.join(z['keys']) if z['type'] == 'many' else z['keys'][0] for z in box)
    # the picture: the drawing (and the graph or table beside the box); the whole question when it has a fraction
    fr = bool(re.search(FRQ, words(h).replace('\x01', '') if not K else words(h))) or bool(re.search(r'\d/\d', head)); art = b['art'] if P[0] != 'g5-g' or k < 4 else ''
    if P in NOPIC: return it, ''
    if P == ('g3-md', 23): art = '<div>' + b['qs'][0]['h'].split('<br><br>')[0] + '</div>'
    if fr or P in FULL or letters:
        w = re.sub(r'<span class="ch".*?</span></span>', '', h, flags=re.S); c = [0]
        def lt(_m): c[0] += 1; return f'<span class="bb">{"abcdefghi"[c[0] - 1] if letters else ""}</span>'
        w = re.sub(r'<br>\s*$', '', re.sub('\x01', lt, w)); pic = (f'<div class="t w">{b["head"].replace(" Draw an X for each seed.", "")}</div>' if re.search(r'\d/\d', head) and 'class="fr"' in b['head'] else '') + art + f'<div class="t{" w" if x["w"] else ""}">{w.replace("<br><br>", "<br>")}</div>'
    else: pic = f'<div class="t">{art}<span class="row" style="gap:6mm">{pics or ""}</span></div>' if art or pics else ''
    if pic: it['picture'] = True
    alt = ''
    if fr: alt = (head + ' ' + words(h).replace('\x01', '___')).strip()
    for z in box:
        if pic: z['alt'] = alt or z['q']
    return it, pic


CSS = build.CSS.replace('size:A4', 'size:170mm 190mm') + 'body{font-family:Andika;color:#111;padding:4mm;--fs:18pt;--w:16pt}.t{display:block;flex:none}.bb{display:inline-block;min-width:11mm;height:9mm;border:.6mm solid #0D47A1;border-radius:1.5mm;background:#E3F2FD;color:#0D47A1;font:700 15pt/7.8mm Andika;text-align:center;vertical-align:middle}.fr .bb{height:8mm;line-height:6.8mm;margin:.4mm 0}.art{padding:0}'
def picture(pic, fc):          # -> png bytes, 640 px wide, a quiet page around the drawing
    import pymupdf
    from PIL import Image, ImageChops
    from weasyprint import HTML
    d = pymupdf.open(stream=HTML(string=f'<!DOCTYPE html><meta charset="utf-8"><style>{CSS}</style><body>{pic}', base_url=H).write_pdf(font_config=fc)); assert len(d) == 1, 'a picture on 2 pages'
    p = d[0].get_pixmap(dpi=220); im = Image.frombytes('RGB', (p.width, p.height), p.samples); box = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).convert('L').point(lambda v: 255 if v > 12 else 0).getbbox()
    im = im.crop((max(0, box[0] - 20), max(0, box[1] - 20), box[2] + 20, box[3] + 20)); s = min(5.6 / (220 / 25.4), 640 / im.width, 720 / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    c = Image.new('RGB', (640, im.height), 'white'); c.paste(im, ((640 - im.width) // 2, 0)); o = io.BytesIO(); c.quantize(48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(o, 'PNG', optimize=True); return o.getvalue()


def papers():          # every paper: [(name, title, [(item, picture html)])]
    S.form = 1
    for slug in build.D:
        g, d = slug.split('-')
        for v in 0, 1:
            S.v = v; S.log = []; got = []; k = 0; S.key = 0; pages = build.D[slug](); S.key = 1; keys = build.D[slug](); S.key = 0
            for p, qp in zip(pages, keys):
                for b, qb in zip(p['boxes'], qp['boxes']):
                    for x, qx in zip(b['qs'], qb['qs']):
                        k += 1; S.hit = ()
                        if 'Circle all' in b['head']: S.hit = {('k-g', 0): 'ACF', ('k-g', 1): 'ADF', ('g1-g', 0): 'ACE', ('g1-g', 1): 'ACD', ('g3-g', 0): 'ABDF', ('g3-g', 1): 'ACEF'}[slug, v]
                        got.append(one(slug, k, b, qb, x, qx))
            yield f'{slug}-{"ab"[v]}', f'{build.GN[g]} {build.NAME[d]}, Version {"AB"[v]}, Minimal help', got
    S.form = 0


def main(a):
    from weasyprint.text.fonts import FontConfiguration
    fc = FontConfiguration(); out, m = {}, {}; os.makedirs(os.path.join(FP, 'img'), exist_ok=True); memo = {}
    for name, title, got in papers():
        out[name] = dict(title=title, items=[z[0] for z in got])
        for it, pic in got:
            if '--list' in a:
                for i, z in enumerate(it['boxes'] or [None]): print(name, f'{it["n"]}{"abcdefghi"[i] if it["boxes"] and len(it["boxes"]) > 1 else ""}', 'PIC' if pic else '', '| PAPER ' + it['prompt'] if z is None else f'| {z["q"]} | {z.get("options") or ""} {" ~ ".join(z["keys"])[:150]}')
            if pic and '--dry' not in a:
                if pic not in memo:
                    b = picture(pic, fc); memo[pic] = hashlib.sha1(b).hexdigest()[:12]
                    with open(os.path.join(FP, 'img', memo[pic] + '.png'), 'wb') as h: h.write(b)
                m[it['id']] = memo[pic]
    if '--dry' in a: return
    pf = os.path.join(FP, 'pictures.json'); old = json.load(open(pf)); gone = {h for i, h in old.items() if i.startswith('MIN_')}; new = {**{i: h for i, h in old.items() if not i.startswith('MIN_')}, **m}
    for h in gone - set(new.values()): os.path.isfile(os.path.join(FP, 'img', h + '.png')) and os.remove(os.path.join(FP, 'img', h + '.png'))
    json.dump(new, open(pf, 'w'), indent=0, sort_keys=True)
    json.dump(dict(about='The questions of the minimal help papers for the Google Form, built by lessons/_kit/minimal_tests/forms.py. boxes null = the question stays on paper.', forms=out), open(os.path.join(OUT, 'forms.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    Q = [i for f in out.values() for i in f['items']]; print(len(out), 'papers,', len(Q), 'questions,', sum(1 for i in Q if i['boxes']), 'on a Form,', len(m), 'with a picture,', len(set(m.values())), 'pictures')


if __name__ == '__main__': main(sys.argv[1:])
