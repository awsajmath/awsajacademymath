"""Lesson-focused unit tests (Phase 4 of HANDOFF_STREAMS; Tim, 28 Nov). Every unit, PK to G5, in three versions, one
per pacing (Standard, Priority, Essential), each a pre-test and a post-test (parallel forms: the same lessons and
pictures, different numbers), about 8 minutes each.

    python3 render_unit_test.py --grade G3          # every unit of a grade (heavy: run one grade at a time)
    python3 render_unit_test.py G3.OA.1 G3.NF.1     # some units
    python3 render_unit_test.py --grade G3 --check-only   # the gate only (no PDFs)
    python3 render_unit_test.py --page              # the review page, index.json and ALIGNMENT.md from what is built
    python3 render_unit_test.py --plan G3.OA.1      # each version's items of a unit

What a version covers: exactly the lessons that pacing's calendar gives it in the unit by its test week
(tests/tracks.py: index.html PACING, track keys standard / priority / essential, old key intervention read too).
Enrichment (off-grade) lessons are never on a test. A unit with no lesson of its own on the calendar gets no test.

Where the items come from: tests/lesson_items.py. Each item is a real You Do or exit ticket problem of one of those
lessons, drawn by that lesson's own picture helper, with only the numbers changed (relations kept, answers
recomputed). A problem with no number to change is used as the lesson has it (choices reordered where safe).

How many items: about 8 minutes (PK 6 items, K to G5 8). Few lessons: 2 or 3 items per lesson; many lessons: one item
per lesson, chosen so every on-grade standard the version's lessons teach has an item, then spread over the unit.

Output, lessons/tests/<grade>-<unit slug>/:
    <version>-<pre|post>.pdf + .html            the student test (the lesson-sheet look: big type, one problem per cell,
                                                answer boxes sized from the answer, pictures; CCSS code on every problem)
    <version>-<pre|post>-key.pdf + .html        answers in red on the same pages, then the teacher notes: answer, every
                                                accepted form, CCSS, the source lesson and problem, the read-aloud script,
                                                the three ways to take the test, scoring, a class record
    items.json                                  every version and form as data for the Forms generator (Apps Script)
Then lessons/tests/unit-tests.html (review page), lessons/tests/index.json (key unit_tests) and lessons/tests/ALIGNMENT.md.

Gate (FAIL = that test is not printed): alignment (every item from a lesson that version taught in the unit by its
test week, published, on-grade, not enrichment); standards (item codes are the lesson's codes, in the school's
standards list, none above the grade; every on-grade standard of the version's lessons is on the test); answers
(every number sentence that was true in the lesson problem is true in the item and a false one stays false; every
changed answer number recomputed from the item's numbers; pre and post differ); language (no em dash, no US money
words, no decimals before G4, no percentages, no banned words, never "intervention" or "reteach"); layout
(check_test_layout.py).
"""
import os, re, sys, json, glob, time, io, contextlib, zlib, html as H

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
import render_test as RT
import render_sheet2 as R2
import render_html as RH
from tests import tracks as T
from tests import choice_fixes as CF

OUT = os.path.join(RT.SITE, 'tests')
UNITS_JSON = os.path.join(B, 'strands', 'units.json')
GRADES = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']
VERSIONS = ('standard', 'priority', 'essential')
VNAME = {'standard': 'Standard pacing', 'priority': 'Priority pacing', 'essential': 'Essential pacing', 'rung': 'Intervention pathway'}
VSHORT = {'standard': 'Standard', 'priority': 'Priority', 'essential': 'Essential', 'rung': 'Rung'}
VPACE = {'standard': 4, 'priority': 3, 'essential': 2, 'rung': 2}
VCOLOR = {'standard': '#1f5fa8', 'priority': '#a86a00', 'essential': '#2e7d4f', 'rung': '#6a3d9a'}
FORMS = (('pre', 'Pre-assessment', 'Before the unit'), ('post', 'Post-assessment', 'After the unit'))
CAP = {'PK': 6, 'K': 8, 'G1': 8, 'G2': 8, 'G3': 8, 'G4': 8, 'G5': 8}       # about 8 minutes
MIN_PER_ITEM = {'PK': 1.2, 'K': 1.0, 'G1': 1.0, 'G2': 1.0, 'G3': 1.0, 'G4': 1.0, 'G5': 1.0}
PAGE_CAP = {'PK': 5, 'K': 5, 'G1': 5, 'G2': 5, 'G3': 4, 'G4': 4, 'G5': 4}
DESIGN_PAGES = {'PK': 3, 'K': 3, 'G1': 3, 'G2': 3, 'G3': 3, 'G4': 3, 'G5': 3}
GNAME = {'PK': 'PK4', 'K': 'Kindergarten', 'G1': 'Grade 1', 'G2': 'Grade 2', 'G3': 'Grade 3', 'G4': 'Grade 4', 'G5': 'Grade 5'}
READ_ALOUD = {'PK', 'K', 'G1', 'G2'}
OLD_PILOT_FILES = ('intervention', 'normal', 'priority')        # the 28 Nov pilot's three versions (superseded)

# the key: the answer digits in red in the same one-per-digit boxes as the paper (DESIGN_RULES 1; audit 05 split items)
KEY_DGT_CSS = """.dstrip.dgt .dc::after { content: attr(data-d); display: block; text-align: center; color: #c62828; font: 700 calc(var(--dsq) * .62) Andika, sans-serif;
  line-height: calc(var(--dsq) - 0.9mm); }"""
CSS3 = """
/* audit 05 fixed choice items: option 5 (DESIGN_RULES 2): a blue letter circle, then the bare choice, one per line at the
   bottom of the card; picture letters print as the circles alone, in one row */
p.chl5 { display: flex; flex-direction: column; align-items: flex-start; gap: 1.6mm; margin: 2.5mm 0 1mm 3mm; flex: none; }
p.chl5 .r5 { display: flex; align-items: center; gap: 3.5mm; }
p.chl5 .l5 { display: inline-flex; align-items: center; justify-content: center; flex: none; box-sizing: border-box;
  width: 9mm; height: 9mm; border: 0.5mm solid #1f4e8c; border-radius: 50%; color: #1f4e8c; font: 700 12pt Lexend, sans-serif; }
p.chl5 .ch { border: 0; margin: 0; padding: 0.3mm 2mm; min-height: 0; min-width: 0; line-height: 1.25; text-align: left;
  font-size: calc(18pt * var(--k)); }
p.choices.lets5 { white-space: nowrap; }
p.choices.lets5 .ch.cl5 { width: calc(var(--ah) * .8 * var(--k)); height: calc(var(--ah) * .8 * var(--k)); min-width: 0; min-height: 0;
  line-height: calc(var(--ah) * .8 * var(--k) - 1.2mm); padding: 0; margin: 0 2.5mm; border: 0.6mm solid #1f4e8c;
  border-radius: 50%; color: #1f4e8c; font-family: Lexend, sans-serif; font-weight: 700; }
.knote.kn5 { position: static; align-self: flex-end; flex: none; margin: 0.5mm 0 0.5mm auto; width: max-content; }
p.chl5 .ch.kc { border: 0.9mm solid #c62828 !important; border-radius: 4mm; color: #c62828; }
p.choices.lets5 .ch.cl5.kc { border-radius: 50%; color: #c62828; }
/* Tim, 5 Dec night (white space above the problems): the standard chip sits on the prompt's line, top right, so the
   height goes to the pictures. Tim, 6 Dec: a picture is centred in the space under the prompt (assessment_space.space
   spreads the room left evenly above and below the picture and the answer row; .gapb is its spacer), packed under
   the prompt only when there is no room; the form pill sits on the subtitle line (assessment_space.py does the same
   to built pages) */
.qh > .ccss.qc { float: right; display: inline-block; font: 700 7.5pt Andika, sans-serif; color: #3d4752; background: #eef2f7;
  border: 0.7px solid #9aa6b2; border-radius: 1.5mm; padding: 0.2mm 1.3mm; line-height: 1.25; white-space: nowrap; margin: 1mm 0 0.5mm 2.5mm; }
.qh { display: flex; align-items: flex-start; } .qh > .ccss.qc { float: none; order: 3; flex: none; } .qh > .prompt { flex: 1 1 auto; min-width: 0; }
.row > .cell:not(:only-child) > .qh { display: block; } .row > .cell:not(:only-child) > .qh > .ccss.qc { display: table; float: none; margin: 0 0 0.6mm auto; }   /* a narrow cell: the chip on its own line, top right */
/* (WeasyPrint ran the prompt under a floated chip: the chip is its own column on the prompt's line) */
.cell > .vis, .cell > .pw > .vis { align-items: center; } .cell > .vis { margin-top: 0; } .cell > .gapb { flex: 0 1 auto; min-height: 0; }
.title small .frm { margin: 0 2mm 0 0; vertical-align: 0.1em; }
.ccssl { text-align: right; line-height: 1; margin: 0.4mm 0 0.6mm; flex: none; }
.ccssl .ccss { display: inline-block; font: 700 7.5pt Andika, sans-serif; color: #3d4752; background: #eef2f7; border: 0.7px solid #9aa6b2;
  border-radius: 1.5mm; padding: 0.2mm 1.3mm; line-height: 1.25; white-space: nowrap; }
.title .trk { display: inline-block; font: 700 9pt Lexend, sans-serif; color: #fff; border-radius: 3mm; padding: 0.3mm 2.5mm;
  margin-left: 2.5mm; vertical-align: middle; }
.title .frm { display: inline-block; font: 700 9pt Lexend, sans-serif; color: #111; border: 1.2px solid #111; border-radius: 3mm;
  padding: 0.2mm 2.4mm; margin-left: 2mm; vertical-align: middle; }

.cband .ccss { font: 700 7.5pt Andika, sans-serif; color: #3d4752; background: #eef2f7; border: 0.7px solid #9aa6b2; border-radius: 1.5mm; padding: 0.2mm 1.3mm; }
.knote { position: absolute; right: 1.5mm; bottom: 1mm; max-width: 70%; font: 700 10pt Andika, sans-serif; color: #c62828; text-align: right;
  background: rgba(255,255,255,.92); border: 0.8px solid #c62828; border-radius: 1.5mm; padding: 0.4mm 1.5mm; z-index: 4; }
"""


# ------------------------------------------------------------------ data
_UL = None


def units_list():
    global _UL
    if _UL is None: _UL = json.load(open(UNITS_JSON, encoding='utf-8'))['units']
    return _UL


EXTRA_UNITS = {}      # pseudo units (render_rung_test.py: an Intervention pathway rung is tested like a unit)


