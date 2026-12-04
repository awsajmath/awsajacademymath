"""The item gate for the strand tests (HANDOFF_STREAMS 5.1, 5.2, 5.5, 10; Tim 28 Nov): run on strand_items.json.

    python3 -m tests.strand_check          (from lessons/_kit)

Rules (FAIL unless marked WARN):
  shape      every strand has Forms A and B, every grade PK..G5 in each, items 1, 2, 3 in each grade
  answer     the key equals the answer recomputed from the item's own numbers (strand_calc.CALC); the numbers in the
             calculation are on the item (prompt, read-aloud line or picture); no calculation: WARN (checked by eye)
  accept     the accept list holds the answer and the answer's other forms (with and without thousands commas);
             a choice answer is one of the choices
  kind       number | text | choice | money | time | fraction | measure
  ccss       every code is a real K-5 CCSS code; none is above the grade (PK uses K); at least one code is on the
             grade, unless the item is the grade's prerequisite step (item 1) or the grade has no on-grade standard
             for the strand (then WARN); every code is a code of the Strand Map units for that strand and grade
             (units.json) or of the source lesson (WARN if only the lesson's)
  unit       the item's unit is one of the Strand Map units for that strand and grade
  source     the source lesson's def file exists (lessons/_kit/defs), its slug matches, its picture helper renders
  parallel   Form B item n uses the same source lesson (WARN if a sibling lesson) and the same kind as Form A item n,
             with different numbers
  language   one sentence per prompt (one end mark), 14 words or fewer (WARN over 12), no em dash, no banned (pig)
             words, US spelling, no US money words, no percentages, no decimals before G4, starts with a command verb
             or a question word (WARN)
"""
import json, os, re, sys
from fractions import Fraction

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if B not in sys.path: sys.path.insert(0, B)
from tests import strand_calc as SC

STR = os.path.join(B, 'strands')
ITEMS = os.path.join(B, 'tests', 'strand_items.json')
GRADES = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']
GNUM = {'PK': 0, 'K': 0, 'G1': 1, 'G2': 2, 'G3': 3, 'G4': 4, 'G5': 5}
CONST = {'0', '1', '2', '10', '100', '1000', '10000', '60', '90', '180'}   # place values, minutes in an hour, angle facts
KINDS = {'number', 'text', 'choice', 'money', 'time', 'fraction', 'measure'}
VERBS = {'write', 'circle', 'draw', 'count', 'match', 'color', 'find', 'fill', 'round', 'explain', 'use', 'look', 'order',
         'choose', 'share', 'add', 'subtract', 'multiply', 'divide', 'simplify', 'convert', 'measure', 'read', 'work',
         'check', 'shade', 'how', 'what', 'which', 'is', 'are'}
BANNED = re.compile(r'\b(pigs?|piglets?|hogs?|hams?|pork|lard|sows?|bacon)\b', re.I)
UK = re.compile(r'\b(\w*(?:colour|centre|litre|metre|favourite|neighbour|behaviour|honour|labour|organis|recognis|realis|'
                r'memoris|summaris|categoris|visualis|practis|analogue)\w*|greys?)\b', re.I)
MONEY_US = re.compile(r'[$¢]|\b(?:cents?|dollars?|penny|pennies|nickels?|dimes?)\b', re.I)


def code_grade(c): return 0 if c.startswith('K.') else int(c[0])


def load_refs():
    units = {u['unit']: u for u in json.load(open(os.path.join(STR, 'units.json'), encoding='utf-8'))['units']}
    cells = {(c['strand'], c['grade']): c for c in json.load(open(os.path.join(STR, 'strand_map.json'), encoding='utf-8'))['cells']}
    codes = {s['code'] for s in json.load(open(os.path.join(STR, 'ccss_k5.json'), encoding='utf-8'))['standards']}
    return units, cells, codes


def lesson_codes(mod):
    M = sys.modules.get('defs.' + mod)
    if not M: return set()
    return set(re.findall(r'\b(?:K|[1-5])\.[A-Z]+\.[A-D]\.\d+(?:\.[A-Za-z])?\b', str(M.L.get('ccss', ''))))


def _num(s):
    s = str(s).strip()
    m = re.search(r'-?\d[\d,]*(?:\.\d+)?|-?\.\d+', s.replace(' ', '') if re.match(r'^[\d ,.]+$', s) else s)
    if not m: return None
    t = m.group(0).replace(',', '')
    try: return float(t)
    except ValueError: return None


