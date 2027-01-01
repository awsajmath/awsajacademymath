"""One more question for each part of a standard that a domain test skipped (Tim, 25 Dec: "Yes, add all 30").
They go at the END of the finished test, on Versions A and B, so the old question numbers stay. The finished pages are not built again.

    python3 lessons/_kit/tests/added_questions.py [domain-g3-md ...]     # adds what is missing; safe to run again
Run it again after render_domain_exam.py. Then: fix_test_keys.py --pdf on the same folders, help entries (assess_help/own-*.json), key_actions.py --check, publish.py --write.

A test that gets one question shares its last page again, so the new question has company; the others get new pages.
"""
import copy, fcntl, html as H, json, math, os, re, sys, tempfile
K = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); sys.path.insert(0, K)
import render_domain_exam as DE, render_test as RT, render_unit_test as RU, assessment_space as AS, fix_test_keys as TK
from tests import tracks as T, lesson_items as LI
RW, R2 = RT.RW, RU.R2

INK = '#222'; B = '<span class="box"></span>'
TWO_SITTINGS = {'domain-g3-md': 12}          # the first sitting ends with this question
fr = lambda t: re.sub(r'(\d+)/(\d+)', r'<span class="sfrac"><span class="fn">\1</span><span class="fd">\2</span></span>', t)
P = lambda *a: ''.join(f'<p class="frame">{fr(x).replace("_", B)}</p>' for x in a)
CH = lambda *a: '<p class="choices">' + ''.join(f'<span class="ch">{x}</span>' for x in a) + '</p>'
svg = lambda w, h, b: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{b}</svg>'
R = lambda x, y, w, h, f='#fff', s=2.5: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{INK}" stroke-width="{s}"/>'
Li = lambda a, b, c, d, s=3, col=INK, more='': f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{col}" stroke-width="{s}"{more}/>'


def tx(x, y, t, s=26, a='middle', f=INK):
    return f'<text x="{x}" y="{y}" font-family="Andika, sans-serif" font-size="{s}" font-weight="700" text-anchor="{a}" fill="{f}">{t}</text>'


def mixed(x, y, t, s=24):
    """2 1/2 in a picture, the fraction stacked; x is the middle."""
    w, _, f = str(t).partition(' ')
    if not f: return tx(x, y, w, s)
    a, b = f.split('/'); k = s * .72
    return (tx(x - k * .45, y, w, s) + tx(x + k * .55, y - s * .42, a, k) + Li(x + k * .15, y - s * .33, x + k * .95, y - s * .33, 2) + tx(x + k * .55, y + s * .32, b, k))


def line(n, labels, w=560):
    b = Li(20, 40, 20 + w, 40)
    for i in range(n + 1):
        x = 20 + w * i / n; b += Li(x, 28, x, 52)
        if i in labels: b += tx(x, 82, labels[i])
    return svg(w + 50, 92, b)


def circles(rows):
    b = ''
    for i, ((n, k), c) in enumerate(zip(rows, ('#4a90d9', '#e39a3b', '#5aa469'))):
        b += tx(4, 36 + i * 48, n, 24, 'start') + ''.join(f'<circle cx="{120 + j * 42}" cy="{28 + i * 48}" r="16" fill="{c}" stroke="{INK}" stroke-width="2"/>' for j in range(k))
    return svg(400, 146, b)


def pies(*ns):
    def one(cx, n, l):
        b = f'<circle cx="{cx}" cy="70" r="60" fill="#fff" stroke="{INK}" stroke-width="3"/>'
        for i in range(n):
            a = 2 * math.pi * i / n - math.pi / 2; b += Li(cx, 70, round(cx + 60 * math.cos(a), 1), round(70 + 60 * math.sin(a), 1))
        return b + f'<path d="M{cx} 70V10A60 60 0 0 1 {cx + 60 if n == 4 else cx} {70 if n == 4 else 130}Z" fill="#8ec9ef" stroke="{INK}" stroke-width="3"/>' + tx(cx, 162, l)
    return svg(340, 172, one(80, ns[0], 'A') + one(250, ns[1], 'B'))