def unit_info(uid):
    if uid in EXTRA_UNITS: return EXTRA_UNITS[uid]
    return next(u for u in units_list() if u['unit'] == uid)


def slug(uid):
    if uid in EXTRA_UNITS: return EXTRA_UNITS[uid]['slug']
    return RT.slug(dict(unit=uid))


def code_g(c):
    return 0 if c.startswith('K.') else int(c[0]) if c[0].isdigit() else 99


def gnum(g):
    return 0 if g in ('PK', 'K') else int(g[1])


def on_grade(c, g):
    return code_g(c) == gnum(g)


CODE_RE = re.compile(r'^(K|[1-8])\.(CC|OA|NBT|NF|MD|G|NS|RP)\.[A-D]\.\d+(\.?[a-dA-D])?$')
_LOADED = False


def load_lessons():
    global _LOADED
    if not _LOADED:
        with contextlib.redirect_stderr(io.StringIO()):
            import lessons  # noqa: F401
        _LOADED = True


def ccss_label(codes, g):
    """the CCSS codes as printed: a code below the test's grade reads "Review · 3.MD.A.2" (assessment fix 2, curriculum lead,
    29 Nov: the lesson on the calendar reviews an earlier grade's standard)."""
    if codes and all(code_g(c) < gnum(g) for c in codes): return "Review · " + " · ".join(codes)
    return " · ".join(("Review · " + c) if code_g(c) < gnum(g) else c for c in codes)


def item_codes(l, g, uid=None):
    """the CCSS codes printed on an item from lesson l: its on-grade codes (at most 2), else its first code."""
    cs = [c for c in l.codes if CODE_RE.match(c) and code_g(c) <= gnum(g)]
    og = [c for c in cs if on_grade(c, g)]
    if not cs and uid:                 # a lesson with no code of its own: its unit's codes (units.json, the record Sheet)
        cs = [c for c in unit_info(uid).get('ccss') or [] if CODE_RE.match(c) and code_g(c) <= gnum(g)]
        og = [c for c in cs if on_grade(c, g)]
    return (og or cs)[:2]


# ------------------------------------------------------------------ items from lessons
_CAND = {}
SALT = ''          # render_rung_test.py sets its own, so a rung test never repeats a unit test's numbers


def _helper(P):
    import ast
    sv = P.kw.get('svg')
    if isinstance(sv, ast.Call):
        f = sv.func
        return f.id if isinstance(f, ast.Name) else getattr(f, 'attr', '')
    return type(sv).__name__ if sv is not None else ''


def lesson_candidates(l, uid):
    """[(score, P, (dA, infoA), (dB, infoB)[, sibling P])] for one lesson: its problems that make a pre and a post item."""
    from tests import lesson_items as LI
    key = (uid, l.L['id'])
    if key in _CAND: return _CAND[key]
    u = unit_info(uid); g = u['grade']
    out = []
    probs = LI.problems(l.L)
    easy = [P for P in probs if P.stars != 3 and not ((P.orig or {}).get('multistep') or (P.orig or {}).get('work') is True)]
    for P in (easy or probs):                     # star 3 / multi-step problems only when the lesson has nothing else
        o = P.orig or {}
        if re.search(r'\b(problem|question|number) \d\b|\babove\b|\bprevious\b|\blast (problem|question)\b', plain(o.get('prompt')), re.I): continue
        pr = re.sub(r'<[^>]+>', ' ', str(o.get('prompt', '')))
        sA = zlib.crc32(f'{SALT}{l.L["id"]}|{P.kind}|{P.idx}|A'.encode()); sB = zlib.crc32(f'{SALT}{l.L["id"]}|{P.kind}|{P.idx}|B'.encode())
        unit_maps = []
        if SALT:                                   # a rung test never reuses a unit test's numbers for the same problem
            for tag in ('A', 'B'):
                d0, i0 = LI.variant(P, g, u['strand'], l.L['title'], zlib.crc32(f'{l.L["id"]}|{P.kind}|{P.idx}|{tag}'.encode()),
                                    avoid=unit_maps)
                if d0 is not None and i0.get('mapping'): unit_maps.append(i0['mapping'])
        dA, iA = LI.variant(P, g, u['strand'], l.L['title'], sA, avoid=unit_maps)
        if dA is None: continue
        avoid = unit_maps + ([iA['mapping']] if iA.get('mapping') else [])
        dB, iB = LI.variant(P, g, u['strand'], l.L['title'], sB, avoid=avoid)
        if dB is None: continue
        fix = TEST_FIX.get((l.L['id'], P.label))
        if fix:                                    # the test's own key for a lesson problem (assessment fix 6)
            import importlib
            mod = importlib.import_module('defs.' + fix['module'])
            for d in (dA, dB):
                d.update({k: (eval(v[5:], vars(mod)) if isinstance(v, str) and v.startswith('eval:') else v) for k, v in fix.items() if k != 'module'})
        if any(not isinstance(d.get(k) or '', str) for d in (dA, dB) for k in ('prompt', 'work', 'svg', 'a')): continue
        if not text_ok(dA, g) or not text_ok(dB, g): continue
        num = iA['how'] == 'numbers' and iB['how'] == 'numbers'
        if not num and (iA['how'] == 'numbers') != (iB['how'] == 'numbers'): continue
        if num and LI.visible_numbers(dA) == LI.visible_numbers(dB) and LI.svg_numbers(dA) == LI.svg_numbers(dB): continue
        sc = (10 if num else 0) + (3 if P.kind == 'exit' else 0) + {1: 2, 2: 1.5}.get(P.stars, 0) + (1 if o.get('svg') else 0)
        words = len(re.findall(r"[A-Za-z][A-Za-z'-]*", pr))
        if words > 14: sc -= 2
        if re.search(r'\bexplain\b|\bwhy\b', pr, re.I): sc -= 3
        if o.get('calc'): sc -= 0.5
        out.append((sc, P, (dA, iA), (dB, iB)))
    out.sort(key=lambda x: -x[0])
    # a problem with no number to change: the post-test uses a sibling problem of the lesson when there is one
    nonum = [x for x in out if x[2][1]['how'] != 'numbers']
    fixed = []
    for x in out:
        if x[2][1]['how'] == 'numbers': fixed.append(x); continue
        par = PARALLEL_POST.get((l.L['id'], x[1].label))
        if par:                                    # a post item of the same kind as the pre item (assessment fix 6)
            import importlib
            mod = importlib.import_module('defs.' + par['module'])
            dB = dict(x[2][0], prompt=par['prompt'], svg=eval(par['svg'], vars(mod)), a=par['a'])
            fixed.append((x[0], x[1], x[2], (dB, dict(x[2][1], sibling=par['sibling'], source_label=par['sibling'])), x[1])); continue
        sib = next((y for y in nonum if y is not x and y[1].kind == x[1].kind and _helper(y[1]) == _helper(x[1])), None) or \
              next((y for y in nonum if y is not x), None)
        if sib: fixed.append((x[0], x[1], x[2], (sib[2][0], dict(sib[2][1], sibling=sib[1].label)), sib[1]))
        else: fixed.append(x)
    _CAND[key] = fixed
    return fixed


# A lesson problem whose test key differs from the lesson's (assessment fix 6, curriculum lead 29 Nov): G3 Shape "Circle all
# the isosceles triangles" is keyed A, C and D on the tests (D, the equilateral triangle, has 2 equal sides too). The lesson
# itself still teaches "exactly 2 equal sides" (its sort problem and guide), so the lesson file is not changed here.
# Picture fixes G3 (4 Dec): the lesson now draws D as a right triangle with no equal sides, so the lesson's key (A and C)
# is right under either definition and this entry is no longer needed.
TEST_FIX = {
}


# Pre and post items that must be parallel (assessment fix 6, curriculum lead 29 Nov). The lesson's sibling problem of
# the same helper was a different task (G5 Shape pre-8 "Circle every name for this rhombus", post-8 "Count the right
# angles"); the post item is now the lesson's own parallel problem (its parallelogram version, which the lesson's
# exit_swap moved to You Do, so the def file's You Do list does not show it).
PARALLEL_POST = {
    ('G5_Classify_two_dimensional_figures_in_a_hierarchy', 'You Do 1'): dict(
        module='g5_classify_two_dimensional_figures', sibling='You Do 7',
        prompt='Circle every name for this parallelogram.', svg='quad("parallelogram")', a='quadrilateral, parallelogram'),
}


def text_ok(d, g):
    """the gate's text rules, checked before a problem is chosen (a lesson problem that breaks them is never used)."""
    gn = gnum(g)
    txt = ' '.join(plain(d.get(k)) for k in ('prompt', 'work', 'a'))
    if '—' in txt or MONEY_US.search(txt) or BANNED.search(txt) or NOT_FOR_TEXT.search(txt): return False
    if '%' in txt or re.search(r'\bpercent', txt, re.I): return False
    decs = re.findall(r'(?<![\d,])\d+\.\d+', plain(d.get('prompt')) + ' ' + plain(d.get('work')) + ' ' + plain(d.get('a')))
    if decs and gn <= 3: return False
    if decs and gn == 4 and max(len(x.split('.')[1]) for x in decs) > 2: return False
    return True


def per_lesson(n):
    return 3 if n == 1 else 2 if n <= 4 else 1


def choose(uid, tr, ls, g):
    """([(lesson, k)], untested lessons): the lessons on the test and how many items each, within the 8-minute cap;
    every on-grade standard of the version's lessons keeps an item."""
    cap = CAP[g]
    usable = [l for l in ls if lesson_candidates(l, uid) and item_codes(l, g, uid)]     # (a lesson with no CCSS code at all is not tested)
    if not usable: return [], list(ls)
    k = per_lesson(len(usable))
    if len(usable) * k <= cap or len(usable) <= cap and k == 1:
        return [(l, min(k, len(lesson_candidates(l, uid)))) for l in usable], [l for l in ls if l not in usable]
    if len(usable) * k > cap and k > 1:
        # 2-4 lessons: 2 each would pass the cap only for PK (6): 1 each, the first lessons get a second
        res = [(l, 1) for l in usable]
        extra = cap - len(usable)
        for i in range(len(res)):
            if extra <= 0: break
            if len(lesson_candidates(res[i][0], uid)) > 1: res[i] = (res[i][0], 2); extra -= 1
        return res, [l for l in ls if l not in usable]
    need = set()
    for l in usable:
        for c in item_codes(l, g, uid):
            if on_grade(c, g): need.add(RT.base_code(c))
    pick, covered = [], set()
    while need - covered:                      # greedy: the lesson that covers most uncovered standards
        mid = len(usable) / 2
        best = max((l for l in usable if l not in pick),
                   key=lambda l: (len({RT.base_code(c) for c in item_codes(l, g, uid)} & (need - covered)), -abs(usable.index(l) - mid)))
        gain = {RT.base_code(c) for c in item_codes(best, g, uid)} & (need - covered)
        if not gain: break
        pick.append(best); covered |= gain
    rest = [l for l in usable if l not in pick]
    num = lambda l: lesson_candidates(l, uid)[0][2][1]['how'] == 'numbers'
    if sum(map(num, rest)) >= cap - len(pick): rest = [l for l in rest if num(l)]     # lessons whose problem gets new numbers first
    slots = max(0, cap - len(pick))
    if slots and rest:                          # spread the others over the unit (calendar order)
        step = len(rest) / slots
        for i in range(min(slots, len(rest))):
            l = rest[min(len(rest) - 1, int(i * step + step / 2))] if step >= 1 else rest[i]
            if l not in pick: pick.append(l)
    pick.sort(key=lambda l: ls.index(l))
    return [(l, 1) for l in pick], [l for l in ls if l not in pick]


