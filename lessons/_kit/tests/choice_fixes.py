"""Choice item fixes (audit 05, answer choices, 4 Dec): the 24 multiple choice questions whose key was not one of
their choices, so the Google Form could not score them. Applied by render_unit_test.build_items to every copy of the
source problem (every pacing, pre and post, and the rung assessments, which use the same items).

Keyed by (lesson id, problem label), the lesson problem the item is made from:
    split      a problem that asks two or three things becomes one item per question (a number item, then the
               choice item). Only the item gets split; the lesson itself is unchanged.
    fix        the choice item: the key and `accept` become the exact choice text (`multi`: every right choice, for
               "circle all" questions, which the Form makes a checkbox question), and `mistakes` names the common
               mistake behind each wrong choice. The key page prints them after the answer, in parentheses.
Every fixed item prints its choices as option 5 (DESIGN_RULES 2): a blue letter circle, then the bare choice, one per
line at the bottom of the card. Number answers of split items get one box per digit (DESIGN_RULES 1).
"""
import re, sys
import html as H

BOX_DG = '<span class="box dgt"></span>'      # one box per digit (render_sheet2 draws it as a digit strip)
LETTERS = 'ABCDEFGH'


def _plain(s):
    s = re.sub(r'<svg\b.*?</svg>', ' ', str(s or ''), flags=re.S)
    s = re.sub(r'<span class="fn">(.*?)</span>\s*<span class="fd">(.*?)</span>', r'\1/\2', s)
    s = re.sub(r'</?[A-Za-z][^>]*>', ' ', s)
    return re.sub(r'\s+', ' ', H.unescape(s)).strip()


def ch_spans(work):
    """the inner HTML of each <span class="ch"> (nested spans, e.g. a stacked fraction, kept whole)."""
    out = []
    for m in re.finditer(r'<span class="ch(?: cl5)?">', str(work or '')):
        i, depth = m.end(), 1
        for t in re.finditer(r'<span\b[^>]*>|</span>', work[i:]):
            depth += 1 if t.group(0) != '</span>' else -1
            if depth == 0: out.append(work[i:i + t.start()]); break
    return out


def option5(items):
    """choices as option 5: a lettered list at the bottom of the card. Picture letters (the choices are the letters
    under the pictures) print as the letter circles alone, in one row."""
    texts = [_plain(x) for x in items]
    if all(re.fullmatch(r'[A-H]', t) for t in texts):
        return '<p class="choices lets5">' + ''.join(f'<span class="ch cl5">{t}</span>' for t in texts) + '</p>'
    rows = []
    for i, x in enumerate(items):
        x = re.sub(r'^\s*[a-h]\)\s*', '', x)                 # "a) 2 at night": the letter circle replaces "a)"
        rows.append(f'<span class="r5"><span class="l5">{LETTERS[i]}</span><span class="ch">{x}</span></span>')
    return '<p class="chl5">' + ''.join(rows) + '</p>'


def _to_option5(work):
    m = re.search(r'<p class="choices">.*?</p>', work, flags=re.S)
    if not m: return work
    inner = ch_spans(m.group(0))
    return work[:m.start()] + option5(inner) + work[m.end():]


def _frames(work):
    return re.findall(r'<p class="frame">.*?</p>', work, flags=re.S)


def _digits(frame):
    return re.sub(r'<span class="box(?: sm)?"></span>', BOX_DG, frame)


def _choices_html(work):
    m = re.search(r'<p class="choices">.*?</p>', work, flags=re.S)
    return m.group(0) if m else ''


# ------------------------------------------------------------------ splits
def split_count_and_name(verb):
    """K: "1. Count the sides. 2. Circle the name/shape." -> "Count the sides." ([ ] sides) and "Circle the name/shape."."""
    def f(d, mod):
        parts = [p.strip() for p in re.split(r'\s+·\s+', _plain(d.get('a')))]
        n = re.match(r'\d+', parts[0]).group(0)
        w = str(d.get('work') or '')
        a = dict(d, prompt='Count the sides.', work=_digits(_frames(w)[0]), a=f'{n} sides')
        b = dict(d, prompt=f'Circle the {verb}.', work=_choices_html(w), a=parts[1])
        return [a, b]
    return f