def graph(rows):
    """a bar graph with the first bar drawn; the students draw the others from the list."""
    b = ''.join(Li(60, 20 + i * 28, 360, 20 + i * 28, 1.4, '#8a97a8') + tx(48, 27 + i * 28, 6 - i, 20, 'end') for i in range(7))
    b += R(80, 188 - 28 * rows[0][1], 50, 28 * rows[0][1], '#4a90d9') + Li(60, 20, 60, 188) + Li(60, 188, 360, 188)
    for i, (n, k) in enumerate(rows): b += tx(105 + i * 90, 214, n, 20) + tx(395, 70 + i * 36, f'{n}: {k}', 22, 'start')
    return svg(530, 222, b)


def lineplot(what, data, marks):
    """the list of lengths on top, room for the Xs, then the line."""
    b = tx(8, 34, what, 24, 'start')
    for i, d in enumerate(data): b += mixed(250 + i * 62, 34, d, 26) + (tx(250 + i * 62 + (24 if ' ' in d else 14), 36, ',', 24) if i < len(data) - 1 else '')
    return svg(620, 236, b + Li(70, 180, 550, 180) + ''.join(Li(110 + i * 200, 170, 110 + i * 200, 190) + mixed(110 + i * 200, 220, l, 28) for i, l in enumerate(marks)))


def split(a, b, c):
    return svg(64 + (b + c) * 50, 144, R(50, 10, b * 50, 92, '#a8d5a2') + R(50 + b * 50, 10, c * 50, 92, '#9ec9e8') + tx(30, 64, a) + tx(50 + b * 25, 134, b) + tx(50 + b * 50 + c * 25, 134, c)
               + tx(50 + b * 25, 64, f'{a} × {b}', 24) + tx(50 + b * 50 + c * 25, 64, f'{a} × {c}', 24))


def ell(w1, h1, w2, h2, u=34):
    """rectangle A (w1 by h1) on top of rectangle B (w2 by h2), the cut dashed."""
    x, y = 70, 34; X = lambda n: x + n * u; Y = lambda n: y + n * u
    return svg(X(w2) + 20, Y(h1 + h2) + 34, f'<path d="M{x} {y}H{X(w1)}V{Y(h1)}H{X(w2)}V{Y(h1 + h2)}H{x}Z" fill="#cfe3f7" stroke="{INK}" stroke-width="3"/>'
               + Li(x, Y(h1), X(w1), Y(h1), 3, '#c62828', ' stroke-dasharray="8 6"') + tx(X(w1 / 2), Y(h1 / 2) + 9, 'A') + tx(X(w2 / 2), Y(h1 + h2 / 2) + 9, 'B')
               + tx(X(w1 / 2), y - 10, f'{w1} m', 22) + tx(x - 10, Y(h1 / 2) + 8, f'{h1} m', 22, 'end') + tx(x - 10, Y(h1 + h2 / 2) + 8, f'{h2} m', 22, 'end') + tx(X(w2 / 2), Y(h1 + h2) + 26, f'{w2} m', 22))


def pair(a, b, u=34):
    o, x = '', 8
    for (w, h), l, c in ((a, 'A', '#cfe3f7'), (b, 'B', '#f7e3c4')):
        y = 10 + (4 - h) * u
        o += R(x, y, w * u, h * u, c) + tx(x + w * u / 2, y + h * u / 2 + 9, l) + tx(x + w * u / 2, 10 + 4 * u + 28, f'{w} cm', 22) + tx(x + w * u + 10, y + h * u / 2 + 8, f'{h} cm', 22, 'start')
        x += w * u + 120
    return svg(x - 40, 10 + 4 * u + 36, o)


def plane(u=36):
    b = ''
    for i in range(7):
        b += Li(40 + i * u, 20, 40 + i * u, 236, 1.4, '#8a97a8') + Li(40, 20 + i * u, 256, 20 + i * u, 1.4, '#8a97a8') + tx(40 + i * u, 260, i, 18) + (tx(28, 242 - i * u, i, 18, 'end') if i else '')
    return svg(290, 268, b + Li(40, 236, 262, 236) + Li(40, 14, 40, 236) + tx(274, 242, 'x', 20) + tx(40, 10, 'y', 18))