def build_items(uid, tr, by, tw):
    """({'pre': [...], 'post': [...]}, untested lessons) for one version."""
    u = unit_info(uid); g = u['grade']
    ls = by[tr]
    chosen, untested = choose(uid, tr, ls, g)
    forms = {'pre': [], 'post': []}
    for l, k in chosen:
        cands = lesson_candidates(l, uid)
        pick = cands[:k]
        used = {x[1].label for x in pick}
        for x in pick:
            sc, P, (dA, iA), (dB, iB) = x[:4]
            sibP = x[4] if len(x) > 4 else P
            if sibP is not P and sibP.label in used:        # the post-test never repeats another pre-test problem
                alt = next((y for y in cands if y[2][1]['how'] != 'numbers' and y[1].label not in used and y[1] is not P), None)
                if alt: sibP, dB, iB = alt[1], alt[2][0], dict(alt[2][1], sibling=alt[1].label)
                else: sibP, (dB, iB) = P, x[2]
            used.add(sibP.label)
            for form, d, info, PP in (('pre', dA, iA, P), ('post', dB, iB, sibP)):
                for dd in CF.split(l.L['id'], PP.label, d, PP.mod):     # audit 05: one question per item
                    dd = CF.prepare(l.L['id'], PP.label, dd)
                    it = make_item(uid, tr, form, len(forms[form]) + 1, l, PP, dd, info, g, tw[tr])
                    if dd.get('_split'): it['split'] = dd['_split']
                    forms[form].append(CF.apply(l.L['id'], PP.label, it))
    return forms, untested


# ------------------------------------------------------------------ one item as data
def plain(s):
    s = re.sub(r'<svg\b.*?</svg>', ' ', str(s or ''), flags=re.S)
    s = re.sub(r'<span class="fn">(.*?)</span>\s*<span class="fd">(.*?)</span>', r' \1/\2 ', s)     # a stacked fraction: 1/4
    s = re.sub(r'<span class="box[^"]*"[^>]*></span>', ' ___ ', s)
    s = re.sub(r'</?[A-Za-z][^>]*>', ' ', s)          # tags only: a bare "<, > or =" in a prompt stays
    return re.sub(r'\s+', ' ', H.unescape(s)).strip()


def choices_of(d):
    w = str(d.get('work') or '')
    return [plain(x).replace(' / ', '/').strip() for x in CF.ch_spans(w)]      # nested spans (a stacked fraction) kept whole


def kind_of(ans, ch):
    a = ans.strip()
    if ch and any(plain(c).lower() == a.lower() or re.sub(r'^[a-d]\)\s*', '', a.lower()) == plain(c).lower() for c in ch): return 'choice'
    if re.search(r'\bQR\b|\bdh\b|dirham|riyal', a): return 'money'
    if re.fullmatch(r'\d{1,2}:\d\d(\s*[ap]\.m\.)?|.*o[’\']clock|half past.*|quarter (past|to).*', a, re.I): return 'time'
    if re.fullmatch(r'\d+\s+\d+/\d+|\d+/\d+', a): return 'fraction'
    if re.fullmatch(r'-?[\d,]+(\.\d+)?', a): return 'number'
    if re.fullmatch(r'-?[\d,]+(\.\d+)?\s*(cm|mm|m|km|g|kg|mL|ml|L|l|cm²|m²|cm³|m³|°|square units|square cm|cubes?|units?|minutes?|hours?|inches|feet|days?)\b.*', a): return 'measure'
    return 'text'


def accept_of(ans, kind):
    out = [ans]
    if re.search(r'\d,\d{3}', ans): out.append(re.sub(r'(?<=\d),(?=\d{3})', '', ans))
    m = re.fullmatch(r'(-?[\d,.]+)\s*(.*)', ans)
    if kind == 'measure' and m: out += [m.group(1), m.group(1).replace(',', '') + ' ' + m.group(2).strip()]
    if kind == 'money':                 # the bare number only when the answer is one amount in one unit
        qr = re.fullmatch(r'QR\s*([\d,.]+)|([\d,.]+)\s*QR', ans)
        dh = re.fullmatch(r'([\d,]+)\s*dh', ans)
        both = re.fullmatch(r'QR\s*([\d,]+)\s+and\s+([\d,]+)\s*dh', ans)
        if qr: n = qr.group(1) or qr.group(2); out += [n, f'{n} QR', f'QR {n}']
        elif dh: out += [dh.group(1), f'{dh.group(1)} dirhams']
        elif both: out += [f'{both.group(1)} QR and {both.group(2)} dh', f'QR {both.group(1)} {both.group(2)} dh']
    if kind == 'choice':
        m = re.fullmatch(r'([a-d])\)\s*(.*)', ans)
        if m: out += [m.group(1), m.group(2)]
    if kind == 'text' and ';' in ans: out.append(ans.replace(';', ','))
    if kind in ('choice', 'text'): out.append(ans.lower())
    seen, res = set(), []
    for x in out:
        x = x.strip()
        if x and x not in seen: seen.add(x); res.append(x)
    return res


def final_answer(a_full, work, prompt):
    """the last answer of a problem with several blanks (curriculum lead, 29 Nov: the Form takes the final answer,
    the steps stay on paper): "8. 32." -> "32"; "76 − 28 = 48 · 48 + 35 = 83" -> "83". None for one blank, a fact
    family or a list of facts (every part is wanted), or when the last part is not a plain answer."""
    blanks = len(re.findall(r'<span class="box', str(work or '')))
    if blanks < 2 or re.search(r'fact family|facts\b|\bboth\b|each\b|all\b', plain(prompt), re.I): return None
    parts = [p.strip() for p in re.split(r'\s+·\s+|(?<=[\w)])\.\s+|;\s*', a_full) if p.strip()]
    if len(parts) < 2: return None
    last = parts[-1].rstrip('.').strip()
    if '=' in last: last = last.rsplit('=', 1)[1].strip()
    last = re.sub(r'\s*\(.*\)$', '', last).strip()
    return last if re.fullmatch(r'(QR\s*)?-?[\d,]+(\.\d+)?(\s+\d+/\d+|/\d+)?(\s*[A-Za-z²³°]+(\s[a-z]+)?)?', last) else None


def answer_line(work):
    """the printed answer line as text ("QR 5 and 70 dh − QR 3 and 30 dh = QR ___ and ___ dh"), or None. The Form
    shows only the prompt and the picture: when the numbers or the sentence to complete are on this line, the Form
    needs it too (as the question's help text)."""
    w = plain(work)
    return w if re.search(r'[A-Za-z0-9]', w.replace('___', '')) else None


def read_aloud(d, g, ch):
    pr = plain(d.get('prompt'))
    parts = [f'Say: "{pr}"']
    if d.get('svg') or '<svg' in str(d.get('work') or ''): parts.append('Point to the picture.')
    if ch: parts.append('Read the choices: ' + ', '.join(f'"{c}"' for c in ch) + '.')
    w = plain(d.get('work'))
    if w and not ch and '___' in w: parts.append(f'Read the answer line: "{w.replace("___", "blank")}".')
    if g in ('PK', 'K'): parts.append('The child may point, say or write the answer. Record what they show.')
    else: parts.append('Do not read out numbers that are only in the picture.')
    return ' '.join(parts)


DRAW_VERBS = {'draw': 'draw', 'shade': 'shade', 'color': 'color', 'colour': 'color', 'circle': 'circle', 'ring': 'ring',
              'cross': 'cross out', 'mark': 'mark', 'put': 'put', 'make': 'make', 'build': 'build', 'show': 'show', 'plot': 'plot',
              'join': 'join', 'label': 'label', 'tick': 'tick', 'match': 'match', 'sort': 'sort', 'complete': 'complete', 'fill': 'fill in'}
POS = re.compile(r'\b(left|middle|right|top|bottom|first|second|third|last)\b', re.I)


def form_version(d, ans, ch, g):
    """the Google Form version of an item (curriculum lead, 28 Nov): one typed answer (or one choice) that tests the same
    skill with the item's numbers. Returns (form_prompt, form_answer, form_kind, how) ; how is None when the paper
    question works as it is, 'rephrased' when it was made into a question, 'paper' when it cannot be typed (the teacher
    marks the paper copy)."""
    from tests import lesson_items as LI
    pr = plain(d.get('prompt'))
    w = str(d.get('work') or '')
    nbox = len(re.findall(r'<span class="box', w))
    wtxt = plain(w)
    first = (re.findall(r"[A-Za-z]+", pr) or [''])[0].lower()
    if ch:
        return pr + (' ' + wtxt if wtxt and not all(c in wtxt for c in ch) else ''), ans, 'choice', None
    p2 = dict(d)
    import render_sheet2 as R2_
    ann = R2_.annotate_answers({k: d.get(k) for k in ('prompt', 'work', 'a') if d.get(k) is not None})
    an = re.findall(r'data-an="([^"]*)"', str(ann.get('work') or ''))
    if nbox >= 1 and wtxt.count('___') == nbox:                 # read each blank's answer off the answer text by the frame
        pat = r'\s*'.join(re.escape(x) for x in re.split(r'\s+', wtxt.strip()))
        pat = pat.replace(re.escape('___'), r'(.+?)')
        for src in (plain(d.get('a')), ans):
            mm = re.search('^' + pat + r'(?=$|[.;,·(]|\s)', src) or re.search(pat + r'(?=$|[.;,·(]|\s)', src)
            if mm and all(x.strip() for x in mm.groups()):
                an = [x.strip() for x in mm.groups()]; break
    if nbox >= 2:
        k = iter('abcdefghij')
        frame = re.sub(r'_{3}', lambda m: f'({next(k)}) ___', wtxt)
        fa = '; '.join(an) if len(an) == nbox else ans
        return f'{pr} {frame} Type the answers in order, with a ; between them.', fa, 'text', 'rephrased'
    if nbox == 1:
        fa = an[0] if len(an) == 1 and (d.get('model_boxes') or not re.fullmatch(r'-?[\d,.]+', ans) or an[0] == ans) else ans
        return (f'{pr} {wtxt}'.strip() if wtxt != '___' else pr), fa, None, None
    if first in DRAW_VERBS or not ans:
        nums = re.findall(r'(?<![\w/])\d[\d,]*(?:\.\d+)?(?![\w/])', ans)
        verb = DRAW_VERBS.get(first, first)
        if len(nums) == 1:
            what = 'parts' if verb == 'shade' else ''
            return f'{pr} How many {what + " " if what else ""}do you {verb}? Type the number.'.replace('  ', ' '), nums[0], 'number', 'rephrased'
        m = POS.search(ans)
        if m:
            return f'{pr} Which one? Type {"left, middle or right" if m.group(1).lower() in ("left", "middle", "right") else "top or bottom" if m.group(1).lower() in ("top", "bottom") else "first, second or third"}.', m.group(1).lower(), 'text', 'rephrased'
        return f'{pr} (Teacher: check the paper copy. Type 1 if right, 0 if not.)', '1', 'number', 'paper'
    return pr, ans, None, None


