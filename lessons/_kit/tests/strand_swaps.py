#!/usr/bin/env python3
"""22 strand assessment questions that were below their grade, swapped for questions of the grade (Tim, 27 Dec, audit #32).

The strand assessments are finished pages: they are never built from scratch, or corrections made by hand are lost. This puts
the new question in the place of the old one, on the student page, the key, the key's table and items.json, for Forms A and B.
Number, id, place on the page and pass rule stay. Safe to run again. Run it again if a strand assessment is ever rebuilt.

    python3 lessons/_kit/tests/strand_swaps.py            put the questions in
    python3 lessons/_kit/tests/strand_swaps.py --check    exit 1 if a page does not have them

Then print the changed pages (fix_box_sums.reprint), form_question_pictures.py, build_assess_help.py and publish.py --write."""
import html as H, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from fix_test_keys import cells, number
TESTS = os.path.abspath(os.path.join(HERE, '..', '..', 'tests'))
A = 'font-family="Andika, sans-serif"'


# ---------------------------------------------------------------- words
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = '_ _ twenty thirty forty fifty sixty seventy eighty ninety'.split()


def words(n):
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + (f'-{ONES[n % 10]}' if n % 10 else '')
    if n < 1000: return f'{ONES[n // 100]} hundred' + (f' {words(n % 100)}' if n % 100 else '')
    return f'{words(n // 1000)} thousand' + (f' {words(n % 1000)}' if n % 1000 else '')


def whole(n):
    """every way to write a whole number that counts as right."""
    w = words(n); out = [str(n)] + ([f'{n:,}'] if n > 999 else []) + [w] + ([w.replace('-', ' ')] if '-' in w else [])
    if ' hundred ' in w: out.append(w.replace(' hundred ', ' hundred and '))
    return out


# ---------------------------------------------------------------- answer boxes: (html on the student page, html on the key)
def strip(a):
    """one square for each digit; a circle where a decimal point can go, filled red on the key."""
    a = str(a); ds = a.replace('.', ''); at = a.index('.') if '.' in a else 0
    def one(key):
        t = ''
        for i, d in enumerate(ds):
            if at and i: t += f'<span class="dpt{" on" if key and i == at else ""}"></span>'
            t += f'<span class="dc">{f"""<span class="kd">{d}</span>""" if key else ""}</span>'
        return f'<span class="box dstrip" data-an="{a}" data-nd="{len(ds)}" style="height:12.00mm;width:{12 * len(ds)}.00mm;--dsq:12.00mm">{t}</span>'
    return one(False), one(True)


def box(a, w=22):
    s = f'<span class="box" data-an="{a}" style="width:max({w}.0mm, 1.62em, calc(1.5 * max(calc(var(--bh) * 1.25 * var(--k)), 16.0mm)));height:max(calc(var(--bh) * 1.25 * var(--k)), 16.0mm)">'
    return s + '</span>', s + f'<span class="kan">{a}</span></span>'


def fr(a, b): return f'<span class="sfrac"><span class="fn">{a}</span><span class="fd">{b}</span></span>'


def line(before, b, after='', cls='u'):
    return tuple(f'<p class="ans frame" style="font-size:calc(11.85mm * var(--k))"><span class="{cls}">{before}{x}{after}</span></p>' for x in b)


def choices(cs, right):
    return tuple('<p class="choices">' + ''.join(f'<span class="ch{" kc" if k and c == right else ""}">{c}</span>' for c in cs) + '</p>' for k in (0, 1))


# ---------------------------------------------------------------- pictures
def svg(w, h, body, px, y=0):
    """px: how wide it is on the page."""
    return (f'<div class="vis"><svg data-wp="1" style="max-height:none !important;max-width:none !important;width:{px}px;height:{px * h / w:.1f}px;min-height:0 !important;'
            f'margin-left:auto !important;margin-right:auto !important;" xmlns="http://www.w3.org/2000/svg" viewBox="0 {y} {w} {h}" width="{w}" height="{h}">{body}</svg></div>')


def t(x, y, s, size=26, fill='#222', bold=True, at='middle'):
    return f'<text x="{x:g}" y="{y:g}" {A} font-size="{size}"{" font-weight=" + chr(34) + "700" + chr(34) if bold else ""} fill="{fill}" text-anchor="{at}">{s}</text>'


def ln(x1, y1, x2, y2, w=2.5, c='#222', d=''):
    return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{c}" stroke-width="{w}"{d}/>'