def split_share(d, mod):
    """G2: "Share 30 slices into 6 bowls, or onto 5 plates. Circle which has more" -> 30 ÷ 6, 30 ÷ 5, then the choice."""
    m = re.search(r'Share (\d+) slices into (\d+) bowls, or onto (\d+) plates', _plain(d.get('prompt')))
    W, b, p = (int(x) for x in m.groups())
    qb, qp = W // b, W // p
    assert qb * b == W and qp * p == W
    bar = lambda n: mod.label(mod.bar(W, n, 200, show=False), f'{W} ÷ {n}', 24)
    w = str(d.get('work') or '')
    one = dict(d, prompt=f'Share {W} slices into {b} bowls. How many slices are in each bowl?', svg=bar(b),
               work=f'<p class="frame">{W} ÷ {b} = {BOX_DG}</p>', a=str(qb))
    two = dict(d, prompt=f'Share {W} slices onto {p} plates. How many slices are on each plate?', svg=bar(p),
               work=f'<p class="frame">{W} ÷ {p} = {BOX_DG}</p>', a=str(qp))
    more = 'plate' if qp > qb else 'bowl'
    three = dict(d, prompt='Which has more slices: a bowl or a plate? Circle.', work=_choices_html(w), a=more)
    return [one, two, three]


def split_odd_even(d, mod):
    """G4: "Start at 2. Add 3. Write O or E. What do you notice?" -> the next numbers, then the pattern choice."""
    m = re.search(r'Start at (\d+)\. Add (\d+)\.', _plain(d.get('prompt')))
    s, k = int(m.group(1)), int(m.group(2))
    seq = [s + i * k for i in range(5)]
    nxt = re.match(r'([\d, ]+)\.', _plain(d.get('a'))).group(1).strip()
    assert nxt == ', '.join(str(x) for x in seq[3:]), (nxt, seq)
    w = str(d.get('work') or '')
    a = dict(d, prompt=f'Start at {s}. Add {k}. Write the next 2 numbers.', work='', a=nxt)
    b = dict(d, prompt=f'Write O or E under each number. What do you notice? Circle.', work=_choices_html(w),
             a='Alternate' if (k % 2) else ('All even' if s % 2 == 0 else 'All odd'))
    return [a, b]


SHAPE_LETTER = re.compile(r'(<text\b[^>]*font-weight="700"[^>]*>)([A-H])(</text>)')


def number_shapes(svg):
    """the bold letter over each shape (A, B, C) becomes its number (1, 2, 3), so a part whose answer choices are
    lettered A, B, C does not reuse the letters for the shapes (G1 split question 8, Tim, 4 Dec)."""
    out, n = SHAPE_LETTER.subn(lambda m: m.group(1) + str(ord(m.group(2)) - 64) + m.group(3), svg)
    assert n, 'no shape letters to number'
    return out


def split_odd_one_out(words):
    """G1 (Tim, 4 Dec): "Circle the odd one out. It is the only one with a ___." -> circle the odd one out (the letters),
    then "It is the only one with a ___." with a choice of words."""
    def f(d, mod):
        w = str(d.get('work') or '')
        a = dict(d, prompt='Circle the odd one out.', work=_choices_html(w), a=_plain(d.get('a')).split(',')[0].strip())
        ch = '<p class="choices">' + ''.join(f'<span class="ch">{x}</span>' for x in words) + '</p>'
        b = dict(d, prompt='Look at the odd one out. It is the only one with a ___. Circle.', work=ch,
                 a=re.search(r'only one with an? ([a-z ]+)', _plain(d.get('a'))).group(1).strip())
        if isinstance(d.get('svg'), str): b['svg'] = number_shapes(d['svg'])   # Tim, 4 Dec: shapes 1, 2, 3; choices A, B, C
        return [a, b]
    return f