def make_item(uid, tr, form, n, l, P, d, info, g, tw):
    from tests import lesson_items as LI
    a_full = plain(d.get('a'))
    ans = LI.main_answer(d.get('a'))
    ch = choices_of(d)
    fin = final_answer(a_full, d.get('work'), d.get('prompt'))
    if fin and not ch: ans = fin
    multi = not ch and len(re.findall(r'<span class="box', str(d.get('work') or ''))) >= 2 and len(
        [p for p in re.split(r'\s+·\s+|(?<=[\w)])\.\s+|;\s*', a_full) if p.strip()]) >= 2
    scoring = 'teacher' if multi and not fin else 'auto'   # several answers and no single final one (29 Nov)
    kind = kind_of(ans, ch)
    how = ('numbers changed' if info['how'] == 'numbers' else
           'as in the lesson, no number to change' + (', choices in a new order' if 'new order' in info['how'] else ''))
    mp = {LI._fmt(k): LI._fmt(v) for k, v in (info.get('mapping') or {}).items() if k != v}
    fp, fa, fk, fhow = form_version(d, ans, ch, g)
    if not ch and fhow != 'paper':                 # a Form question must not print its own answer ("Shade 3 blocks" -> 3)
        parts = [x.strip() for x in re.split(r'[;,]', str(fa)) if x.strip()]
        toks = set(re.findall(r'(?<![\d.,/])\d[\d,]*(?:\.\d+)?(?:/\d+)?(?![\d.,/])', fp))
        if parts and all(re.fullmatch(r'\d[\d,]*(?:\.\d+)?(?:/\d+)?', x) and x in toks for x in parts):
            fp, fa, fk, fhow = f'{plain(d.get("prompt"))} (Teacher: check the paper copy. Type 1 if right, 0 if not.)', '1', 'number', 'paper'
    fk = fk or kind_of(fa, ch)
    return dict(form_prompt=fp, form_answer=fa, form_kind=fk, form_how=fhow, form_accept=accept_of(fa, fk), model_boxes=bool(d.get('model_boxes')),
        id=f'{uid.replace(".", "_")}-{tr}-{form}-{n}', n=n, unit=uid, version=tr, form=form,
        ccss=item_codes(l, g, uid), review=[c for c in item_codes(l, g, uid) if code_g(c) < gnum(g)], grade=g, lesson=l.L['id'], lesson_title=l.L['title'], lesson_slug=T.lesson_slug(l.L), week=l.week,
        lesson_codes=l.codes, source=info.get('source_label') or P.label, source_kind=P.kind, helper=_helper(P), how=how, mapping=mp,
        equations=info.get('equations', 0), derived=info.get('derived', 0),
        prompt=d.get('prompt', ''), svg=d.get('svg'), work=d.get('work', ''), a=d.get('a', ''), wide=d.get('wide'),
        calc=d.get('calc'), h=d.get('h'), img=d.get('img'),
        answer=ans, answer_full=a_full, kind=kind, choices=ch, accept=accept_of(ans, kind), read_aloud=read_aloud(d, g, ch), scoring=scoring)


# ------------------------------------------------------------------ gate
MONEY_US = re.compile(r'[$¢]|\b(?:cents?|dollars?|penny|pennies|nickels?|dimes?)\b', re.I)
BANNED = re.compile(r'\b(pigs?|piglets?|hogs?|hams?|pork|lard|sows?|bacon)\b', re.I)
NOT_FOR_TEXT = re.compile(r'\b(intervention|reteach)\b', re.I)


def gate(uid, tr, forms, by, tw, untested):
    from tests import lesson_items as LI
    F = []
    def add(level, where, rule, msg): F.append(dict(level=level, where=where, rule=rule, msg=msg))
    u = unit_info(uid); g = u['grade']; gn = gnum(g)
    name = f'{uid} {VSHORT[tr]}'
    std = RT.school_standards()
    taught = {l.L['id']: l for l in by[tr]}
    for form in ('pre', 'post'):
        its = forms[form]
        if not its: add('FAIL', f'{name} {form}', 'items', 'no item'); continue
        for it in its:
            w = f'{name} {form} {it["n"]}'
            l = taught.get(it['lesson'])
            if not l: add('FAIL', w, 'alignment', f'{it["lesson"]} is not a lesson {VSHORT[tr]} pacing taught in {uid} by W{tw[tr]:02d}'); continue
            L = l.L
            if L.get('enrichment'): add('FAIL', w, 'alignment', f'{L["id"]} is an enrichment lesson: never tested')
            if not l.published: add('FAIL', w, 'alignment', f'{L["id"]} is not published')
            if l.week > tw[tr]: add('FAIL', w, 'alignment', f'{L["id"]} is taught in W{l.week:02d}, after the assessment week W{tw[tr]:02d}')
            lg = {'PK4': 'PK', 'Kindergarten': 'K'}.get(L['grade'], L['grade'].replace('Grade ', 'G'))
            if lg != g: add('FAIL', w, 'alignment', f'{L["id"]} is a {lg} lesson, not {g}')
            if not it['ccss']: add('FAIL', w, 'ccss', 'no CCSS code')
            for c in it['ccss']:
                if not CODE_RE.match(c): add('FAIL', w, 'ccss', f'{c} is not a CCSS code')
                if code_g(c) > gn: add('FAIL', w, 'ccss', f'{c} is above {g}')
                if c not in l.codes:
                    if not any(CODE_RE.match(x) and code_g(x) <= gn for x in l.codes) and c in (unit_info(uid).get('ccss') or []): add('WARN', w, 'ccss', f'{c}: the lesson has no code; the unit\'s code')
                    else: add('FAIL', w, 'ccss', f'{c} is not one of the lesson\'s codes')
                ck = RT.GKEY.get(code_g(c))
                if ck and RT.base_code(c) not in std.get(ck, set()) and c not in std.get(ck, set()):
                    add('FAIL', w, 'ccss', f'{c} is not in the school standards list for {ck}')
                if not on_grade(c, g): add('WARN', w, 'ccss', f'{c} is below {g} (the lesson has no {g} code)')
            # answers: the independent check again, on the final item
            P = next((p for p in LI.problems(L) if p.label == it['source']), None)
            par = any(k[0] == L['id'] and v['sibling'] == it['source'] for k, v in PARALLEL_POST.items())
            if P is None and par: pass             # a PARALLEL_POST item: the lesson problem as it is, no number changed
            elif P is None: add('FAIL', w, 'source', f'{it["source"]} of {L["id"]} not found')
            else:
                e0 = [t for _x, t in LI.equations(LI.filled_text(P.orig))]
                e1 = [t for _x, t in LI.equations(LI.filled_text(it))]
                if it.get('split') and all(e1): e1 = e0     # a part of a split problem (audit 05): its own sentences all true
                if e0 != e1: add('FAIL', w, 'answer', f'a number sentence changed truth ({e0} -> {e1})')
            if not str(it.get('a') or '').strip(): add('FAIL', w, 'answer', 'no answer')
            txt = ' '.join(plain(it.get(k)) for k in ('prompt', 'work', 'a'))
            if '—' in txt: add('FAIL', w, 'language', 'em dash')
            if MONEY_US.search(txt): add('FAIL', w, 'language', 'US money words (QR and dh only)')
            if BANNED.search(txt): add('FAIL', w, 'language', 'banned word')
            if NOT_FOR_TEXT.search(txt): add('FAIL', w, 'language', '"intervention" or "reteach" in the item')
            if '%' in txt or re.search(r'\bpercent', txt, re.I): add('FAIL', w, 'off-grade', 'percentages are Grade 6')
            decs = re.findall(r'(?<![\d,])\d+\.\d+', plain(it.get('prompt')) + ' ' + plain(it.get('work')) + ' ' + it['answer'])
            if decs and gn <= 3: add('FAIL', w, 'off-grade', f'decimal {decs[0]} before Grade 4')
            if decs and gn == 4 and max(len(x.split('.')[1]) for x in decs) > 2: add('FAIL', w, 'off-grade', 'Grade 4 decimals stop at hundredths')
            words = re.findall(r"[A-Za-z][A-Za-z'-]*", plain(it.get('prompt')))
            if len(words) > 16: add('WARN', w, 'language', f'prompt has {len(words)} words (the lesson\'s own wording)')
            if it['how'].startswith('as in the lesson'): add('WARN', w, 'numbers', f'no number to change: {it["source"]} of {L["id"]} as the lesson has it')
        need = {RT.base_code(c) for l in by[tr] for c in item_codes(l, g, uid) if on_grade(c, g) and lesson_candidates(l, uid)}
        for c in sorted({RT.base_code(c) for l in by[tr] for c in item_codes(l, g, uid) if on_grade(c, g)} - need):
            if form == 'pre': add('WARN', name, 'coverage', f'{c}: its lessons have no problem that makes an assessment item (not tested)')
        got = {RT.base_code(c) for it in its for c in it['ccss']}
        miss = sorted(need - got)
        if miss: add('FAIL', f'{name} {form}', 'coverage', f'misses {", ".join(miss)} (taught by this version\'s lessons)')
    pre, post = forms['pre'], forms['post']
    pre = [it for it in pre if not (it.get('split') and it['split'][2])]      # a split problem counts once
    post = [it for it in post if not (it.get('split') and it['split'][2])]
    if [it['lesson'] for it in pre] != [it['lesson'] for it in post]: add('FAIL', name, 'parallel', 'pre and post do not test the same lessons in order')
    for a, b in zip(pre, post):
        if a['how'] == 'numbers changed' and LI.visible_numbers(a) == LI.visible_numbers(b) and LI.svg_numbers(a) == LI.svg_numbers(b):
            add('FAIL', f'{name} {a["n"]}', 'parallel', 'pre and post items have the same numbers')
    mins = len(pre) * MIN_PER_ITEM[g]
    if mins > 11: add('WARN', name, 'time', f'{len(pre)} items, about {mins:.0f} minutes (aim: 8)')
    for l in untested:
        if not item_codes(l, g, uid): add('WARN', name, 'no-ccss', f'"{l.title}" ({l.L["id"]}) has no CCSS code (nor its unit): not tested'); continue
        add('WARN', name, 'sampled', f'"{l.title}" ({l.L["id"]}, W{l.week:02d}) has no item: the 8-minute test samples the lessons'
            if lesson_candidates(l, uid) else f'"{l.title}" ({l.L["id"]}, W{l.week:02d}) has no problem that makes an assessment item')
    return F