def rect(x, y, w, h, fill, sw=2.5):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{fill}" stroke="#222" stroke-width="{sw}"/>'


def poly(pts, fill): return f'<polygon points="{" ".join(f"{x:g},{y:g}" for x, y in pts)}" fill="{fill}" stroke="#222" stroke-width="3.5" stroke-linejoin="round"/>'


def whole_bar(a, b):
    k = 170 * a / (a + b)
    return svg(190, 118, rect(10, 54, k, 56, '#8fc3ea') + t(10 + k / 2, 89.8, a) + rect(10 + k, 54, 170 - k, 56, '#f6b26b') + t(95 + k / 2, 89.8, b)
               + '<path d="M12.0 46.0 L12.0 36.0 L178.0 36.0 L178.0 46.0" fill="none" stroke="#222" stroke-width="2.5"/>' + t(95, 32, '?'), 310.9)


def part_bar(w, a):
    k = 300 * a / w
    return svg(308, 100, rect(4, 4, 300, 46, '#fff1c9', 2.4) + t(154, 35.6, w, 24, bold=False) + rect(4, 50, k, 46, '#dcebfa', 2.4) + t(4 + k / 2, 81.6, a, 24, bold=False)
               + rect(4 + k, 50, 300 - k, 46, '#e3f3dc', 2.4) + t(154 + k / 2, 81.6, '?', 24, '#d12f2f'), 560)


def tens_line(lo):
    b = ln(36, 80, 404, 80, 3)
    for i in range(11):
        x = 54 + 33.2 * i; big = i in (0, 10)
        b += ln(x, 63 if big else 68, x, 97 if big else 92, 3 if big else 2.4)
        if big: b += t(x, 128, lo + i, 22, '#111')
    return svg(440, 88, b, 310.9, 52)


def area(a, b, c, d):
    """a/b along the bottom, c/d up the side."""
    x, y, W, Hh = 56, 6, 260, 190; w, h = W * a / b, Hh * c / d; D = ' stroke-dasharray="5 4"'
    s = f'<rect x="{x}" y="{y}" width="{W}" height="{Hh}" fill="white" stroke="#222" stroke-width="2.4"/><rect x="{x}" y="{y + Hh - h:.1f}" width="{w:.1f}" height="{h:.1f}" fill="#cfe3f7"/>'
    s += ''.join(ln(x + W * i / b, y, x + W * i / b, y + Hh, 1.2, '#777', D) for i in range(1, b)) + ''.join(ln(x, y + Hh * i / d, x + W, y + Hh * i / d, 1.2, '#777', D) for i in range(1, d))
    s += f'<rect x="{x}" y="{y + Hh - h:.1f}" width="{w:.1f}" height="{h:.1f}" fill="none" stroke="#1f4e8c" stroke-width="3.4"/>'
    f = lambda cx, cy, p, q: t(cx, cy, p, 25, '#1f4e8c') + ln(cx - 12, cy + 6, cx + 12, cy + 6, 2, '#1f4e8c') + t(cx, cy + 30, q, 25, '#1f4e8c')
    return svg(330, 256, s + f(x + w / 2, y + Hh + 23, a, b) + f(30, y + Hh - h / 2 - 6, c, d), 395)


def join(p, q):
    return svg(430, 104, p + t(154, 66, '+', 40) + q + t(318, 66, '=', 40) + t(384, 70, '?', 52), 560)


def shapes(three):
    return svg(330, 128, ''.join(poly([(x + 110 * i, y) for x, y in pts], f) + t(55 + 110 * i, 122, 'ABC'[i], 24) for i, (pts, f) in enumerate(three)), 312)


def picture_graph(rows, c):
    b = ''
    for i, (n, k) in enumerate(rows):
        y = 2 + 38 * i
        b += rect(2, y, 104, 38, '#dcebfa', 2) + t(54, y + 26, n, 19) + rect(106, y, 292, 38, '#fff', 2)
        b += ''.join(f'<circle cx="{128 + 35 * j}" cy="{y + 19}" r="12.5" fill="{c}" stroke="#222" stroke-width="2"/>' for j in range(k))
    key = f'<circle cx="60" cy="15" r="12.5" fill="{c}" stroke="#222" stroke-width="2"/>' + t(4, 22, 'Key:', 19, at='start') + t(80, 22, '= 1 child', 19, at='start')
    wide = lambda v, w: v.replace('<div class="vis">', f'<div class="vis" style="flex:0 0 {w}px;margin:0">')
    return tuple(f'<div style="display:flex;align-items:center;justify-content:space-evenly">{wide(svg(400, 156, b, 400), 400)}<div>{wide(svg(170, 30, key, 170), 170)}{x}</div></div>'
                 for x in line('', box(sum(k for _, k in rows))))