SPLITS = {
    ('G1_Sort_3D_shapes', 'Exit ticket 1'): split_odd_one_out(['curved surface', 'flat face', 'corner']),
    ('K_Recognise_and_name_2D_shapes', 'Exit ticket 1'): split_count_and_name('name'),
    ('K_Build_and_draw_shapes', 'Exit ticket 1'): split_count_and_name('shape'),
    ('G2_Reasoning_about_multiplication', 'You Do 6'): split_share,
    ('G4_Find_emergent_features', 'Exit ticket 1'): split_odd_even,
}


# ------------------------------------------------------------------ choice fixes
# right: the right choice(s) (a function of the item's choices where the numbers change between pre and post);
# mistakes: {choice: the mistake behind it} (or a function of the choices). Choice texts as the Form shows them.
def _gt(target_of):
    def right(ch, it):
        t = target_of(it)
        return [c for c in ch if int(c.replace(',', '')) > t]
    return right


def _nbt_target(it):
    return int(re.search(r'greater than ([\d,]+)', _plain(it['prompt'])).group(1).replace(',', ''))


def _nbt_mistakes(ch, it):
    t = _nbt_target(it)
    out = {}
    for c in ch:
        v = int(c.replace(',', ''))
        if v > t: continue
        out[c] = ('more 9s is bigger (it has only 6 digits)' if v < 1_000_000 else
                  'looked only at the millions digit (2 millions, like the target)')
    return out


def _val(e):
    """the value of an expression with ×, ÷, +, − and parentheses (order of operations), to check the G5 key."""
    from fractions import Fraction
    s = e.replace('×', '*').replace('÷', '/').replace('−', '-')
    s = re.sub(r'(\d+)', r'Fraction(\1)', s)
    return eval(s, {'Fraction': Fraction, '__builtins__': {}})


def _oa3_right(ch, it):
    t = int(re.search(r'value of (\d+)', _plain(it['prompt'])).group(1))
    return [c for c in ch if _val(c) == t]


def _oa3_mistakes(ch, it):
    t = int(re.search(r'value of (\d+)', _plain(it['prompt'])).group(1))
    out = {}
    for c in ch:
        v = _val(c)
        if v == t: continue
        out[c] = f'worked left to right (gets {t}); its value is {v}'
        assert c == '2 + 4 × 4' and v == 18
    return out


def _nf3_right(ch, it):
    d = re.search(r'equal to 0\.(\d)\b', _plain(it['prompt'])).group(1)
    return [c for c in ch if c in (f'{d}/10', f'{d} tenths')]


def _nf3_mistakes(ch, it):
    d = re.search(r'equal to 0\.(\d)\b', _plain(it['prompt'])).group(1)
    return {c: 'tenths read as hundredths' for c in ch if c in (f'0.0{d}', f'{d}/100')}