# ------------------------------------------------------------------ HTML
def cell(it, n, idx, key=False):
    c = RT.item_cell(it, n, idx, False, '')
    code = ccss_label(it["ccss"], it["grade"]) if it.get("grade") else " · ".join(it["ccss"])
    tag = f'<div class="ccssl"><span class="ccss">{code}</span></div>'
    wmm = 1.55 * len(code) + 4
    m = re.match(r'(<div data-q="[^"]*" class="[^"]*"[^>]*>)', c)
    if 'class="cband"' in c[:400]:
        c = c.replace('<div class="cband">', f'<div class="cband"><span class="ccss" style="float:right;margin:0 0 0 2mm">{code}</span>', 1)
    elif m and '<div class="qh">' in c and not key:   # on the prompt's line, top right (Tim, 5 Dec night)
        c = c.replace('<div class="qh">', f'<div class="qh"><span class="ccss qc">{code}</span>', 1)
    elif m and re.search(r'<div class="qh">.*?</div>', c, flags=re.S):
        # a key: first under the prompt (the answer note goes beside it), then moved onto the prompt line below
        c = re.sub(r'(<div class="qh">.*?</div>)', lambda mm: mm.group(1) + tag, c, count=1, flags=re.S)
    elif m:
        c = m.group(1) + tag + c[m.end():]
    if key:
        ans = RH.stack_fracs(H.escape(it.get('key_answer') or it['answer_full'] or it['answer']))   # key_answer: audit 05 items
        if 'class="cgrid"' in c and 'calcA' in c[:300]:
            c = c.replace('<div class="cgrid"></div>', f'<div class="cgrid"><span class="kcalc">{ans}</span></div>', 1)
        elif 'class="box dgt"' in str(it.get('work')):
            pass                                        # the digits print in red in their boxes (KEY_DGT_CSS)
        elif re.search(r'<span class="prompt">.*?</span></div>', c, flags=re.S):
            c = re.sub(r'(<span class="prompt">.*?</span></div>)', lambda m: m.group(1) + f'<div class="knote">Answer: {ans}</div>', c, count=1, flags=re.S)
        elif tag in c:
            c = c.replace(tag, tag + f'<div class="knote">Answer: {ans}</div>', 1)
        if it.get('key_answer'):     # audit 05 items: the answer under the CCSS tag, in the flow (never over the lettered choices)
            kn = f'<div class="knote">Answer: {ans}</div>'
            if kn in c and tag in c: c = c.replace(kn, '', 1).replace(tag, tag + kn, 1)
            c = c.replace('<div class="knote">', '<div class="knote kn5">', 1)
        if it['kind'] == 'choice':
            right = {x.lower() for x in [it['answer']] + it['accept']}
            c = CF.mark_right(c, lambda x: plain(x).replace(' / ', '/').lower() in right)
        if m and tag in c and '<div class="qh">' in c:
            # as on the paper: the chip on the prompt's line; the red answer note keeps the line under the prompt to
            # itself (.ccssl.kline, answer_boxes.KEY_CSS), never over the answer boxes
            kn = re.search(r'<div class="knote">(?:(?!</div>).)*</div>' + re.escape(tag), c, flags=re.S)
            if kn: c = c.replace(kn.group(0), '<div class="ccssl kline">' + kn.group(0)[:-len(tag)] + '</div>', 1)
            else: c = c.replace(tag, '', 1)
            c = c.replace('<div class="qh">', f'<div class="qh"><span class="ccss qc">{code}</span>', 1)
    return c


def build_html(uid, tr, form, its, key=False):
    u = unit_info(uid); g = u['grade']; G_ = GNAME[g]
    R2.GRADE = G_; R2.MSTEP_COMPACT = False
    css = re.sub(r'@page\s*\{.*?\}\s*\}', '', RT.RS.css(R2.STYLE), flags=re.S)
    fname = dict((f, n) for f, n, _ in FORMS)[form]
    chip = f'<span class="gchip" style="background:{RT.GRADE_COLOR[g]}">{G_}</span>'
    trk = f'<span class="trk" style="background:{VCOLOR[tr]}">{VNAME[tr]}</span>'
    title = f'{u.get("kind_title", "Unit assessment")}: {H.escape(u["name"])}'
    head = (f'<div class="hdr"><div>Name: <span style="width:70mm">&nbsp;</span></div><div>Class: <span style="width:22mm">&nbsp;</span></div>'
            f'<div>Date: <span style="width:30mm">&nbsp;</span></div></div>'
            f'<div class="title" style="border-bottom-color:{RT.GRADE_COLOR[g]}">{chip}{title}{" · ANSWER KEY" if key else ""}{trk}'
            f'<small><span class="frm">{fname}</span>{G_} · {H.escape(u.get("code", uid))} · Awsaj Academy</small></div>')
    foot = f'<span>{G_} · {H.escape(u.get("code", uid))} {H.escape(u["name"])} · {u.get("kind_title", "Unit assessment")} · {VNAME[tr]} · {fname} · Awsaj Academy</span>'
    blocks = []
    def blk(inner, grow=False):
        inner = R2._num_space(inner, G_, 1, 180)
        inner = RH.stack_fracs(R2.flatten_svgs(R2.flexcells(inner)))
        inner = R2._cap_minh(inner)
        blocks.append(f'<div class="blk{" grow" if grow else ""}">{inner}</div>')
    ra = ('<span class="ra">The teacher reads every question aloud.</span>' if g in READ_ALOUD
          else '<span class="ra">You may ask for any question to be read aloud.</span>')
    blk(f'<div class="scorestrip"><span class="sc"><b>Score</b> <span class="sbox"></span>/ {len(its)}</span>{ra}</div>')
    cells = [cell(it, i + 1, i, key) for i, it in enumerate(its)]
    rs = RT.rows_of(cells, G_)
    hint = 'Show what you know.' if form == 'pre' else 'Show what you learned.'
    bar = f'<div class="bar sec-new">{H.escape(u["name"])}<span class="hint">{hint}</span></div>'
    blk(bar + rs[0], grow=True)
    for r in rs[1:]: blk(r, grow=True)
    pk = g == 'PK'
    style = css + R2.LAYOUT_CSS + R2.GRADE_CSS + (R2.PK_CSS if pk else '') + RH.FRAC_CSS + R2.FRAC_SHEET_CSS + RT.TEST_CSS + CSS3 + (KEY_DGT_CSS if key else '')
    body = f'pk fillg {R2.GRADE_SCALE["PK4"]}' if pk else RT._grade_body(g)
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{style}</style></head><body class="{body}">'
            f'<template id="headTpl">{head}</template><template id="footTpl">{foot}</template>'
            f'<div id="pages"></div><div id="pool">{"".join(blocks)}</div><script>{R2.PAGINATE_JS}</script></body></html>')


def notes_html(uid, tr, form, its, by, tw, untested):
    u = unit_info(uid); g = u['grade']
    fname = dict((f, n) for f, n, _ in FORMS)[form]
    rows = []
    for it in its:
        acc = ' · '.join(H.escape(a) for a in it['accept'])
        link = f'<a href="../../{it["lesson_slug"]}/">{H.escape(it["lesson_title"])}</a>'
        rows.append(f'<tr><td class="n">{it["n"]}</td><td class="ans">{RH.stack_fracs(H.escape(it["answer_full"] or it["answer"]))}</td>'
                    f'<td>{RH.stack_fracs(acc)}</td><td>{"<br>".join(ccss_label([c], it["grade"]) if it.get("grade") else c for c in it["ccss"])}</td>'
                    f'<td>{link}<br><span style="color:#555">W{it["week"]:02d} · {H.escape(it["source"])}, {H.escape(it["how"])}</span></td>'
                    f'<td>{H.escape(it["read_aloud"])}</td></tr>')
    head = ('<tr><th style="width:7mm">#</th><th style="width:34mm">Answer</th><th style="width:40mm">Counts as right</th>'
            '<th style="width:20mm">CCSS</th><th style="width:56mm">Source lesson (problem)</th><th>Read-aloud script</th></tr>')
    ra = 'Read every question aloud (PK4 to Grade 2: always). ' if g in READ_ALOUD else 'Read any question aloud when a student asks. '
    n_l = len(by[tr])
    samp = (f' The assessment samples them: {len(untested)} of the lessons have no question of their own, and every standard they teach is on the assessment.'
            if untested else '')
    when = ('Give it on the first day of the unit, before the first lesson.' if form == 'pre'
            else 'Give it on the last day of the unit, after the last lesson.')
    lead = (f'<p class="lead"><b>{VNAME[tr]}</b> ({VPACE[tr]} new lessons a week). This {fname.lower()} covers the {n_l} lessons of '
            f'{uid} that {VNAME[tr]} teaches by W{tw[tr]:02d}, and nothing else.{samp} About {len(its) * MIN_PER_ITEM[g]:.0f} minutes. '
            f'{when} No timer, no calculator.</p>'
            f'<ul class="rules"><li><b>Three ways to take it</b> (one Google Form for all three): <b>Student online</b>: the student types their ID '
            f'and name and answers. <b>Teacher entered paper copy</b>: after the student finishes this paper copy, you type the student\'s ID and '
            f'name and enter their answers. <b>Teacher read aloud</b>: read each question from the script below and enter the student\'s answer.</li>'
            f'<li>{ra}Point to the pictures; do not read out numbers that are only in a picture.</li>'
            f'<li><b>Score:</b> 1 point per question; a question with 2 or more boxes scores 1 only when every box is right. Score out of '
            f'{len(its)}. <b>Secure</b> 80% or more, <b>Developing</b> 50% or more, else <b>Beginning</b>.</li>'
            f'<li>Every question is a problem from the lesson named in the table, drawn the same way, with new numbers. When a question is '
            f'wrong, that lesson teaches the skill.</li></ul>')
    if u.get('kind') == 'rung':
        lead = (f'<p class="lead"><b>Intervention pathway rung assessment</b>: {H.escape(u["name"])}. This {fname.lower()} covers only the critical '
                f'path of the rung: its {n_l} critical and connection lessons (power standard steps and the steps they need), and nothing '
                f'else.{samp} About {len(its) * MIN_PER_ITEM[g]:.0f} minutes. '
                f'{"Give it before the rung lessons start." if form == "pre" else "Give it after the last rung lesson."} No timer, no calculator.</p>'
                + lead[lead.index('<ul class="rules">'):])
    title = f'{u.get("kind_title", "Unit assessment")}: {H.escape(u["name"])} · {VNAME[tr]} · {fname} · Key'
    cols = ''.join(f'<th>{n}</th>' for n in range(1, len(its) + 1))
    body = ''.join(f'<tr><td class="nm"></td>{"<td></td>" * (len(its) + 2)}</tr>' for _ in range(18))
    rec = (f'<div class="pg"><h1>{title}: class record<small>1 point per question. Secure 80% or more, Developing 50% or more, '
           f'else Beginning. First names or class numbers only.</small></h1><table class="rec"><tr><th class="nm">Student (first name or number)</th>{cols}'
           f'<th>Score<br>/ {len(its)}</th><th>Band</th></tr>{body}</table></div>')
    return (f'<h1>{title}<small>{GNAME[g]} · {uid} · answers, every accepted form, CCSS, source lessons and the read-aloud script</small></h1>'
            f'{lead}<table class="kt">{head}{"".join(rows)}</table>{rec}')