def same_answer(calc, ans):
    """the recomputed value against the key's answer (numbers by value; text by words, case and commas ignored)."""
    if isinstance(calc, (int, float)) and not isinstance(calc, bool):
        a = _num(ans)
        return a is not None and abs(a - calc) < 1e-9
    c = re.sub(r'[\s,]+', ' ', str(calc)).strip().lower()
    a = re.sub(r'[\s,]+', ' ', str(ans)).strip().lower()
    if c == a: return True
    try: return Fraction(c.replace(' ', '')) == Fraction(a.replace(' ', ''))
    except (ValueError, ZeroDivisionError): pass
    an, cn = _num(a), _num(c)
    if an is not None and cn is not None and abs(an - cn) < 1e-9 and re.sub(r'[\d.,\s]', '', a) == re.sub(r'[\d.,\s]', '', c): return True
    return a.startswith(c) and c and not c[0].isdigit()


def comma_forms(a):
    """'6,948' and '6948' (and '1,747 r 2' / '1747 r 2'): the forms a child may write."""
    out = {a}
    if re.search(r'\d,\d{3}', a): out.add(re.sub(r'(?<=\d),(?=\d{3})', '', a))
    m = re.search(r'\b\d{4,}\b', a)
    if m and '.' not in a: out.add(a.replace(m.group(0), f'{int(m.group(0)):,}'))
    return out