def column(top, low, sign):
    n, u = len(str(top)), 40; b = ''
    heads = ('TTh', 'Th', 'H', 'T', 'O')[-n:]
    for i in range(n):
        x = 50 + i * u; b += R(x, 6, u, 28, '#e3edf8', 1.5) + tx(x + u / 2, 27, heads[i], 17)
        for r, s in enumerate((str(top), str(low).rjust(n), '')): b += R(x, 34 + r * 44, u, 44, '#fff', 1.5) + (tx(x + u / 2, 65 + r * 44, s[i]) if s and s[i] != ' ' else '')
    return svg(70 + n * u, 172, b + tx(28, 109, sign, 28) + Li(44, 122, 50 + n * u, 122, 3.5))


# ok: other right answers for the online form; plain: no grid paper, the numbers are not a calculation; half: half the page wide
Q = lambda prompt, a, work='', pic=None, ok=(), plain=0, half=0: {k: v for k, v in dict(prompt=fr(prompt), svg=pic, work=work, a=a, wide=not half, ok=ok, plain=plain).items() if v}
# (test, standard, lesson the part is taught in, Version A, Version B)
S = [
 ('domain-k-cc', 'K.CC.A.1', 'K_Count_in_10s', Q('Count by tens. Write the missing numbers.', '40; 50', P('10, 20, 30, _ , _')), Q('Count by tens. Write the missing numbers.', '50; 60', P('30, 40, _ , _ , 70'))),
 ('domain-g1-oa', '1.OA.A.1', 'G1_Word_problems_within_20_bar_models', Q('There are 12 birds. 5 birds fly away. How many birds are left?', '7', P('12 − 5 = _')), Q('Huda has 14 dates. Huda eats 6 dates. How many dates are left?', '8', P('14 − 6 = _'))),
 ('domain-g1-nbt', '1.NBT.C.4', 'G1_Add_across_a_10', Q('Add.', '43', P('36 + 7 = _')), Q('Add.', '53', P('48 + 5 = _'))),
 ('domain-g1-md', '1.MD.C.4', 'G1_Interpret_pictograms_1_1', Q('1 circle is 1 animal. How many more cats than birds?', '4', P('_ more'), circles((('Cats', 6), ('Dogs', 4), ('Birds', 2)))),
  Q('1 circle is 1 fruit. How many more dates than figs?', '5', P('_ more'), circles((('Apples', 3), ('Dates', 6), ('Figs', 1))))),
 ('domain-g1-g', '1.G.A.3', 'G1_Recognise_a_quarter', Q('The circles are the same size. Which shaded part is smaller?', 'B', CH('A', 'B'), pies(2, 4)), Q('The circles are the same size. Which shaded part is bigger?', 'B', CH('A', 'B'), pies(4, 2))),
 ('domain-g2-nbt', '2.NBT.A.2', 'G1_Count_in_2s_5s_and_10s', Q('Count by 10s. Then count by 100s.', '360; 600', P('340, 350, _ , 370', '400, 500, _ , 700')), Q('Count by 10s. Then count by 100s.', '640; 400', P('620, 630, _ , 650', '200, 300, _ , 500'))),
 ('domain-g2-nbt', '2.NBT.A.3', 'G2_Read_write_numbers_to_1000', Q('Write the number: four hundred twenty-six.', '426', P('_')), Q('Write the number: three hundred fifty-eight.', '358', P('_'))),
 ('domain-g2-nbt', '2.NBT.B.7', 'G2_Subtract_two_numbers_no_exchange', Q('Subtract.', '324', P('584 − 260 = _')), Q('Subtract.', '335', P('675 − 340 = _'))),
 ('domain-g2-md', '2.MD.B.6', 'G2_Add_and_subtract_on_a_number_line', Q('Use the number line. Find 30 + 45.', '75', P('30 + 45 = _'), line(10, {0: 0, 3: 30, 5: 50, 10: 100})), Q('Use the number line. Find 20 + 45.', '65', P('20 + 45 = _'), line(10, {0: 0, 2: 20, 5: 50, 10: 100}))),
 ('domain-g2-md', '2.MD.D.10', 'G2_Draw_bar_charts', Q('Draw the bars for Banana and Grape.', 'Banana to 3. Grape to 5.', '', graph((('Apple', 4), ('Banana', 3), ('Grape', 5)))), Q('Draw the bars for Dog and Bird.', 'Dog to 2. Bird to 6.', '', graph((('Cat', 5), ('Dog', 2), ('Bird', 6))))),
 ('domain-g3-oa', '3.OA.A.3', 'G3_One_step_multiplication_and_division_word_problems', Q('6 children share 24 dates equally. How many dates does each child get?', '4', P('24 ÷ 6 = _')), Q('Omar puts 32 pencils equally into 4 boxes. How many pencils are in each box?', '8', P('32 ÷ 4 = _'))),
 ('domain-g3-nf', '3.NF.A.2', 'G3_Equivalent_fractions_on_a_number_line', Q('Draw a dot at 3/4.', 'a dot on the third mark after 0', '', line(4, {0: 0, 4: 1})), Q('Draw a dot at 2/3.', 'a dot on the second mark after 0', '', line(3, {0: 0, 3: 1}))),
 ('domain-g3-md', '3.MD.A.1', 'G2_Hours_and_minutes_use_start_and_end_times', Q('A game starts at 3:15 and ends at 3:50. How many minutes is the game?', '35', P('_ minutes'), plain=1, half=1), Q('A show starts at 4:20 and ends at 4:45. How many minutes is the show?', '25', P('_ minutes'), plain=1, half=1)),
 ('domain-g3-md', '3.MD.C.7', 'G3_Area_as_multiplication', Q('A garden is 6 m long and 4 m wide. Find its area.', '6; 4; 24', P('_ × _ = _ square m'), plain=1, half=1), Q('A room is 7 m long and 5 m wide. Find its area.', '7; 5; 35', P('_ × _ = _ square m'), plain=1, half=1)),
 ('domain-g3-md', '3.MD.B.4', 'G3_Build_a_line_plot_from_inch_measurements', Q('Draw an X for each ribbon.', '2 inches: 1 X. 2 1/2 inches: 2 Xs. 3 inches: 3 Xs.', '', lineplot('Ribbons (inches):', ('2', '2 1/2', '2 1/2', '3', '3', '3'), ('2', '2 1/2', '3'))),
  Q('Draw an X for each pencil.', '4 inches: 3 Xs. 4 1/2 inches: 1 X. 5 inches: 2 Xs.', '', lineplot('Pencils (inches):', ('4', '4', '4', '4 1/2', '5', '5'), ('4', '4 1/2', '5')))),
 ('domain-g3-md', '3.MD.C.7', 'G3_Distributive_and_additive_area', Q('Add the two areas.', '14; 49', P('35 + _ = _ square units'), split(7, 5, 2)), Q('Add the two areas.', '18; 48', P('30 + _ = _ square units'), split(6, 5, 3))),
 ('domain-g3-md', '3.MD.C.7', 'G3_Distributive_and_additive_area', Q('Find the area of A and B. Then add.', '8; 24; 32', P('A = _ &nbsp; B = _ &nbsp; Total = _ square m'), ell(4, 2, 8, 3)), Q('Find the area of A and B. Then add.', '6; 28; 34', P('A = _ &nbsp; B = _ &nbsp; Total = _ square m'), ell(3, 2, 7, 4))),
 ('domain-g3-md', '3.MD.D.8', 'G3_Perimeter_of_a_rectangle', Q('Both shapes have a perimeter of 14 cm. Which has the greater area?', 'B', CH('A', 'B', 'They are the same.'), pair((5, 2), (4, 3))), Q('Both shapes have a perimeter of 16 cm. Which has the greater area?', 'A', CH('A', 'B', 'They are the same.'), pair((5, 3), (6, 2)))),
 ('domain-g4-nbt', '4.NBT.A.2', 'G4_Read_and_write_numbers_to_1000000', Q('Write the number: forty-two thousand, three hundred six.', '42,306', P('_')), Q('Write the number: sixty-one thousand, four hundred five.', '61,405', P('_'))),
 ('domain-g4-nbt', '4.NBT.B.4', 'G4_Subtract_whole_numbers_more_than_four_digits', Q('Subtract. Use the columns.', '33,225', P('45,382 − 12,157 = _'), column(45382, 12157, '−')), Q('Subtract. Use the columns.', '45,325', P('68,451 − 23,126 = _'), column(68451, 23126, '−'))),
 ('domain-g4-nbt', '4.NBT.B.5', 'G4_Multiply_2digit_by_2digit', Q('Find 23 × 14.', '230; 92; 322', P('23 × 10 = _ &nbsp; 23 × 4 = _', '23 × 14 = _')), Q('Find 32 × 13.', '320; 96; 416', P('32 × 10 = _ &nbsp; 32 × 3 = _', '32 × 13 = _'))),
 ('domain-g4-nf', '4.NF.B.3', 'G4_Add_two_mixed_numbers', Q('Add.', '3 4/5', P('2 1/5 + 1 3/5 = _'), ok=['19/5']), Q('Add.', '5 5/7', P('3 2/7 + 2 3/7 = _'), ok=['40/7'])),
 ('domain-g4-nf', '4.NF.B.3', 'G4_Add_fractions_within_1', Q('Sara walks 2/8 km. Then Sara walks 3/8 km. How far does Sara walk in all?', '5/8', P('2/8 + 3/8 = _ km')), Q('Omar eats 1/6 of a pizza. Huda eats 4/6 of the same pizza. How much do they eat in all?', '5/6', P('1/6 + 4/6 = _ of the pizza'))),
 ('domain-g4-nf', '4.NF.B.4', 'G4_Multiply_a_non_unit_fraction_by_an_integer', Q('Each child drinks 3/4 cup of milk. How much milk do 4 children drink?', '3', P('4 × 3/4 = _ cups')), Q('One bag holds 2/3 kg of rice. How much rice do 6 bags hold?', '4', P('6 × 2/3 = _ kg'))),
 ('domain-g5-oa', '5.OA.B.3', 'G5_Form_ordered_pairs', Q('Draw a dot for each pair: (1, 2), (2, 4), (3, 6).', 'dots at (1, 2), (2, 4) and (3, 6)', '', plane()), Q('Draw a dot for each pair: (1, 3), (2, 4), (3, 5).', 'dots at (1, 3), (2, 4) and (3, 5)', '', plane())),
 ('domain-g5-nbt', '5.NBT.A.3', 'G5_Read_write_decimals_thousandths', Q('Write the decimal: three and forty-five thousandths.', '3.045', P('_')), Q('Write the decimal: two and sixty-eight thousandths.', '2.068', P('_'))),
 ('domain-g5-nbt', '5.NBT.B.7', 'G5_Multiply_decimals_by_decimals', Q('Multiply.', '0.24', P('0.6 × 0.4 = _')), Q('Multiply.', '0.21', P('0.7 × 0.3 = _'))),
 ('domain-g5-nbt', '5.NBT.B.7', 'G5_Divide_decimals_by_integers', Q('Divide.', '0.9', P('3.6 ÷ 4 = _')), Q('Divide.', '0.8', P('5.6 ÷ 7 = _'))),
 ('domain-g5-nf', '5.NF.B.3', 'G5_Fractions_as_division', Q('5 children share 3 pizzas equally. How much pizza does each child get?', '3/5', P('3 ÷ 5 = _ of a pizza'), ok=['0.6']), Q('6 children share 5 melons equally. How much melon does each child get?', '5/6', P('5 ÷ 6 = _ of a melon'))),
 ('domain-g5-nf', '5.NF.B.7', 'G5_Divide_whole_by_unit_fraction', Q('A rope is 4 m long. Each piece is 1/3 m. How many pieces are there?', '12', P('4 ÷ 1/3 = _ pieces')), Q('A jug holds 3 liters of juice. Each cup holds 1/5 liter. How many cups can you fill?', '15', P('3 ÷ 1/5 = _ cups'))),
]