def build_test(uid, tr, form, its, by, tw, untested, fc, report):
    g = unit_info(uid)['grade']
    d = os.path.join(OUT, slug(uid)); os.makedirs(d, exist_ok=True)
    f = f'{tr}-{form}'
    sh = build_html(uid, tr, form, its); kh = build_html(uid, tr, form, its, key=True)
    pdf = os.path.join(d, f'{f}.pdf'); kpdf = os.path.join(d, f'{f}-key-answers.pdf')
    rep, krep, doc, kdoc = RT.print_pair(sh, kh, PAGE_CAP[g], pdf, kpdf, fc, DESIGN_PAGES[g])
    npdf = os.path.join(d, f'{f}-key-notes.pdf')
    ndoc = RT.render_notes(notes_html(uid, tr, form, its, by, tw, untested), npdf, fc)
    RT.merge_pdfs([kpdf, npdf], os.path.join(d, f'{f}-key.pdf'))
    os.replace(os.path.join(d, f'{f}-key-answers.html'), os.path.join(d, f'{f}-key.html'))
    RT.append_notes_to_html(os.path.join(d, f'{f}-key.html'), ndoc)
    os.remove(kpdf); os.remove(npdf)
    import assessment_space as AS                  # Tim, 6 Dec: each picture centred in its box when there is room
    for x in (f'{f}.html', f'{f}-key.html'): AS.one(os.path.join(d, x), fc, pdf=True)
    import check_test_layout as CL
    r = CL.check_one(dict(unit=uid, test=f, pdf=pdf, html=sh, pages=rep['pages'], cap=PAGE_CAP[g], design=DESIGN_PAGES[g], rep=rep,
                          doc=doc, kdoc=kdoc, items=len(its), grade=GNAME[g], its=its))
    for x in r['findings']:            # the lesson rule "a calculation cell is mostly grid paper" is advice on a test
        if x['rule'] == 'calc' and x['level'] == 'FAIL': x['level'] = 'WARN'; x['msg'] += ' (test: WARN)'
    report.append(r)                   # layout result only: the printed documents are freed (memory)
    del doc, kdoc
    import gc; gc.collect()
    return rep['pages']



# ------------------------------------------------------------------ pictures for the Google Form (one PNG per item)
IMG_W = 800


def picture_svg(it):
    """the item's picture: its svg, else the pictures in its answer line (none: a text-only question)."""
    sv = str(it.get('svg') or '')
    if '<svg' in sv: return sv
    ws = re.findall(r'<svg\b.*?</svg>', str(it.get('work') or ''), flags=re.S)
    return ''.join(ws) if ws else None