FIXES = {
    ('G1_Sort_3D_shapes', 'Exit ticket 1'): dict(parts={                 # split (Tim, 4 Dec): the odd one out, then why
        0: dict(right=['C'], mistakes={'A': 'looked at color or size, not at the faces (a cube has only flat faces)',
                                       'B': 'looked at color or size, not at the faces (a rectangular prism has only flat faces)'}),
        1: dict(right=['curved surface'], mistakes={'flat face': 'the cube and the rectangular prism have flat faces too; the sphere has none',
                                                    'corner': 'the sphere has no corners; the cube and the rectangular prism do'})}),
    ('G1_Sort_3D_shapes', 'Exit ticket 2'): dict(
        right=['B'], mistakes={'A': 'a rectangular prism has only flat faces: it slides, it does not roll',
                               'C': 'a pyramid has flat faces and a point: it does not roll'}),
    ('G1_Count_vertices_on_3D_shapes', 'Exit ticket 2'): dict(
        right=['fewer'], mistakes={'more': 'counted the curved edges as corners'}),
    ('G1_Hours_in_a_day', 'You Do 5'): dict(
        multi=True, right=['2 at night', 'half past 10 at night'],
        mistakes={'2 in the day': 'mixes up day and night', 'half past 10 in the morning': 'mixes up morning and night'}),
    ('G2_Reasoning_about_multiplication', 'You Do 6'): dict(           # the choice part of the split
        right=None, mistakes=lambda ch, it: {c: 'more groups means more in each' for c in ch if c != it['answer']}),
    ('G2_Interpret_pictograms', 'You Do 3'): dict(
        multi=True, right=['white', 'red'],
        mistakes={'blue': '7 cars: counted the half square as 2 cars (8), and 8 is not more than 8',
                  'yellow': '3 cars: counted the squares as cars, or circled every color'}),
    ('G2_Use_am_and_pm', 'You Do 2'): dict(
        right=['8:15 p.m.'], mistakes={'8:15 a.m.': 'mixes up morning and night'}),
    ('G3_Understand_the_whole', 'You Do 3'): dict(
        multi=True, right=['A', 'C'],
        mistakes={'B': 'counted 3 parts, but they are not the same size',
                  'D': 'counted 2 parts, but they are not the same size'}),
    ('G4_Equivalent_fractions_and_decimals_tenths', 'You Do 4'): dict(
        multi=True, right=_nf3_right, mistakes=_nf3_mistakes),
    ('G4_Find_emergent_features', 'Exit ticket 1'): dict(                # the choice part of the split
        right=None, mistakes={'All even': 'looked only at the start number 2',
                              'All odd': 'looked only at the step + 3'}),
    ('G5_Compare_and_order_any_integers', 'You Do 5'): dict(
        multi=True, right=_gt(_nbt_target), mistakes=_nbt_mistakes),
    ('G5_Consolidation_of_arithmetic', 'You Do 6'): dict(
        multi=True, right=_oa3_right, mistakes=_oa3_mistakes),
    ('G5_Classify_two_dimensional_figures_in_a_hierarchy', 'Exit ticket 2'): dict(
        right=['True'], mistakes={'False': 'thinks the right angles stop a square being a rhombus'}),
    ('G5_Classify_two_dimensional_figures_in_a_hierarchy', 'You Do 2'): dict(
        right=['True'], mistakes={'False': 'thinks a rhombus is not a parallelogram because its sides slant'}),
    ('G5_Classify_two_dimensional_figures_in_a_hierarchy', 'You Do 1'): dict(
        multi=True, right=['quadrilateral', 'parallelogram', 'rhombus'],
        mistakes={'rectangle': 'any 4-sided shape is a rectangle (a rhombus has no right angles)',
                  'square': 'equal sides make it a square (a square also needs right angles)'}),
    ('G5_Classify_two_dimensional_figures_in_a_hierarchy', 'You Do 7'): dict(        # the parallelogram (PARALLEL_POST)
        multi=True, right=['quadrilateral', 'parallelogram'],
        mistakes={'rectangle': 'any 4-sided shape is a rectangle (a parallelogram needs no right angles)',
                  'rhombus': 'any slanted shape is a rhombus (a rhombus needs 4 equal sides)',
                  'square': 'a square needs 4 equal sides and 4 right angles'}),
    ('K_Heavier_and_lighter', 'You Do 1'): dict(
        right=['book'], mistakes={'clip': 'mixes up heavier and lighter'}),
    ('K_Heavier_and_lighter', 'You Do 2'): dict(
        right=['spoon'], mistakes={'bucket': 'mixes up lighter and heavier (chose the bigger one)'}),
    ('K_Recognise_and_name_2D_shapes', 'Exit ticket 1'): dict(            # the choice part of the split
        right=['square'], mistakes={'triangle': 'miscounted the sides (3), or a turned square looks like a new shape'}),
    ('K_Build_and_draw_shapes', 'Exit ticket 1'): dict(                    # the choice part of the split
        right=['square'], mistakes={'triangle': 'miscounted the sides (3)'}),
    ('G5_Draw_shapes_accurately', 'You Do 5'): dict(
        right=['angles 60° and 60°'],
        mistakes={'angles 90° and 95°': 'did not add the angles: 90° + 95° is more than 180°',
                  'angles 120° and 70°': 'did not add the angles: 120° + 70° is more than 180°'}),
}