def check(items, render=None, picture_ok=None):
    """findings: dicts(level, where, rule, msg)."""
    units, cells, codes = load_refs()
    F = []
    def add(level, where, rule, msg): F.append(dict(level=level, where=where, rule=rule, msg=msg))
    by = {}
    for it in items: by.setdefault(it['strand'], {}).setdefault(it['form'], {}).setdefault(it['grade'], []).append(it)
    for s, forms in by.items():
        for f in 'AB':
            for g in GRADES:
                ns = sorted(it['item'] for it in forms.get(f, {}).get(g, []))
                if ns != [1, 2, 3]: add('FAIL', f'{s} {f} {g}', 'shape', f'items {ns}, want [1, 2, 3]')
    for it in items:
        w = it['id']; g = it['grade']; gn = GNUM[g]
        cell = cells.get((it['strand'], g))
        # kind / accept
        if it['kind'] not in KINDS: add('FAIL', w, 'kind', f'kind {it["kind"]!r}')
        acc = it['accept']
        if it['answer'] not in acc: add('FAIL', w, 'accept', f'answer {it["answer"]!r} not in accept')
        for form in comma_forms(it['answer']):
            if form not in acc: add('FAIL', w, 'accept', f'accept misses {form!r}')
        if it['kind'] == 'choice' and it['answer'] not in it['choices']: add('FAIL', w, 'accept', f'answer {it["answer"]!r} is not one of the choices')
        # answer recomputed
        expr = SC.CALC.get(it['key'], 'missing')
        if expr == 'missing': add('FAIL', w, 'answer', 'no entry in strand_calc.CALC')
        elif expr is None: add('WARN', w, 'answer', 'nothing to compute (shape, word or picture match): key checked by eye on the rendered key')
        else:
            try:
                if expr.startswith('pic:'):
                    ns = dict(vars(sys.modules['defs.' + it['def_module']])); ns.update(vars(SC)); val = eval(expr[4:], ns)
                else: val = eval(expr, vars(SC))
            except Exception as e: add('FAIL', w, 'answer', f'calc error {e}'); val = None
            if val is not None and not same_answer(val, it['answer']):
                add('FAIL', w, 'answer', f'key {it["answer"]!r}, recomputed {val!r} ({expr})')
            seen = ' '.join([it['prompt'], it['read_aloud'], (it.get('render') or {}).get('svg') or '', (it.get('render') or {}).get('work') or ''])
            seen_n = {n.replace(',', '') for n in re.findall(r'\d[\d,]*(?:\.\d+)?', seen)}
            for n in re.findall(r'(?<![\w.])\d+(?:\.\d+)?', re.sub(r"'[^']*'(?=\))", '', expr) if 'mins(' in expr else expr):
                if n not in seen_n and n not in CONST and not expr.startswith('pic:'):
                    add('FAIL', w, 'answer', f'{n} in the calculation is not on the item')
        # ccss
        cs = it['ccss']
        if not cs: add('FAIL', w, 'ccss', 'no CCSS code')
        unit_codes = set()
        for u in (cell['units'] if cell else []): unit_codes |= set(units.get(u, {}).get('ccss', []))
        lc = lesson_codes(it['def_module'])
        for c in cs:
            if c not in codes: add('FAIL', w, 'ccss', f'{c} is not a K-5 CCSS code'); continue
            if code_grade(c) > gn: add('FAIL', w, 'ccss', f'{c} is above {g}')
            if c not in unit_codes:
                if c in lc: add('WARN', w, 'ccss', f'{c} is the source lesson\'s code but not a Strand Map unit code for {g}')
                elif it['item'] == 1 or it.get('ccss_note'):
                    add('WARN', w, 'ccss', f'{c} is not a Strand Map unit code for {g} ({"prerequisite item" if it["item"] == 1 else it.get("ccss_note")})')
                else: add('FAIL', w, 'ccss', f'{c} is neither a Strand Map unit code for {g} nor the source lesson\'s')
        if cs and all(c in codes for c in cs) and not any(code_grade(c) == gn for c in cs):
            lvl = 'WARN' if (it['item'] == 1 or it.get('ccss_note')) else 'FAIL'
            add(lvl, w, 'ccss', f'no {g} code ({", ".join(cs)}){": " + it["ccss_note"] if it.get("ccss_note") else ""}')
        if not cell or it['unit'] not in cell['units']: add('FAIL', w, 'unit', f'{it["unit"]} is not a Strand Map unit for {it["strand"]} {g}')
        # source
        if not os.path.isfile(os.path.join(B, 'defs', it['def_module'] + '.py')): add('FAIL', w, 'source', f'defs/{it["def_module"]}.py missing')
        M = sys.modules.get('defs.' + it['def_module'])
        if M is not None:
            from tests import tracks as T
            if T.lesson_slug(M.L) != it['source_lesson']: add('FAIL', w, 'source', f'slug {it["source_lesson"]} != {T.lesson_slug(M.L)}')
        if picture_ok is not None and it['key'] in picture_ok and picture_ok[it['key']] is not True:
            add('FAIL', w, 'source', f'picture helper failed: {picture_ok[it["key"]]}')
        # language
        p = it['prompt']
        words = re.findall(r"[A-Za-z][A-Za-z'-]*", p)
        if len(words) > 14: add('FAIL', w, 'language', f'prompt has {len(words)} words')
        elif len(words) > 12: add('WARN', w, 'language', f'prompt has {len(words)} words (12 or fewer)')
        ends = len(re.findall(r'[.?!](?=\s|$)', p.replace('p.m.', 'pm'))) + (1 if p.rstrip().endswith('p.m.') else 0)
        if ends != 1: add('FAIL', w, 'language', 'one sentence per prompt')
        if (words[0].lower() if words else '') not in VERBS: add('WARN', w, 'language', f'prompt starts "{p[:30]}"')
        for field in ('prompt', 'answer', 'read_aloud', 'source_title'):
            t = str(it.get(field, ''))
            if '—' in t: add('FAIL', w, 'language', f'em dash in {field}')
            if BANNED.search(t): add('FAIL', w, 'language', f'banned word in {field}')
            if UK.search(t): add('FAIL', w, 'language', f'UK spelling "{UK.search(t).group(0)}" in {field}')
            if MONEY_US.search(t): add('FAIL', w, 'language', f'US money word in {field}')
            if '%' in t or re.search(r'\bpercent', t, re.I): add('FAIL', w, 'language', f'percentage in {field}')
            if gn < 4 and re.search(r'(?<![\d:])\d+\.\d+', t.replace('p.m.', '')): add('FAIL', w, 'language', f'decimal before G4 in {field}')
    # parallel forms
    idx = {(it['strand'], it['form'], it['grade'], it['item']): it for it in items}
    for (s, f, g, n), a in idx.items():
        if f != 'A': continue
        b = idx.get((s, 'B', g, n))
        if not b: continue
        w = f'{a["id"]} / B'
        if a['kind'] != b['kind']: add('FAIL', w, 'parallel', f'kind {a["kind"]} vs {b["kind"]}')
        if a['source_lesson'] != b['source_lesson']: add('WARN', w, 'parallel', f'different source lessons: {a["source_lesson"]} / {b["source_lesson"]}')
        na = sorted(re.findall(r'\d[\d,.]*', a['prompt'] + ' ' + a['read_aloud'] + ' ' + str((a.get('render') or {}).get('svg'))))
        nb = sorted(re.findall(r'\d[\d,.]*', b['prompt'] + ' ' + b['read_aloud'] + ' ' + str((b.get('render') or {}).get('svg'))))
        if na == nb and a['prompt'] == b['prompt'] and a['answer'] == b['answer'] and SC.CALC.get(a['key']) is not None:
            add('FAIL', w, 'parallel', 'Form B repeats Form A (same numbers and answer)')
    return F


def summary(F):
    nf = sum(f['level'] == 'FAIL' for f in F); nw = len(F) - nf
    return f'{nf} FAIL, {nw} WARN'


if __name__ == '__main__':
    import io, contextlib
    os.chdir(B)
    with contextlib.redirect_stderr(io.StringIO()):
        import lessons  # noqa: F401  (loads every def module)
    items = json.load(open(ITEMS, encoding='utf-8'))['items']
    F = check(items)
    for f in F: print(f"{f['level']:<4} {f['rule']:<9} {f['where']:<16} {f['msg']}")
    print(summary(F))
    sys.exit(1 if any(f['level'] == 'FAIL' for f in F) else 0)