def new_items(E, form, start, vlessons):
    """the added questions of one form as the builder's items."""
    out, g = [], E['grade']
    defs = {L['id']: L for L in T.defs().values()}
    for slug, code, lid, a, b in S:
        if slug != E['slug']: continue
        L, v = defs[lid], next(x for x in vlessons if x['id'] == lid)
        l = T.Lesson(L['title'], int(v['week'][1:]), L, True, [code])
        q = copy.deepcopy(b if form == 'post' else a); ok, plain = q.pop('ok', []), q.pop('plain', 0)
        it = RU.make_item(E['uid'], DE.TR, form, start + len(out) + 1, l, LI.problems(L)[0], q, {'how': 'as'}, g, 99)
        for k in ('accept', 'form_accept'): it[k] = list(it[k]) + ok
        if plain: it['multistep'] = False
        if not q.get('work'):                                                         # drawn on the paper: the teacher checks it
            it.update(accept=[it['answer_full']], form_prompt=f"{RU.plain(it['prompt'])} (Teacher: check the paper copy. Type 1 if right, 0 if not.)", form_answer='1', form_kind='number', form_how='paper', form_accept=['1'])
        it.update(ccss=[code], review=[], pacings=v['pacings'], source='New question', how='written for this assessment')
        out.append(it)
    return out


