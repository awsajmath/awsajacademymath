"""Unit tests and vertical diagnostics (UNIT_TEST_DESIGN.md, build plan steps 1-2): renders pre-tests, post-tests,
answer keys and the diagnostic ladder booklets in our lesson-sheet style, after a content gate that refuses to build
a test that breaks Tim's requirements.

    python3 render_test.py                     # the pilot: every unit in tests/defs + the place value ladder
    python3 render_test.py G2.NBT.1 G4.NBT.1   # some units only (no ladder)
    python3 render_test.py --check-only        # content gate only (no PDFs)
    python3 render_test.py --out DIR           # default: lessons/tests

Content: lessons/_kit/tests/defs/<unit id>.py (U = dict(unit=..., skills=[...], pre=[...], post=[...], diag=[...]))
and lessons/_kit/tests/ladders.py. Item helpers: tests/items.py.

Rendering reuses the sheet renderer: problem cells from render_sheet2._cell (answer boxes sized from the answer,
digit strips, option A calculation cells, pictures that fill their cell), the A4 page plan from render_sheet_weasy
(_plan / _print: blocks packed onto pages, each page stretched to full, HTML copy beside every PDF). Only the test
header, the part bars, the score strip and the key are new here.

Content gate (FAIL = no PDF for that unit):
  ccss       every item has a CCSS code in the right form
  coverage   the pre-test New part covers every grade-level standard of the unit; the post-test covers them plus the
             standards of the supplement units tested with it (unit_map.json test_with)
  off-grade  no item above the unit's grade (Ready items come from earlier units); K-G3: no decimal point;
             G4: tenths and hundredths only; G5: to thousandths; no percent in K-G5
  exam       no item repeats a domain-exam item (coverage.json): a shared 3+ digit number (not a round number),
             a whole exam number set inside the item, or the exam's single number as the answer in the same format
  forms      pre, post and diagnostic items of one skill use different numbers (parallel forms)
  shape      item counts per part (design table: K 2+5 / 6+2, G1-G2 3+7 / 7+3, G3-G5 3+8 / 8+3+1), every New
             skill in both tests, every exam item of the unit mirrored by a skill
  language   one short prompt (12 words or fewer, WARN 13-14, FAIL 15+), it starts with a command verb or
             "How many" / "What"; no US money words, no slash fractions
  alignment  (Tim, 27 Nov; UNIT_TEST_DESIGN.md Alignment rule) every item's skill is taught by published, on-grade
             lessons (enrichment: FAIL, never tested), on the calendar by the test week (the unit's or its supplements'
             last week), in the unit (Ready: an earlier unit); no item assumes a later standard (progression); every
             code is in the school's standards list (window.CURRICULUM.standards); coverage = the unit's standards its
             lessons teach by the test week; exam items taught later are carried by the unit that teaches them.
             Report: lessons/tests/ALIGNMENT.md (standard -> teaching lessons -> items, gaps both ways).
Layout (check_test_layout.py, after printing): check_layout.py's rules (overflow, box size and shape, digit size,
centering, splits, grid, text) plus the page cap (K-G2 2 pages, G3-G5 3, a diagnostic rung 1).
"""
import os, re, sys, json, glob, time, importlib.util, html as H
B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
import warnings, logging
warnings.filterwarnings('ignore'); logging.getLogger('weasyprint').setLevel(logging.ERROR)
logging.getLogger('fontTools').setLevel(logging.ERROR)
import render_html as RH
import render_sheet as RS
import render_sheet2 as R2
import render_sheet_weasy as RW
from tests import items as IT

TESTS = os.path.join(B, 'tests')
TEAM = os.path.join(B, 'handoff', 'team', 'tests')
SITE = os.path.dirname(B)                               # lessons/
OUT_DEFAULT = os.path.join(SITE, 'tests')

GRADE_NAME = {'K': 'Kindergarten', 'G1': 'Grade 1', 'G2': 'Grade 2', 'G3': 'Grade 3', 'G4': 'Grade 4', 'G5': 'Grade 5', 'PK': 'PK4'}
GRADE_NUM = {'K': 0, 'G1': 1, 'G2': 2, 'G3': 3, 'G4': 4, 'G5': 5, 'PK': -1}
GRADE_COLOR = {'K': '#F6C96A', 'G1': '#E86A5C', 'G2': '#9AB88B', 'G3': '#7A9AC2', 'G4': '#C291B8', 'G5': '#8B7FC0', 'PK': '#E8A36B'}
DESIGN_PAGES = {'K': 2, 'G1': 2, 'G2': 2, 'G3': 3, 'G4': 3, 'G5': 3}   # design table
PAGE_CAP = {'K': 3, 'G1': 3, 'G2': 3, 'G3': 3, 'G4': 3, 'G5': 3}        # hard cap (K-G2 over 2 pages: WARN)
READ_ALOUD = {'K', 'G1', 'G2'}
# design table "Length and parts": (ready, new) pre, (new, exam + explain) post
SHAPE = {'K': ((2, 5), (6, 2)), 'G1': ((3, 7), (7, 3)), 'G2': ((3, 7), (7, 3)),
         'G3': ((3, 8), (8, 4)), 'G4': ((3, 8), (8, 4)), 'G5': ((3, 8), (8, 4))}
PARTS = [('ready', 'Ready?', 'Things you learned before.'), ('new', 'New', 'This unit.'),
         ('exam', 'Exam style', 'Like the unit exam.'), ('explain', 'Explain', 'Show your thinking.')]
PART_COLOR = {'ready': '#6b7480', 'new': '#1f5fa8', 'exam': '#c0392b', 'explain': '#1e8c80'}

TEST_CSS = """
.bar.sec-ready { background: #6b7480; border-color: #6b7480; color: #fff; }
.bar.sec-new { background: #1f5fa8; border-color: #1f5fa8; color: #fff; }
.bar.sec-exam { background: #c0392b; border-color: #c0392b; color: #fff; }
.bar.sec-explain { background: #1e8c80; border-color: #1e8c80; color: #fff; }
.phead .hdr > div { white-space: nowrap; }
.title { border-bottom-width: 3px !important; }
.title .gchip { display: inline-block; font: 700 9pt Lexend, sans-serif; color: #111; border-radius: 3mm; padding: 0.3mm 2.5mm;
  margin-right: 2.5mm; vertical-align: middle; }
.scorestrip { display: flex; justify-content: space-between; align-items: center; font: 10.5pt Andika, sans-serif; color: #333;
  border: 1.2px solid #9aa3ad; border-radius: 2mm; padding: 1.2mm 3mm; margin-top: 0.5mm; }
.scorestrip .sc { white-space: nowrap; margin-right: 4mm; } .scorestrip .sc b { font-family: Lexend, sans-serif; }
.scorestrip .sbox { display: inline-block; width: 11mm; height: 7mm; border: 1.3px solid #333; vertical-align: middle; margin: 0 1mm; background: #fff; }
.scorestrip .ra { font-size: 9.5pt; color: #555; }
/* answer key */
.kan { color: #c62828; font-weight: 700; font-family: Andika, sans-serif; display: block; position: absolute; left: 0; right: 0;
  top: 50%; margin-top: -.55em; height: 1.1em; line-height: 1.1em; text-align: center; white-space: nowrap; font-size: .95em; }
.box { position: relative; }
.dstrip .dc { position: relative; }
.dstrip .dc .kd { color: #c62828; font-weight: 700; font-family: Andika, sans-serif; position: absolute; left: 0; right: 0; top: 0; bottom: 0;
  text-align: center; line-height: var(--dsq); font-size: calc(var(--dsq) * .62); }
.choices .ch.kc, .ch.kc { border: 0.9mm solid #c62828 !important; border-radius: 50%; color: #c62828; }
.kcalc { display: block; color: #c62828; font: 700 15pt Andika, sans-serif; text-align: center; padding-top: 3mm; }
.cell { position: relative; }
.ktag { position: absolute; right: 2mm; bottom: 1.2mm; font: 700 7.5pt Andika, sans-serif; color: #c62828; background: #fff;
  padding: 0 1mm; z-index: 2; }
.knote { font: 8.5pt Andika, sans-serif; color: #c62828; text-align: center; margin-top: 1mm; }
"""


# ------------------------------------------------------------------ data
def load_json(p):
    return json.load(open(p, encoding='utf-8'))


_UM = _COV = _LIDX = None


def unit_map():
    global _UM
    if _UM is None: _UM = {u['id']: u for u in load_json(os.path.join(TEAM, 'unit_map.json'))['units']}
    return _UM


def coverage():
    global _COV
    if _COV is None: _COV = load_json(os.path.join(TEAM, 'coverage.json'))['rows']
    return _COV


def lesson_index():
    """(grade, normalized title) -> lesson entry (lessons/index.json), for 'reteach' links in the keys."""
    global _LIDX
    if _LIDX is None:
        _LIDX = {}
        for l in load_json(os.path.join(SITE, 'index.json'))['lessons']:
            _LIDX[(l['grade'], _norm(l['title']))] = l
    return _LIDX


def _norm(s):
    s = s.lower().replace('recognise', 'recognize')
    return re.sub(r'[^a-z0-9]', '', s)


def lesson_for(grade, step):
    return lesson_index().get((grade, _norm(step)))