def line_plot(xs, px):
    """xs: how many eighths of an inch each one is long."""
    b = ln(8, 132, 392, 132, 2.8); X = lambda i: 24 + 44 * i
    for i in range(9):
        b += ln(X(i), 123, X(i), 141, 2.4)
        if i in (0, 8): b += t(X(i), 183, i // 8, 30)
        else: b += t(X(i), 163, i, 24) + ln(X(i) - 10, 169, X(i) + 10, 169, 2) + t(X(i), 193, 8, 24)
        b += ''.join(t(X(i), 118 - 30 * j, 'X', 30, '#2a5db0') for j in range(xs.count(i)))
    top = 118 - 30 * max(xs.count(i) for i in xs) + 2
    return svg(400, 226 - top, b + t(200, 219, 'Length (inches)', 20, '#444', False), px, top)


SQ = lambda x: [(x, 14), (x + 76, 14), (x + 76, 90), (x, 90)]
half = lambda x, y, up: f'<path d="M{x} {y} a44 44 0 0 {1 if up else 0} 88 0 Z" fill="#fcd5ae" stroke="#222" stroke-width="3.5" stroke-linejoin="round"/>'
HOUSE = [(20, 48), (55, 14), (90, 48), (90, 92), (20, 92)]
LEAN5 = [(14, 60), (46, 16), (96, 26), (88, 84), (30, 94)]
ELL6 = [(18, 14), (54, 14), (54, 54), (92, 54), (92, 92), (18, 92)]
HEX6 = [(32, 18), (78, 18), (100, 54), (78, 90), (32, 90), (10, 54)]
KITE4 = [(55, 10), (92, 44), (55, 96), (18, 44)]
TRAP4 = [(34, 20), (78, 20), (102, 88), (10, 88)]
BL, GR, YE = '#cfe0f5', '#d5efcf', '#fff0a8'


# ---------------------------------------------------------------- the questions: (strand, id, lesson, its problem) -> what changes
def q(ccss, prompt, body, answer, accept, say, picture, lesson, kind='number', choices=(), full=None, calc=None):
    return dict(ccss=ccss, prompt=prompt, body=body, answer=answer, accept=accept, say=say, picture=picture, lesson=lesson, kind=kind, choices=list(choices), full=full or answer, calc=calc)


def both(pic, ans): return pic + ans[0], pic + ans[1]


def make():
    Q = {}
    for F, a, b in (('A', 340, 275), ('B', 425, 386)):
        Q['addition-subtraction', f'ADD-G3-{F}1'] = q(['3.NBT.A.2'], 'Find the whole of the bar model.', both(whole_bar(a, b), line('', strip(a + b))), str(a + b), whole(a + b),
            f'The parts are {a} and {b}. Find the whole.', f'A bar split into parts {a} and {b}, with ? over the whole bar', None)
    for F, a, b in (('A', 45786, 23547), ('B', 56478, 27365)):
        Q['addition-subtraction', f'ADD-G4-{F}1'] = q(['4.NBT.B.4'], f'Add {a:,} and {b:,}.', None, str(a + b), whole(a + b), f'Add {a:,} and {b:,}. Use the column method. What is the total?',
            f'No picture in the lesson: {a:,} + {b:,} = □ in big type worked on the squared grid', ('g4-add-whole-numbers-with-more-than-four-digits', 'You Do 1'), calc=(f'{a:,} + {b:,} =', 6.6, 'Find the total.'))
    for F, a, b, c, w in (('A', '13.45', '2.78', '16.23', 'sixteen and twenty-three hundredths'), ('B', '24.56', '3.87', '28.43', 'twenty-eight and forty-three hundredths')):
        Q['addition-subtraction', f'ADD-G5-{F}1'] = q(['5.NBT.B.7'], f'Add {a} and {b}.', None, c, [c, c + '0', w, w.replace('-', ' ')],
            f'Add {a.replace(".", " point ")[:-1]} {a[-1]} and {b.replace(".", " point ")[:-1]} {b[-1]}. Line up the decimal points. What is the total?',
            f'No picture: {a} + {b} = □ written across in big type, worked in columns on the squared grid', ('g5-add-and-subtract-decimals', 'You Do 1'), calc=(f'{a} + {b} =', 7.81))
    for F, a, b, c, d in (('A', '43.75', '28.50', '35.50', '36.75'), ('B', '52.25', '19.50', '40.50', '31.25')):
        Q['addition-subtraction', f'ADD-G5-{F}2'] = q(['5.NBT.B.7'], f'Find the money left: get QR {a} and QR {b}, spend QR {c}.', tuple(x + '<div class="gapfill"></div>' for x in line('QR ', strip(d))), d,
            [d, f'QR {d}', f'{d} QR'], f'Huda gets QR {a} on Sunday. Huda gets QR {b} on Monday. Then Huda spends QR {c}. How much money is left?',
            'No picture: the story with an answer frame QR □', ('g5-add-and-subtract-decimals', 'You Do 4'), 'money')
    for F, n, r, lo in (('A', 364, 360, 360), ('B', 487, 490, 480)):
        Q['counting-place-value', f'CPV-G3-{F}1'] = q(['3.NBT.A.1'], f'Round {n} to the nearest 10.', both(tens_line(lo), line('', box(r, 31))), str(r), whole(r),
            f'Round {n} to the nearest 10. Is it closer to {lo} or {lo + 10}?', f'A number line from {lo} to {lo + 10} with 10 equal jumps, {lo} and {lo + 10} labeled', ('g3-round-to-the-nearest-10', 'We Do 1'))
    N = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 9: 'nine', 15: 'fifteen', 20: 'twenty'}
    P = {(2, 3): 'two thirds', (2, 5): 'two fifths', (3, 5): 'three fifths', (3, 4): 'three fourths'}
    for F, a, b, c, d, w in (('A', 2, 5, 2, 3, 'four fifteenths'), ('B', 3, 5, 3, 4, 'nine twentieths')):
        n, m = a * c, b * d; s, k = zip(strip(n), strip(m)); s = [fr(*s), fr(*k)]
        ans = tuple(f'<p class="ans big" style="font-size:11.85mm"><span class="u nu">{fr(a, b)} × {fr(c, d)} = {x}</span></p>' for x in s)
        Q['fractions-decimals-percentages', f'FDP-G5-{F}1'] = q(['5.NF.B.4'], f'Multiply {a}/{b} by {c}/{d}.', both(area(a, b, c, d), ans), f'{n}/{m}', [f'{n}/{m}', f'{n} / {m}', w],
            f'Multiply {P[a, b]} by {P[c, d]}. Use the grid. What is the product?', f'A rectangle grid, {b} columns by {d} rows, with {a}/{b} of the width and {c}/{d} of the height shaded; below: {a}/{b} × {c}/{d} = ___/___',
            ('g5-multiply-fractions-by-fractions', 'We Do 2'), 'fraction')
    tri = lambda p: poly(p, '#f8cfe0')
    for F, what, pic, cs, right in (('A', '2 triangles', join(tri([(24, 14), (24, 90), (100, 90)]), tri([(204, 14), (280, 14), (280, 90)])), ('circle', 'square', 'hexagon'), 'square'),
                                    ('B', '2 half circles', join(half(18, 74, True), half(198, 30, False)), ('circle', 'triangle', 'square'), 'circle')):
        Q['geometry', f'GEO-G1-{F}3'] = q(['1.G.A.2'], f'Choose the shape the {what} make.', both(pic, choices(cs, right)), right, [right, 'a ' + right],
            f'Put the {what} together. Do they make a {cs[0]}, a {cs[1]} or a {cs[2]}?', f'{what} + = ?', ('g1-compose-and-recompose-shapes', 'Exit 1' if F == 'A' else 'I Do 1'), 'choice', cs)
    for F, name, three, right in (('A', 'hexagon', ((HOUSE, BL), (KITE4, GR), (ELL6, YE)), 'C'), ('B', 'pentagon', ((HEX6, GR), (LEAN5, YE), (TRAP4, BL)), 'B')):
        Q['geometry', f'GEO-G2-{F}1'] = q(['2.G.A.1'], f'Choose the {name}.', both(shapes(three), tuple(x.replace('<span class="ch', '<span style="min-width:0;width:19mm" class="ch') for x in choices('ABC', right))), right, [right, right.lower()],
            f'Look at the 3 shapes. Which shape is a {name}: A, B or C?', 'Three shapes in a row: ' + ('A a 5-sided house shape, B a 4-sided kite, C a 6-sided L shape' if F == 'A' else 'A a hexagon, B an uneven 5-sided shape, C a trapezoid'),
            ('g2-recognise-and-describe-2d-shapes', 'I Do 1'), 'choice', 'ABC')
    for F, a, w in (('A', 8, 15), ('B', 6, 13)):
        m = w - a
        Q['operations-algebra', f'STRAND_operations-algebra_G1-rung-{F}-3'] = q(['1.OA.D.8'], 'Find the missing number.', both(part_bar(w, a), line(f'{a} + ', strip(m), f' = {w}')), str(m), whole(m),
            f'Say: "{a} plus what makes {w}?" Point to the picture. Do not say the answer.', True, ('g1-find-the-missing-number-within-20', 'You Do 1'), full=str(m))
    for F, rows, c in (('A', (('Apple', 6), ('Banana', 4), ('Dates', 5), ('Pear', 3)), '#f2c200'), ('B', (('Apple', 4), ('Banana', 7), ('Dates', 2), ('Pear', 6)), '#7cc47f')):
        n = sum(k for _, k in rows)
        Q['statistics-data', f'STA-G2-{F}1'] = q(['2.MD.D.10'], 'Find how many children there are in all.', picture_graph(rows, c), str(n), whole(n) + [f'{n} children'],
            'Each circle is 1 child. Look at every row. How many children are there in all?', 'A picture graph, one row per fruit, 1 circle = 1 child: ' + ', '.join(f'{a} {b}' for a, b in rows), ('g2-interpret-pictograms', 'Learn'))
    for F, xs in (('A', (2, 3, 3, 5, 5, 7)), ('B', (1, 2, 2, 4, 4, 6))):
        d = max(xs) - min(xs); s, k = (x if F == 'A' else x.replace('12.00mm', '9.00mm') for x in strip(d))       # Form B's page has less room
        w = f'{ONES[d]} eighths'
        Q['statistics-data', f'STA-G4-{F}1'] = q(['4.MD.B.4'], 'Subtract the shortest length from the longest length.', both(line_plot(xs, 300 if F == 'A' else 262), tuple(f'<p class="ans big" style="font-size:{8.8 if F == 'A' else 7.8}mm"><span class="u nu">{fr(x, 8)} inch</span></p>' for x in (s, k))),
            f'{d}/8', [f'{d}/8', f'{d} / 8', f'{d}/8 inch', w], 'Each X is 1 ribbon. Find the longest length. Find the shortest length. How much longer is the longest ribbon than the shortest ribbon?',
            'A line plot of ribbon lengths from 0 to 1 inch in eighths, X marks at ' + ', '.join(f'{x}/8' for x in xs), ('g4-line-plots-with-fractions', 'You Do 1'), 'fraction')
    return Q