def page_divs(h): return [p for p in AS.page_divs(h) if p.startswith('<div class="page"')]


def clean(b):
    """a block of a finished page as it was before it was sized for that page."""
    b = AS.strip_sizes(AS.strip_space(b))
    b = re.sub(r'^<div([^>]*?) style="height:[\d.]+px"', r'<div\1', b)
    return re.sub(r' data-(?:bi|wp|h0)="[^"]*"', '', b)


def lay(E, form, its, old, key, fc, share, plan, tmp):
    """the new pages, sized: (list of page html without head and foot changes, the plan)."""
    side = R2.with_workspace                                                        # the grid paper under the question, never beside it
    def under(cell, avail=66):
        R2.MSTEP_COMPACT = True
        try: return side(cell, avail)
        finally: R2.MSTEP_COMPACT = False
    R2.with_workspace = under
    try: h = RU.build_html(E['uid'], DE.TR, form, its, key=key)
    finally: R2.with_workspace = side
    h = h.replace('</style>', DE.NUM_CSS + '</style>', 1)
    pages = page_divs(old); level = int(re.search(r'<div id="pages" data-level="(\d)"', old)[1])
    css, _, _, blocks = RT._parts_from_html(h)
    blocks = [clean(b) for b in blocks[1:]]                                          # no second score strip
    blocks[0] = re.sub(r'<div class="bar sec-new">.*?</div>', '', blocks[0], count=1, flags=re.S)
    k0 = 0
    if share: ob = [clean(b) for b in AS.body_blocks(pages[-1])]; k0 = len(ob); blocks = ob + blocks
    n0 = its[0]['n'] - 1                                                             # build_html numbers from 1
    for j in range(k0, len(blocks)):
        blocks[j] = re.sub(r'<span class="num">(\d+)</span>', lambda m: f'<span class="num">{int(m[1]) + n0}</span>', blocks[j])
        blocks[j] = re.sub(r'data-q="youdo-(\d+)"', lambda m: f'data-q="youdo-{int(m[1]) + n0}"', blocks[j])
        if key:                                                                      # a fraction or a mixed number in one box: all of it, stacked
            for it in its:
                m = re.fullmatch(r'(\d+ )?\d+/\d+', it['answer'])
                if m and f'data-q="youdo-{it["n"] - 1}"' in blocks[j] and blocks[j].count('class="kan"') == 1:
                    blocks[j] = re.sub(r'(<span class="kan">)[^<]*(</span>)', lambda x: x[1] + '<span style="font-size:.6em">' + fr(it['answer'].replace(' ', '&nbsp;')) + '</span>' + x[2], blocks[j])
    k = [max([int(x) for x in re.findall(r'data-wp="(\d+)"', old)] or [0])]
    def tag(m): k[0] += 1; return f'{m[1]} data-wp="{k[0]}"'
    blocks = [re.sub(r'(<(?:svg|img))\b', tag, b) for b in blocks]
    bi = len(re.findall(r'data-bi="', old)) - k0
    blocks = [b.replace('<div ', f'<div data-bi="{i}" ', 1) for i, b in enumerate(blocks)]
    last = pages[-1]
    head = re.search(r'<div class="phead">(.*?)</div><div class="pbody', last, re.S)[1]
    head = re.sub(r'<span class="pn">.*?</span>', '', head); foot = re.sub(r'<span class="pn pnslot".*?</span>', '', re.search(r'<div class="pfoot">(.*?)</div>\s*</div>\s*$', last, re.S)[1])
    M = RW.Measure(css, head, foot, blocks, fc, {}); M.half_exit = False
    M.run([(level, '', list(range(len(blocks))))], cap=True)
    if plan is None:
        plan, _, over = RW._pack(M.blocks, M.height(level, ''), M.nprob, M.cap); plan = RT.balance(M, plan, M.height(level, ''))
        if over: raise ValueError(f'{E["slug"]} {form}: a question is taller than a page')
    f = os.path.join(tmp, f'{form}{"-key" if key else ""}.html')
    RW._print(M, level, '', plan, fc, f[:-5] + '.pdf')
    AS.one(f, fc, pdf=True)
    out = page_divs(open(f, encoding='utf-8').read())
    return [re.sub(r' data-bi="(\d+)"', lambda m: f' data-bi="{int(m[1]) + bi}"', p) for p in out], plan