def load_unit(path):
    spec = importlib.util.spec_from_file_location('tdef_' + os.path.basename(path)[:-3], path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.U


def all_units():
    out = {}
    for p in sorted(glob.glob(os.path.join(TESTS, 'defs', '*.py'))):
        if os.path.basename(p).startswith('_'): continue
        U = load_unit(p)
        out[U['unit']] = U
    return out


def gkey(uid):
    return uid.split('.')[0]


def slug(U):
    u = unit_map()[U['unit']]
    return f"{gkey(U['unit']).lower()}-" + re.sub(r'[^a-z0-9]+', '-', u['name'].lower()).strip('-')


def skill_of(U, it, units=None):
    """the blueprint skill of an item (a Ready item may name another unit's skill: 'G1.NBT.1:S2')."""
    sid = it['skill']
    if ':' in sid:
        uid, s = sid.split(':')
        V = (units or {}).get(uid)
        if V: return next((k for k in V['skills'] if k['id'] == s), None), V
        return None, None
    return next((k for k in U['skills'] if k['id'] == sid), None), U


def codes_of(U, it, units=None):
    c = ccss_of(U, it, units)
    return c.split() if c else []


def ccss_of(U, it, units=None):
    if it.get('ccss'): return it['ccss']
    sk, _ = skill_of(U, it, units)
    return sk['ccss'] if sk else None


def type_of(U, it, units=None):
    if it.get('type'): return it['type']
    sk, _ = skill_of(U, it, units)
    return sk.get('type') if sk else None


# ------------------------------------------------------------------ numbers in items and exam rows
NUM = re.compile(r'(?<![\d.])\d{1,3}(?:,\d{3})+(?:\.\d+)?|(?<![\d,.])\d+(?:\.\d+)?')


def _nums(text):
    return {n.replace(',', '') for n in NUM.findall(text or '')}


def item_text(it):
    """everything a student or the key sees: prompt, work, the words and numbers in the pictures, the answer."""
    t = ' '.join(str(it.get(k) or '') for k in ('prompt', 'work', 'svg'))
    labels = ' '.join(re.findall(r'<(?:text|tspan)\b[^>]*>([^<]*)', t))
    t = re.sub(r'<svg\b.*?</svg>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t) + ' ' + labels
    t = IT.strip_keys(t)
    return H.unescape(t) + ' ' + ' '.join(it.get('keys') or []) + ' ' + str(it.get('a') or '')


def item_numbers(it):
    return _nums(item_text(it))


def answer_numbers(it):
    return _nums(' '.join(it.get('keys') or []) + ' ' + ' '.join(it.get('circle') or []) + ' ' + str(it.get('a') or ''))


def _round(n):
    """a 'round' number: one nonzero digit (300, 4,000, 70,000) or a power of ten; these are place values, not items."""
    d = n.replace('.', '').lstrip('0')
    return len(d.rstrip('0')) <= 1


def exam_sets(row):
    """the number sets of one coverage.json row: each sub-item of 'numbers' (split at ; and at commas that are not
    thousands separators), each sentence of the example item, each parenthesis of the problem type. Returns
    (set, from_numbers_field) pairs; a single 1-digit number read from a sentence ("1 ten rod") is not a set."""
    sets = []
    for part in re.split(r';|,(?!\d{3}\b)', row.get('numbers') or ''):
        if re.search(r'\d\s*-\s*\d', part) and not re.search(r'\+|/', part): continue      # a range ("29-115")
        s = _nums(part)
        if s: sets.append((s, True))
    # "587,258,670,434" may be four numbers, not one: every comma-separated piece counts too (stricter is safe)
    for piece in re.split(r'[;,/+]', row.get('numbers') or ''):
        s = _nums(piece)
        if len(s) == 1 and len(next(iter(s))) >= 3: sets.append((s, True))
    ex = (row.get('example_item') or '')
    chunks = re.split(r'(?<=[.)])\s+(?=[A-Z])|\band\b|;', ex)
    for paren in re.findall(r'\(([^)]*)\)', row.get('problem_type') or ''):
        chunks += re.split(r';|,\s', paren)
    for chunk in chunks:
        s = _nums(chunk)
        if s and not (len(s) == 1 and len(next(iter(s))) == 1): sets.append((s, False))
    return sets


def exam_hits(it, typ, grades):
    """the exam rows an item repeats (see the module doc, 'exam'), among the exams of `grades`: the unit's grade
    (the exam the student sits next) and the grade of the item's own CCSS code (a Ready or review item)."""
    hits = []
    I = item_numbers(it); A = answer_numbers(it)
    for row in coverage():
        if row['grade'] not in grades: continue
        rid = f"{row['grade']} {row['domain']} Q{row['question']}"
        for S, _ in exam_sets(row):
            big = [n for n in S & I if len(n.replace('.', '')) >= 3 and not _round(n)]
            if big: hits.append((rid, f'shares {", ".join(sorted(big))}')); break
            if len(S) >= 2 and S <= I and not all(_round(n) or len(n) == 1 for n in S):
                hits.append((rid, f'contains the exam set {{{", ".join(sorted(S))}}}')); break
            if len(S) == 1 and S <= A and typ and typ == row.get('answer_format'):
                hits.append((rid, f'same format ({typ}) and answer {next(iter(S))}')); break
    return hits


GKEY = {0: 'K', 1: 'G1', 2: 'G2', 3: 'G3', 4: 'G4', 5: 'G5'}


# ------------------------------------------------------------------ the content gate
CCSS_RE = re.compile(r'^(K|[1-8])\.(CC|OA|NBT|NF|MD|G|NS|RP)\.[A-D]\.\d+(\.[a-z])?$')
VERBS = {'write', 'circle', 'draw', 'count', 'match', 'color', 'find', 'fill', 'round', 'explain', 'partition', 'use', 'look', 'order'}
MONEY_US = re.compile(r'[$¢]|\b(?:cents?|dollars?|penny|pennies|nickels?|dimes?)\b', re.I)


def code_grade(code):
    g = code.split('.')[0]
    return 0 if g == 'K' else int(g)


def supplements(uid):
    return [u for u in unit_map().values() if u.get('test_with') == uid]


def check_content(U, units):
    """the content gate for one unit: list of findings (level, where, rule, msg)."""
    F = []
    def add(level, where, rule, msg): F.append(dict(level=level, where=where, rule=rule, msg=msg))
    um = unit_map().get(U['unit'])
    if not um: add('FAIL', U['unit'], 'unit', 'not in unit_map.json'); return F
    g = gkey(U['unit']); gn = GRADE_NUM[g]
    need = set(um['ccss_grade'])
    need_post = need | {c for s in supplements(U['unit']) for c in s['ccss_grade'] if code_grade(c) == gn}
    # alignment rule: a unit test covers the unit's standards that its lessons teach by the test week (calendar);
    # a standard of a step the calendar teaches later is not tested here (WARN), nor any enrichment step's standard
    by = taught_by_test(U)
    for c in sorted(need_post - by): add('WARN', U['unit'], 'coverage', f'{c}: its lessons are taught after the assessment week (or are enrichment): not tested here')
    need, need_post = need & by, need_post & by
    skills = {k['id']: k for k in U['skills']}
    tests = [('pre', U.get('pre', [])), ('post', U.get('post', [])), ('diag', U.get('diag', []))]
    for name, its in tests:
        for i, it in enumerate(its):
            w = f'{U["unit"]} {name} {i + 1}'
            cs = codes_of(U, it, units)
            if not cs or not all(CCSS_RE.match(x) for x in cs): add('FAIL', w, 'ccss', f'no valid CCSS code ({cs!r})'); continue
            c = max(cs, key=code_grade); cg = code_grade(c)
            if cg > gn: add('FAIL', w, 'off-grade', f'{c} is above {g}')
            if it['part'] != 'ready' and cg < gn and name != 'diag': add('WARN', w, 'off-grade', f'{c} is below {g} (review item in {it["part"]})')
            if ':' not in it['skill'] and it['skill'] not in skills: add('FAIL', w, 'skill', f'unknown skill {it["skill"]}')
            txt = item_text(it)
            decs = re.findall(r'\d\.\d+', txt)
            if decs:
                places = max(len(d.split('.')[1]) for d in decs)
                if gn <= 3: add('FAIL', w, 'off-grade', f'decimal {decs[0]} before Grade 4')
                elif gn == 4 and places > 2: add('FAIL', w, 'off-grade', f'{decs[0]}: Grade 4 decimals stop at hundredths')
                elif gn == 5 and places > 3: add('FAIL', w, 'off-grade', f'{decs[0]}: Grade 5 decimals stop at thousandths')
            if '%' in txt or re.search(r'\bpercent', txt, re.I): add('FAIL', w, 'off-grade', 'percentages are Grade 6')
            if MONEY_US.search(txt): add('FAIL', w, 'language', 'US money words (QR and dh only)')
            vis = re.sub(r'<[^>]+>', ' ', IT.strip_keys(str(it.get('prompt', '')) + ' ' + re.sub(r'<svg\b.*?</svg>', ' ', str(it.get('work', '')), flags=re.S)))
            if re.search(r'(?<![\w/])\d+\s*/\s*\d+(?![\w/])', vis): add('FAIL', w, 'language', 'slash fraction (fractions are stacked)')
            for rid, why in exam_hits(it, type_of(U, it, units), {g} | {GKEY.get(code_grade(x), '') for x in cs}):
                add('FAIL', w, 'exam', f'repeats exam item {rid}: {why}')
            pr = re.sub(r'<[^>]+>', ' ', H.unescape(str(it.get('prompt', ''))))
            words = [x for x in re.findall(r"[A-Za-z][A-Za-z'-]*", pr)]
            lim = 18 if it['part'] == 'explain' else 12
            if len(words) > lim + 2: add('FAIL', w, 'language', f'prompt has {len(words)} words (12 or fewer)')
            elif len(words) > lim: add('WARN', w, 'language', f'prompt has {len(words)} words (12 or fewer)')
            first = (words[0].lower() if words else '')
            if first not in VERBS and not re.match(r'\s*(How many|What|Which|Is)\b', pr) and it['part'] != 'explain':
                add('WARN', w, 'language', f'prompt does not start with a command verb: "{pr.strip()[:40]}"')
            if not (it.get('keys') or it.get('circle') or it.get('a')): add('FAIL', w, 'key', 'no answer')
    # coverage
    for name, its, want in (('pre', U.get('pre', []), need), ('post', U.get('post', []), need_post)):
        got = {c for it in its if it['part'] != 'ready' for c in codes_of(U, it, units)}
        miss = sorted(want - got)
        if miss: add('FAIL', f'{U["unit"]} {name}', 'coverage', f'misses {", ".join(miss)}')
    # shape (counts per part)
    (r0, n0), (n1, e1) = SHAPE[g]
    cnt = lambda its, parts: sum(1 for it in its if it['part'] in parts)
    pre, post = U.get('pre', []), U.get('post', [])
    if (cnt(pre, {'ready'}), cnt(pre, {'new'})) != (r0, n0) or cnt(pre, {'exam', 'explain'}):
        add('FAIL', f'{U["unit"]} pre', 'shape', f'Ready {cnt(pre, {"ready"})} + New {cnt(pre, {"new"})}, want {r0} + {n0}')
    if cnt(post, {'new'}) != n1 or cnt(post, {'exam', 'explain'}) != e1 or cnt(post, {'ready'}):
        add('FAIL', f'{U["unit"]} post', 'shape', f'New {cnt(post, {"new"})} + Exam/Explain {cnt(post, {"exam", "explain"})}, want {n1} + {e1}')
    if gn >= 3 and cnt(post, {'explain'}) != 1: add('FAIL', f'{U["unit"]} post', 'shape', 'G3-G5 post-assessment needs one Explain item (the last)')
    if post and post[-1]['part'] != 'explain' and cnt(post, {'explain'}): add('FAIL', f'{U["unit"]} post', 'shape', 'the Explain item comes last')
    order = [p for p, *_ in PARTS]
    for name, its in (('pre', pre), ('post', post)):
        idx = [order.index(it['part']) for it in its]
        if idx != sorted(idx): add('FAIL', f'{U["unit"]} {name}', 'shape', 'parts out of order (Ready, New, Exam style, Explain)')
    sp = {it['skill'] for it in pre if it['part'] == 'new'}; so = {it['skill'] for it in post if it['part'] == 'new'}
    for s in sorted(sp ^ so): add('WARN', f'{U["unit"]}', 'shape', f'skill {s} is New in only one of pre / post')
    for k in U['skills']:
        if k.get('test') is False: continue
        if not any(it['skill'] == k['id'] for it in pre + post): add('WARN', U['unit'], 'shape', f'skill {k["id"]} ({k["name"]}) has no item')
    # every exam item of the unit is mirrored by a skill, and that skill is on the post-test
    rows = {f"{r['grade']} {r['domain']} Q{r['question']}" for r in coverage()}
    for ex in um.get('exam_items') or []:
        q = ex.split(':')[0]                                  # "NBT Q3"
        rid = f'{g} {q}'
        if rid not in rows: add('WARN', U['unit'], 'exam', f'{rid} not found in coverage.json'); continue
        sk = [k for k in U['skills'] if rid in (k.get('exam') or [])]
        if not sk: add('FAIL', U['unit'], 'exam', f'exam item {rid} has no skill in the blueprint'); continue
        # alignment rule: an exam item whose lessons are all taught after this unit (the calendar teaches them later,
        # before the domain exam) is not mirrored here; the unit that teaches it carries it
        wks = [wk for k in sk for _st, L, wk, pub in skill_lessons(U, k) if L and not L.get('enrichment') and wk]
        if wks and min(wks) > test_week(U['unit']):
            add('WARN', U['unit'], 'exam', f'exam item {rid}: taught in W{min(wks):02d}, after this unit: not on this assessment'); continue
        if not any(it['skill'] in {k['id'] for k in sk} for it in post):
            add('FAIL', U['unit'], 'exam', f'exam item {rid}: its skill is not on the post-assessment')
    for it in post:
        if it['part'] == 'exam' and not it.get('exam'): add('WARN', U['unit'], 'exam', 'an Exam style item names no exam row')
        if it.get('exam') and it['exam'] not in rows: add('FAIL', U['unit'], 'exam', f'{it["exam"]} is not a coverage.json row')
    # forms: one skill's items never repeat a number set across forms
    seen = {}
    for name, its in tests:
        for i, it in enumerate(its):
            ns = frozenset(n for n in item_numbers(it) if not _round(n) and len(n) > 1)
            if not ns: continue
            key = (it['skill'], ns)
            if key in seen and seen[key][0] != name:
                add('FAIL', f'{U["unit"]} {name} {i + 1}', 'forms', f'same numbers as {seen[key][0]} {seen[key][1]} (skill {it["skill"]})')
            seen.setdefault(key, (name, i + 1))
    F += check_alignment(U, units)
    return F


# ------------------------------------------------------------------ alignment (Tim, 27 Nov)
# "all off grade level material must be moved into enrichment and cannot be tested" and "make sure that our testing
# is in accordance with the actual curriculum including the CCSS builds and our CCSS standards" (UNIT_TEST_DESIGN.md,
# Alignment rule). Every item is traced three ways:
#   curriculum   its skill's steps are published, on-grade lessons (never L['enrichment']), in that unit (New items) or
#                an earlier unit / grade (Ready items), on the calendar (schedule.json) before the test (unit's last week)
#   progression  no item assumes a later standard: an item's grade-level code is taught in a unit of that grade that
#                starts by the test week; diagnostic rungs never go above their rung's grade
#   standards    every code is in the school's standards list for its grade (window.CURRICULUM.standards, the
#                Awsaj CCSS standards the domain exams use); the unit's own codes are in that list too
_DEFS = _SCH = _STD = None


def _lnorm(s):
    s = _norm(s or '')
    return re.sub(r'(centi|milli|kilo)?meter', lambda m: (m.group(1) or '') + 'metre', s)


def lesson_defs():
    """(grade, normalized title) -> the lesson def (lessons.LESSONS), for enrichment and the lesson id."""
    global _DEFS
    if _DEFS is None:
        import lessons as LS
        gid = {'PK4': 'PK', 'Kindergarten': 'K', 'Grade 1': 'G1', 'Grade 2': 'G2', 'Grade 3': 'G3', 'Grade 4': 'G4', 'Grade 5': 'G5'}
        _DEFS = {}
        for L in LS.LESSONS:
            _DEFS.setdefault((gid.get(L['grade'], L['grade']), _lnorm(L['title'])), L)
    return _DEFS


def schedule_weeks(g):
    """{normalized step title: first week number} on the grade's calendar (standard track, schedule.json)."""
    global _SCH
    if _SCH is None:
        S = load_json(os.path.join(B, 'schedule.json'))['grades']
        _SCH = {gg: {} for gg in S}
        for gg, steps in S.items():
            for wk, n, _c in steps: _SCH[gg].setdefault(_lnorm(n), wk)
    return _SCH.get(g, {})


def school_standards():
    """{grade: set of codes} from the site's standards list (window.CURRICULUM.standards in index.html)."""
    global _STD
    if _STD is None:
        import base64, gzip
        s = open(os.path.join(os.path.dirname(SITE), 'index.html'), encoding='utf-8').read()
        m = re.search(r'<script id="__data"[^>]*>(.*?)</script>', s, re.S)
        D = json.loads(gzip.decompress(base64.b64decode(m.group(1).strip())))
        _STD = {}
        for c in D['CURRICULUM']['standards']:
            _STD.setdefault(GKEY.get(code_grade(c), 'PK'), set()).add(c)
    return _STD


def base_code(c):
    """5.NBT.A.3.A / 3.NF.A.3b / 3.NF.A.3.d -> the standard (5.NBT.A.3, 3.NF.A.3)."""
    return re.sub(r'(\.[A-Da-d]|[a-d])$', '', c) if re.match(r'^(K|\d)\.[A-Z]+\.[A-D]\.\d+', c) else c


def skill_lessons(V, sk):
    """the lessons that teach a skill: [(step title, def or None, first week or None, published)]."""
    g = gkey(V['unit']); out = []
    for st in sk.get('steps') or []:
        L = lesson_defs().get((g, _lnorm(st)))
        pub = bool(L) and os.path.isfile(os.path.join(SITE, lesson_slug(L), 'index.html'))
        out.append((st, L, schedule_weeks(g).get(_lnorm(st)), pub))
    return out


def lesson_slug(L):
    if L.get('slug'): return L['slug']
    gid = {'PK4': 'PK', 'Kindergarten': 'K'}.get(L['grade'], L['grade'].replace('Grade ', 'G'))
    return gid.lower() + '-' + re.sub(r'[^a-z0-9]+', '-', re.sub(r'(\d),(\d)', r'\1\2', L['title'].lower())).strip('-')


def test_week(uid):
    """the week the post-test is given: the end of the unit or of the supplement units tested with it (test_with)."""
    um = unit_map()[uid]
    return max([int(um['weeks'][1][1:])] + [int(x['weeks'][1][1:]) for x in supplements(uid)])


def taught_by_test(U):
    """the grade-level codes of the unit's (and its supplements') on-grade steps scheduled by the test week."""
    um = unit_map()[U['unit']]; g = gkey(U['unit']); gn = GRADE_NUM[g]; wt = test_week(U['unit'])
    names = {_lnorm(t) for t in um.get('step_titles') or []} | {_lnorm(t) for x in supplements(U['unit']) for t in x.get('step_titles') or []}
    out = set()
    for wk, n, cs in load_json(os.path.join(B, 'schedule.json'))['grades'].get(g, []):
        if _lnorm(n) not in names or wk > wt: continue
        L = lesson_defs().get((g, _lnorm(n)))
        if L and L.get('enrichment'): continue
        out |= {c for c in cs or [] if CCSS_RE.match(c) and code_grade(c) == gn}
    return out


def units_teaching(code, g):
    """first week of the earliest unit of grade g whose grade-level codes include code (None: no unit teaches it)."""
    ws = [int(u['weeks'][0][1:]) for u in unit_map().values() if u['grade'] == g and code in {base_code(c) for c in u['ccss_grade']}]
    return min(ws) if ws else None


def check_alignment(U, units):
    F = []
    def add(level, where, rule, msg): F.append(dict(level=level, where=where, rule=rule, msg=msg))
    um = unit_map().get(U['unit'])
    if not um: return F
    g = gkey(U['unit']); gn = GRADE_NUM[g]
    w0, w1 = int(um['weeks'][0][1:]), test_week(U['unit'])
    steps_here = {_lnorm(s) for s in um.get('step_titles') or []} | {_lnorm(s) for x in supplements(U['unit']) for s in x.get('step_titles') or []}
    std = school_standards()
    for c in um.get('ccss_grade') or []:
        if base_code(c) not in std.get(g, set()) and c not in std.get(g, set()):
            add('WARN', U['unit'], 'standards', f'unit code {c} is not in the school standards list for {g}')
    used = {it['skill'] for _, its in (('pre', U.get('pre', [])), ('post', U.get('post', [])), ('diag', U.get('diag', []))) for it in its}
    # the skills behind the items: each needs a published, on-grade lesson on the calendar before the test
    checked = set()
    for sid in sorted(used):
        sk, V = skill_of(U, {'skill': sid}, units)
        if not sk or not V or (V['unit'], sk['id']) in checked: continue
        checked.add((V['unit'], sk['id']))
        vu = unit_map().get(V['unit']) or um
        vg = gkey(V['unit']); vend = int(vu['weeks'][1][1:])
        where = f'{U["unit"]} skill {sid}'
        ls = skill_lessons(V, sk)
        if not ls: add('FAIL', where, 'curriculum', f'{sk["name"]}: no teaching lesson (steps) named'); continue
        good = []
        for st, L, wk, pub in ls:
            if L and L.get('enrichment'):
                add('FAIL', where, 'enrichment', f'"{st}" ({L["id"]}) is an enrichment lesson (beyond the grade CCSS): never tested')
                continue
            if not L: add('FAIL', where, 'curriculum', f'"{st}": no lesson built'); continue
            if not pub: add('FAIL', where, 'curriculum', f'"{st}" ({L["id"]}): lesson not published (no page)'); continue
            if wk is None: add('FAIL', where, 'curriculum', f'"{st}" ({L["id"]}): not on the {vg} calendar'); continue
            if V['unit'] == U['unit'] and _lnorm(st) not in steps_here:
                add('WARN', where, 'curriculum', f'"{st}" is not a step of {U["unit"]} (Units tab)')
            if V['unit'] == U['unit'] and wk > w1:
                add('FAIL', where, 'curriculum', f'"{st}" is taught in W{wk:02d}, after the unit (W{w0:02d}-W{w1:02d})'); continue
            if V['unit'] != U['unit'] and GRADE_NUM[vg] == gn and wk > w0:
                add('FAIL', where, 'curriculum', f'Ready skill "{st}" is taught in W{wk:02d}, after this unit starts (W{w0:02d})'); continue
            good.append(L['id'])
        if not good: add('FAIL', where, 'curriculum', f'{sk["name"]}: no published on-grade lesson teaches it before the assessment')
    for name, its in (('pre', U.get('pre', [])), ('post', U.get('post', [])), ('diag', U.get('diag', []))):
        for i, it in enumerate(its):
            w = f'{U["unit"]} {name} {i + 1}'
            for c in codes_of(U, it, units):
                if not CCSS_RE.match(c): continue
                cgk = GKEY.get(code_grade(c))
                if cgk and base_code(c) not in std.get(cgk, set()) and c not in std.get(cgk, set()):
                    add('FAIL', w, 'standards', f'{c} is not in the school standards list for {cgk}')
                if code_grade(c) == gn:
                    first = units_teaching(base_code(c), g)
                    if first is None: add('WARN', w, 'progression', f'{c}: no {g} unit lists it (unit_map ccss_grade)')
                    elif first > w1: add('FAIL', w, 'progression', f'{c} is first taught in W{first:02d}, after this assessment (W{w1:02d})')
    return F


def alignment_rows(U, units):
    """the coverage report of one unit: [(standard, [(lesson id, week)], [items])], taught-but-untested, tested-but-not-taught."""
    um = unit_map()[U['unit']]; g = gkey(U['unit']); gn = GRADE_NUM[g]
    w1 = test_week(U['unit'])
    std = school_standards().get(g, set())
    sch = load_json(os.path.join(B, 'schedule.json'))['grades'].get(g, [])
    taught = {}
    for st in (um.get('step_titles') or []) + [t for x in supplements(U['unit']) for t in x.get('step_titles') or []]:
        L = lesson_defs().get((g, _lnorm(st)))
        if not L or L.get('enrichment'): continue
        hits = [(wk, c) for wk, n, c in sch if _lnorm(n) == _lnorm(st)]
        if not hits: continue
        wk = hits[0][0]
        for c in hits[0][1] or []:
            if code_grade(c) == gn: taught.setdefault(base_code(c), []).append((L['id'], wk))
    tested = {}
    for name, its in (('pre', U.get('pre', [])), ('post', U.get('post', [])), ('diag', U.get('diag', []))):
        for i, it in enumerate(its):
            for c in codes_of(U, it, units):
                if CCSS_RE.match(c) and code_grade(c) == gn: tested.setdefault(base_code(c), []).append(f'{name} {i + 1}')
    rows = [(c, taught.get(c, []), tested.get(c, [])) for c in sorted(set(taught) | set(tested))]
    untested = [c for c in sorted(taught) if c not in tested]
    untaught = [c for c in sorted(tested) if c not in taught and not any(
        lw <= w1 for u in unit_map().values() if u['grade'] == g and c in {base_code(x) for x in u['ccss_grade']} for lw in [int(u['weeks'][0][1:])])]
    return rows, untested, untaught, std


def write_alignment(units, path=None):
    path = path or os.path.join(SITE, 'tests', 'ALIGNMENT.md')
    out = ['# Unit assessment alignment (place value pilot)', '',
           'Built by `lessons/_kit/render_test.py` (Alignment rule, UNIT_TEST_DESIGN.md; Tim, 27 Nov). Per unit: each '
           'grade-level standard -> the on-grade lessons of the unit that teach it (lesson id, calendar week) -> the assessment '
           'items that assess it (pre / post / diag item number). Enrichment lessons (beyond the grade CCSS) are never '
           'teaching lessons here and never tested. Gaps both ways are listed under each table.', '']
    for uid, U in sorted(units.items(), key=lambda kv: (GRADE_NUM[gkey(kv[0])], kv[0])):
        if uid not in unit_map(): continue
        um = unit_map()[uid]
        rows, untested, untaught, std = alignment_rows(U, units)
        out += [f'## {uid} {um["name"]} ({um["weeks"][0]}-{um["weeks"][1]})' + ('' if U.get('pre') else ' - blueprint only, no test'), '',
                '| Standard | In school list | Teaching lessons (week) | Items |', '|---|---|---|---|']
        for c, ls, its in rows:
            out.append(f'| {c} | {"yes" if c in std else "NO"} | ' + (', '.join(f'`{i}` (W{w:02d})' for i, w in ls) or '-') + ' | ' + (', '.join(its) or '-') + ' |')
        out += ['', '- Taught but not tested: ' + (', '.join(untested) or 'none'),
                '- Tested but not taught (no unit of the grade teaches it by the assessment week): ' + (', '.join(untaught) or 'none')]
        nt = U.get('not_tested') or []
        if nt: out.append('- Not tested on purpose: ' + '; '.join(f'{a} ({b})' for a, b in nt))
        out.append('')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    return path


# ------------------------------------------------------------------ HTML (render_sheet2 blocks, our header)
def _grade_body(g):
    return f'fillg {R2.GRADE_SCALE.get(GRADE_NAME[g], "g4")}'


def item_cell(it, n, idx, key=False, ktag=''):
    p = {k: v for k, v in it.items() if k in ('prompt', 'svg', 'work', 'a', 'wide', 'calc', 'multistep', 'img', 'h')}
    p['prompt'] = IT.strip_keys(p.get('prompt', ''))
    w = p.get('work', '') or ''
    if re.search(r'\(\d+, \d+\)', p['prompt']): p.setdefault('multistep', False)     # points on a graph are not numbers to work with: no grid paper, the graph takes the room
    if key: w = w.replace('<span class="ch">⟦c⟧', '<span class="ch kc">')
    p['work'] = IT.strip_keys(w)
    c = R2._cell(p, n, 'youdo')
    c = R2._tag(c, f'youdo-{idx}')
    if key:
        if ktag: c = re.sub(r'(<span class="num">[^<]*</span>)', lambda m: m.group(1) + f'<span class="ktag">{ktag}</span>', c, count=1)
    return c


def fill_key(c, it):
    """write the answers (red) into the boxes, digit strips and calculation grids of one cell."""
    keys = list(it.get('keys') or [])
    if '<span class="box' not in c and 'calcA' not in c[:400] and 'ch kc' not in c:
        return re.sub(r'(<span class="prompt">.*?</span></div>)', lambda m: m.group(1) + f'<div class="knote">{it.get("a", "")}</div>', c, count=1, flags=re.S)
    if 'calcA' in c[:400]:
        k = iter(keys or [it.get('a', '')])
        return re.sub(r'<div class="cgrid"></div>', lambda m: f'<div class="cgrid"><span class="kcalc">{next(k, "")}</span></div>', c)
    out, i, k = [], 0, iter(keys)
    while True:
        j = c.find('<span class="box', i)
        if j < 0: out.append(c[i:]); break
        out.append(c[i:j])
        tag_end = c.index('>', j) + 1
        tag = c[j:tag_end]
        ans = next(k, '')
        if 'dstrip' in tag:
            depth, m_end = 1, tag_end
            for t in re.finditer(r'<span\b[^>]*>|</span>', c[tag_end:]):
                depth += 1 if t.group().startswith('<span') else -1
                if depth == 0: m_end = tag_end + t.end(); break
            inner = c[tag_end:m_end - len('</span>')]
            digits = iter([d for d in ans if d.isdigit()])
            inner = re.sub(r'<span class="dc"></span>', lambda m: f'<span class="dc"><span class="kd">{next(digits, "")}</span></span>', inner)
            out.append(tag + inner + '</span>'); i = m_end
        else:
            close = c.index('</span>', tag_end)
            fs = '' if len(ans) <= 6 else f' style="font-size:{max(.45, 6 / len(ans)):.2f}em"'
            out.append(tag + f'<span class="kan"{fs}>{ans}</span>' + c[tag_end:close] + '</span>'); i = close + len('</span>')
    return ''.join(out)


def fill_block(html, its):
    """the key: each item's answers into its own cell (cells are found by their data-q="youdo-<i>")."""
    marks = [(m.start(), int(m.group(1))) for m in re.finditer(r'<div data-q="youdo-(\d+)"', html)]
    if not marks: return html
    out = [html[:marks[0][0]]]
    for k, (pos, i) in enumerate(marks):
        end = marks[k + 1][0] if k + 1 < len(marks) else len(html)
        out.append(fill_key(html[pos:end], its[i]))
    return ''.join(out)


WIDE_AR = 2.0          # QC 15 Dec: a picture at least twice as wide as tall (number line, ruler, track, bar model)
DETAIL_MIN = 48        # mm: the least height of a picture with fine detail to count or read (clock, grid, counters)


def _svg_heads(c):
    """(head tag, whole svg) of each outer picture of a cell, choices left out (a picture choice is small on purpose)."""
    out, i = [], 0
    while True:
        j = c.find('<svg', i)
        if j < 0: return out
        depth, k = 0, None
        for t in re.finditer(r'<svg\b|</svg>', c[j:]):
            depth += 1 if t.group() == '<svg' else -1
            if depth == 0: k = j + t.end(); break
        if k is None: return out
        before = c[:j]
        in_choice = before.rfind('<span class="ch') > max(before.rfind('</span>'), before.rfind('<div'))
        if not in_choice: out.append((c[j:c.index('>', j) + 1], c[j:k], j))
        i = k


def _ar(head):
    vb = re.search(r'viewBox="\s*[-0-9.]+[ ,]+[-0-9.]+[ ,]+([0-9.]+)[ ,]+([0-9.]+)"', head)
    return float(vb.group(1)) / float(vb.group(2)) if vb and float(vb.group(2)) else None


def _detail(svg):
    """a picture students must count or read closely: many marks (a hundredths grid, counters, a ruler, base-ten
    blocks) or a clock face (a circle and 12 numbers)."""
    n = len(re.findall(r'<(?:rect|circle|line|text|path|polygon|ellipse|polyline)\b', svg))
    nt = len(re.findall(r'<text\b', svg))
    clock = '<circle' in svg and nt >= 12 and abs((_ar(svg[:svg.index('>') + 1]) or 0) - 1) < .25
    return n >= 60 or clock


def wide_pic(c):
    """QC 15 Dec: a cell whose picture is wide (a number line, ruler, track or bar model) prints full width, so the
    picture is not shrunk to half the page to be read."""
    if 'calcA' in c[:300]: return False
    for head, svg, _ in _svg_heads(c):
        ar = _ar(head)
        if ar and ar >= WIDE_AR and len(re.findall(r'<(?:rect|circle|line|text|path|polygon|ellipse|polyline)\b', svg)) >= 4: return True
    for m in re.finditer(r'<img\b[^>]*src="([^"]+)"', c):
        ar = RW._img_ar(m.group(1))
        if ar and ar >= WIDE_AR + .2: return True
    return False


PIC_MIN = 30           # mm: the least height of any problem picture (a packed page shrank them to 1.5 cm)


PIC_MIN_YOUNG = 38     # mm: PK4 to Grade 2 (big type, pictures to count)


def detail_min(c, mm=DETAIL_MIN, least=PIC_MIN):
    """a picture gets a least height (PIC_MIN; DETAIL_MIN with fine detail), so a full page never shrinks it until
    it cannot be read: the problem moves to the next page instead."""
    out, last = [], 0
    for head, svg, j in _svg_heads(c):
        if 'min-height' in head: continue
        if c.rfind('<div class="vis', 0, j) <= c.rfind('</div>', 0, j): continue      # a picture in a problem's picture box only
        ar = _ar(head) or 1
        h = min(mm if _detail(svg) else least, 170 / ar)
        out.append(c[last:j]); out.append(head[:-1] + f' style="min-height:{h:.1f}mm">' if ' style="' not in head else
                                          head.replace(' style="', f' style="min-height:{h:.1f}mm;', 1))
        last = j + len(head)
    out.append(c[last:])
    return ''.join(out)


def one_line_compare(c, avail):
    """a comparison ("4,530 − 717 [ ] 4,530 − 2,380") stays on one line: the type shrinks (to 60% at most) so both
    sides fit beside the box, and the line never wraps under it (QC 15 Dec, AS placement Q18)."""
    def fix(m):
        inner = m.group(4)
        if inner.count('<span class="box') != 1: return m.group(0)
        i = inner.index('<span class="box')
        left, right = R2._text(inner[:i]).strip(), R2._text(inner[i:]).strip()
        if '=' in left + right or not re.search(r'\d', left) or not re.search(r'\d', right): return m.group(0)
        if not re.search(r'[+\u2212×÷-]', left + right): return m.group(0)         # two expressions, not "6 [ ] 7"
        f = float(m.group(2))
        bw = re.search(r'width:max\(([0-9.]+)em', inner)
        em = R2._em(left) + R2._em(right) + (float(bw.group(1)) if bw else 3.3) + 1.2
        f2 = max(f * .6, min(f, (avail - 4) / em))
        return f'{m.group(1)}font-size:{f2:.2f}mm;white-space:nowrap{m.group(3)}{inner}</p>'
    return re.sub(r'(<p class="ans frame" style=")font-size:([0-9.]+)mm(">)((?:(?!</p>).)*)</p>', fix, c, flags=re.S)


ORDER_Q = re.compile(r'\b(?:order|ordered)\b|\b(?:from|start with) the (?:shortest|longest|smallest|greatest|least|most|tallest|lightest|heaviest)\b', re.I)


def equal_boxes(c):
    """an ordering question: its answer boxes are all one width, plain boxes, not one square per digit (the number of
    squares showed the order: QC 15 Dec, g2-length-and-perimeter post 4)."""
    pr = re.search(r'<span class="prompt">(.*?)</span></div>', c, re.S)
    if not pr or not ORDER_Q.search(R2._text(pr.group(1))): return c
    def frame(m):
        p = m.group(0)
        strips = [(x.start(), _span_close(p, x.start()), x) for x in re.finditer(r'<span class="box dstrip"([^>]*)>', p)]
        if len(strips) < 2: return p
        ws = [float(re.search(r'width:([0-9.]+)mm', x.group(1)).group(1)) for _, _, x in strips if re.search(r'width:([0-9.]+)mm', x.group(1))]
        hs = [float(re.search(r'height:([0-9.]+)mm', x.group(1)).group(1)) for _, _, x in strips if re.search(r'height:([0-9.]+)mm', x.group(1))]
        if not ws or not hs: return p
        Hh = max(max(hs), R2.ANS_H.get(R2.GRADE, 15))          # a plain box: the grade's answer box height
        W = max(max(ws), 1.6 * Hh)
        out, last = [], 0
        for a, b, x in strips:
            an = re.search(r'data-an="([^"]*)"', x.group(1))
            out.append(p[last:a]); last = b
            out.append(f'<span class="box obox"{f" data-an={chr(34)}{an.group(1)}{chr(34)}" if an else ""} '
                       f'style="display:inline-block;vertical-align:middle;box-sizing:border-box;width:{W:.2f}mm;height:{Hh:.2f}mm"></span>')
        out.append(p[last:])
        return ''.join(out)
    return re.sub(r'<p class="ans frame"[^>]*>(?:(?!</p>).)*</p>', frame, c, flags=re.S)


def _span_close(h, start):
    depth = 0
    for t in re.finditer(r'<span\b[^>]*>|</span>', h[start:]):
        depth += 1 if t.group().startswith('<span') else -1
        if depth == 0: return start + t.end()
    return len(h)


def rows_of(cells, G_, per=2):
    """render_sheet2.build_html's rows(): pairs of half cells; a cell that needs the width gets a row of its own."""
    out, pend = [], []
    for c in cells:
        c = detail_min(R2.flatten_svgs(c), least=PIC_MIN_YOUNG if G_ in ('PK4', 'Kindergarten', 'Grade 1', 'Grade 2') else PIC_MIN)
        half, fits = R2._answers(c, G_, 84)
        if not R2.FULL.match(c) and (not fits or wide_pic(c) or R2._needs_full(R2._num_space(c, G_), G_)):
            c = re.sub(r'class="((?:hasgrid )?)cell\b', r'class="\1cell full', c, count=1)
        if R2.FULL.match(c):
            if pend: out.append(pend); pend = []
            sl = R2.side_lines(c)
            out.append([equal_boxes(one_line_compare(R2._num_space(sl if sl else R2._answers(c, G_, 164)[0], G_, avail=100 if sl else 172, hmax=64), 100 if sl else 168))])
        else:
            pend.append(equal_boxes(one_line_compare(R2._num_space(half, G_, avail=84, hmax=60), 80)))
            if len(pend) == per: out.append(pend); pend = []
    if pend: out.append(pend)
    return [f'<div class="row">{"".join(r)}</div>' for r in out]


def build_html(U, its, title, sub, foot_txt, key=False, units=None, score=True, notes_tag=True, rung=None):
    """a test (or one diagnostic rung) as a render_sheet2 page: header template, pool of blocks."""
    g = gkey(U['unit']); G_ = GRADE_NAME[g]
    R2.GRADE = G_; R2.MSTEP_COMPACT = False
    css = re.sub(r'@page\s*\{.*?\}\s*\}', '', RS.css(R2.STYLE), flags=re.S)
    chip = f'<span class="gchip" style="background:{GRADE_COLOR[g]}">{G_}</span>'
    head = (f'<div class="hdr"><div>Name: <span style="width:70mm">&nbsp;</span></div><div>Class: <span style="width:22mm">&nbsp;</span></div>'
            f'<div>Date: <span style="width:30mm">&nbsp;</span></div></div>'
            f'<div class="title" style="border-bottom-color:{GRADE_COLOR[g]}">{chip}{title}{" · ANSWER KEY" if key else ""}<small>{sub}</small></div>')
    foot = f'<span>{foot_txt}</span>'
    blocks = []
    def blk(inner, grow=False, newpage=False):
        inner = R2._num_space(inner, G_, 1, 180)
        inner = RH.stack_fracs(R2.flatten_svgs(R2.flexcells(inner)))
        inner = R2._cap_minh(inner)
        blocks.append(f'<div class="blk{" grow" if grow else ""}"{" data-newpage=\"1\"" if newpage else ""}>{inner}</div>')
    if score:
        parts = []
        for pk, pname, _ in PARTS:
            pts = sum(it.get('points', 1) for it in its if it['part'] == pk)
            if pts: parts.append(f'<span class="sc"><b>{pname}</b> <span class="sbox"></span>/ {pts}</span>')
        tot = sum(it.get('points', 1) for it in its)
        parts.append(f'<span class="sc"><b>Total</b> <span class="sbox"></span>/ {tot}</span>')
        ra = '<span class="ra">Teacher reads every item aloud.</span>' if g in READ_ALOUD else '<span class="ra">You may ask for any item to be read aloud.</span>'
        blk(f'<div class="scorestrip">{"".join(parts)}{ra}</div>')
    n = 0
    its_n = [it for pk, _, _ in PARTS for it in its if it['part'] == pk]
    for pk, pname, hint in PARTS:
        cells = []
        for it in its:
            if it['part'] != pk: continue
            tag = ''
            if key:
                sk, V = skill_of(U, it, units)
                tag = f'{ccss_of(U, it, units)} · {it["skill"].split(":")[-1]}{" · ★" * 0}{"★" * it.get("stars", 1) if it["part"] != "ready" else ""}'
            cells.append(item_cell(it, n + 1, n, key, tag)); n += 1
        if not cells: continue
        rs = rows_of(cells, G_)
        if key: rs = [fill_block(r, its_n) for r in rs]
        bar = (f'<div class="bar sec-ready">{rung}</div>' if rung else
               f'<div class="bar sec-{pk}">{pname}<span class="hint">{hint}</span></div>')
        blk(bar + rs[0], grow=True)
        for r in rs[1:]: blk(r, grow=True)
    body_cls = _grade_body(g)
    style = css + R2.LAYOUT_CSS + R2.GRADE_CSS + RH.FRAC_CSS + R2.FRAC_SHEET_CSS + TEST_CSS
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{style}</style></head><body class="{body_cls}">'
            f'<template id="headTpl">{head}</template><template id="footTpl">{foot}</template>'
            f'<div id="pages"></div><div id="pool">{"".join(blocks)}</div><script>{R2.PAGINATE_JS}</script></body></html>')


def _parts_from_html(h):
    """render_sheet_weasy._parts for our HTML (the same steps, without render_sheet2.build_html)."""
    h = RW._paint_order(RW._chrome_borders(h))
    css = RW._between(h, '<style>', '</style>')
    bc = re.search(r'<body class="([^"]*)"', h)
    css = f'/*bodyclass:{bc.group(1) if bc else ""}*/' + css
    css = css.replace('body[data-level=', 'div[data-level=')
    css = re.sub(r'body\.([\w-]+)\[data-level', r'body.\1 div[data-level', css)
    css += RW._row_css(css)
    head = RW._between(h, '<template id="headTpl">', '</template>')
    foot = RW._between(h, '<template id="footTpl">', '</template>')
    pool = h[h.index('<div id="pool">') + len('<div id="pool">'):h.rindex('</div><script>')]
    blocks = RW._top_divs(pool)
    k = [0]
    def tag(m):
        k[0] += 1; return f'{m.group(1)} data-wp="{k[0]}"'
    blocks = [re.sub(r'(<(?:svg|img))\b', tag, b) for b in blocks]
    blocks = [b.replace('<div ', f'<div data-bi="{i}" ', 1) for i, b in enumerate(blocks)]
    return css, head, foot, blocks


def balance(M, pages, h):
    """QC 15 Dec: no lone question on a mostly empty last page. A last page with one question that fits on the page
    before goes back onto it; else blocks move from the page before onto the last page while that evens the two."""
    if len(pages) < 2: return pages
    newp = lambda j: bool(re.match(r'<div[^>]*data-newpage="1"', M.blocks[j]))
    load = lambda p: sum(h(j) for j in p)
    prev, last = pages[-2], pages[-1]
    if sum(M.nprob[j] for j in last) <= 1 and not newp(last[0]) and load(prev) + load(last) <= M.cap + 1 and \
            sum(M.nprob[j] for j in prev + last) <= 6:
        prev.extend(last); pages.pop(); return pages
    while len(prev) > 1 and not newp(last[0]):
        j = prev[-1]
        if j == M.p1 or not 0 < h(j) < load(prev) - load(last) or load(last) + h(j) > M.cap + 1: break
        if sum(M.nprob[x] for x in last) + M.nprob[j] > 6: break
        prev.pop(); last.insert(0, j)
    return pages


def print_pair(student_html, key_html, cap, pdf, key_pdf, fc, design=None):
    """plan the student pages once, then print the student test and its key on the same page plan."""
    from weasyprint.document import Document
    written = {}
    orig = Document.write_pdf
    def keep(self, target=None, *a, **kw):
        written[target] = self
        return orig(self, target, *a, **kw)
    Document.write_pdf = keep
    try:
        M = RW.Measure(*_parts_from_html(student_html), fc, {})
        M.half_exit = False
        level, t, pages, over = RW._plan(M, design or cap)
        pages = balance(M, pages, M.height(level, t))
        rep = RW._print(M, level, t, pages, fc, pdf)
        rep.update(cap=cap, planned=len(pages), over=over)
        krep = None
        if key_html:
            Mk = RW.Measure(*_parts_from_html(key_html), fc, {})
            Mk.half_exit = False
            Mk.run([(level, t, list(range(len(Mk.blocks))))], cap=True)
            krep = RW._print(Mk, level, t, pages, fc, key_pdf)
    finally:
        Document.write_pdf = orig
    return rep, krep, written.get(pdf), written.get(key_pdf)


# ------------------------------------------------------------------ key notes (teacher table + class record)
NOTES_CSS = """
@page { size: A4 landscape; margin: 10mm 10mm 10mm 10mm; @bottom-right { content: "Key page " counter(page); font: 7.5pt Andika, sans-serif; color: #777; } @bottom-center { content: "© 2027 Cultivating the Digital"; font: 6pt Arial, "Liberation Sans", sans-serif; color: #666; } }
body { font-family: Andika, 'DejaVu Sans', sans-serif; font-size: 9pt; color: #111; margin: 0; }
h1 { font-family: Lexend, sans-serif; font-size: 14pt; margin: 0 0 1mm; } h1 small { font: 400 9.5pt Andika, sans-serif; color: #555; margin-left: 3mm; }
h2 { font-family: Lexend, sans-serif; font-size: 11pt; margin: 3mm 0 1mm; color: #1f4e8c; }
p.lead { margin: 0 0 2mm; font-size: 9.5pt; }
table.kt { width: 100%; border-collapse: collapse; table-layout: fixed; }
table.kt th { background: #1f4e8c; color: #fff; font: 700 8.5pt Lexend, sans-serif; text-align: left; padding: 1.2mm 1.5mm; }
table.kt td { border-bottom: 0.8px solid #c9d3de; padding: 1.2mm 1.5mm; vertical-align: top; }
table.kt tr { break-inside: avoid; }
td.ans { color: #c62828; font-weight: 700; } td.n { font-weight: 700; text-align: center; }
.pt { display: inline-block; color: #fff; font: 700 7.5pt Lexend, sans-serif; border-radius: 1.5mm; padding: 0.2mm 1.5mm; }
.sfrac { display: inline-block; vertical-align: middle; text-align: center; line-height: 1.05; margin: 0 .08em; }
.sfrac > .fn { display: block; border-bottom: 1px solid currentColor; padding: 0 .1em; } .sfrac > .fd { display: block; padding: 0 .1em; }
table.rec { width: 100%; border-collapse: collapse; table-layout: fixed; margin-top: 2mm; }
table.rec th, table.rec td { border: 0.8px solid #8895a3; height: 7.2mm; text-align: center; font-size: 8pt; padding: 0; }
table.rec th { background: #eef2f7; font-family: Lexend, sans-serif; }
table.rec td.nm, table.rec th.nm { width: 34mm; text-align: left; padding-left: 1.5mm; }
ul.rules { margin: 1mm 0 2mm 5mm; padding: 0; } ul.rules li { margin: 0.6mm 0; }
.pg { break-before: page; }
a { color: #1f4e8c; }
"""


def _font_faces():
    return re.search(r'(@font-face.*@font-face[^}]*\})', RS.css(R2.STYLE), re.S).group(1)


def lesson_cell(U, it, units):
    sk, V = skill_of(U, it, units)
    if not sk: return ''
    grade = gkey(V['unit'])
    links = []
    for st in sk.get('steps', []):
        l = lesson_for(grade, st)
        if l: links.append(f'<a href="../../{l["path"].split("lessons/", 1)[1]}">{H.escape(l["title"])}</a>')
        else: links.append(f'{H.escape(st)} <i>(lesson not built yet)</i>')
    return '; '.join(links)


def notes_html(U, which, its, title, units, extra=''):
    g = gkey(U['unit'])
    rows = []
    for n, it in enumerate(its, 1):
        sk, V = skill_of(U, it, units)
        pc = PART_COLOR[it['part']]
        pname = dict((p, nm) for p, nm, _ in PARTS)[it['part']]
        stars = '★' * it.get('stars', 1) if it['part'] != 'ready' else '·'
        skn = (sk['name'] if sk else it['skill']) + (f' <i>({V["unit"]})</i>' if V is not U and V else '')
        right = H.escape(it.get('accept') or 'The answer shown.') if it.get('accept') else 'The answer shown.'
        if it.get('points', 1) == 2:
            right = (it.get('rubric') or '2 = right choice and the frame filled correctly; 1 = one of them; 0 = neither.')
        if len(it.get('keys') or []) + len(it.get('circle') or []) > 1 and it.get('points', 1) == 1:
            right += ' 1 point only when every box is right.'
        careless = it.get('careless')
        if careless: right += f' <i>Careless (Nearly):</i> {H.escape(careless)}'
        wrong = '<br>'.join(f'<b>{H.escape(H.unescape(a))}</b>: {H.escape(b)}' for a, b in (it.get('wrong') or [])) or '·'
        ex = f'<br><i>mirrors {it["exam"]}</i>' if it.get('exam') else ''
        rows.append(f'<tr><td class="n">{n}</td><td><span class="pt" style="background:{pc}">{pname}</span>{ex}</td>'
                    f'<td class="ans">{RH.stack_fracs(H.escape(H.unescape(str(it.get("a", "")))))}</td><td>{ccss_of(U, it, units)}<br>{stars}</td>'
                    f'<td>{skn}</td><td>{right}</td><td>{wrong}</td><td>{lesson_cell(U, it, units)}</td></tr>')
    head = ('<tr><th style="width:7mm">#</th><th style="width:22mm">Part</th><th style="width:34mm">Answer</th><th style="width:20mm">CCSS</th>'
            '<th style="width:38mm">Skill</th><th style="width:44mm">Counts as right</th><th>Common wrong answer: what it means</th>'
            '<th style="width:46mm">If wrong, reteach</th></tr>')
    return f'<h1>{title}<small>{GRADE_NAME[g]} · {U["unit"]} · answers, CCSS and reteach notes</small></h1>{extra}<table class="kt">{head}{"".join(rows)}</table>'


def record_html(U, its, title):
    cols = ''.join(f'<th style="background:{PART_COLOR[it["part"]]};color:#fff">{n}</th>' for n, it in enumerate(its, 1))
    parts = [(p, nm) for p, nm, _ in PARTS if any(it['part'] == p for it in its)]
    pcols = ''.join(f'<th>{nm}<br>/ {sum(it.get("points", 1) for it in its if it["part"] == p)}</th>' for p, nm in parts)
    tot = sum(it.get('points', 1) for it in its)
    body = ''.join(f'<tr><td class="nm"></td>{"<td></td>" * (len(its) + len(parts) + 2)}</tr>' for _ in range(20))
    return (f'<div class="pg"><h1>{title}: class record<small>1 point per item (Explain 0, 1 or 2). Level: At Target 80% or more, '
            f'Approaching 60 to 79%, Emerging 59% or less.</small></h1>'
            f'<table class="rec"><tr><th class="nm">Student (first name or number)</th>{cols}{pcols}<th>Total<br>/ {tot}</th><th>Level</th></tr>{body}</table></div>')


def scoring_html(U, which):
    g = gkey(U['unit'])
    pre = which == 'pre'
    ra = 'Read every item aloud (K-G2: always). ' if g in READ_ALOUD else 'Read any item aloud when a student asks (the assessment checks math, not reading). '
    when = ('Give it on day 1 of the unit, before lesson 1, in place of the warm-up.' if pre else
            'Give it on the last day of the unit, at least 2 days before the domain exam.')
    grouping = ('<li><b>Groups:</b> Low = Ready 0 or 1 (give the place value diagnostic), Mid = Ready 2-3 and New under half, '
                'High = New half or more (give the ★★★ tasks in the lessons).</li>' if pre else
                '<li><b>Per skill:</b> Got it = all right; Nearly = some right or a careless slip; Not yet = none. '
                'Compare with the pre-assessment skill by skill (growth).</li>')
    return (f'<p class="lead">{when} {ra}No timer. Students may not use a calculator.</p><ul class="rules">'
            f'<li><b>Score:</b> 1 point per item; an item with 2 or more boxes scores 1 only when every box is right. '
            f'Explain: 0, 1 or 2.</li>{grouping}<li><b>Unit score</b> = points / total: At Target 80% or more, Approaching 60 to 79%, Emerging 59% or less.</li></ul>')


def render_notes(html_body, pdf_path, fc):
    from weasyprint import HTML
    doc = f'<!doctype html><html><head><meta charset="utf-8"><style>{_font_faces()}{NOTES_CSS}</style></head><body>{html_body}</body></html>'
    HTML(string=doc, base_url=B).write_pdf(pdf_path, font_config=fc)
    return doc


def merge_pdfs(paths, out):
    from pypdf import PdfWriter
    w = PdfWriter()
    for p in paths: w.append(p)
    with open(out, 'wb') as f: w.write(f)


def append_notes_to_html(html_path, notes_doc):
    """the key's HTML copy: the answer pages, then the teacher notes (screen view)."""
    h = open(html_path, encoding='utf-8').read()
    body = notes_doc[notes_doc.index('<body>') + 6:notes_doc.rindex('</body>')]
    css = NOTES_CSS.split('@page')[0] + re.sub(r'@page\s*\{[^{}]*\{[^}]*\}[^}]*\}', '', NOTES_CSS)
    css = re.sub(r'body\s*\{[^}]*\}', '', css)
    scoped = '<style>@media screen { .knotes { background: #fff; width: 277mm; margin: 6mm auto; padding: 10mm; box-shadow: 0 1px 6px rgba(0,0,0,.4); } }' \
             '@media print { .knotes { break-before: page; } }' + re.sub(r'(^|\})\s*([^@{}][^{}]*)\{', lambda m: f'{m.group(1)} .knotes {m.group(2).strip().replace(",", ", .knotes ")} {{', css) + '</style>'
    h = h.replace('</body>', f'{scoped}<div class="knotes">{body}</div></body>', 1)
    open(html_path, 'w', encoding='utf-8').write(h)


# ------------------------------------------------------------------ build one unit
def build_unit(U, units, out_dir, fc, report):
    g = gkey(U['unit']); um = unit_map()[U['unit']]
    d = os.path.join(out_dir, slug(U)); os.makedirs(d, exist_ok=True)
    files = {}
    for which, label, form in (('pre', 'Before the unit', 'A'), ('post', 'After the unit', 'B')):
        its = U[which]
        title = f'{label}: {um["name"]}'
        sub = f'{GRADE_NAME[g]} · {"Pre-assessment" if which == "pre" else "Post-assessment"} · Form {form}'
        foot = f'{GRADE_NAME[g]} · {U["unit"]} {um["name"]} · {"Pre" if which == "pre" else "Post"}-test Form {form}'
        sh = build_html(U, its, title, sub, foot, units=units)
        kh = build_html(U, its, title, sub, foot, key=True, units=units)
        pdf = os.path.join(d, f'{which}.pdf'); kpdf = os.path.join(d, f'{which}-key-answers.pdf')
        rep, krep, doc, kdoc = print_pair(sh, kh, PAGE_CAP[g], pdf, kpdf, fc, DESIGN_PAGES[g])
        notes = notes_html(U, which, its, f'{title} · Key', units, scoring_html(U, which)) + record_html(U, its, title)
        npdf = os.path.join(d, f'{which}-key-notes.pdf')
        ndoc = render_notes(notes, npdf, fc)
        merge_pdfs([kpdf, npdf], os.path.join(d, f'{which}-key.pdf'))
        os.replace(os.path.join(d, f'{which}-key-answers.html'), os.path.join(d, f'{which}-key.html'))
        append_notes_to_html(os.path.join(d, f'{which}-key.html'), ndoc)
        os.remove(kpdf); os.remove(npdf)
        files[which] = f'{slug(U)}/{which}.pdf'; files[which + '_html'] = f'{slug(U)}/{which}.html'
        files[which + '_key'] = f'{slug(U)}/{which}-key.pdf'; files[which + '_key_html'] = f'{slug(U)}/{which}-key.html'
        report.append(dict(unit=U['unit'], test=which, pdf=pdf, html=sh, pages=rep['pages'], cap=PAGE_CAP[g], design=DESIGN_PAGES[g], rep=rep,
                           doc=doc, kdoc=kdoc, items=len(its), grade=GRADE_NAME[g], U=U, its=its))
    return files


# ------------------------------------------------------------------ the diagnostic ladder
COVER_CSS = """
@page { size: A4; margin: 12mm 14mm; }
body { font-family: Andika, sans-serif; color: #111; }
h1 { font-family: Lexend, sans-serif; font-size: 20pt; margin: 0 0 2mm; } h1 small { display: block; font: 400 11pt Andika, sans-serif; color: #555; }
.who { display: flex; justify-content: space-between; font-size: 12pt; margin: 4mm 0 6mm; } .who span { display: inline-block; border-bottom: 1.2px solid #111; }
table.strip { width: 100%; border-collapse: collapse; margin: 3mm 0 5mm; }
table.strip th { font: 700 10pt Lexend, sans-serif; padding: 1.5mm; border: 1px solid #8895a3; background: #eef2f7; }
table.strip td { border: 1px solid #8895a3; height: 16mm; text-align: center; font-size: 10pt; }
table.strip td.lbl { font: 700 10pt Lexend, sans-serif; background: #f7f9fb; width: 30mm; }
.rule { border: 2px solid #1f4e8c; border-radius: 3mm; padding: 3mm 4mm; font-size: 12.5pt; margin: 3mm 0; }
.rule b { font-family: Lexend, sans-serif; }
ol { font-size: 11pt; margin: 2mm 0 0 5mm; padding: 0; } ol li { margin: 1.2mm 0; }
.res { border: 1.4px dashed #777; border-radius: 3mm; padding: 3mm 4mm; margin-top: 5mm; font-size: 12pt; line-height: 2.2; }
.res span { display: inline-block; border-bottom: 1.2px solid #111; }
"""


def ladder_cover(L, rungs, key=False):
    um = unit_map()
    heads = ''.join(f'<th>{i}<br><span style="font-weight:400;font-size:8.5pt">{um[r["unit"]]["grade"]} · {H.escape(r["short"])}</span></th>'
                    for i, r in enumerate(rungs, 1))
    cells = ''.join('<td></td>' for _ in rungs)
    return (f'<h1>{L["title"]}{" · ANSWER KEY" if key else ""}<small>Vertical diagnostic · {len(rungs)} rungs · 3 items a rung · '
            f'Form C</small></h1>'
            f'<div class="who"><div>Name: <span style="width:70mm">&nbsp;</span></div><div>Grade: <span style="width:18mm">&nbsp;</span></div>'
            f'<div>Date: <span style="width:30mm">&nbsp;</span></div></div>'
            f'<table class="strip"><tr><td class="lbl">Rung</td>{heads}</tr><tr><td class="lbl">Right (of 3)</td>{cells}</tr>'
            f'<tr><td class="lbl">✓ passed (2-3)<br>✗ failed (0-1)</td>{cells}</tr></table>'
            f'<div class="rule"><b>Stop rule.</b> 2 ticks in a row going down: stop going down. 2 crosses in a row going up: stop.</div>'
            f'<ol><li><b>Start</b> at the rung of the last place value unit of the student\'s grade, one grade down '
            f'(a G4 student starts at the G3 rung). Far behind (IEP / SPED list): two grades down.</li>'
            f'<li>A rung is <b>passed</b> with 2 or 3 of its 3 items right, <b>failed</b> with 0 or 1.</li>'
            f'<li><b>Go down</b> one rung at a time until 2 rungs in a row are passed (the floor). If the first rung is passed, '
            f'it is the floor: go up.</li><li><b>Go up</b> one rung at a time until 2 rungs in a row are failed (the ceiling), '
            f'the top rung, or 25 minutes (K-G2: two sittings).</li>'
            f'<li>Rungs 1-4 (K and G1): the teacher reads every item; the student may point, say or write.</li>'
            f'<li>Print only the rungs you need: each rung is one page.</li></ol>'
            f'<div class="res">Skills stop at: <span style="width:120mm">&nbsp;</span><br>At Target up to: <span style="width:120mm">&nbsp;</span><br>'
            f'Next to teach: <span style="width:118mm">&nbsp;</span></div>')


def build_ladder(ladder_mod, units, out_dir, fc, report):
    L = ladder_mod.LADDER
    rungs = ladder_mod.rungs(units)
    d = os.path.join(out_dir, 'diagnostic'); os.makedirs(d, exist_ok=True)
    hd = os.path.join(d, L['slug']); os.makedirs(hd, exist_ok=True)
    from weasyprint import HTML
    stud, keys, links = [], [], []
    cov = f'<!doctype html><html><head><meta charset="utf-8"><style>{_font_faces()}{COVER_CSS}</style></head><body>{{}}</body></html>'
    cpath, ckpath = os.path.join(hd, 'cover.pdf'), os.path.join(hd, 'cover-key.pdf')
    for path, k in ((cpath, False), (ckpath, True)):
        doc = cov.replace('<body>{}</body>', '<body>' + ladder_cover(L, rungs, k) + '</body>', 1)
        HTML(string=doc, base_url=B).write_pdf(path, font_config=fc)
        open(path[:-4] + '.html', 'w', encoding='utf-8').write(doc)
    stud.append(cpath); keys.append(ckpath)
    for i, r in enumerate(rungs, 1):
        V = units.get(r['unit']) or r['U']
        um = unit_map()[r['unit']]
        title = f'{L["title"]} · Rung {i}'
        sub = f'{um["grade"]} {H.escape(um["name"])} ({r["unit"]}) · {"Teacher reads aloud" if gkey(r["unit"]) in ("K", "G1") else "Read aloud if asked"}'
        foot = f'{L["title"]} · Rung {i} of {len(rungs)} · {r["unit"]} · Form C'
        its = r['items']
        lab = f'Rung {i} · {um["grade"]} {H.escape(um["name"])}<span class="hint">2 or 3 right: passed. 0 or 1 right: failed.</span>'
        sh = build_html(V, its, title, sub, foot, units=units, score=False, rung=lab)
        kh = build_html(V, its, title, sub, foot, key=True, units=units, score=False, rung=lab)
        pdf, kpdf = os.path.join(hd, f'rung-{i}.pdf'), os.path.join(hd, f'rung-{i}-key.pdf')
        rep, krep, doc, kdoc = print_pair(sh, kh, 1, pdf, kpdf, fc)
        stud.append(pdf); keys.append(kpdf)
        links.append((i, r, f'{L["slug"]}/rung-{i}.html', f'{L["slug"]}/rung-{i}-key.html'))
        report.append(dict(unit=r['unit'], test=f'ladder rung {i}', pdf=pdf, html=sh, pages=rep['pages'], cap=1, design=1, rep=rep, doc=doc,
                           kdoc=kdoc, items=len(its), grade=GRADE_NAME[gkey(r['unit'])], U=V, its=its))
    # key notes: every rung's items, with the stop rule
    body = ''
    for i, r in enumerate(rungs, 1):
        V = units.get(r['unit']) or r['U']
        body += ('' if i == 1 else '<div style="height:3mm"></div>') + notes_html(V, 'diag', r['items'], f'Rung {i} · {unit_map()[r["unit"]]["grade"]} {unit_map()[r["unit"]]["name"]}', units)
    npdf = os.path.join(hd, 'notes.pdf')
    ndoc = render_notes(body, npdf, fc)
    open(os.path.join(hd, 'notes.html'), 'w', encoding='utf-8').write(ndoc)
    merge_pdfs(stud, os.path.join(d, f'{L["slug"]}.pdf'))
    merge_pdfs(keys + [npdf], os.path.join(d, f'{L["slug"]}-key.pdf'))
    for p in stud + keys + [npdf]: os.remove(p)
    # HTML copy: one page that shows the cover and every rung (each rung keeps its own grade sizes in a frame)
    def wrap(key):
        fr = ''.join(f'<h2>Rung {i} · {H.escape(unit_map()[r["unit"]]["grade"] + " " + unit_map()[r["unit"]]["name"])}</h2>'
                     f'<iframe src="{(lk if key else ls)}" style="width:230mm;height:330mm;border:0"></iframe>' for i, r, ls, lk in links)
        cv = f'{L["slug"]}/cover{"-key" if key else ""}.html'
        nt = f'<h2>Key notes</h2><iframe src="{L["slug"]}/notes.html" style="width:300mm;height:400mm;border:0"></iframe>' if key else ''
        return (f'<!doctype html><html><head><meta charset="utf-8"><title>{L["title"]}{" key" if key else ""}</title>'
                f'<style>body{{font-family:sans-serif;background:#888;text-align:center}}h2{{color:#fff}}</style></head><body>'
                f'<iframe src="{cv}" style="width:230mm;height:320mm;border:0;background:#fff"></iframe>{fr}{nt}</body></html>')
    open(os.path.join(d, f'{L["slug"]}.html'), 'w', encoding='utf-8').write(wrap(False))
    open(os.path.join(d, f'{L["slug"]}-key.html'), 'w', encoding='utf-8').write(wrap(True))
    return dict(id=L['id'], title=L['title'], rungs=[dict(n=i, unit=r['unit']) for i, r, _, _ in links],
                pdf=f'diagnostic/{L["slug"]}.pdf', key=f'diagnostic/{L["slug"]}-key.pdf',
                html=f'diagnostic/{L["slug"]}.html', key_html=f'diagnostic/{L["slug"]}-key.html')


# ------------------------------------------------------------------ index files
def write_index(out_dir, units_files, ladders, layout_summary):
    um = unit_map()
    rows = []
    for uid, f in units_files.items():
        u = um[uid]
        rows.append(dict(unit=uid, grade=u['grade'], domain=u['domain'], name=u['name'], weeks=u['weeks'], files=f))
    data = dict(about='Unit assessments (pilot: place value strand). Built by lessons/_kit/render_test.py. Not linked from the site yet.',
                generated=time.strftime('%Y-%m-%d'), units=rows, diagnostics=ladders, layout=layout_summary)
    json.dump(data, open(os.path.join(out_dir, 'index.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    return data


PILOT_CSS = """
:root { --bg: #f6f4ef; --card: #fff; --ink: #1a1614; --muted: #5d5650; --line: #ddd6cb; --accent: #1f4e8c; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --bg: #171512; --card: #22201c; --ink: #f1ece4; --muted: #b3aaa0; --line: #3a362f; --accent: #8db4ea; } }
:root[data-theme="dark"] { --bg: #171512; --card: #22201c; --ink: #f1ece4; --muted: #b3aaa0; --line: #3a362f; --accent: #8db4ea; }
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--ink); font: 15px/1.5 system-ui, -apple-system, 'Segoe UI', sans-serif; }
main { max-width: 1060px; margin: 0 auto; padding: 24px 16px 60px; }
h1 { font-size: 26px; margin: 0 0 4px; } .sub { color: var(--muted); margin: 0 0 18px; }
.note { background: var(--card); border: 1px solid var(--line); border-left: 5px solid #c0392b; border-radius: 8px; padding: 10px 14px; margin: 0 0 18px; }
table { width: 100%; border-collapse: collapse; background: var(--card); border: 1px solid var(--line); border-radius: 8px; overflow: hidden; }
th, td { padding: 9px 10px; border-bottom: 1px solid var(--line); text-align: left; vertical-align: top; }
th { font-size: 12px; text-transform: uppercase; letter-spacing: .05em; color: var(--muted); }
td .g { display: inline-block; min-width: 28px; text-align: center; border-radius: 10px; padding: 1px 8px; font-weight: 700; color: #1a1614; }
a { color: var(--accent); text-decoration: none; font-weight: 600; } a:hover { text-decoration: underline; }
.files a { margin-right: 10px; white-space: nowrap; } .muted { color: var(--muted); font-size: 13px; }
h2 { font-size: 18px; margin: 28px 0 8px; }
.wrap { overflow-x: auto; }
"""


def write_pilot(out_dir, data):
    um = unit_map()
    tr = []
    for r in data['units']:
        f = r['files']; g = r['unit'].split('.')[0]
        n_pre = len(r.get('_pre', [])) if False else ''
        tr.append(f'<tr><td><span class="g" style="background:{GRADE_COLOR[g]}">{g}</span></td><td><b>{H.escape(r["name"])}</b><br>'
                  f'<span class="muted">{r["unit"]} · {r["weeks"][0]}-{r["weeks"][1]} · {H.escape(", ".join(um[r["unit"]]["ccss_grade"]))}</span></td>'
                  f'<td class="files"><a href="{f["pre"]}">Pre-assessment</a><a href="{f["pre_key"]}">Pre key</a><br>'
                  f'<span class="muted"><a href="{f["pre_html"]}">HTML</a><a href="{f["pre_key_html"]}">key HTML</a></span></td>'
                  f'<td class="files"><a href="{f["post"]}">Post-assessment</a><a href="{f["post_key"]}">Post key</a><br>'
                  f'<span class="muted"><a href="{f["post_html"]}">HTML</a><a href="{f["post_key_html"]}">key HTML</a></span></td>'
                  f'<td class="muted">{H.escape(f.get("counts", ""))}</td></tr>')
    dg = ''.join(f'<tr><td><b>{H.escape(d["title"])}</b><br><span class="muted">{len(d["rungs"])} rungs: '
                 f'{H.escape(" > ".join(x["unit"] for x in d["rungs"]))}</span></td>'
                 f'<td class="files"><a href="{d["pdf"]}">Booklet</a><a href="{d["key"]}">Key</a><br><span class="muted">'
                 f'<a href="{d["html"]}">HTML</a><a href="{d["key_html"]}">key HTML</a></span></td></tr>' for d in data['diagnostics'])
    lay = data.get('layout') or {}
    page = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>Unit Assessment Pilot</title><meta name="robots" content="noindex"><style>{PILOT_CSS}</style></head><body><main>'
            f'<h1>Unit assessment pilot: place value</h1><p class="sub">Pre- and post-assessments, answer keys and the vertical diagnostic for the '
            f'place value strand (UNIT_TEST_DESIGN.md, build plan steps 1-2). Built {data["generated"]}.</p>'
            f'<div class="note"><b>For Tim\'s review.</b> Not linked from the site navigation. Every item carries its CCSS code '
            f'(in the keys); no item repeats a domain exam item (checked by render_test.py). Layout check: '
            f'{H.escape(lay.get("summary", ""))}.</div>'
            f'<h2>Unit assessments</h2><div class="wrap"><table><tr><th>Grade</th><th>Unit</th><th>Before the unit</th><th>After the unit</th><th>Items</th></tr>'
            f'{"".join(tr)}</table></div><h2>Vertical diagnostic</h2><div class="wrap"><table><tr><th>Ladder</th><th>Files</th></tr>{dg}</table></div>'
            f'<p class="muted">Not built: G4.NBT.5 Negative Numbers (no on-grade CCSS: negative numbers are 6.NS). '
            f'PK units get observation cards, not written tests.</p></main></body></html>')
    open(os.path.join(out_dir, 'pilot.html'), 'w', encoding='utf-8').write(page)


# ------------------------------------------------------------------ main
def print_findings(F):
    order = {'FAIL': 0, 'WARN': 1}
    for f in sorted(F, key=lambda f: (order[f['level']], f['where'])):
        print(f"  {f['level']:<4}  {f['rule']:<9}  {f['where']:<22}  {f['msg']}")


def main(argv):
    args = list(argv)
    out = OUT_DEFAULT
    if '--out' in args:
        k = args.index('--out'); out = args[k + 1]; del args[k:k + 2]
    check_only = '--check-only' in args
    if check_only: args.remove('--check-only')
    units = all_units()
    want = args or [u for u in units if units[u].get('pre')]
    allF, ok_units = [], []
    print('Content gate')
    for uid in want:
        U = units[uid]
        if not U.get('pre'):
            print(f'  {uid}: no test ({U.get("no_test", "blueprint only")})'); continue
        F = check_content(U, units)
        nf = sum(f['level'] == 'FAIL' for f in F)
        print(f"{'FAIL' if nf else 'PASS'}  {uid}  pre {len(U['pre'])} items, post {len(U['post'])} items, diag {len(U.get('diag', []))}"
              f"  ({nf} FAIL, {len(F) - nf} WARN)")
        print_findings(F)
        allF += F
        if not nf: ok_units.append(uid)
    from tests import ladders as _LD
    ladder_ok = not args
    if ladder_ok:
        F = _LD.check(units, check_content_items)
        print(f"{'FAIL' if any(f['level'] == 'FAIL' for f in F) else 'PASS'}  ladder {_LD.LADDER['id']}  ({len(_LD.rungs(units))} rungs)")
        print_findings(F); allF += F
        ladder_ok = not any(f['level'] == 'FAIL' for f in F)
    if not args:                                  # the unit tests' tables + these pilot sections (render_unit_test.py)
        import render_unit_test as RU
        print('alignment report:', RU.write_report())
    if check_only:
        return 1 if any(f['level'] == 'FAIL' for f in allF) else 0
    from weasyprint.text.fonts import FontConfiguration
    fc = FontConfiguration()
    os.makedirs(out, exist_ok=True)
    report, files = [], {}
    for uid in ok_units:
        t0 = time.time()
        files[uid] = build_unit(units[uid], units, out, fc, report)
        U = units[uid]
        files[uid]['counts'] = f'pre {len(U["pre"])} · post {len(U["post"])}'
        print(f'built {uid} in {time.time() - t0:.0f}s')
    ladders = []
    if ladder_ok:
        ladders.append(build_ladder(_LD, units, out, fc, report)); print('built ladder')
    import check_test_layout as CL
    res = CL.check_all(report)
    summary = CL.summary(res)
    print(CL.report_text(res))
    if not args:
        data = write_index(out, files, ladders, dict(summary=summary))
        write_pilot(out, data)
    return 1 if (any(f['level'] == 'FAIL' for f in allF) or CL.n_fail(res)) else 0


def check_content_items(U, its, units, label):
    """the item-level gate (ccss, off-grade, exam, language) for a list of items, e.g. a ladder rung."""
    V = dict(U, pre=[], post=[], diag=its)
    return [dict(f, where=f['where'].replace(f'{U["unit"]} diag', label)) for f in check_content(V, units)
            if f['rule'] not in ('coverage', 'shape') and ' diag ' in f['where'] + ' ']


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