# ---------------------------------------------------------------- putting them in
IDS = {'g1-find-the-missing-number-within-20': 'G1_Find_the_missing_number_within_20'}


def dots(x): return re.sub(r'(\d)\.(\d)', r'\1<b class="gdp">.</b>\2', x)      # a decimal point is printed bigger


def shown(x): return re.sub(r'(?<![\d/])(\d+)/(\d+)(?![\d/])', lambda m: fr(m[1], m[2]), H.escape(str(x), quote=False))


def cell(old, e, key):
    codes = ' · '.join(e['ccss'])
    out = re.sub(r'(<span class="ccss[^"]*"[^>]*>)[^<]*', rf'\g<1>{codes}', old, count=1)
    out = re.sub(r'(<span class="ktag"[^>]*>)[^<]*', rf'\g<1>{codes}', out, count=1)
    if e['calc']:                                                      # a sum on the squared grid
        s, size, short = (*e['calc'], None)[:3]
        out = re.sub(r'(<div class="cpr">).*?(</div>)', lambda m: m[1] + (short or dots(shown(e['prompt']))) + m[2], out, flags=re.S)
        out = re.sub(r'<p class="cq" style="font-size:[\d.]+mm">.*?(?=</p>)', f'<p class="cq" style="font-size:{size}mm">{dots(s)}{" " if key else ""}', out)
        if key: out = re.sub(r'(<span class="kcalc">)[^<]*', rf'\g<1>{int(e["answer"]):,}' if '.' not in e['answer'] else rf'\g<1>{e["answer"]}', out)
        return out
    wp = re.search(r'<svg data-wp="(\d+)"', old)
    i = out.index('<span class="prompt">'); head = out[:i]
    body = e['body'][key]
    if wp: body = body.replace('data-wp="1"', f'data-wp="{wp[1]}"', 1)
    ask = dots(re.sub(r'QR [\d,.]*\d', r'<span style="white-space:nowrap">\g<0></span>', shown(e['prompt'])))
    return f'{head}<span class="prompt">{ask}</span></div>{body}</div>'