def split(lid, label, d, modname):
    f = SPLITS.get((lid, label))
    if not f: return [d]
    parts = f(d, sys.modules.get(modname))
    for i, p in enumerate(parts):
        p['_split'] = (lid, label, i, len(parts))
    return parts


def has_fix(lid, label):
    return (lid, label) in FIXES


def prepare(lid, label, d):
    """before the item is made: option 5 choices for a fixed choice problem."""
    if (lid, label) not in FIXES or 'class="choices"' not in str(d.get('work') or ''): return d
    return dict(d, work=_to_option5(str(d['work'])))


def apply(lid, label, it):
    """after the item is made: the key, accept, multi and mistakes of a fixed choice item."""
    if it.get('split') and not it.get('choices') and re.fullmatch(r'\d+, \d+', str(it.get('form_answer'))):
        a = it['form_answer']                                # "11, 14": the Form also takes "11 14" and "11; 14"
        it['form_accept'] = it['accept'] = [a, a.replace(', ', ' '), a.replace(', ', '; ')]
    fx = FIXES.get((lid, label))
    if fx and 'parts' in fx: fx = fx['parts'].get((it.get('split') or (0, 0, 0))[2])
    if not fx or not it.get('choices'): return it
    ch = it['choices']
    r = fx['right']
    right = r(ch, it) if callable(r) else (r if r is not None else [it['answer']])
    right = [c for c in ch if c in right]                       # in the order the choices are printed
    assert right and (fx.get('multi') or len(right) == 1), (lid, label, ch, right)
    mk = fx['mistakes']
    mistakes = mk(ch, it) if callable(mk) else {c: v for c, v in mk.items() if c in ch}
    assert set(mistakes) == set(ch) - set(right), (lid, label, ch, right, mistakes)
    ans = ' and '.join(right)
    full = ans + ' (' + '; '.join(f'{c} = {v}' for c, v in mistakes.items()) + ')'
    it.update(answer=ans, form_answer=ans, accept=list(right), form_accept=list(right), kind='choice', form_kind='choice',
              answer_full=full, key_answer=ans, mistakes=mistakes)     # the answer box on the key page: the answer only (it
    # sits in the bottom corner of the card); the key's notes table and items.json give the answer with the mistakes
    if fx.get('multi'): it['multi'] = True
    return it


def mark_right(html, is_right):
    """the key: class kc (a red ring) on every right choice; nested spans (a stacked fraction) kept whole."""
    out, pos = [], 0
    for m in re.finditer(r'<span class="ch( cl5)?">', html):
        if m.start() < pos: continue
        i, depth, end = m.end(), 1, None
        for t in re.finditer(r'<span\b[^>]*>|</span>', html[i:]):
            depth += 1 if t.group(0) != '</span>' else -1
            if depth == 0: end = i + t.start(); break
        if end is None: break
        inner = html[i:end]
        cls = 'ch' + (m.group(1) or '') + (' kc' if is_right(inner) else '')
        out.append(html[pos:m.start()] + f'<span class="{cls}">' + inner)
        pos = end
    return ''.join(out) + html[pos:]


def extra(it):
    """the items.json fields a fixed item adds: multi (a checkbox question on the Form) and mistakes."""
    return {k: it[k] for k in ('multi', 'mistakes') if it.get(k)}