def join(old, new, share, total, extra_head=''):
    """the finished page with the new pages after its own."""
    pages = page_divs(old); a = old.index(pages[0]); z = old.rindex(pages[-1]) + len(pages[-1])
    ph = re.search(r'<div class="phead">.*?</div>(?=<div class="pbody)', pages[-1], re.S)[0]
    pf = re.search(r'<div class="pfoot">.*?</div>(?=\s*</div>\s*$)', pages[-1], re.S)[0]
    new = [re.sub(r'<div class="phead">.*?</div>(?=<div class="pbody)', lambda m: ph, p, count=1, flags=re.S) for p in new]
    new = [re.sub(r'<div class="pfoot">.*?</div>(?=\s*</div>\s*$)', lambda m: pf, p, count=1, flags=re.S) for p in new]
    al = (pages[:-1] if share else pages) + new
    al = [re.sub(r'Page \d+ of \d+', f'Page {i} of {len(al)}', p) for i, p in enumerate(al, 1)]
    al[0] = re.sub(r'(<span class="sbox"></span>/ )\d+', rf'\g<1>{total}', al[0], count=1)
    return old[:a] + ''.join(al) + old[z:], len(al)


def notes(h, E, its, total, minutes):
    """the teacher table, the class record and the lead line with the new questions."""
    i = h.index('<div class="knotes">'); n = h[i:]
    rows = re.findall(r'<tr>.*?</tr>', re.search(r'<table class="kt">.*?</table>', DE.notes_html(E, 'pre', its, E['P']), re.S)[0], re.S)[1:]
    t = [m for m in re.finditer(r'<table class="kt">.*?</table>', n, re.S) if 'class="ans"' in m[0]][-1]
    n = n[:t.end() - 8] + ''.join(rows) + n[t.end() - 8:]
    rec = n.index('<table class="rec">'); r = n[rec:]; old = total - len(its)
    r = r.replace(f'<th>{old}</th>', ''.join(f'<th>{x}</th>' for x in range(old, total + 1)), 1).replace(f'/ {old}<', f'/ {total}<', 1)
    r = re.sub(r'(<tr><td class="nm"></td>)', r'\1' + '<td></td>' * len(its), r)
    n = n[:rec] + r
    n = re.sub(r'About \d+ minutes', f'About {minutes} minutes', n, count=1)
    if E['slug'] in TWO_SITTINGS:
        s = TWO_SITTINGS[E['slug']]
        n = n.replace('<ul class="rules">', f'<ul class="rules"><li><b>Two sittings:</b> this is a long test. You can give questions 1 to {s} on one day and {s + 1} to {total} on another day.</li>', 1)
    return h[:i] + n