def title(slug):
    h = open(os.path.join(TESTS, '..', slug, 'index.html'), encoding='utf-8').read(20000)
    return re.sub(r'\s*[|·].*$', '', H.unescape(re.search(r'<title>(.*?)</title>', h, re.S)[1])).strip()


def main(write=True):
    left = 0; byf = {}
    for (s, i), e in make().items(): byf.setdefault(s, {})[i] = e
    for s, E in byf.items():
        d = os.path.join(TESTS, 'strand-' + s); J = json.load(open(d + '/items.json', encoding='utf-8')); same = json.dumps(J)
        for F in 'AB':
            flat = [it for sec in J['forms'][F]['sections'] for it in sec['items']]
            pg = {k: open(f'{d}/{F}{k}.html', encoding='utf-8').read() for k in ('', '-key')}; was = dict(pg)
            for n, it in enumerate(flat, 1):
                e = E.get(it['id'])
                if not e: continue
                for k in pg:
                    a, z = next((a, z) for a, z in cells(pg[k]) if number(pg[k][a:z]) == str(n))
                    pg[k] = pg[k][:a] + cell(pg[k][a:z], e, k == '-key') + pg[k][z:]
                les = e['lesson']; L = it['source_lesson']; txt = None
                for f, v in (('ccss', e['ccss']), ('prompt', e['prompt']), ('form_prompt', e['prompt']), ('help', e['say']), ('kind', e['kind']), ('choices', e['choices']), ('answer', e['answer']),
                             ('accept', e['accept']), ('read_aloud', e['say']), ('picture', e['picture'])): it[f] = v
                if 'paper_answer' in it: it['paper_answer'] = e['answer']
                if les:
                    if isinstance(L, dict):
                        T = title(les[0]); it.update(step=les[0], step_title=T, how='new numbers')
                        it['source_lesson'] = dict(id=IDS[les[0]], title=T, url=f'/lessons/{les[0]}/', problem=les[1])
                    else: it['source_lesson'] = les[0]
                h = pg['-key']; m = re.search(rf'<tr><td class="n">{n}</td>.*?</tr>', h, re.S); td = re.findall(r'<td\b[^>]*>.*?</td>', m[0], re.S)
                td[2] = f'<td class="ans">{shown(e["full"])}</td>'; td[3] = f'<td>{" · ".join(map(shown, e["accept"]))}</td>'; td[4] = f'<td>{"<br>".join(e["ccss"])}</td>'
                if les:
                    a = f'<a href="../../{les[0]}/">{H.escape(title(les[0]), quote=False)}</a>'
                    td[5] = f'<td>{a}<br><span style="color:#555">{les[1]}, new numbers</span></td>' if isinstance(L, dict) else f'<td>{a} ({les[1]})</td>'
                td[6] = f'<td>{H.escape(e["say"])}</td>'
                pg['-key'] = h[:m.start()] + '<tr>' + ''.join(td) + '</tr>' + h[m.end():]
            for k in pg:
                if pg[k] != was[k]:
                    left += 1; print(('changed ' if write else 'NOT THERE ') + f'strand-{s}/{F}{k}.html')
                    if write: open(f'{d}/{F}{k}.html', 'w', encoding='utf-8').write(pg[k])
        if json.dumps(J) != same:
            left += 1
            if write:
                raw = open(d + '/items.json', encoding='utf-8').read(); ind = re.match(r'\{\n( *)"', raw)
                open(d + '/items.json', 'w', encoding='utf-8').write(json.dumps(J, ensure_ascii='\\u' in raw, indent=len(ind[1]) if ind else None) + ('\n' if raw.endswith('\n') else ''))
    print(f'{sum(map(len, byf.values()))} questions, {left} files {"changed" if write else "to change"}')
    return left


if __name__ == '__main__':
    bad = main('--check' not in sys.argv); sys.exit(1 if '--check' in sys.argv and bad else 0)