def export_images(uid, items_by_id, fc=None):
    """lessons/tests/<unit>/img/<item id>.png for every item with a picture: white background, cropped to the picture,
    about 800 px wide. Returns {item id: site-relative path or None}."""
    import subprocess, tempfile
    from PIL import Image, ImageChops
    from weasyprint import HTML
    d = os.path.join(OUT, slug(uid), 'img'); os.makedirs(d, exist_ok=True)
    ids, pages = [], []
    out = {}
    for iid, it in items_by_id.items():
        sv = picture_svg(it)
        al = answer_line(it.get('work'))           # the printed answer line, so the Form shows its numbers (29 Nov)
        if not sv and not al: out[iid] = None; continue
        ids.append(iid)
        line = f'<div class="al">{H.escape(al)}</div>' if al else ''
        pages.append(f'<div class="pg">{RH.stack_fracs(RT.RW._paint_order(sv)) if sv else ""}{line}</div>')   # white-outlined labels as on paper
    if not ids: return out
    css = ('@page { size: 200mm 200mm; margin: 4mm; } body { margin: 0; background: #fff; font-family: Andika, sans-serif; } '
           '.pg { page-break-after: always; width: 192mm; height: 190mm; display: flex; flex-wrap: wrap; align-items: flex-start; } '
           '.pg svg { max-width: 190mm !important; max-height: 186mm !important; width: 190mm !important; height: auto !important; } '
           '.pg svg + svg { width: 92mm !important; } '
           '.al { width: 190mm; margin-top: 6mm; font: 700 22pt Andika, sans-serif; color: #111; text-align: center; }')
    doc = f'<!doctype html><html><head><meta charset="utf-8"><style>{RT._font_faces()}{css}</style></head><body>{"".join(pages)}</body></html>'
    with tempfile.TemporaryDirectory() as tmp:
        pdf = os.path.join(tmp, 'p.pdf')
        HTML(string=doc, base_url=B).write_pdf(pdf, **({'font_config': fc} if fc else {}))
        subprocess.run(['pdftoppm', '-r', '110', '-png', pdf, os.path.join(tmp, 'q')], check=True)
        pngs = sorted(glob.glob(os.path.join(tmp, 'q-*.png')), key=lambda f: int(re.search(r'-(\d+)\.png$', f).group(1)))
        for iid, f in zip(ids, pngs):
            im = Image.open(f).convert('RGB')
            bg = Image.new('RGB', im.size, (255, 255, 255))
            box = ImageChops.difference(im, bg).convert('L').point(lambda v: 255 if v > 12 else 0).getbbox()
            if not box: out[iid] = None; continue
            pad = 14
            im = im.crop((max(0, box[0] - pad), max(0, box[1] - pad), min(im.width, box[2] + pad), min(im.height, box[3] + pad)))
            sc = IMG_W / im.width
            if im.height * sc > 1100: sc = 1100 / im.height
            im = im.resize((max(1, round(im.width * sc)), max(1, round(im.height * sc))), Image.LANCZOS)
            canvas = Image.new('RGB', (max(IMG_W, im.width), im.height), (255, 255, 255))
            canvas.paste(im, ((canvas.width - im.width) // 2, 0))
            canvas.save(os.path.join(d, f'{iid}.png'), optimize=True)
            out[iid] = f'/lessons/tests/{slug(uid)}/img/{iid}.png'
    return out


def add_images(uid, plans, fc=None):
    """export the pictures of every item of a unit and put each item's path on it (it['image'])."""
    byid = {it['id']: it for P in plans.values() for f in ('pre', 'post') for it in P['forms'][f]}
    d = os.path.join(OUT, slug(uid), 'img')
    if os.path.isdir(d):
        for f in glob.glob(os.path.join(d, '*.png')): os.remove(f)
    paths = export_images(uid, byid, fc)
    for iid, it in byid.items(): it['image'] = paths.get(iid)
    return sum(1 for v in paths.values() if v)


# ------------------------------------------------------------------ items.json (for the Forms generator)
def forms_json(uid, plans):
    u = unit_info(uid)
    out = dict(about='Lesson-focused unit assessment items for the Forms generator (apps-script/Forms.gs): blank items and keys only, no '
                     'student data. One Form per assessment covers the three ways to take it (Student online, Teacher entered paper '
                     'copy, Teacher read aloud). Each version covers only the lessons that pacing taught in the unit.',
               unit=uid, name=u['name'], grade=u['grade'], strand=u['strand'], slug=slug(uid),
               ways=['Student online', 'Teacher entered paper copy', 'Teacher read aloud'],
               bands=dict(secure=0.8, developing=0.5),
               normalize=['strip', 'lowercase', 'collapse_spaces', 'remove_commas_in_numbers', 'unicode_fractions',
                          'units_long_or_short', 'money_QR_either_side'], versions={})
    for tr, P in plans.items():
        gt = P.get('gate') or {}
        v = dict(name=VNAME[tr], lessons_per_week=VPACE[tr], test_week=f'W{P["tw"]:02d}',
                 lessons=[dict(id=l.L['id'], title=l.L['title'], week=f'W{l.week:02d}', codes=l.codes, tested=l not in P['untested'])
                          for l in P['lessons']],
                 gate=dict(fail=gt.get('fail', 0), warn=gt.get('warn', 0), findings=gt.get('findings', [])), forms={})
        for form, fname, _ in FORMS:
            v['forms'][form] = dict(name=fname, paper=f'{slug(uid)}/{tr}-{form}.pdf', key=f'{slug(uid)}/{tr}-{form}-key.pdf',
                                    pages=(P.get('pages') or {}).get(form), minutes=round(len(P['forms'][form]) * MIN_PER_ITEM[u['grade']]),
                                    items=[dict(id=it['id'], n=it['n'], ccss=it['ccss'], review=bool(it.get('review')),
                                                ccss_label=ccss_label(it['ccss'], it['grade']) if it.get('grade') else ' · '.join(it['ccss']),
                                                prompt=plain(it['prompt']),
                                                form_prompt=it['form_prompt'], form=it['form_how'] or 'as on paper', kind=it['form_kind'],
                                                choices=it['choices'], answer=it['form_answer'], accept=it['form_accept'],
                                                paper_answer=it['answer'], answer_full=it['answer_full'], points=1,
                                                help=it['read_aloud'], read_aloud=it['read_aloud'], model_boxes=it['model_boxes'], answer_line=answer_line(it.get('work')), scoring=it.get('scoring', 'auto'),
                                                picture=bool(picture_svg(it)), image=it.get('image'),
                                                source_lesson=dict(id=it['lesson'], title=it['lesson_title'], url=f'/lessons/{it["lesson_slug"]}/',
                                                                   week=f'W{it["week"]:02d}', problem=it['source'], helper=it['helper']),
                                                how=it['how'], numbers_changed=it['mapping']) | CF.extra(it)
                                           for it in P['forms'][form]])
        out['versions'][tr] = v
    return out


# ------------------------------------------------------------------ plan one unit
def plan_unit(uid):
    """({version: plan}, None) or (None, the reason there is no test)."""
    um = T.unit_map()
    if uid not in um: return None, 'no lessons of its own on the calendar (its weeks review other units, or its lessons are enrichment)'
    by, tw, _sk = T.lessons_by_track(uid)
    plans = {}
    for tr in VERSIONS:
        if not by[tr]: continue
        forms, untested = build_items(uid, tr, by, tw)
        if not forms['pre']: continue
        plans[tr] = dict(by=by, tw=tw[tr], twall=tw, lessons=by[tr], forms=forms, untested=untested)
    if not plans: return None, 'no lesson of the unit on any pacing by its assessment week'
    return plans, None


def run_unit(uid, check_only, fc, report):
    plans, why = plan_unit(uid)
    if plans is None:
        print(f'NO TEST  {uid}: {why}', flush=True)
        return dict(unit=uid, test=False, why=why, fail=0)
    by = next(iter(plans.values()))['by']; tw = next(iter(plans.values()))['twall']
    nfail = 0
    for tr in VERSIONS:
        if tr not in plans:
            print(f'SKIP  {uid} {VSHORT[tr]:<9} no lesson of the unit on this pacing by W{tw[tr]:02d}: no version', flush=True)
            continue
        P = plans[tr]
        F = gate(uid, tr, P['forms'], by, tw, P['untested'])
        nf = sum(f['level'] == 'FAIL' for f in F)
        nfail += nf
        P['gate'] = dict(fail=nf, warn=len(F) - nf, findings=F)
        nnum = sum(it['how'] == 'numbers changed' for it in P['forms']['pre'])
        print(f"{'FAIL' if nf else 'PASS'}  {uid} {VSHORT[tr]:<9} {len(P['lessons']):2d} lessons, {len(P['forms']['pre']):2d} items "
              f"({nnum} with new numbers), test W{tw[tr]:02d}  ({nf} FAIL, {len(F) - nf} WARN)", flush=True)
        for f in F:
            if f['level'] == 'FAIL': print(f"    FAIL {f['rule']:<10} {f['where']:<28} {f['msg']}")
        if not check_only and not nf:
            P['pages'] = {}
            for form, _n, _x in FORMS:
                P['pages'][form] = build_test(uid, tr, form, P['forms'][form], by, tw, P['untested'], fc, report)
    if not check_only:
        nimg = add_images(uid, {tr: P for tr, P in plans.items() if not (P.get('gate') or {}).get('fail')}, fc)
        print(f'  {nimg} pictures exported for the Form', flush=True)
        d = os.path.join(OUT, slug(uid)); os.makedirs(d, exist_ok=True)
        for old in OLD_PILOT_FILES:                 # the superseded pilot versions (intervention / normal / priority)
            for ext in ('.pdf', '.html', '-key.pdf', '-key.html'):
                p = os.path.join(d, old + ext)
                if os.path.isfile(p): os.remove(p)
        json.dump(forms_json(uid, plans), open(os.path.join(d, 'items.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return dict(unit=uid, test=True, fail=nfail, plans=plans)


# ------------------------------------------------------------------ review page, index, report (from the built items.json)
def built():
    out = {}
    for p in glob.glob(os.path.join(OUT, '*', 'items.json')):
        try:
            d = json.load(open(p, encoding='utf-8'))
        except Exception:
            continue
        if 'versions' in d and 'unit' in d and d.get('kind') not in ('rung', 'quiz', 'domain'): out[d['unit']] = d   # weekly quizzes reuse unit ids; domain exams: render_domain_exam.py
    return out


def _ord():
    return {u['unit']: i for i, u in enumerate(units_list())}


def write_page():
    B_ = built(); order = _ord()
    rows, notest = [], []
    tot = dict(units=0, tests=0, items=0, numbers=0, fail=0)
    for u in sorted(units_list(), key=lambda u: (GRADES.index(u['grade']), order[u['unit']])):
        uid = u['unit']; g = u['grade']
        if uid not in B_: notest.append(u); continue
        d = B_[uid]; tot['units'] += 1
        cells = []
        for tr in VERSIONS:
            v = d['versions'].get(tr)
            if not v: cells.append('<td class="muted">no lesson of the unit on this pacing</td>'); continue
            fp = v['forms']['pre']; fq = v['forms']['post']
            nit = len(fp['items']); nnum = sum(1 for it in fp['items'] if it['how'] == 'numbers changed')
            gt = v.get('gate') or {}
            if gt.get('fail'):
                tot['fail'] += 1
                cells.append(f'<td><span class="bad">gate: {gt["fail"]} FAIL, not printed</span></td>'); continue
            tot['tests'] += 2; tot['items'] += nit + len(fq['items'])
            tot['numbers'] += nnum + sum(1 for it in fq['items'] if it['how'] == 'numbers changed')
            lnk = f'<a href="{fp["paper"]}">Pre</a><a href="{fp["key"]}">key</a> <a href="{fq["paper"]}">Post</a><a href="{fq["key"]}">key</a>'
            ntested = sum(1 for l in v['lessons'] if l['tested'])
            cells.append(f'<td class="files">{lnk}<br><span class="muted">{len(v["lessons"])} lessons ({ntested} with a question) · {nit} questions '
                         f'({nnum} new numbers) · {v["test_week"]} · {fp.get("pages") or "?"} / {fq.get("pages") or "?"} pages</span></td>')
        rows.append(f'<tr><td><span class="g" style="background:{RT.GRADE_COLOR[g]}">{g}</span></td><td><b>{H.escape(u["name"])}</b>'
                    f'<br><span class="muted">{uid} · {H.escape(u["strand"])} · {u["weeks"]}</span><br><a class="muted" href="{d["slug"]}/items.json">items.json</a></td>{"".join(cells)}</tr>')
    nt = ''.join(f'<li><b>{u["unit"]}</b> {H.escape(u["name"])} ({u["weeks"]}): no lessons of its own on the calendar (its weeks review '
                 f'other units, or its lessons are enrichment), so no test.</li>' for u in notest)
    page = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>Unit Assessments Review</title><meta name="robots" content="noindex"><style>{RT.PILOT_CSS}.bad{{color:#c0392b;font-weight:700}}</style></head><body><main>'
            f'<h1>Unit assessments: three pacings, pre and post</h1><p class="sub">Lesson-focused tests for every unit, PK4 to Grade 5. Each version '
            f'covers only the lessons that pacing teaches in the unit (Standard pacing 4 new lessons a week, Priority 3, Essential 2). Every '
            f'question is a problem from one of those lessons, drawn with the lesson\'s own picture, with new numbers; the CCSS code is printed '
            f'on every question. About 8 minutes each. Keys: answers, accepted forms, source lesson, read-aloud script, class record. '
            f'{tot["units"]} units, {tot["tests"]} assessments, {tot["items"]} questions ({tot["numbers"]} with new numbers). '
            f'Built {time.strftime("%Y-%m-%d")}.</p>'
            f'<div class="wrap"><table><tr><th>Grade</th><th>Unit</th><th>Standard pacing</th><th>Priority pacing</th><th>Essential pacing</th></tr>'
            f'{"".join(rows)}</table></div><h2>Units with no test</h2><ul>{nt}</ul>'
            f'<p class="muted">Alignment report: <a href="ALIGNMENT.md">ALIGNMENT.md</a>.</p></main></body></html>')
    open(os.path.join(OUT, 'unit-tests.html'), 'w', encoding='utf-8').write(page)
    p = os.path.join(OUT, 'index.json')
    data = json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else {}
    data['unit_tests'] = dict(
        about='Lesson-focused unit assessments, every unit PK4-G5, three versions (Standard, Priority, Essential pacing), pre and post. '
              'Built by lessons/_kit/render_unit_test.py; items from real lesson problems (tests/lesson_items.py).',
        generated=time.strftime('%Y-%m-%d'),
        units=[dict(unit=uid, name=d['name'], grade=d['grade'], strand=d['strand'], items=f'{d["slug"]}/items.json',
                    versions={tr: dict(test_week=v['test_week'], lessons=[l['id'] for l in v['lessons']],
                                       files={f: dict(paper=v['forms'][f]['paper'], key=v['forms'][f]['key'], items=len(v['forms'][f]['items']),
                                                      pages=v['forms'][f].get('pages')) for f in v['forms']})
                              for tr, v in d['versions'].items() if not (v.get('gate') or {}).get('fail')})
               for uid, d in sorted(B_.items(), key=lambda kv: (GRADES.index(kv[1]['grade']), order.get(kv[0], 999)))],
        no_test=[dict(unit=u['unit'], name=u['name'], why='no lessons of its own on the calendar') for u in notest])
    json.dump(data, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    return tot


def write_form_list():
    """lessons/tests/FORM_REPHRASED.md: every question whose Google Form version differs from the paper (Draw / Shade items
    and sentence frames made into one typed answer), and the ones the teacher marks on paper."""
    rows, paper = [], []
    for p in sorted(glob.glob(os.path.join(OUT, '*', 'items.json'))):
        d = json.load(open(p, encoding='utf-8'))
        for tr, v in (d.get('versions') or {}).items():
            for f, x in v['forms'].items():
                for it in x['items']:
                    if it.get('form') == 'rephrased':
                        rows.append(f'| {d["slug"]} | {tr}-{f} {it["n"]} | {it["prompt"]} | {it["form_prompt"]} | {it["answer"]} |')
                    elif it.get('form') == 'paper':
                        paper.append(f'| {d["slug"]} | {tr}-{f} {it["n"]} | {it["prompt"]} | {it.get("paper_answer", "")} |')
    out = ['# Google Form versions of the questions', '',
           'Curriculum lead, 28 Nov: a Draw / Shade question or a sentence frame becomes one typed answer in the Google Form '
           '(items.json form_prompt, answer; the picture is the Form image; help = the read-aloud line). Built by render_unit_test.py '
           'and render_rung_test.py.', '', f'## Rephrased ({len(rows)})', '', '| Test | Item | Paper | Form | Form answer |', '|---|---|---|---|---|'] + rows + \
          ['', f'## Paper only: the teacher marks the paper copy and enters right / wrong ({len(paper)})', '',
           '| Test | Item | Paper | Answer |', '|---|---|---|---|'] + paper
    open(os.path.join(OUT, 'FORM_REPHRASED.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    return len(rows), len(paper)


def write_report():
    """lessons/tests/ALIGNMENT.md from the built items.json (per unit and version: lesson -> week -> codes -> items), then
    the 27 Nov pilot pre-tests (render_test.py). Called by render_test.py too."""
    B_ = built(); order = _ord()
    intro = ['# Unit assessment alignment', '',
             'Built by `lessons/_kit/render_unit_test.py` (Tim, 28 Nov: one lesson-focused test per unit in three versions, one per '
             'pacing; pre and post). Per unit and version: the lessons that pacing\'s calendar (index.html PACING) gives it in the unit by '
             'its assessment week, their week and codes, and the questions (pre / post number) made from each. Enrichment lessons are never '
             'tested. "sampled" = the 8-minute test has no question from that lesson; every on-grade standard is still on the assessment.', '']
    body, gsum = [], {}
    for uid, d in sorted(B_.items(), key=lambda kv: (GRADES.index(kv[1]['grade']), order.get(kv[0], 999))):
        body += [f'## {uid} {d["name"]}', '', '| Version | Lessons | With a question | Questions (pre / post) | New numbers | Test week | Gate |',
                 '|---|---|---|---|---|---|---|']
        for tr, v in d['versions'].items():
            fp, fq = v['forms']['pre']['items'], v['forms']['post']['items']
            nn = sum(1 for it in fp + fq if it['how'] == 'numbers changed')
            gt = v.get('gate') or {}
            body.append(f'| {VNAME[tr]} | {len(v["lessons"])} | {sum(1 for l in v["lessons"] if l["tested"])} | {len(fp)} / {len(fq)} | '
                        f'{nn} of {len(fp) + len(fq)} | {v["test_week"]} | {gt.get("fail", 0)} FAIL, {gt.get("warn", 0)} WARN |')
            s = gsum.setdefault(d['grade'], dict(units=set(), tests=0, items=0, nn=0, fail=0))
            s['units'].add(uid); s['tests'] += 2; s['items'] += len(fp) + len(fq); s['nn'] += nn; s['fail'] += gt.get('fail', 0)
        body.append('')
        for tr, v in d['versions'].items():
            body += [f'### {VNAME[tr]}', '', '| Lesson | Id | Week | Lesson codes | Pre | Post |', '|---|---|---|---|---|---|']
            fp, fq = v['forms']['pre']['items'], v['forms']['post']['items']
            for l in v['lessons']:
                a = [f'{it["n"]} ({", ".join(it["ccss"])}; {it["source_lesson"]["problem"]}; {it["how"]})' for it in fp if it['source_lesson']['id'] == l['id']]
                b = [f'{it["n"]} ({it["source_lesson"]["problem"]})' for it in fq if it['source_lesson']['id'] == l['id']]
                body.append(f'| {l["title"]} | `{l["id"]}` | {l["week"]} | {", ".join(l["codes"])} | {"; ".join(a) or "sampled"} | {"; ".join(b) or "sampled"} |')
            body.append('')
            fs = [f for f in (v.get('gate') or {}).get('findings', []) if f['level'] == 'FAIL' or f['rule'] in ('ccss', 'time', 'coverage')]
            if fs: body += [f'- {f["level"]} {f["rule"]}: {f["where"]}: {f["msg"]}' for f in fs] + ['']
    head = ['## Summary by grade', '', '| Grade | Units | Tests | Questions | With new numbers | Gate FAIL |', '|---|---|---|---|---|---|']
    for g in GRADES:
        if g in gsum:
            s = gsum[g]
            head.append(f'| {g} | {len(s["units"])} | {s["tests"]} | {s["items"]} | {s["nn"]} ({100 * s["nn"] // max(1, s["items"])}%) | {s["fail"]} |')
    nt = [u for u in units_list() if u['unit'] not in B_]
    head += ['', 'No test (no lessons of their own on the calendar): ' + ', '.join(f'{u["unit"]} {u["name"]}' for u in nt) + '.', '']
    out = intro + head + body
    path = os.path.join(OUT, 'ALIGNMENT.md')
    tmp = path + '.pilot'
    try:
        RT.write_alignment(RT.all_units(), tmp)
        pilot = open(tmp, encoding='utf-8').read().split('\n', 1)[1]
        os.remove(tmp)
        out += ['---', '', '# Pilot pre-assessments and diagnostic (render_test.py, 27 Nov)', pilot]
    except Exception as e:
        out += ['', f'(pilot section not written: {type(e).__name__})']
    open(path, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    return path


def plan_print(uid):
    load_lessons()
    plans, why = plan_unit(uid)
    if plans is None: print(uid, 'NO TEST:', why); return
    for tr, P in plans.items():
        print(f'{uid} {VNAME[tr]}: {len(P["lessons"])} lessons, test W{P["tw"]:02d}, {len(P["forms"]["pre"])} items')
        for it, jt in zip(P['forms']['pre'], P['forms']['post']):
            print(f'   {it["n"]:2d} {it["lesson"]:<44} {it["source"]:<14} {it["how"][:16]:<16} {plain(it["prompt"])[:50]!r} -> {it["answer"]!r} | post {jt["answer"]!r}')
        for l in P['untested']: print('   sampled:', l.L['id'])


def items_only(uids, args):
    """rewrite the Form fields of built units' items.json (form_prompt, answer, accept, kind, help) from the plans made
    again (same seeds, same items; checked item by item), without printing PDFs or pictures again."""
    if '--grade' in args:
        g = args[args.index('--grade') + 1]
        uids = [u for u in uids if u != g] + [u['unit'] for u in units_list() if u['grade'] == g]
    load_lessons()
    bad = 0
    for uid in uids:
        p = os.path.join(OUT, slug(uid) if uid in T.unit_map() else '_none_', 'items.json')
        if not os.path.isfile(p): continue
        data = json.load(open(p, encoding='utf-8'))
        plans, why = plan_unit(uid)
        new = {it['id']: it for P in plans.values() for f in ('pre', 'post') for it in P['forms'][f]}
        n = 0
        for v in data['versions'].values():
            for f in v['forms'].values():
                for it in f['items']:
                    m = new.get(it['id'])
                    if not m or m['answer'] != it['paper_answer']: bad += 1; continue
                    it.update(prompt=plain(m['prompt']), form_prompt=m['form_prompt'], form=m['form_how'] or 'as on paper', kind=m['form_kind'],
                              answer=m['form_answer'], accept=m['form_accept'], help=m['read_aloud'], read_aloud=m['read_aloud'], choices=m['choices'])
                    n += 1
        json.dump(data, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(f'{uid}: {n} items rewritten', flush=True)
    print('mismatches:', bad)
    write_form_list()
    return 1 if bad else 0


def images_only(uids, args):
    """pictures for units already built: the plans are made again (the same seeds, the same items), checked against the
    built items.json item by item, then the PNGs are written and items.json gets the image paths."""
    if '--grade' in args:
        g = args[args.index('--grade') + 1]
        uids = uids + [u['unit'] for u in units_list() if u['grade'] == g and u['unit'] != g]
    load_lessons()
    from weasyprint.text.fonts import FontConfiguration
    fc = FontConfiguration()
    bad = 0
    for uid in uids:
        p = os.path.join(OUT, slug(uid) if uid in T.unit_map() else '_none_', 'items.json')
        if not os.path.isfile(p): print('not built:', uid); continue
        data = json.load(open(p, encoding='utf-8'))
        plans, why = plan_unit(uid)
        built_items = {it['id']: it for v in data['versions'].values() for f in v['forms'].values() for it in f['items']}
        new = {it['id']: it for P in plans.values() for f in ('pre', 'post') for it in P['forms'][f]}
        diff = [i for i in built_items if i not in new or plain(new[i]['prompt']) != built_items[i]['prompt'] or new[i]['answer'] != built_items[i]['answer']]
        if diff: print(f'MISMATCH {uid}: {len(diff)} items differ from the built test (rebuild it)'); bad += 1; continue
        n = add_images(uid, {tr: plans[tr] for tr in data['versions']}, fc)
        for iid, it in built_items.items():
            it['image'] = new[iid].get('image'); it['picture'] = bool(picture_svg(new[iid]))
        json.dump(data, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(f'{uid}: {n} pictures', flush=True)
    return 1 if bad else 0


def main(argv):
    args = list(argv)
    if '--page' in args:
        print(write_page()); print(write_report()); print(write_form_list()); return 0
    if '--plan' in args:
        for u in args[args.index('--plan') + 1:]: plan_print(u)
        return 0
    check_only = '--check-only' in args
    if '--items-only' in args:
        return items_only([a for a in args if not a.startswith('--')], args)
    if '--images-only' in args:
        return images_only([a for a in args if not a.startswith('--')], args)
    want, gs = [], []
    while '--grade' in args:
        i = args.index('--grade'); g = args[i + 1]; gs.append(g)
        want += [u['unit'] for u in units_list() if u['grade'] == g]
        del args[i:i + 2]
    want += [a for a in args if not a.startswith('--')]
    if not want: print(__doc__); return 2
    load_lessons()
    fc = None
    if not check_only:
        from weasyprint.text.fonts import FontConfiguration
        fc = FontConfiguration()
    report, res = [], []
    t0 = time.time()
    for uid in want:
        res.append(run_unit(uid, check_only, fc, report))
    nfail = sum(r['fail'] for r in res)
    print(f'Gate: {sum(1 for r in res if r["test"])} units with a test, {sum(1 for r in res if not r["test"])} with none; {nfail} FAIL findings')
    if not check_only:
        import check_test_layout as CL
        lr = report
        print(CL.report_text(lr))
        lay = {r['name']: dict(pages=r['pages'], fail=sum(f['level'] == 'FAIL' for f in r['findings']),
                               warn=sum(f['level'] == 'WARN' for f in r['findings']),
                               findings=[f for f in r['findings'] if f['level'] == 'FAIL']) for r in lr}
        tag = '-'.join(gs) if gs else 'units'
        json.dump(lay, open(os.path.join(OUT, f'layout-{tag}.json'), 'w'), indent=1)
        write_page(); write_report(); write_form_list()
        nfail += CL.n_fail(lr)
    print(f'done in {time.time() - t0:.0f}s')
    print('Next: python3 lessons/_kit/paper_cutouts.py 8977  (puts the paper cut-out of each question on its Form item)')
    return 1 if nfail else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