def add(E, fc):
    d = os.path.join(DE.OUT, E['slug']); jf = os.path.join(d, 'items.json'); J = json.load(open(jf, encoding='utf-8')); V = J['versions'][DE.TR]
    DE.register(E); ex, done = {}, 0
    std = dict(taught=J['standards_taught'], covered=J['standards_covered'], uncovered={}); DE.standards = lambda *_: std; E['P'] = {}
    tmp = tempfile.mkdtemp()
    for form in ('pre', 'post'):
        F = V['forms'][form]
        if any(x.get('added') for x in F['items']): continue
        n0 = len(F['items']); its = new_items(E, form, n0, V['lessons']); total = n0 + len(its); mins = round(total * DE.MIN_PER[E['grade']])
        share, plan, out = len(its) == 1, None, {}
        for key in (False, True):
            p = os.path.join(d, f'{form}{"-key" if key else ""}.html'); h = open(p, encoding='utf-8').read()
            new, plan = lay(E, form, its, h, key, fc, share, plan, tmp); h, pages = join(h, new, share, total)
            if key: h = notes(h, E, its, total, mins)
            elif E['slug'] in TWO_SITTINGS:
                s = TWO_SITTINGS[E['slug']]
                h = h.replace('</span></div></div>', f'</span><span class="ra">Two sittings: 1 to {s}, then {s + 1} to {total}.</span></div></div>', 1)
            out[p] = h
        for p, h in out.items(): open(p, 'w', encoding='utf-8').write(h)
        html = [os.path.relpath(os.path.join(d, x), TK.ROOT) for x in (f'{form}.html', f'{form}-key.html')]
        import answer_boxes as AB, key_actions as KA
        from pypdf import PdfReader, PdfWriter
        old_n = len(PdfReader(os.path.join(d, f'{form}.pdf')).pages); kp = os.path.join(d, f'{form}-key.pdf'); kept = PdfReader(kp).pages[old_n:]
        AB.reprint(os.path.join(TK.ROOT, html[0]), fc)                                     # the student pages, then the key's answer pages and its notes
        w = PdfWriter(); [w.add_page(x) for x in PdfReader(os.path.join(d, f'{form}.pdf')).pages]; [w.add_page(x) for x in kept]; w.write(kp + '.t'); os.replace(kp + '.t', kp)
        AB.reprint(os.path.join(TK.ROOT, html[1]), fc); print(KA.build(os.path.join(TK.ROOT, html[1])))
        keep = RU.slug, RU.answer_line
        RU.slug = lambda u: E['slug']
        ids = {it['id']: it for it in its if RU.picture_svg(it)}
        try:
            if ids: RU.export_images(E['uid'], ids, fc)
        finally: RU.slug = keep[0]
        for it in its:
            if it['id'] in ids: it['image'] = f'/lessons/tests/{E["slug"]}/img/{it["id"]}.png'
            x = RU.item_json(it); x['added'] = True; x['pacings'] = it['pacings']; x['blocks'] = J['blocks']; x['source_lesson']['slug'] = it['lesson_slug']; F['items'].append(x)
        F['pages'] = pages; F['minutes'] = mins; ex.update(items=total, minutes=mins); ex.setdefault('pages', {})[form] = pages; done += len(its)
        print(E['slug'], form, f'{n0} -> {total} questions, {old_n} -> {pages} pages', flush=True)
    json.dump(J, open(jf, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return ex


def main(only):
    from weasyprint.text.fonts import FontConfiguration
    p = os.path.join(DE.OUT, 'domain-exams.json'); fc = FontConfiguration(); RU.load_lessons()
    for E in DE.exams():
        if not any(s[0] == E['slug'] for s in S) or only and E['slug'] not in only: continue
        x = add(E, fc)
        if not x: continue
        with open(os.path.join(tempfile.gettempdir(), 'domain-exams.lock'), 'w') as lock:          # several tests side by side write one list
            fcntl.flock(lock, fcntl.LOCK_EX); ex = json.load(open(p, encoding='utf-8')); e = next(e for e in ex['exams'] if e['slug'] == E['slug'])
            e['pages'].update(x.pop('pages')); e.update(x); json.dump(ex, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__': main(sys.argv[1:])
