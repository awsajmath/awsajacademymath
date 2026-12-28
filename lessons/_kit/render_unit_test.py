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

Part 1 (Tim, 13 Dec; PRE form only, the same on the 3 versions of a unit): the unit's 2 to 4 KEY SKILLS (key lessons:
prerequisite map tag "key" or pathway "critical", spread over the unit's standards) checked at earlier grades, from 3
grades below the unit's grade (lowest PK) up to one grade below: one item per key skill per grade, from that skill's
rung at that grade (assess/maps/<strand>.json, copies of the L8 prerequisite maps: the key lesson's ladder, then its
requires chain, then its skill ladder; lessons/intervention/pathways.json read for critical steps and requires). One
section per grade, lowest first, numbered 1 to k; Part 2 (the unit's lessons, above) goes on from k + 1. The key and
teacher notes print the stop rule (climb from the lowest grade, stop after 2 grades missed in a row: the level on each
skill), how to give it (whole class on paper G2 up, small group read-aloud PK to G1) and a level record. PK4 units have
no Part 1. items.json: part1 (skills, rungs, items). Part 1 gate: published lesson below the unit's grade, CCSS valid
and at or below the item's grade, number sentences keep their truth, language; a failing item is replaced.

    python3 render_unit_test.py --clean             # delete unit folders no longer in the unit map (retired units)

Gate (FAIL = that test is not printed): alignment (every item from a lesson that version taught in the unit by its
test week, published, on-grade, not enrichment); standards (item codes are the lesson's codes, in the school's
standards list, none above the grade; every on-grade standard of the version's lessons is on the test); answers
(every number sentence that was true in the lesson problem is true in the item and a false one stays false; every
changed answer number recomputed from the item's numbers; pre and post differ); language (no em dash, no US money
words, no decimals before G4, no percentages, no banned words, never "intervention" or "reteach"); layout
(check_test_layout.py).
"""
import os, re, sys, json, glob, time, io, contextlib, zlib, math, html as H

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


def about_minutes(part2, part1, grade):
    """the time on the key, for the whole paper. Part 1 has a stop rule, so with a Part 1 it is the longest time: "Up to about 17 minutes"
    (the same words on the board: lessons/paper/paper.js timeOf)."""
    return f'{"Up to about" if part1 else "About"} {(part1 + part2) * MIN_PER_ITEM[grade]:.0f} minutes'

PAGE_CAP = {'PK': 5, 'K': 5, 'G1': 5, 'G2': 5, 'G3': 4, 'G4': 4, 'G5': 4}
DESIGN_PAGES = {'PK': 3, 'K': 3, 'G1': 3, 'G2': 3, 'G3': 3, 'G4': 3, 'G5': 3}
GNAME = {'PK': 'PK4', 'K': 'Kindergarten', 'G1': 'Grade 1', 'G2': 'Grade 2', 'G3': 'Grade 3', 'G4': 'Grade 4', 'G5': 'Grade 5'}
READ_ALOUD = {'PK', 'K', 'G1', 'G2'}
OLD_PILOT_FILES = ('intervention', 'normal', 'priority')        # the 28 Nov pilot's three versions (superseded)

# the key: the answer digits in red in the same one-per-digit boxes as the paper (DESIGN_RULES 1; audit 05 split items)
KEY_DGT_CSS = """.dstrip.dgt .dc::after { content: attr(data-d); display: block; text-align: center; color: #c62828; font: 700 calc(var(--dsq) * .62) Andika, sans-serif;
  line-height: calc(var(--dsq) - 0.9mm); }"""
CSS3 = """
/* QC 15 Dec: a working grid never runs past its card (wide calc grids in half-width cells) */
.row > .cell.hasgrid { overflow: hidden; }
/* a calc question in a half-width card: the big sum line fits the card (126 × 5 = [ ] pushed G5.NBT post past the page) */
.row > .cell.calcA:not(:only-child) { min-width: 0; }
.row > .cell.calcA:not(:only-child) .cq { font-size: 6.8mm !important; }
.row > .cell.calcA:not(:only-child) .cband { min-width: 0; }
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

/* the big blue number (about 9 mm) is wider than the lesson's: the command and a multi-calculation header start after it (audit 13 Dec) */
.cell.calcA .cband:not(.chead) > .cpr { margin-left: 5mm; } .cell.calcA .cband.chead { padding-left: 13mm; }
.cband .ccss { font: 700 7.5pt Andika, sans-serif; color: #3d4752; background: #eef2f7; border: 0.7px solid #9aa6b2; border-radius: 1.5mm; padding: 0.2mm 1.3mm; }
.knote { position: absolute; right: 1.5mm; bottom: 1mm; max-width: 70%; font: 700 10pt Andika, sans-serif; color: #c62828; text-align: right;
  background: rgba(255,255,255,.92); border: 0.8px solid #c62828; border-radius: 1.5mm; padding: 0.4mm 1.5mm; z-index: 4; }
/* QC 15 Dec: a key's answer note that could not go in a box sits on its own row at the bottom of the card, under
   the picture and the answer row, never over them */
.cell > .knote.krow, .cell .mleft > .knote.krow { position: static !important; flex: none; align-self: flex-end; width: max-content; max-width: 100%;
  box-sizing: border-box; margin: 0.6mm -1mm -2mm auto; font-size: 8pt; line-height: 1.1; padding: 0.2mm 1.4mm; }   /* into the card's bottom padding */
.cell.kr > .vis, .cell.kr .pw > .vis, .cell.kr > .pw, html body .cell.kr.kr > .vis:is(div, div), html body .cell.kr.kr .pw > .vis:is(div, div) { min-height: 0 !important; }   /* the key's picture may give the note row its height */
.cell.calcA > .knote.krow { margin: 0.5mm 1.5mm 1mm auto; }
/* a calculation cell's answer box at the end of the problem line (calc_box) */
.cq .box.cqb { display: inline-block; position: relative; width: 3.2em; height: 1.15em; vertical-align: -0.22em; border: 0.55mm solid #111;
  border-radius: 1.2mm; background: #fff; box-sizing: border-box; margin-left: 0.12em; }
/* QC 15 Dec: the squared working grid stays inside its card (it ran past the card's border to the page margin) */
body .row > .cell.hasgrid > .gridpad { margin: 1mm 0 0.3mm !important; border: 0.3mm solid #9fb6cf !important; border-radius: 1mm; }
"""


# ------------------------------------------------------------------ data
_UL = None


def units_list():
    global _UL
    if _UL is None: _UL = json.load(open(UNITS_JSON, encoding='utf-8'))['units']
    return _UL


def current_units():
    """the units of the current unit map (Units tab: unit_map.json core units, retired ones left out), units.json order."""
    um = T.unit_map()
    return [u for u in units_list() if u['unit'] in um and um[u['unit']]['kind'] == 'core' and not um[u['unit']].get('retired')]


def stale_folders():
    """unit assessment folders (items.json of a unit test) whose unit is not in the current unit map."""
    cur = {u['unit'] for u in current_units()}
    out = []
    for p in sorted(glob.glob(os.path.join(OUT, '*', 'items.json'))):
        try: d = json.load(open(p, encoding='utf-8'))
        except Exception: continue
        if 'versions' in d and 'unit' in d and d.get('kind') not in ('rung', 'quiz', 'domain') and d['unit'] not in cur:
            out.append((os.path.dirname(p), d['unit']))
    return out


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


_ISTD = None
STRICT_GRADE = False      # render_domain_exam.py sets True: a lower grade's task is left out, not used last


STRAND_DOMS = {'counting-place-value': ('CC', 'NBT'), 'addition-subtraction': ('OA', 'NBT'), 'multiplication-division-operations': ('OA', 'NBT'),
               'fractions': ('NF',), 'measurement': ('MD',), 'statistics-data': ('MD',), 'geometry': ('G',)}


def item_std(l, label):
    """the item-level CCSS check of one lesson problem (tests/item_standards.json, QC 15 Dec 2026), or None when it is fine."""
    global _ISTD
    if _ISTD is None:
        f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tests', 'item_standards.json')
        _ISTD = json.load(open(f))['items'] if os.path.exists(f) else {}
    k = re.sub(r'[^a-z0-9]', '', str(l.L.get('id', '')).lower()) + '|' + str(label)
    e = _ISTD.get(k)
    if e is None and l.L.get('slug'): e = _ISTD.get(re.sub(r'[^a-z0-9]', '', l.L['slug'].lower()) + '|' + str(label))
    return e


def std_grade(e):
    g = str((e or {}).get('grade') or '')
    return -1 if g == 'PK' else 0 if g == 'K' else int(g[1]) if g[:1] == 'G' and g[1:2].isdigit() else None


def problem_codes(l, label, g, uid=None):
    """the CCSS codes printed on one item: the item check's codes where it re-chipped the problem, else the lesson's."""
    e = item_std(l, label)
    if e and e['verdict'] in ('rechip', 'too_easy'):
        cs = [c for c in e.get('ccss') or [] if CODE_RE.match(c) and code_g(c) <= gnum(g)]
        if cs: return cs[:2]
    return item_codes(l, g, uid)


def item_off_grade(l, label, g):
    """True when the item check found the problem tests a skill above grade g (left off g's tests)."""
    e = item_std(l, label)
    if e and e['verdict'] == 'exclude': return True
    if e and e['verdict'] == 'too_easy' and STRICT_GRADE: return True      # domain exams: on-grade items only (D3)
    if e and STRICT_GRADE and e['verdict'] == 'rechip' and e.get('ccss') and all(CODE_RE.match(c) and code_g(c) < gnum(g) for c in e['ccss']): return True
    sg = std_grade(e)
    return bool(e and e['verdict'] == 'off_grade' and sg is not None and sg > (-1 if g == 'PK' else gnum(g)))


def top_codes(l, g, uid=None):
    """the CCSS codes the lesson's first-choice problem really carries (item check 15 Dec): what an item from it covers."""
    c = lesson_candidates(l, uid) if uid else None
    return problem_codes(l, c[0][1].label, g, uid) if c else item_codes(l, g, uid)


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


def lesson_candidates(l, uid, wide=False):
    """[(score, P, (dA, infoA), (dB, infoB)[, sibling P])] for one lesson: its problems that make a pre and a post item.
    wide: every problem of the lesson, star 3 and multi-step too (audit 2, 13 Dec: post items when the easy ones run out)."""
    from tests import lesson_items as LI
    key = (uid, l.L['id'], wide)
    if key in _CAND: return _CAND[key]
    u = unit_info(uid); g = u['grade']
    out = []
    probs = LI.problems(l.L)
    easy = [P for P in probs if P.stars != 3 and not ((P.orig or {}).get('multistep') or (P.orig or {}).get('work') is True)]
    for P in (probs if wide else (easy or probs)):  # star 3 / multi-step problems only when the lesson has nothing else
        o = P.orig or {}
        if item_off_grade(l, P.label, g): continue          # QC 15 Dec: the problem tests a higher grade's skill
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
        _e = item_std(l, P.label)
        if _e and _e['verdict'] == 'too_easy': sc -= 12     # QC 15 Dec: a lower grade's task, used only when nothing else
        out.append((sc, P, (dA, iA), (dB, iB)))
    out.sort(key=lambda x: -x[0])
    # a problem with no number to change: the post-test uses a sibling problem of the lesson when there is one
    nonum = [x for x in out if x[2][1]['how'] != 'numbers']
    fixed = []
    for x in out:
        if x[2][1]['how'] == 'numbers': fixed.append(x); continue
        par = PARALLEL_POST.get((l.L['id'], x[1].label))
        if par and (not par.get('added') or uid in ADDED):     # a post item of the same kind as the pre item (assessment fix 6)
            import importlib
            mod = importlib.import_module('defs.' + par['module'])
            dB = dict(x[2][0], prompt=par['prompt'], svg=eval(par['svg'], vars(mod)), a=par['a'])
            if par.get('work'): dB['work'] = eval(par['work'], vars(mod))
            fixed.append((x[0], x[1], x[2], (dB, dict(x[2][1], sibling=par['sibling'], source_label=par['sibling'])), x[1])); continue
        _xc = set(problem_codes(l, x[1].label, g, uid))           # QC 15 Dec: the post sibling tests the same standard
        _same = lambda y: set(problem_codes(l, y[1].label, g, uid)) == _xc
        sib = next((y for y in nonum if y is not x and _same(y) and y[1].kind == x[1].kind and _helper(y[1]) == _helper(x[1])), None) or \
              next((y for y in nonum if y is not x and _same(y)), None)
        if sib: fixed.append((x[0], x[1], x[2], (sib[2][0], dict(sib[2][1], sibling=sib[1].label)), sib[1]))
        else: fixed.append((x[0] - 15,) + tuple(x[1:]))      # QC 15 Dec: pre and post would print the same: last choice
    fixed.sort(key=lambda x: -x[0])
    _CAND[key] = fixed
    return fixed


# A lesson problem whose test key differs from the lesson's (assessment fix 6, curriculum lead 29 Nov): G3 Shape "Circle all
# the isosceles triangles" is keyed A, C and D on the tests (D, the equilateral triangle, has 2 equal sides too). The lesson
# itself still teaches "exactly 2 equal sides" (its sort problem and guide), so the lesson file is not changed here.
# Picture fixes G3 (4 Dec): the lesson now draws D as a right triangle with no equal sides, so the lesson's key (A and C)
# is right under either definition and this entry is no longer needed.
# G3 Equivalent fractions on a number line You Do 1, 3 and 4 label every mark on both lines, so "Complete the equivalent
# fractions" had nothing to write (audit 13 Dec, G3 NF pre 7-8, post 7): on a test the matching marks on the bottom line
# are write-in boxes, as on the old Grade 3 fractions paper.
TEST_FIX = {
    ('G3_Equivalent_fractions_on_a_number_line', 'You Do 1'): dict(module='g3_equivalent_fractions_on_a_number_line',
        svg='eval:dnl(3, 6, 0, 1, top="improper", bot="improper", box_bot=(2, 4), w=380, fs=30)'),
    ('G3_Equivalent_fractions_on_a_number_line', 'You Do 3'): dict(module='g3_equivalent_fractions_on_a_number_line',
        svg='eval:dnl(5, 10, 0, 1, top="improper", bot="improper", box_bot=(4, 8), w=480, fs=26)'),
    ('G3_Equivalent_fractions_on_a_number_line', 'You Do 4'): dict(module='g3_equivalent_fractions_on_a_number_line',
        svg='eval:dnl(6, 3, 1, 2, w=380, fs=26, only_top={2, 4}, box_bot=(1, 2))'),
}


# Pre and post items that must be parallel (assessment fix 6, curriculum lead 29 Nov). The lesson's sibling problem of
# the same helper was a different task (G5 Shape pre-8 "Circle every name for this rhombus", post-8 "Count the right
# angles"); the post item is now the lesson's own parallel problem (its parallelogram version, which the lesson's
# exit_swap moved to You Do, so the def file's You Do list does not show it).
PARALLEL_POST = {
    ('G5_Classify_two_dimensional_figures_in_a_hierarchy', 'You Do 1'): dict(
        module='g5_classify_two_dimensional_figures', sibling='You Do 7',
        prompt='Circle every name for this parallelogram.', svg='quad("parallelogram")', a='quadrilateral, parallelogram'),
    # audit 2, 13 Dec: G5 Fractions A post forms repeated the pre forms (fraction problems get no new numbers)
    ('G5_Add_and_subtract_simple_fractions', 'You Do 7'): dict(
        module='g5_add_and_subtract_simple_fractions', sibling='You Do 7 (post)',
        prompt='Find 2/3 − 1/12 − 1/4.', svg='col(E((None, 12), "−", (1, 12), "−", (None, 12), fs=40), E("=", (None, 12), fs=40), gap=4)',
        a='8/12 − 1/12 − 3/12 = 4/12 = 1/3'),
    ('G5_Add_and_subtract_simple_fractions', 'You Do 8'): dict(
        module='g5_add_and_subtract_simple_fractions', sibling='You Do 8 (post)',
        prompt='The whole is 7/8. One part is 1/4. Find the other part.',
        svg='stack(fbars([R(8, 7, fill=C1, lab=(7, 8)), R(4, 1, fill=C2, lab=(1, 4))], unit=230, h=44, fs=30), col(E((7, 8), "−", (None, 8), "=", (None, 8), fs=36), gap=4))',
        a='7/8 − 2/8 = 5/8'),
    ('G5_Add_and_subtract_any_two_fractions', 'You Do 3'): dict(
        module='g5_add_and_subtract_any_two_fractions', sibling='You Do 3 (post)',
        prompt='Find 1/3 + 1/4. Circle the answer.', svg='xeq([(1, 3), "+", (1, 4), "=", "?"], fs=48)',
        work='choices(["2/7", "7/12", "2/12"])', a='7/12'),
    # the 2 lessons of 23 Dec (ADDED): the same question about other things. added: only on the tests that name the lesson
    ('G1_Compare_lengths_with_a_string', 'Exit ticket 2'): dict(added=True,
        module='g1_compare_lengths_with_a_string', sibling='Exit ticket 2 (post)', prompt='Which is shorter, the mat or the bench? Use the string.',
        svg='cmp([("mat", 4), ("string", 6), ("bench", 8)])', work='W2("mat", "bench")', a='mat'),
    ('G1_Compare_lengths_with_a_string', 'You Do 2'): dict(added=True,
        module='g1_compare_lengths_with_a_string', sibling='You Do 2 (post)', prompt='The string is as long as the rope. Which is shorter? Circle.',
        svg='cmp([("pen", 4), ("string", 7), ("rope", 7)])', work='W2("pen", "rope")', a='pen'),
    ('G1_Compare_lengths_with_a_string', 'You Do 4'): dict(added=True,
        module='g1_compare_lengths_with_a_string', sibling='You Do 4 (post)', prompt='Which is longer, the scarf or the belt? Use the string.',
        svg='cmp([("scarf", 7), ("string", 5), ("belt", 4)])', work='W2("scarf", "belt")', a='scarf'),
    ('G4_Sort_shapes_by_lines_and_angles', 'Exit ticket 1'): dict(added=True,
        module='g4_sort_shapes_by_lines_and_angles', sibling='Exit ticket 1 (post)', prompt='Which shape has parallel sides and no right angles? Write the letter.',
        svg='shapes(RHOMB, RTRAP, KITE)', work='CIRC(1)', a='A'),
    ('G4_Sort_shapes_by_lines_and_angles', 'Exit ticket 2'): dict(added=True,
        module='g4_sort_shapes_by_lines_and_angles', sibling='Exit ticket 2 (post)', prompt='Which one is a right triangle? Write the letter.',
        svg='shapes(OBT, _turn(RTRI, -40), EQT)', work='CIRC(1)', a='B'),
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


# lessons added after a unit or domain test was made (Tim, 23 Dec): their questions come ON TOP, every question the test
# already had stays. {unit or domain exam: {lesson id: the lesson problems to ask}}. render_domain_exam.py uses it too.
ADDED = {'G1.MD.2': {'G1_Compare_lengths_with_a_string': ['Exit ticket 2', 'You Do 2']},
         'G1.OA.1': {'G1_Word_problems_join_and_take_away': ['Exit ticket 1'], 'G1_Word_problems_how_many_more_how_many_fewer': ['Exit ticket 1'],   # 25 Dec
                     'G1_Find_the_missing_number_within_20': [], 'G1_Word_problems_put_together_and_take_apart': []},   # [] = not asked: the test already has this skill
         'G2.NBT.2': {'G2_Add_within_20_pick_a_fast_way': ['Exit ticket 1'], 'G2_Subtract_within_20_think_of_the_add_fact': ['Exit ticket 1']},
         'G4.G.1': {'G4_Sort_shapes_by_lines_and_angles': ['Exit ticket 1']},
         'DOMAIN.G1.MD': {'G1_Compare_lengths_with_a_string': ['You Do 4']},
         'DOMAIN.G4.G': {'G4_Sort_shapes_by_lines_and_angles': ['Exit ticket 2']}}


# one lesson's question in place of another's, on one version only (27 Dec): with the lessons across a 100 on Priority, its test
# would ask three column additions and no column subtraction. {(unit, version): {lesson chosen: lesson asked instead}}
INSTEAD = {('G2.NBT.2', 'priority'): {'G2_Add_two_numbers_no_exchange': 'G2_Subtract_two_numbers_across_a_10'}}


def with_instead(uid, tr, ls, chosen, untested):
    """chosen and untested with the INSTEAD lessons changed over, in calendar order."""
    new = INSTEAD.get((uid, tr)) or {}; by = {l.L['id']: l for l in ls}; chosen, untested = list(chosen), list(untested)
    for a, b in new.items():
        i = next((i for i, (l, _k) in enumerate(chosen) if l.L['id'] == a), None)
        if i is None or by.get(b) not in untested: continue
        untested[untested.index(by[b])] = chosen[i][0]; chosen[i] = (by[b], chosen[i][1])
    return sorted(chosen, key=lambda x: ls.index(x[0])), sorted(untested, key=ls.index)


def with_added(uid, tr, ls, g, pick):
    """pick: a choose function. It chooses from the other lessons; then the ADDED ones join, in calendar order."""
    new = ADDED.get(uid) or {}
    more = [l for l in ls if l.L['id'] in new and lesson_candidates(l, uid)]
    if not more: return pick(uid, tr, ls, g)
    res, left = pick(uid, tr, [l for l in ls if l not in more], g)
    res = list(res) + [(l, len(new[l.L['id']])) for l in more if new[l.L['id']]]
    return sorted(res, key=lambda x: ls.index(x[0])), list(left) + [l for l in more if not new[l.L['id']]]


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
        for c in top_codes(l, g, uid):
            if on_grade(c, g): need.add(RT.base_code(c))
    pick, covered = [], set()
    while need - covered:                      # greedy: the lesson that covers most uncovered standards
        mid = len(usable) / 2
        best = max((l for l in usable if l not in pick),
                   key=lambda l: (len({RT.base_code(c) for c in top_codes(l, g, uid)} & (need - covered)), -abs(usable.index(l) - mid)))
        gain = {RT.base_code(c) for c in top_codes(best, g, uid)} & (need - covered)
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


BORROWED_MAX = 6          # Tim, 25 Dec: "up to 6 more questions" on a Grade 3, 4 or 5 unit test


def choose_borrowed(uid, bor, chosen, g):
    """the borrowed lessons that get a question (one each, at most BORROWED_MAX): first the ones whose standard the unit's own
    questions miss, then the others spread over the unit."""
    usable = [l for l in bor if lesson_candidates(l, uid) and any(on_grade(c, g) for c in item_codes(l, g, uid))]
    codes = lambda l: {RT.base_code(c) for c in top_codes(l, g, uid) if on_grade(c, g)}
    have = {c for l, _k in chosen for c in codes(l)}
    pick = []
    while len(pick) < min(BORROWED_MAX, len(usable)):
        best = max((l for l in usable if l not in pick), key=lambda l: len(codes(l) - have))
        if not codes(best) - have: break
        pick.append(best); have |= codes(best)
    rest = [l for l in usable if l not in pick]
    slots = min(BORROWED_MAX - len(pick), len(rest))
    pick += [rest[int((i + .5) * len(rest) / slots)] for i in range(slots)]
    return sorted(pick, key=bor.index)


def _ans_sig(d):
    """an item's answer, plain and lower case ('' when it has none)."""
    return re.sub(r'\s+', ' ', plain(str(d.get('a') or ''))).strip().lower()


def _same_q(d1, d2):
    """two items that print the same: same words, same picture, same answer."""
    return (plain(str(d1.get('prompt') or '')) == plain(str(d2.get('prompt') or '')) and str(d1.get('svg') or '') == str(d2.get('svg') or '')
            and str(d1.get('work') or '') == str(d2.get('work') or '') and _ans_sig(d1) == _ans_sig(d2))


def p2_off_grade(d, g):
    """audit 2: a lesson problem that asks a lower or higher grade than the unit's (column subtraction in Grade 1 is 2.NBT;
    rounding a 2-digit number to the nearest 10 in Grade 4 is 3.NBT)."""
    t = ' '.join(plain(str(d.get(k) or '')) for k in ('prompt', 'work', 'a')).lower()
    nums = [int(x) for x in re.findall(r'(?<![\d.,])\d+(?![\d.,])', t)]
    if gnum(g) <= 1 and 'column' in t and ('subtract' in t or '−' in t): return True
    if gnum(g) >= 4 and 'round' in t and 'nearest 10' in t and 'nearest 100' not in t and nums and max(nums) < 100: return True
    return False


def build_items(uid, tr, by, tw, bor=()):
    """({'pre': [...], 'post': [...]}, untested lessons) for one version. bor: the lessons borrowed from another grade that this
    pacing taught in the unit; their questions come after the unit's own."""
    from render_domain_exam import fix_words          # "groups of" never "lots of", "jump" never "hop"
    u = unit_info(uid); g = u['grade']
    ls = by[tr]
    chosen, untested = with_added(uid, tr, ls, g, choose)
    if (uid, tr) in INSTEAD: chosen, untested = with_instead(uid, tr, ls, chosen, untested)
    if bor:
        more = choose_borrowed(uid, bor, chosen, g)
        untested = list(untested) + [l for l in bor if l not in more]
        chosen = list(chosen) + [(l, 1) for l in more]        # last: the unit's own questions keep their numbers (test_swaps.json)
    forms = {'pre': [], 'post': []}
    for l, k in chosen:
        cands = lesson_candidates(l, uid)
        cands = [x for x in cands if not (p2_off_grade(x[2][0], g) or p2_off_grade(x[3][0], g))] or cands   # audit 2
        want = (ADDED.get(uid) or {}).get(l.L['id'])
        if want: cands = sorted((x for x in cands if x[1].label in want), key=lambda x: want.index(x[1].label))
        pick, seen = [], set()                    # audit 13 Dec: no two questions in a form with the same answer from one lesson
        for x in cands:
            if len(pick) >= k: break
            s_ = _ans_sig(x[2][0])
            if s_ and s_ in seen: continue
            pick.append(x); seen.add(s_)
        pick += [x for x in cands if x not in pick][:k - len(pick)]
        used = {x[1].label for x in pick}
        for x in pick:
            sc, P, (dA, iA), (dB, iB) = x[:4]
            sibP = x[4] if len(x) > 4 else P
            if sibP is not P and sibP.label in used:        # the post-test never repeats another pre-test problem
                alt = next((y for y in cands if y[2][1]['how'] != 'numbers' and y[1].label not in used and y[1] is not P), None)
                if alt: sibP, dB, iB = alt[1], alt[2][0], dict(alt[2][1], sibling=alt[1].label)
                else: sibP, (dB, iB) = P, x[2]
            # audit 13 Dec: the post item word for word the pre item; audit 2: or the same problem with its choices reordered
            if _same_q(dA, dB) or (sibP is P and iB.get('how') != 'numbers' and not iB.get('source_label')):
                ok = lambda y: (y[1].label not in used and y[1].label != P.label and not _same_q(dA, y[2][0])
                                and _ans_sig(y[2][0]) not in seen and _ans_sig(y[2][0]) != _ans_sig(dA))
                alt = next((y for y in cands if ok(y)), None) or next((y for y in lesson_candidates(l, uid, wide=True) if ok(y)), None)
                if alt: sibP, dB, iB = alt[1], alt[2][0], dict(alt[2][1], sibling=alt[1].label)
            used.add(sibP.label)
            for form, d, info, PP in (('pre', dA, iA, P), ('post', dB, iB, sibP)):
                # a PARALLEL_POST item keeps P but is another lesson problem: its choice fix is the one of that problem
                # (audit 13 Dec: G5 Shape post 8, a parallelogram, was keyed with the rhombus problem's answer)
                lab = (info.get('source_label') if form == 'post' else None) or PP.label
                for dd in CF.split(l.L['id'], lab, d, PP.mod):     # audit 05: one question per item
                    dd = CF.prepare(l.L['id'], lab, dd)
                    it = make_item(uid, tr, form, len(forms[form]) + 1, l, PP, dd, info, g, tw[tr])
                    if dd.get('_split'): it['split'] = dd['_split']
                    forms[form].append(fix_words(CF.apply(l.L['id'], lab, it)))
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
        pat = r'[\s,;]*'.join(re.escape(x) for x in re.split(r'\s+', wtxt.strip()))   # a comma or ; between parts is a
        pat = pat.replace(re.escape('___'), r'([^\s,;·].*?)')                    # separator, never a blank's answer (13 Dec)
        for src in (plain(d.get('a')), ans):
            mm = re.search('^' + pat + r'(?=$|[.;,·(]|\s)', src) or re.search(pat + r'(?=$|[.;,·(]|\s)', src)
            if mm and all(x.strip() for x in mm.groups()):
                an = [x.strip() for x in mm.groups()]; break
    if nbox >= 2:
        k = iter('abcdefghijklmnopqrstuvwxyz')          # 16 Dec: a G3 quiz item had 11 blanks
        frame = re.sub(r'_{3}', lambda m: f'({next(k)}) ___', wtxt)
        an = [x.strip(' ,;·') for x in an]
        fa = '; '.join(an) if len(an) == nbox and all(an) else ans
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


NUM_FULL = re.compile(r'(?<![\d.])(?<!\d,)\d{1,3}(?:,\d{3})+(?:\.\d+)?(?!\d|,\d)|(?<![\d.])(?<!\d,)\d+(?:\.\d+)?(?!\d|[.,]\d)')


def fix_machine(a, full):
    """audit 2: the machine answer kept the full answer's numbers whole. "8; ; 5" -> "8; 5"; "5; 530; 80" from
    "5,530, 80,500, 85,000" -> "5,530; 80,500; 85,000"; "1" from "1,300, then 3,900" -> "1,300; 3,900"."""
    if not a or not isinstance(a, str): return a
    pairs = re.findall(r'\(\s*[−-]?\d+\s*,\s*[−-]?\d+\s*\)', full or '')
    if len(pairs) >= 2 and a.count('(') < len(pairs): return '; '.join(pairs)     # "(0, 0)," -> every ordered pair
    raw = [x.strip() for x in a.split(';')]
    parts = [x.strip(',').strip() for x in raw]
    parts = [x for x in parts if x]                      # "6; , 12; , 8" -> "6; 12; 8" (an empty slot is not an answer)
    if len(parts) < len(raw) and full:                   # a slot was empty: the full answer's list, if it is a plain one
        toks = [t.strip() for t in re.split(r'[;,]\s+', full) if t.strip()]
        short = [(re.match(r'[−-]?\d[\d.]*(?:/\d+)?', t) or re.fullmatch(r'[A-Za-z]', t)) for t in toks]
        if len(toks) > len(parts) and all(short): parts = [m.group(0) for m in short]
    whole = [m.group(0) for m in NUM_FULL.finditer(full or '')]
    if len(parts) == len(whole) > 1 and re.fullmatch(r'\d+', parts[-1]) and whole[-1].startswith(parts[-1] + '.'):
        parts[-1] = whole[-1]                             # "0.205; 0.35; 0.576; 0" from "..., 0.664" (25 Dec)
    big = [w for w in whole if ',' in w]
    frag = lambda x: re.fullmatch(r'\d{1,3}', x) and x not in whole and any(x in w.split(',') for w in big)
    if big and any(frag(x) for x in parts):
        return '; '.join(whole)
    return '; '.join(parts) if len(parts) > 1 or a.count(';') else (parts[0] if parts else a)


VERB = {frozenset('+'): 'Add.', frozenset('−'): 'Subtract.', frozenset('-'): 'Subtract.', frozenset('×'): 'Multiply.',
        frozenset('÷'): 'Divide.'}
UNIT_WORDS = re.compile(r'\b(?:cm|mm|km|m|kg|g|mL|ml|L|l|QR|dh|r)\b')


def verb_prompt(d):
    """a prompt that is only a number sentence with no verb ("4,914 ÷ 7") gets one in front ("Divide. 4,914 ÷ 7")
    (QC 15 Dec); an empty prompt over a bare calculation gets the verb alone. Returns the item unchanged otherwise."""
    pr = plain(d.get('prompt') or '')
    try: cp = R2.calc_parts(d)
    except Exception: cp = None
    if cp and (pr or not plain(d.get('work') or '')): return d     # a calculation cell keeps its band as it is
    t = pr or plain(d.get('work') or '')
    if not t or re.search(r'[A-Za-z]{2,}', UNIT_WORDS.sub('', t)) or re.search(r'[A-Za-z]{2,}', UNIT_WORDS.sub('', pr)): return d
    u = UNIT_WORDS.sub('', t)
    if not re.fullmatch(r'[\d,./\s+−×÷=<>()_?-]+', u) or not re.search(r'\d\s*[+−×÷-]\s*\d', u): return d
    ops = set(re.findall(r'(?<=[\d\s])[+−×÷](?=[\s\d])', u))
    v = VERB.get(frozenset(ops), 'Work it out.')
    return dict(d, prompt=f'{v} {d.get("prompt")}' if pr else v)


def frame_giveaway(w):
    """a reason frame that gives the answer away ("It is not, because ___" after True / False): the frame starts at
    "because", with a box wide enough for a reason (QC 15 Dec, g4-fractions-a post 7)."""
    if not isinstance(w, str): return w
    w = re.sub(r'\bIt (?:is not|isn[’\']t|is|does not|doesn[’\']t|was not|wasn[’\']t|was),\s*(<span class="nw">)?because\b', lambda m: (m.group(1) or '') + 'because', w)
    return re.sub(r'(because\s*)<span class="box"></span>', r'\1<span class="box" data-aw="14"></span>', w)


def result_of_prompt(prompt, a_full):
    """the result of the calculation the prompt asks for, read off the answer's working ("4 ÷ 7 = 0 r 4, ...
    4,914 ÷ 7 = 702" for "Divide. 4,914 ÷ 7" -> "702"), or None."""
    norm = lambda x: re.sub(r'\s+', '', x.replace('-', '−'))
    pm = re.findall(r'\d[\d,.]*\s*[+−×÷-]\s*\d[\d,.]*(?:\s*[+−×÷-]\s*\d[\d,.]*)*', plain(prompt))
    if len(pm) != 1: return None
    for sent in re.split(r'(?<=[\w)])\.\s+|;\s*|,\s+(?=\d)', a_full):
        if '=' not in sent: continue
        lhs, rhs = sent.rsplit('=', 1)
        if norm(lhs).endswith(norm(pm[0])) and re.fullmatch(r'\s*[\d,.]+(?:\s*r\s*\d+)?\s*\.?\s*', rhs):
            return rhs.strip().rstrip('.')
    return None


def make_item(uid, tr, form, n, l, P, d, info, g, tw):
    from tests import lesson_items as LI
    d = verb_prompt(dict(d, work=frame_giveaway(d.get('work'))))
    import name_fit                                # a long name beside its bar or stars, small enough to fit (23 Dec)
    d.update({k: name_fit.fit(d[k]) for k in ('svg', 'work') if d.get(k)})
    if not any('<svg' in str(d.get(k) or '') for k in ('svg', 'work', 'prompt')) and not d.get('img') and not d.get('calc'):
        d['prompt'] = re.sub(r' on the (?:dot )?grid\b', '', str(d.get('prompt') or ''))      # no grid is printed (23 Dec)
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
    ans, fa = fix_machine(ans, a_full), fix_machine(fa, a_full)        # audit 2: the machine answer splitter
    if not ch:                                     # QC 15 Dec: the final result, not the list of steps
        res = result_of_prompt(d.get('prompt'), a_full)
        if res and '=' in str(ans): ans = res
        if res and '=' in str(fa): fa = res
    if isinstance(fa, str): fa = '; '.join(_clean_part(x) for x in fa.split(';')) if ';' in fa else (_clean_part(fa) or fa)
    if not ch and re.search(r'<\s*,?\s*>|\bwrite\s*<', plain(d.get('prompt')), re.I) and isinstance(fa, str) and ';' not in fa and re.search(r'\d', fa):
        last = re.split(r',\s*so\s+|;\s*|\.\s+', fa.strip().rstrip('.'))[-1]     # "3/4 = 6/8, so 3/4 > 5/8": the sign (QC 15 Dec)
        sg = re.findall(r'\s([<>=])\s', f' {last} ')
        if len(sg) == 1 and len(fa) > 1: fa, fk = sg[0], 'text'
    places = len(re.findall(r'<span class="box', str(d.get('work') or ''))) + len(svg_cells_of(d))
    if not ch and fhow != 'paper' and places >= 2 and len([x for x in str(fa).split(';') if x.strip()]) < places:
        parts = box_answers(dict(answer_full=a_full, answer=ans), places)     # every blank, not only the first (QC 15 Dec)
        if parts and all(parts):
            fa, fk = '; '.join(parts), 'text'
            if 'with a ; between them' not in fp: fp = f'{fp} Type the {places} answers in order, with a ; between them.'
            fhow = fhow or 'rephrased'
    kind = kind_of(ans, ch)
    if fk == 'number' and ';' in str(fa): fk = None
    if not ch and fhow != 'paper':                 # a Form question must not print its own answer ("Shade 3 blocks" -> 3)
        parts = [x.strip() for x in re.split(r'[;,]', str(fa)) if x.strip()]
        toks = set(re.findall(r'(?<![\d.,/])\d[\d,]*(?:\.\d+)?(?:/\d+)?(?![\d.,/])', fp))
        if parts and all(re.fullmatch(r'\d[\d,]*(?:\.\d+)?(?:/\d+)?', x) and x in toks for x in parts):
            fp, fa, fk, fhow = f'{plain(d.get("prompt"))} (Teacher: check the paper copy. Type 1 if right, 0 if not.)', '1', 'number', 'paper'
    fk = fk or kind_of(fa, ch)
    return dict(form_prompt=fp, form_answer=fa, form_kind=fk, form_how=fhow, form_accept=accept_of(fa, fk), model_boxes=bool(d.get('model_boxes')),
        id=f'{uid.replace(".", "_")}-{tr}-{form}-{n}', n=n, unit=uid, version=tr, form=form,
        ccss=problem_codes(l, info.get('source_label') or P.label, g, uid), review=[c for c in problem_codes(l, info.get('source_label') or P.label, g, uid) if code_g(c) < gnum(g)], grade=g, lesson=l.L['id'], lesson_title=l.L['title'], lesson_slug=T.lesson_slug(l.L), week=l.week,
        lesson_codes=l.codes, source=info.get('source_label') or P.label, source_kind=P.kind, helper=_helper(P), how=how, mapping=mp,
        equations=info.get('equations', 0), derived=info.get('derived', 0),
        prompt=d.get('prompt', ''), svg=d.get('svg'), work=d.get('work', ''), a=d.get('a', ''),
        wide=None if d.get('calc') else d.get('wide'),   # a wide calculation printed with no grid to write on (audit 13 Dec)
        calc=d.get('calc'), h=d.get('h'), img=d.get('img'),
        answer=ans, answer_full=a_full, kind=kind, choices=ch, accept=accept_of(ans, kind), read_aloud=read_aloud(d, g, ch), scoring=scoring)


# ------------------------------------------------------------------ gate
MONEY_US = re.compile(r'[$¢]|\b(?:cents?|dollars?|penny|pennies|nickels?|dimes?)\b', re.I)
BANNED = re.compile(r'\b(pigs?|piglets?|hogs?|hams?|pork|lard|sows?|bacon)\b', re.I)
NOT_FOR_TEXT = re.compile(r'\b(intervention|reteach)\b', re.I)


def gate(uid, tr, forms, by, tw, untested, borrowed=()):
    from tests import lesson_items as LI
    F = []
    def add(level, where, rule, msg): F.append(dict(level=level, where=where, rule=rule, msg=msg))
    u = unit_info(uid); g = u['grade']; gn = gnum(g)
    name = f'{uid} {VSHORT[tr]}'
    std = RT.school_standards()
    taught = {l.L['id']: l for l in by[tr]}
    lent = {l.L['id'] for l in borrowed}
    for form in ('pre', 'post'):
        its = forms[form]
        if not its: add('FAIL', f'{name} {form}', 'items', 'no item'); continue
        for it in its:
            w = f'{name} {form} {it["n"]}'
            l = taught.get(it['lesson'])
            if not l: add('FAIL', w, 'alignment', f'{it["lesson"]} is not a lesson {VSHORT[tr]} pacing taught in {uid} by W{tw[tr]:02d}'); continue
            L = l.L
            loan = L['id'] in lent             # borrowed from another grade: "enrichment" there, on level here
            if L.get('enrichment') and not loan: add('FAIL', w, 'alignment', f'{L["id"]} is an enrichment lesson: never tested')
            if not l.published: add('FAIL', w, 'alignment', f'{L["id"]} is not published')
            if l.week > tw[tr]: add('FAIL', w, 'alignment', f'{L["id"]} is taught in W{l.week:02d}, after the assessment week W{tw[tr]:02d}')
            lg = {'PK4': 'PK', 'Kindergarten': 'K'}.get(L['grade'], L['grade'].replace('Grade ', 'G'))
            if lg != g and not loan: add('FAIL', w, 'alignment', f'{L["id"]} is a {lg} lesson, not {g}')
            if not it['ccss']: add('FAIL', w, 'ccss', 'no CCSS code')
            for c in it['ccss']:
                if not CODE_RE.match(c): add('FAIL', w, 'ccss', f'{c} is not a CCSS code')
                if code_g(c) > gn: add('FAIL', w, 'ccss', f'{c} is above {g}')
                _e = item_std(l, it['source'])
                if c not in l.codes and not (_e and c in (_e.get('ccss') or [])):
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
        claimed = {RT.base_code(c) for l in by[tr] for c in item_codes(l, g, uid) if on_grade(c, g)}
        need = claimed & {RT.base_code(c) for l in by[tr] if lesson_candidates(l, uid) for c in top_codes(l, g, uid) if on_grade(c, g)}
        for c in sorted(claimed - need):
            if form == 'pre': add('WARN', name, 'coverage', f'{c}: no problem of its lessons truly tests it (item check 15 Dec) or makes an assessment item (not tested)')
        got = {RT.base_code(c) for it in its for c in it['ccss']}
        miss = sorted(need - got)
        _dom = (re.findall(r'(?:^|\.)(CC|OA|NBT|NF|MD|G)(?:\.|$)', uid) or [None])[0]
        out_dom = [c for c in miss if _dom and c.split('.')[1] != _dom]     # QC 15 Dec: real chips can sit in a neighbour domain
        _sd = next((v for k, v in STRAND_DOMS.items() if uid.startswith('RUNG.' + k + '.')), None)
        if _sd: out_dom = [c for c in miss if c.split('.')[1] not in _sd]   # a step check: a chip outside its strand's domains
        miss = [c for c in miss if c not in out_dom]
        if out_dom: add('WARN', f'{name} {form}', 'coverage', f'{", ".join(out_dom)} (another domain, taught by these lessons) has no item')
        if _sd and form == 'post':      # a step check's Form B: the same lessons as Form A, a sibling problem chipped another way
            _pg = {RT.base_code(c) for it in forms['pre'] for c in it['ccss']}
            _soft = [c for c in miss if c in _pg]; miss = [c for c in miss if c not in _pg]
            if _soft: add('WARN', f'{name} {form}', 'coverage', f'{", ".join(_soft)}: the other form tests it; this form tests the same lessons')
        if miss and uid.startswith('STRAND.'):     # a placement check samples 3 questions a grade (Tim 15 Dec: selective, but broad)
            add('WARN', f'{name} {form}', 'coverage', f'{", ".join(miss)}: not sampled in this grade\'s 3 questions'); miss = []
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


# ------------------------------------------------------------------ Part 1 (PRE form only): the key skills at earlier grades
# Tim, 13 Dec: every PRE form starts with Part 1, the same for the 3 versions of a unit. It checks the unit's 2 to 4 KEY
# SKILLS (key lessons: map tag "key" or pathway "critical", spread over the unit's standards) at earlier grades: from 3
# grades below the unit's grade (lowest PK) up to one grade below. For each key skill and each grade: one item from that
# skill's rung at that grade (the prerequisite maps: the key lesson's ladder, then its requires chain, then its skill
# ladder). One section per grade, lowest first. Stop rule (key + teacher notes): climb from the lowest grade, stop after
# 2 grades missed in a row; the last grade right before that is the student's level on the skill.
MAPS_DIR = os.path.join(B, 'assess', 'maps')          # copies of the L8 prerequisite maps (maps/<strand>.json)
PATHWAYS = os.path.join(RT.SITE, 'intervention', 'pathways.json')
P1_BELOW = 3
P1_MIN, P1_MAX = 2, 4
SEC_LETTERS = 'ABC'
STUDENT_BAN = re.compile(r'\b(tests?|intervention|reteach\w*)\b|\blots of\b|\bhops?\b|—', re.I)
P1_CSS = """
.bar.sec-p1 { background: #e3ecf7; color: #1f4e8c; border-width: 0; }
.bar.sec-p2 { border-width: 0; }
.scorestrip .sc { margin-right: 2.2mm; } .scorestrip .sbox { width: 8mm; }
.bar .kstop { display: inline-block; margin-left: 3mm; font: 700 8.5pt Lexend, sans-serif; color: #c62828; }
"""
_MAPS = _SKILLS = _PSTEPS = _BYSLUG = None


def p1_grades(g):
    """the grades Part 1 checks for a unit of grade g: from 3 grades below (lowest PK) to one grade below."""
    i = GRADES.index(g)
    return GRADES[max(0, i - P1_BELOW):i]


def maps():
    """{slug: map lesson + strand} from the 8 prerequisite maps; {(strand, skill id): skill}."""
    global _MAPS, _SKILLS
    if _MAPS is None:
        _MAPS, _SKILLS = {}, {}
        for f in sorted(glob.glob(os.path.join(MAPS_DIR, '*.json'))):
            d = json.load(open(f, encoding='utf-8'))
            sid = os.path.basename(f)[:-5]
            for l in d['lessons']: _MAPS.setdefault(l['slug'], dict(l, strand_id=sid, strand_name=d['strand']))
            for s in d['skills']: _SKILLS[(sid, s['id'])] = s
    return _MAPS


def psteps():
    """{slug: pathway step} from lessons/intervention/pathways.json (read only)."""
    global _PSTEPS
    if _PSTEPS is None:
        _PSTEPS = {}
        for s in json.load(open(PATHWAYS, encoding='utf-8'))['strands']:
            for r in s['rungs']:
                for st in r['steps']: _PSTEPS.setdefault(st['step'], dict(st, strand_id=s['id'], strand_name=s['name'], rung=r['grade']))
    return _PSTEPS


def lesson_by_slug(s):
    global _BYSLUG
    if _BYSLUG is None:
        load_lessons()
        import lessons as LS
        _BYSLUG = {}
        for L in LS.LESSONS: _BYSLUG.setdefault(T.lesson_slug(L), L)
        lid = {L['id']: L for L in LS.LESSONS}
        for sl, st in psteps().items():           # a pathway step names its lesson by id
            if sl not in _BYSLUG and st.get('lessons') and st['lessons'][0] in lid: _BYSLUG[sl] = lid[st['lessons'][0]]
    return _BYSLUG.get(s)


def map_grade(s):
    m = maps().get(s)
    if m: return m['grade']
    st = psteps().get(s)
    if st: return st.get('rung') or st.get('grade_of')
    p = s.split('-', 1)[0].upper()
    return p if p in GRADES else None


def is_key(s):
    m = maps().get(s); st = psteps().get(s)
    return bool((m and m.get('tag') == 'key') or (st and st.get('critical')))


def requires_of(s):
    m = maps().get(s) or {}; st = psteps().get(s) or {}
    return list(dict.fromkeys((m.get('requires') or []) + (st.get('requires') or [])))


def rung_candidates(s, h):
    """the slugs that can stand for key lesson s's skill at grade h, best first: its map ladder's rung at h (the
    highest one when there are 2), then lessons of grade h on its requires chain (key lessons first, nearest first),
    then the rungs of grade h of its skill ladders (key rungs first)."""
    out = []
    m = maps().get(s) or {}
    out += list(reversed([x for x in m.get('ladder') or [] if map_grade(x) == h]))
    seen, q, found = {s}, [s], []
    while q:
        x = q.pop(0)
        for r in requires_of(x):
            if r in seen: continue
            seen.add(r)
            gr = map_grade(r)
            if gr == h: found.append(r)
            if gr and GRADES.index(gr) > GRADES.index(h): q.append(r)      # walk down to grade h, never below
    out += [x for x in found if is_key(x)] + [x for x in found if not is_key(x)]
    for sk in m.get('skills') or []:
        S = _SKILLS.get((m['strand_id'], sk)) if _SKILLS else None
        if not S: continue
        lad = [x['slug'] for x in S.get('ladder') or [] if x.get('grade') == h]
        out += [x for x in lad if is_key(x)] + [x for x in lad if not is_key(x)]
    return list(dict.fromkeys(out))


def p1_uid(uid, h, strand):
    puid = f'P1|{uid}|{h}|{strand}'
    if puid not in EXTRA_UNITS:
        EXTRA_UNITS[puid] = dict(unit=puid, grade=h, strand=strand, strand_slug='', kind='part1', kind_title='Unit assessment',
                                 name=unit_info(uid)['name'], code=uid, slug=slug(uid) + '-part1', ccss=[], weeks='')
    return puid


def p1_lesson(s, h):
    """(T.Lesson, reason): a published, non-enrichment lesson for map slug s at grade h with a CCSS code."""
    L = lesson_by_slug(s)
    if not L: return None, 'no lesson built'
    if not os.path.isfile(os.path.join(RT.SITE, T.lesson_slug(L), 'index.html')): return None, 'not published'
    if L.get('enrichment'): L = {k: v for k, v in L.items() if k != 'enrichment'}     # placed on the ladder by the map
    st = psteps().get(s) or {}
    lc = [c.strip() for c in (L.get('ccss') or '').split(',') if c.strip()]
    lc += [c for c in re.split(r'[,;]\s*', st.get('ccss') or '') if CODE_RE.match(c) and c not in lc]
    return T.Lesson(L['title'], 0, L, True, lc), None


# Part 1 by CCSS grade (audit 13 Dec, default the curriculum lead's go-ahead allows; can change later): an item sits in
# the section of its own CCSS grade. Its printed code must be of that grade, and what the problem asks must not be above
# it (content_grade: the lowest CCSS grade that asks it, from the words and numbers). A skill with no such item at a grade
# skips that grade, and the key says so.
_FRAC = re.compile(r'(?<![\d/])(\d+)\s*/\s*(\d+)(?![\d/])')


def content_grade(d):
    """the lowest CCSS grade (K = 0) whose standards ask what this problem asks, from its words and numbers."""
    from tests import lesson_items as LI
    txt = ' '.join(plain(str(d.get(k) or '')) for k in ('prompt', 'work', 'a'))
    t = txt.lower()
    nums = []
    for x in re.findall(r'(?<![\d.])\d[\d,]*(?:\.\d+)?', txt) + list(LI.svg_numbers(d)):
        try: nums.append(float(x.replace(',', '')))
        except ValueError: pass
    big = max(nums) if nums else 0
    g = 0
    up = lambda n: max(g, n)
    if re.search(r'(?<![\d,.])\d+\.\d+', txt) or 'decimal' in t or 'tenths' in t or 'hundredths' in t: g = up(4)
    fr = _FRAC.findall(txt)
    if fr or re.search(r'\bfraction|numerator|denominator', t): g = up(3)
    if fr and re.search(r'F\s*[+−-]\s*(\d+\s+)?F', _FRAC.sub('F', txt)):
        dens = {b for _a, b in fr}
        g = up(5 if len(dens) > 1 else 4)
    if fr and (re.search(r'\d+\s*/\s*\d+\s+of\b', txt) or re.search(r'[×x]\s*\d+\s*/|\d+\s*/\s*\d+\s*[×x]', txt)): g = up(4)
    if any(int(a) > int(b) for a, b in fr if int(b)) or re.search(r'\bmixed number|improper', t): g = up(4)
    if any(int(b) not in (1, 2, 3, 4, 6, 8) for _a, b in fr): g = up(4)      # 3.NF: denominators 2, 3, 4, 6, 8 only (13 Dec)
    if fr and re.search(r'part-whole|bar model', t): g = up(4)               # two fraction parts make a whole: adding fractions
    if re.search(r'\b(half|halves|quarter|third)s? of \d', t): g = up(2)
    if re.search(r'÷|\bdivid|\bdivision', t): g = up(3)
    if re.search(r'remainder|\br\s*\d', t): g = up(4)
    for a, op, b in re.findall(r'(\d[\d,]*)\s*([×÷])\s*(\d[\d,]*)', txt):
        a, b = int(a.replace(',', '')), int(b.replace(',', ''))
        if op == '×':
            if a <= 5 and b <= 5: g = up(2)
            else: g = up(3)
            if (a >= 10 and a % 10 and b >= 2) or (b >= 10 and b % 10 and a >= 2): g = up(4)
            if min(a, b) >= 10 and max(a, b) >= 100: g = up(5)
        else:
            g = up(3)
            if a >= 100: g = up(4)
            if b >= 10: g = up(5)
    if re.search(r'\bmultipl|\btimes\b', t): g = up(2)
    if re.search(r'\b(factor|multiple|prime)s?\b', t): g = up(4)
    adds = re.findall(r'(\d[\d,]*)\s*([+−-])\s*(\d[\d,]*)', txt)
    for a, op, b in adds:
        a, b = int(a.replace(',', '')), int(b.replace(',', ''))
        m = max(a, b, a + b if op == '+' else 0)
        if m > 1000: g = up(4)
        elif m > 100: g = up(2)
        elif m > 20: g = up(1 if op == '+' or (b % 10 == 0 and a % 10 == 0) else 2)
        elif m > 10: g = up(1)
        if op == '+' and min(a, b) >= 10 and a % 10 and b % 10: g = up(2)       # audit 2: 2-digit + 2-digit is 2.NBT.B.5 (1.NBT.C.4: + 1-digit or a ten)
    if re.search(r'(?<![\d,.])\d+\.\d+', txt) and re.search(r'[+−]|\badd|\bsubtract|\bcolumns?\b|\btotal|difference|how much (more|less)', t): g = up(5)   # audit 2: decimal sums are 5.NBT.B.7
    if 'column' in t: g = up(2)
    if big > 1000: g = up(4)
    elif big > 120: g = up(2)
    elif big > 100: g = up(1)
    if re.search(r'\btens?\b.*\bones?\b|\bones?\b.*\btens?\b|place value', t): g = up(1)
    if re.search(r'\bhundreds?\b', t) and not re.search(r'\bhundredths', t): g = up(2)
    if re.search(r'\bthousands?\b', t): g = up(4 if big > 1000 else 2)
    if re.search(r'\bround', t): g = up(4 if big >= 1000 else 3)
    if re.search(r"o'clock|half past", t): g = up(1)
    if re.search(r'quarter (past|to)|minutes? past|minutes? to|a\.m\.|p\.m\.', t): g = up(2)
    if re.search(r'\d+:\d\d', txt):
        mins = [int(x) for x in re.findall(r'\d+:(\d\d)', txt)]
        g = up(3 if any(m % 5 for m in mins) else (2 if any(m not in (0, 30) for m in mins) else 1))
    if re.search(r'how long|elapsed|later\b.*\btime|start(s|ed)? at .* end', t): g = up(3)
    if re.search(r'\bqr\b|riyal|dirham|\bdh\b|\bcoins?\b|\bnotes?\b worth', t): g = up(2)
    if re.search(r'\b(cm|centimet|metres?|meters?|inch|inches|feet|foot|ruler)\b', t): g = up(2)
    if re.search(r'\b(kg|kilogram|grams?|litres?|liters?|ml|millilit)\b', t): g = up(3)
    if re.search(r'\b(km|mm|kilomet|millimet|miles?|convert)\b', t): g = up(4)
    if re.search(r'perimeter|\barea\b|square units?', t): g = up(3)
    if re.search(r'volume|cubic|unit cubes', t): g = up(5)
    if re.search(r'acute|obtuse|degrees?|°|perpendicular|parallel|protractor|symmetr|right angle|isosceles|equilateral|scalene|reflex', t): g = up(4)
    if re.search(r'quadrilateral|rhombus|trapezi?o|pentagon|parallelogram|octagon', t): g = up(2)
    if re.search(r'coordinate|\baxis\b|\bplot the point', t): g = up(5)
    if re.search(r'\b(odd|even)\b', t): g = up(2)
    if re.search(r'bar (graph|chart)|pictogram|picture graph|line plot|tally', t): g = up(2 if re.search(r'bar|pictogram|picture graph|line plot', t) else 1)
    if re.search(r'\badd|\+|in total|altogether|more\b', t) and 10 < big <= 20: g = up(1)       # K adds within 10
    m_ = re.search(r'count\w*\b[^.]*?\b(?:in|by) (\d+)s\b', t)
    if m_: g = up(3 if m_.group(1) not in ('1', '2', '5', '10', '100') else (2 if m_.group(1) in ('2', '5', '100') or big > 100 else 0))
    FW = r'(halves|thirds|fourths|quarters|fifths|sixths|sevenths|eighths|ninths|tenths|twelfths)'
    for w in re.findall(r'\b' + FW + r'\b', t): g = up(2 if w in ('halves', 'thirds', 'fourths', 'quarters') else 3)
    if re.search(r'\d+ and \d+ ' + FW, t): g = up(4)
    if re.search(r'\b\d+ and (a|an|one|\d+) (half|third|fourth|quarter|fifth|sixth|seventh|eighth|ninth|tenth|twelfth)s?\b', t) or re.search(r'(?<![\d/])\d+ \d+/\d+', txt): g = up(4)   # audit 2: mixed numbers are 4.NF.B.3
    if re.search(FW, t) and re.search(r'\badd|\bsubtract|\+|−', t): g = up(4)
    for n in re.findall(r'out of (\d+)', t): g = up(3 if int(n) > 4 else 2 if int(n) == 3 else 1)
    if re.search(r'equal (parts|shares|pieces)', t):
        g = up(3 if big > 4 else 2 if big == 3 else 1)
    for n in re.findall(r'(?:parts of|partition|split) (\d[\d,]*)', t):
        n = int(n.replace(',', '')); g = up(4 if n > 1000 else 2 if n > 100 else 1 if n > 19 else 0)
    if re.search(r'\bhalf of (a number|\d)|\bdouble|\bhalve', t) and big > 10: g = up(2)
    if '%' in txt or 'percent' in t: g = up(6)
    return g


KEY_DOMAINS = {'NF': {'NF', 'G'}, 'NBT': {'NBT', 'CC', 'OA'}, 'OA': {'OA', 'NBT', 'CC'}, 'CC': {'CC', 'NBT', 'OA'},
               'MD': {'MD', 'G'}, 'G': {'G', 'MD'}, 'NS': {'NS', 'NF', 'NBT'}, 'RP': {'RP', 'NF', 'OA'}}


def code_domain(c):
    m = re.match(r'^(?:K|\d)\.([A-Z]+)\.', c)
    return m.group(1) if m else None



P1_BAD = set()          # (lesson id, problem label) that failed the Part 1 gate: never chosen again


ORAL_RE = re.compile(r'(?<!\w)(?:say\b(?! *s)|build\b|point to\b|show the\b|show me\b|tell\b|put \d+ (?:more )?counters?\b|clap\b|act out\b)', re.I)


def p1_item(uid, s, h, used, doms=None):
    """(lesson, x) the best problem of slug s at grade h for Part 1, or (None, reason). used: lesson ids taken. doms: the
    CCSS domains that stand for the key skill (None: any)."""
    l, why = p1_lesson(s, h)
    if not l: return None, why
    if l.L['id'] in used: return None, 'already on Part 1'
    m = maps().get(s) or {}
    puid = p1_uid(uid, h, m.get('strand_name') or (psteps().get(s) or {}).get('strand_name') or unit_info(uid)['strand'])
    ic = item_codes(l, h, None)
    if not ic: return None, f'no CCSS code at or below {h}'
    if not any(code_g(c) == gnum(h) for c in ic): return None, f'no {h} CCSS code'          # sorted by CCSS grade
    if doms and not any(code_domain(c) in doms for c in ic): return None, 'another CCSS domain than the key skill'
    from tests import lesson_items as LI
    from render_domain_exam import _variant_wrap
    old, oldv = globals()['SALT'], LI.variant
    globals()['SALT'] = f'part1|{uid}|'              # own numbers: never the lesson's, nor its own unit assessment's
    if not getattr(LI.variant, 'wrapped', False): LI.variant = _variant_wrap(LI.variant)
    try:
        cands = [x for x in lesson_candidates(l, puid) if len(CF.split(l.L['id'], x[1].label, x[2][0], x[1].mod)) == 1
                 and (l.L['id'], x[1].label) not in P1_BAD]
    finally:
        globals()['SALT'] = old; LI.variant = oldv
    if not cands: return None, 'no problem makes an item'
    cands = [x for x in cands if content_grade(x[2][0]) <= gnum(h)]       # what the problem asks is not above the section's grade
    if not cands: return None, f'every problem asks more than {h}'
    if gnum(unit_info(uid)['grade']) >= 2:          # audit 2: Grade 2 up does Part 1 on paper as a whole class
        cands = [x for x in cands if not ORAL_RE.search(plain(str(x[2][0].get('prompt') or '')))]
        if not cands: return None, 'only oral or hands-on problems (Part 1 is on paper from Grade 2)'
    num = [x for x in cands if x[2][1]['how'] == 'numbers']
    return (l, (num or cands)[0], puid), None


# Part 1 kept as it was when a reordered calendar or a newer map would pick weaker questions (25 Dec): key lesson -> its
# lesson at each earlier grade, in the order of the skills. A grade left out has no question for that skill.
P1_PIN = {'G4.G.1': {'g4-points-lines-line-segments-and-rays': {'G1': 'g1-draw-2d-shapes', 'G2': 'g2-recognise-and-describe-2d-shapes', 'G3': 'g3-quadrilaterals'},
                     'g4-regular-and-irregular-polygons': {'G1': 'g1-count-sides-on-2d-shapes', 'G2': 'g2-draw-polygons', 'G3': 'g3-polygons'},
                     'g4-understand-and-use-degrees': {'G1': 'g1-measure-in-centimetres'},
                     'g4-measure-angles-up-to-180': {'G1': 'g1-count-vertices-on-2d-shapes'}}}


def p1_plan(uid, by):
    """Part 1 of a unit (shared by its 3 versions): dict(grades, skills, items, notes) or None when there is no grade
    below the unit's grade (PK)."""
    from render_domain_exam import fix_words
    u = unit_info(uid); g = u['grade']
    hs = p1_grades(g)
    if not hs: return dict(grades=[], skills=[], items=[], notes=['PK4: no grade below, so no Part 1.'], thin=True)
    ls = list({l.L['id']: l for tr in ('standard', 'priority', 'essential') for l in by.get(tr) or []}.values())
    order = {l.L['id']: i for i, l in enumerate(ls)}
    keys = []
    for l in ls:
        s = T.lesson_slug(l.L)
        if not is_key(s): continue
        cs = [c for c in l.codes if CODE_RE.match(c) and on_grade(c, g)]
        keys.append(dict(lesson=l, slug=s, code=RT.base_code(cs[0]) if cs else None, codes=cs))
    notes = []
    if not keys:                      # a short unit with no key lesson: its own lessons stand for its key skills
        notes.append('no key lesson (map tag "key" or pathway critical) among the unit\'s lessons: the unit\'s lessons used')
        for l in ls:
            cs = [c for c in l.codes if CODE_RE.match(c) and on_grade(c, g)]
            keys.append(dict(lesson=l, slug=T.lesson_slug(l.L), code=RT.base_code(cs[0]) if cs else None, codes=cs))
    # each key lesson's rungs: the first candidate slug per grade that makes an item
    def doms_of(k):
        ds = {code_domain(c) for c in k['codes'] or k['lesson'].codes if CODE_RE.match(c)}
        return set().union(*(KEY_DOMAINS.get(x, {x}) for x in ds)) if ds else None
    def rungs(k, used):
        out = {}
        for h in hs:
            for c in rung_candidates(k['slug'], h):
                r, why = p1_item(uid, c, h, used.get(h, set()), k['doms'])
                if r: out[h] = (c, r); break
        return out
    for k in keys: k['doms'] = doms_of(k); k['rungs'] = rungs(k, {})
    keys = [k for k in keys if k['rungs']]
    sig = lambda k: tuple(k['rungs'].get(h, (None,))[0] for h in hs)
    # choose 2 to 4: one per standard first (the key lesson with the most grades covered), spread over the unit
    by_code = {}
    for k in keys: by_code.setdefault(k['code'], []).append(k)
    firsts = [max(v, key=lambda k: (len(k['rungs']), -order[k['lesson'].L['id']])) for v in by_code.values()]
    firsts.sort(key=lambda k: order[k['lesson'].L['id']])
    want = min(P1_MAX, max(P1_MIN, len(firsts)))
    pick, sigs = [], set()
    def add(k):
        if sig(k) in sigs or k in pick: return False
        pick.append(k); sigs.add(sig(k)); return True
    if len(firsts) > want:
        step = len(firsts) / want
        for i in range(want): add(firsts[min(len(firsts) - 1, int(i * step + step / 2))])
    for k in firsts:
        if len(pick) >= want: break
        add(k)
    rest = sorted([k for k in keys if k not in pick], key=lambda k: (-len(k['rungs']), order[k['lesson'].L['id']]))
    for k in rest:
        if len(pick) >= want: break
        add(k)
    pick.sort(key=lambda k: order[k['lesson'].L['id']])
    pin = P1_PIN.get(uid)
    if pin and all(any(k['slug'] == s for k in keys) for s in pin): pick = [next(k for k in keys if k['slug'] == s) for s in pin]
    else: pin = None
    # the items: per grade, per skill; a lower-grade lesson is used once on Part 1 (the next rung candidate otherwise)
    used = {h: set() for h in hs}
    items, skills = [], []
    for si, k in enumerate(pick, 1):
        sk = dict(n=si, key_lesson=k['lesson'].L['id'], key_title=k['lesson'].title, key_slug=k['slug'], codes=k['codes'],
                  map_skills=(maps().get(k['slug']) or {}).get('skills') or [], rungs={}, skipped={})
        for h in hs:
            got = None
            for c in ([x for x in [pin[k['slug']].get(h)] if x] if pin else rung_candidates(k['slug'], h)):
                r, why = p1_item(uid, c, h, used[h], k['doms'])
                if r: got = (c, r); break
            if not got:
                sk['rungs'][h] = None; sk['skipped'][h] = f'no {GNAME[h]} question: no {GNAME[h]} standard item on this skill\'s ladder'
                notes.append(f'Skill {si} ({k["lesson"].title}): no {h} item of a {h} CCSS standard on its ladder, so {h} is skipped for it'); continue
            c, (l, x, puid) = got
            used[h].add(l.L['id'])
            sk['rungs'][h] = dict(slug=c, lesson=l.L['id'], title=l.title)
            sc, P, (dA, iA) = x[0], x[1], x[2]
            d = CF.prepare(l.L['id'], P.label, dA)
            it = make_item(puid, 'part1', 'pre', 0, l, P, d, iA, h, 99)
            it = fix_words(CF.apply(l.L['id'], P.label, it))
            it['read_aloud'] = fix_words(dict(read_aloud=read_aloud(d, g, choices_of(d))))['read_aloud']    # the unit's class
            it.update(id=f'{uid.replace(".", "_")}-part1-{h}-{si}', unit=uid, version='all', part=1, p1_grade=h, skill=si,
                      skill_title=k['lesson'].title, rung_slug=c, key_slug=k['slug'])
            items.append(it)
        skills.append(sk)
    items.sort(key=lambda it: (GRADES.index(it['p1_grade']), it['skill']))
    for i, it in enumerate(items, 1): it['n'] = i
    thin = len(skills) < P1_MIN or any(v is None for sk in skills for v in sk['rungs'].values()) or len(hs) < P1_BELOW
    none_why = None if items else ('none of the unit\'s key skills has a question from a lower grade\'s CCSS standard on its ladder '
                                   '(the prerequisite maps), so there is nothing to check at earlier grades')
    if none_why: notes.append(f'no Part 1: {none_why}')
    return dict(grades=hs, skills=skills, items=items, notes=notes, thin=thin, n_key=len(keys), none_why=none_why)


def p1_gate(uid, P1):
    """the gate on Part 1: every item from a published lesson of its grade, CCSS codes valid and at or below that grade,
    in the school standards list; every number sentence keeps its truth, the answer is there; language."""
    from tests import lesson_items as LI
    F = []
    def add(level, where, rule, msg): F.append(dict(level=level, where=where, rule=rule, msg=msg))
    std = RT.school_standards()
    load_lessons()
    import lessons as LS
    lid = {L['id']: L for L in LS.LESSONS}
    for it in P1['items']:
        h = it['p1_grade']; w = f'{uid} Part 1 {it["n"]}'
        L = lid.get(it['lesson'])
        if not L: add('FAIL', w, 'source', f'{it["lesson"]} not found'); continue
        lg = {'PK4': 'PK', 'Kindergarten': 'K'}.get(L['grade'], L['grade'].replace('Grade ', 'G'))
        if lg != h: add('WARN', w, 'alignment', f'{L["id"]} is a {lg} lesson, on the {h} rung of the map')
        if GRADES.index(lg) >= GRADES.index(unit_info(uid)['grade']): add('FAIL', w, 'alignment', f'{L["id"]} is not below the unit\'s grade')
        if not os.path.isfile(os.path.join(RT.SITE, T.lesson_slug(L), 'index.html')): add('FAIL', w, 'alignment', 'not published')
        if not it['ccss']: add('FAIL', w, 'ccss', 'no CCSS code')
        elif not any(code_g(c) == gnum(h) for c in it['ccss']): add('FAIL', w, 'ccss', f'{" · ".join(it["ccss"])} is not a {h} standard (Part 1 sorts by CCSS grade)')
        if content_grade(it) > gnum(h): add('FAIL', w, 'off-grade', f'the problem asks Grade {content_grade(it)} work, above {h}')
        for c in it['ccss']:
            if not CODE_RE.match(c): add('FAIL', w, 'ccss', f'{c} is not a CCSS code')
            if code_g(c) > gnum(h): add('FAIL', w, 'ccss', f'{c} is above {h}')
            ck = RT.GKEY.get(code_g(c))
            if ck and RT.base_code(c) not in std.get(ck, set()) and c not in std.get(ck, set()):
                add('FAIL', w, 'ccss', f'{c} is not in the school standards list for {ck}')
        P = next((p for p in LI.problems(L) if p.label == it['source']), None)
        if P is None: add('FAIL', w, 'source', f'{it["source"]} of {L["id"]} not found')
        else:
            e0 = [t for _x, t in LI.equations(LI.filled_text(P.orig))]
            e1 = [t for _x, t in LI.equations(LI.filled_text(it))]
            if it.get('split') and all(e1): e1 = e0
            if e0 != e1: add('FAIL', w, 'answer', f'a number sentence changed truth ({e0} -> {e1})')
            if it['how'] == 'numbers changed' and LI.visible_numbers(it) == LI.visible_numbers(P.orig) and LI.svg_numbers(it) == LI.svg_numbers(P.orig):
                add('WARN', w, 'numbers', 'the same numbers as the lesson problem')
        if not str(it.get('a') or '').strip(): add('FAIL', w, 'answer', 'no answer')
        for a in (it['answer'], it['form_answer']):
            if re.search(r'\S\s*[×÷+−=-]\s*$|^\s*$', str(a)): add('FAIL', w, 'answer', f'answer cut short: "{a}"')
        txt = ' '.join(plain(it.get(k)) for k in ('prompt', 'work', 'a'))
        if '—' in txt: add('FAIL', w, 'language', 'em dash')
        if MONEY_US.search(txt): add('FAIL', w, 'language', 'US money words (QR and dh only)')
        if BANNED.search(txt): add('FAIL', w, 'language', 'banned word')
        m = STUDENT_BAN.search(txt)
        if m: add('FAIL', w, 'language', f'"{m.group(0)}" on the page')
        if '%' in txt or re.search(r'\bpercent', txt, re.I): add('FAIL', w, 'off-grade', 'percentages are Grade 6')
        decs = re.findall(r'(?<![\d,])\d+\.\d+', plain(it.get('prompt')) + ' ' + plain(it.get('work')) + ' ' + it['answer'])
        if decs and gnum(h) <= 3: add('FAIL', w, 'off-grade', f'decimal {decs[0]} before Grade 4')
        if it['how'].startswith('as in the lesson'): add('WARN', w, 'numbers', f'no number to change: {it["source"]} of {L["id"]} as the lesson has it')
    if P1['grades'] and len(P1['skills']) < P1_MIN: add('WARN', f'{uid} Part 1', 'thin', f'{len(P1["skills"])} key skill(s) with a rung below the unit\'s grade')
    for n in P1['notes']: add('WARN', f'{uid} Part 1', 'thin', n)
    return F


def p1_run(uid, by):
    """Part 1 planned and gated; an item that fails is never chosen again and Part 1 is planned again (3 rounds)."""
    for _ in range(4):
        P1 = p1_plan(uid, by)
        F1 = p1_gate(uid, P1)
        bad = {(it['lesson'], it['source']) for f in F1 if f['level'] == 'FAIL' for it in P1['items']
               if f['where'] == f'{uid} Part 1 {it["n"]}'}
        if not bad: break
        P1_BAD.update(bad)
    return P1, F1


def p1_level_rule(hs):
    names = [GNAME[h] for h in hs]
    return (f'Stop rule: start at Section A ({names[0]}) and climb one section (one grade) at a time. For each key skill, '
            f'stop after 2 grades missed in a row. The student\'s level on that skill is the last grade answered right before '
            f'the stop (both of the 2 lowest wrong: below {names[0]}; teach the skill\'s first rung). All right: ready for the '
            f'unit\'s grade on that skill. A skill with no question at a grade (the grid says skipped) skips that grade: it does not '
            f'count as missed. Each question sits in the section of its own CCSS grade.')


def student_words(html):
    """the words never allowed on a student page (test, intervention, reteach, lots of, hop, em dash)."""
    txt = re.sub(r'<(style|script|template)\b.*?</\1>', ' ', html, flags=re.S)
    heads = ' '.join(re.findall(r'<template id="(?:headTpl|footTpl)">(.*?)</template>', html, flags=re.S))
    txt = H.unescape(re.sub(r'<[^>]+>', ' ', txt + ' ' + heads))
    txt = re.sub(r'\bStrand placement test\b', ' ', txt)     # Tim 16 Dec: the name he chose for the strand tests
    return sorted({m.group(0).lower() for m in STUDENT_BAN.finditer(txt)})


def p1_mode(g):
    return ('Whole class on paper (Grade 2 and up): each student works Part 1, then Part 2. Read any question aloud on request.'
            if gnum(g) >= 2 and g not in ('PK', 'K') else
            'Small group read-aloud (PK4 to Grade 1): read each Part 1 question aloud to a small group, point to the picture, '
            'and record what each child says, points to or writes. Stop a child by the stop rule.')


# ------------------------------------------------------------------ HTML
def cell(it, n, idx, key=False):
    c = calc_box(RT.item_cell(it, n, idx, False, ''))
    code = ccss_label(it["ccss"], it["grade"]) if it.get("grade") else " · ".join(it["ccss"])
    tag = f'<div class="ccssl"><span class="ccss">{code}</span></div>'
    wmm = 1.55 * len(code) + 4
    m = re.match(r'(<div data-q="[^"]*" class="[^"]*"[^>]*>)', c)
    if 'class="cband chead"' in c[:600]:   # several calculations: the chip on the header line, not over the first one (audit 13 Dec)
        c = c.replace('<div class="cband chead">', f'<div class="cband chead"><span class="ccss" style="float:right;margin:0 0 0 2mm">{code}</span>', 1)
    elif 'class="cband"' in c[:400]:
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
            # QC 15 Dec: the answer goes in red in the problem's answer box (calc_box, fill_keys); this note is kept
            # only when it cannot (then on its own row at the bottom of the card)
            c = c[:-6] + f'<div class="knote">Answer: {ans}</div>' + c[-6:]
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
            if re.search(r'class="[^"]*\bkc\b', c):      # the right choice circled on the key: the in-flow answer line would push the
                c = re.sub(r'<div class="knote kn5">(?:(?!</div>).)*</div>', '', c, count=1, flags=re.S)   # choices out of the cell
        if m and tag in c and '<div class="qh">' in c:
            # as on the paper: the chip on the prompt's line; the red answer note keeps the line under the prompt to
            # itself (.ccssl.kline, answer_boxes.KEY_CSS), never over the answer boxes
            kn = re.search(r'<div class="knote">(?:(?!</div>).)*</div>' + re.escape(tag), c, flags=re.S)
            if kn: c = c.replace(kn.group(0), '<div class="ccssl kline">' + kn.group(0)[:-len(tag)] + '</div>', 1)
            else: c = c.replace(tag, '', 1)
            c = c.replace('<div class="qh">', f'<div class="qh"><span class="ccss qc">{code}</span>', 1)
        # QC 15 Dec: the note rides on the cell as data-kn, so the key's cell is laid out exactly as the student's
        # (rows_of, side lines); fill_cell writes the answers in place and puts the note back only when it must
        notes = re.findall(r'<div class="knote(?: kn5)?">((?:(?!</div>).)*)</div>', c, flags=re.S)
        if notes:
            c = re.sub(r'<div class="knote(?: kn5)?">(?:(?!</div>).)*</div>', '', c, flags=re.S).replace('<div class="ccssl kline"></div>', '')
            gt = c.index('>')
            c = c[:gt] + f' data-kn="{H.escape(notes[0], quote=True)}"' + c[gt:]
    return c


# ------------------------------------------------------------------ QC 15 Dec: shared layout and answer-key fixes
# (every assessment builder prints its cells with cell(), RT.rows_of and RT.print_pair, so the fixes here reach unit,
# rung, strand, domain and weekly quiz pages alike)
CQ_LAST = re.compile(r'(<p class="cq" style="font-size:)([0-9.]+)(mm">)((?:(?!</p>).)*)(</p>)(?=</div><div class="cgrid">)', re.S)


def calc_box(c):
    """a calculation cell (the problem on a white band over grid paper) gets an answer box at the end of its problem
    line, so the answer is always written in a box in the same place (QC 15 Dec: "85 cm − 13 cm =", "51 + 1")."""
    if 'calcA' not in c[:300] or 'cqb' in c: return c
    def one(m):
        t = m.group(4).rstrip()
        if not re.search(r'[=<>]\s*$', R2._text(t)): t += ' ='
        em = max(R2._em(R2._text(t)), 2)
        f = float(m.group(2))
        bh = R2.ANS_H.get(R2.GRADE, 15)
        room = (172 if re.search(r'class="[^"]*\bfull\b', c[:300]) else 86) / max(1, c.count('class="csub"'))
        br = ''
        if f * em + 1.6 * bh + 14 > room:                         # the box beside it does not fit: the type shrinks a little,
            f2 = (room - 1.6 * bh - 14) / em                      # or the box goes on the line under the problem
            if f2 >= f * .8: f = f2
            else: br = '<br>'
        return (f'{m.group(1)}{f:.2f}{m.group(3)}{t} {br}<span class="box cqb" style="height:{bh}mm;width:max(3.2em, {1.6 * bh:.0f}mm)">'
                f'</span>{m.group(5)}')
    return CQ_LAST.sub(one, c)


def _div_end(h, start):
    """index just after the </div> that closes the <div ...> opened at start."""
    depth = 0
    for t in re.finditer(r'<div\b[^>]*>|</div>', h[start:]):
        depth += 1 if t.group().startswith('<div') else -1
        if depth == 0: return start + t.end()
    return len(h)


def _span_end(h, start):
    """index just after the </span> that closes the <span ...> opened at start."""
    depth = 0
    for t in re.finditer(r'<span\b[^>]*>|</span>', h[start:]):
        depth += 1 if t.group().startswith('<span') else -1
        if depth == 0: return start + t.end()
    return len(h)


BOX_OPEN = re.compile(r'<span class="box(?P<cls>[^"]*)"(?P<attrs>[^>]*)>')
_PAREN = re.compile(r'(?<=\S)\s*\((?:[A-Da-d]|[^()]{0,40}[A-Za-z/][^()]{0,40})\)')


def _clean_part(x):
    """one blank's answer as typed: no "(D)" letter, no explanation in brackets, no full stop."""
    x = _PAREN.sub('', str(x)).strip().rstrip('.').strip()
    return x


def box_answers(it, k):
    """the item's answer split into k box answers ("5 in each pot. 15 ÷ 3 = 5." -> ["5", "5"]), or None."""
    for src in (it.get('form_answer'), it.get('answer_full'), it.get('answer')):
        parts = [x.strip() for x in re.split(r';\s*|\s+·\s+|(?<=[\w)])\.\s+', str(src or '')) if x.strip()]
        if len(parts) != k and k > 1:            # "200, 30 and 4" / "2 (2/9) and 5 (5/12)": a plain list of k numbers
            toks = [_clean_part(x) for x in re.split(r',\s*|\s+and\s+|(?<=\d)\.\s+', _clean_part(src or '')) if x.strip()]
            if len(toks) == k and all(re.fullmatch(r'(QR\s*)?-?[\d,]*\d(\.\d+)?(/\d+)?(\s*[a-zA-Z²]{1,6})?', t) for t in toks): parts = toks
        if len(parts) != k: continue
        out = []
        for x in parts:
            x = _clean_part(x)
            if '=' in x: x = x.rsplit('=', 1)[1].strip()
            m = re.match(r'^(QR\s*)?-?[\d,]+(\.\d+)?(/\d+)?', x)
            if m and (len(x) <= 8 or not re.search(r'[A-Za-z]{3}', x[m.end():m.end() + 1] or '')): out.append(m.group(0).strip())
            elif len(x) <= 6: out.append(x)
            else: return None
        return out
    return None


_SVG_RECT = re.compile(r'<rect\b[^>]*>')
_SVG_CIRC = re.compile(r'<circle\b[^>]*>')


def _attr(tag, a):
    m = re.search(rf'\s{a}="(-?[0-9.]+)"', tag)
    return float(m.group(1)) if m else None


def svg_cells(svg):
    """the write-in cells of a picture as (x, y, w, h) in its own units: cells marked data-cell="1", else (on a
    picture students write on) white boxes and circles with an outline that have nothing printed in them."""
    if '<svg' in svg[5:]: return []                       # a picture inside a picture: its units are not the outer ones
    head = svg[:svg.index('>') + 1]
    marked = 'data-cell="1"' in svg
    if not marked and 'data-write' not in head: return []
    texts = [(_attr(t, 'x'), _attr(t, 'y')) for t in re.findall(r'<text\b[^>]*>', svg)]
    out = []
    for m in list(_SVG_RECT.finditer(svg)) + list(_SVG_CIRC.finditer(svg)):
        t = m.group(0)
        if 'transform=' in t: continue
        if marked:
            if 'data-cell="1"' not in t: continue
        elif 'data-cell="0"' in t or not re.search(r'fill="(white|#fff|#ffffff)"', t) or 'stroke=' not in t: continue
        if t.startswith('<rect'):
            x, y, w, h = (_attr(t, a) for a in ('x', 'y', 'width', 'height'))
            if None in (x, y, w, h) or not (16 <= h <= 140 and 16 <= w <= 160 and .45 <= w / h <= 2.4): continue
        else:
            cx, cy, r = (_attr(t, a) for a in ('cx', 'cy', 'r'))
            if None in (cx, cy, r) or not 10 <= r <= 80: continue
            x, y, w, h = cx - r, cy - r, 2 * r, 2 * r
        if any(tx is not None and ty is not None and x < tx < x + w and y < ty < y + h for tx, ty in texts): continue   # printed already
        out.append((m.start(), x, y, w, h, m.end()))
    out.sort()
    return [o[1:] for o in out]


def fill_svg(svg, ans_parts):
    """the answers in red in a picture's write-in cells: one part per cell, or one number's digits, right-aligned, one
    per cell in a row (column addition and subtraction). Returns the picture, or None when they do not match."""
    cells = svg_cells(svg)
    if not cells or not ans_parts: return None
    if len(ans_parts) == len(cells) and not (len(cells) > 1 and len(ans_parts) == 1): vals = list(ans_parts)
    elif len(ans_parts) == 1 and re.fullmatch(r'[\d,]+', ans_parts[0]):
        ds = [c for c in ans_parts[0] if c.isdigit()]
        row = all(abs(c[1] - cells[0][1]) < 2 for c in cells)          # one row of cells
        if not row or len(ds) > len(cells): return None
        vals = [''] * (len(cells) - len(ds)) + ds
    else: return None
    texts = set(re.findall(r'<text\b[^>]*>\s*([^<\s]+)\s*</text>', svg))
    def norm(v):                       # "2/3 = 6/9" -> "6/9"; a fraction in one cell: the part not printed beside it
        v = _clean_part(v)
        if '=' in v: v = v.rsplit('=', 1)[1].strip()
        f = re.fullmatch(r'(\d+)\s*/\s*(\d+)', v)
        if f and len(cells) == 1:
            v = f.group(1) if f.group(2) in texts else f.group(2) if f.group(1) in texts else v
        return v
    vals = [norm(v) for v in vals]
    if any(len(v) > 4 or '/' in v for v in vals): return None      # not one short answer per cell: the note says it
    out, last = [], 0                  # each answer goes right after its cell, so it is drawn in the cell's own group
    for (x, y, w, h, end), v in zip(cells, vals):
        if not v: continue
        fs = min(h * .7, w * 1.2 / max(1, len(v)))
        out.append(svg[last:end]); last = end
        out.append(f'<text x="{x + w / 2:.1f}" y="{y + h / 2 + fs * .36:.1f}" font-family="Andika, sans-serif" font-size="{fs:.1f}" '
                   f'font-weight="700" fill="#c62828" text-anchor="middle">{H.escape(v)}</text>')
    out.append(svg[last:])
    return ''.join(out)


def _outer_svgs(c):
    out, i = [], 0
    while True:
        j = c.find('<svg', i)
        if j < 0: return out
        depth, k = 0, None
        for t in re.finditer(r'<svg\b|</svg>', c[j:]):
            depth += 1 if t.group() == '<svg' else -1
            if depth == 0: k = j + t.end(); break
        if k is None: return out
        out.append((j, k)); i = k


def key_note_row(c, note):
    """the red answer note on a row of its own at the bottom of the card, under everything (QC 15 Dec: never pinned
    over the picture or the answer boxes). c: one whole cell."""
    if not note: return c
    note = re.sub(r'[.,;]?\s*\bthen:.*$', '', note, flags=re.I | re.S) or note     # QC 15 Dec: lesson follow-up talk is not the answer
    # one short line: stacked fractions as a/b (a stacked fraction made the row twice as tall)
    note = re.sub(r'<span class="sfrac[^"]*"><span class="fn">((?:(?!</span>).)*)</span><span class="fd">((?:(?!</span>).)*)</span></span>',
                  r'\1/\2', note)
    row = f'<div class="knote krow">{note}</div>'
    c = re.sub(r'class="([^"]*)"', r'class="\1 kr"', c, count=1)
    if 'mstep' in c[:300] and '<div class="mleft">' in c:
        i = c.index('<div class="mleft">'); e = _div_end(c, i)
        return c[:e - 6] + row + c[e - 6:]
    return c[:-6] + row + c[-6:]


def frame_answers(it, k):
    """each blank's answer read off the answer sentence by the printed frame ("39,474 + ___ = ___" against
    "39,474 + 1,462 = 40,936" -> ["1,462", "40,936"]), when the frame has exactly k blanks; else None."""
    w = plain(it.get('work') or '')
    if w.count('___') != k or k < 1 or not re.search(r'[A-Za-z0-9]', w.replace('___', '')): return None
    pat = r'[\s,;]*'.join(re.escape(x) for x in re.split(r'\s+', w.strip()))
    pat = pat.replace(re.escape('___'), r'([^\s,;·][^;·]*?)')
    for src in (plain(it.get('a') or ''), str(it.get('answer_full') or '')):
        mm = re.search(pat + r'(?=$|\s|[;·(]|[.,](?:\s|$))', src)
        if mm and all(x.strip() for x in mm.groups()):
            out = [_clean_part(x) for x in mm.groups()]
            if all(out) and all(len(x) <= 10 for x in out): return out
    return None


def circle_in_svg(c, ans):
    """a "Circle the number" answer drawn in the picture (number cards): a red ring round the one label that reads
    the answer. The cell, or None when no single label matches."""
    if not re.fullmatch(r'\d{1,3}|[A-D]', ans or ''): return None
    hits = []
    for j, k in _outer_svgs(c):
        for m in re.finditer(r'<text\b([^>]*)>\s*' + re.escape(ans) + r'\s*</text>', c[j:k]):
            if 'transform=' in m.group(1) or 'text-anchor="middle"' not in m.group(1): continue
            x, y, fs = _attr(m.group(0), 'x'), _attr(m.group(0), 'y'), _attr(m.group(0), 'font-size')
            if None in (x, y, fs): continue
            hits.append((j + m.end(), x, y, fs))
    if len(hits) != 1: return None
    e, x, y, fs = hits[0]
    ring = (f'<ellipse cx="{x:.1f}" cy="{y - fs * .35:.1f}" rx="{fs * (.55 + .3 * len(ans)):.1f}" ry="{fs * .8:.1f}" fill="none" '
            f'stroke="#c62828" stroke-width="{max(2, fs * .09):.1f}"/>')
    return c[:e] + ring + c[e:]


def _frac_role(c, pos):
    """'fn' or 'fd' when the box at pos sits in a stacked fraction's numerator or denominator, else None."""
    stack = []
    for t in re.finditer(r'<span\b([^>]*)>|</span>', c[:pos]):
        if t.group(0) == '</span>':
            if stack: stack.pop()
        else:
            m = re.search(r'class="(fn|fd)\b', t.group(1) or '')
            stack.append(m.group(1) if m else None)
    return next((x for x in reversed(stack) if x), None)


def frac_slots(c, boxes, it):
    """the answers of boxes that are stacked fractions (a numerator box, then its denominator box): each fraction of
    the answer fills one pair ("6/100; 85/100" -> 6, 100, 85, 100). {box index: answer} or {}."""
    roles = [_frac_role(c, b[0]) for b in boxes]
    units, i = [], 0
    while i < len(roles):
        if roles[i] == 'fn' and i + 1 < len(roles) and roles[i + 1] == 'fd': units.append((i, i + 1)); i += 2
        else: units.append((i,)); i += 1
    if len(units) == len(boxes): return {}
    parts = box_answers(it, len(units))
    if not parts:
        src = _clean_part(str(it.get('answer_full') or it.get('answer') or ''))
        src = src.rsplit('=', 1)[1] if src.count('=') == 1 and len(units) == 1 else src
        fr = re.findall(r'\d+\s*/\s*\d+|\d[\d,.]*', src)
        parts = fr if len(fr) == len(units) else None
    if not parts: return {}
    out = {}
    for u, v in zip(units, parts):
        f = re.fullmatch(r'(?:\d+\s+)?(\d+)\s*/\s*(\d+)', v.strip())
        if len(u) == 2:
            if not f: return {}
            out[u[0]], out[u[1]] = f.group(1), f.group(2)
        else: out[u[0]] = v
    return out


def fill_cell(c, it):
    """the key of one cell (c: the whole cell): the answers in red in its boxes (digit boxes digit by digit), its
    True / False picks and choices circled, its picture's write-in cells filled. The red note "Answer: ..." stays only
    when something could not be filled, and then on its own row at the bottom of the card."""
    gt = c.index('>')
    notes = [H.unescape(x) for x in re.findall(r' data-kn="([^"]*)"', c[:gt])]
    c = re.sub(r' data-kn="[^"]*"', '', c[:gt]) + c[gt:]
    notes += re.findall(r'<div class="knote(?: kn5)?">((?:(?!</div>).)*)</div>', c, flags=re.S)
    c = re.sub(r'<div class="knote(?: kn5)?">(?:(?!</div>).)*</div>', '', c, flags=re.S)
    c = c.replace('<div class="ccssl kline"></div>', '')
    done = 0                                                    # 1: every answer place filled, 2: nothing to fill
    frames = re.findall(r'<p class="frame">(?:(?!</p>).)*?<span class="pick">', c, flags=re.S)
    if frames and 'class="box' not in c:              # True / False (or other) picks, one row per sentence: circle the right one
        parts = [re.split(r'[\s(]', x.strip(), 1)[0].rstrip('.,').lower()
                 for x in re.split(r'(?<=[\w)])\.\s+|;\s*', str(it.get('answer_full') or '')) if x.strip()]
        rows = [r for r in re.finditer(r'<p class="frame">(?:(?!</p>).)*</p>', c, flags=re.S) if 'class="pick"' in r.group(0)]
        if parts and len(parts) == len(rows):
            ok, res, last = 0, [], 0
            for r, want in zip(rows, parts):
                seg = r.group(0)
                seg2 = re.sub(r'<span class="pick">([^<]*)</span>', lambda mm: (f'<span class="pick kc">{mm.group(1)}</span>'
                              if mm.group(1).strip().lower() == want else mm.group(0)), seg)
                ok += seg2 != seg
                res.append(c[last:r.start()] + seg2); last = r.end()
            res.append(c[last:])
            if ok == len(rows): c = ''.join(res); done = 1
    boxes = [(m.start(), _span_end(c, m.start()), m) for m in BOX_OPEN.finditer(c)]
    boxes = [b for k, b in enumerate(boxes) if not any(o[0] < b[0] < o[1] for o in boxes[:k])]   # outer boxes only
    filled_boxes = False
    if boxes and it.get('kind') != 'choice':
        noan = [k for k, b in enumerate(boxes) if 'data-an="' not in b[2].group('attrs')]
        per = {}
        fm = frame_answers(it, len(boxes))
        if fm:                                         # the answer read off the sentence itself wins over a guessed data-an
            boxes = [(b0, b1, m) for b0, b1, m in boxes]
            c2 = c
            for b0, b1, m in reversed(boxes):
                if 'data-an="' in m.group('attrs'):
                    tag = re.sub(r'\s*data-an="[^"]*"', '', m.group(0))
                    c2 = c2[:b0] + tag + c2[b0 + len(m.group(0)):]
            if c2 != c:
                c = c2
                boxes = [(m.start(), _span_end(c, m.start()), m) for m in BOX_OPEN.finditer(c)]
                boxes = [b for k, b in enumerate(boxes) if not any(o[0] < b[0] < o[1] for o in boxes[:k])]
            noan = list(range(len(boxes)))
            per = dict(enumerate(fm))
        if noan and not per:
            allp = box_answers(it, len(boxes))
            if allp: per = {k: allp[k] for k in noan}
            else:
                some = box_answers(it, len(noan)) if len(noan) < len(boxes) else None
                if some: per = dict(zip(noan, some))
                else: per = frac_slots(c, boxes, it)
        for k, v in list(per.items()):                 # a fraction answer for one box of a stacked fraction: its own part
            f = re.fullmatch(r'(\d+)\s*/\s*(\d+)', str(v))
            role = _frac_role(c, boxes[k][0])
            if f and role: per[k] = f.group(1) if role == 'fn' else f.group(2)
        n_ok, res, last = 0, [], 0
        for k, (b0, b1, m) in enumerate(boxes):
            res.append(c[last:b0]); last = b1
            seg = c[b0:b1]
            an = re.search(r'data-an="([^"]*)"', m.group('attrs'))
            ans = H.unescape(an.group(1)) if an else per.get(k)
            if 'class="kd"' in seg or 'class="kan"' in seg or 'data-d="' in seg:     # filled already (a dgt box prints its digits from data-d)
                res.append(seg); n_ok += 1; continue
            if ans is None:
                res.append(seg); continue
            if 'dstrip' in m.group('cls') or 'dgt' in m.group('cls'):
                ds = iter([ch for ch in ans if ch.isdigit()])
                seg2 = re.sub(r'<span class="dc"></span>', lambda mm: f'<span class="dc"><span class="kd">{next(ds, "")}</span></span>', seg)
                if seg2 == seg and '<span class="dc"' not in seg: seg2 = seg[:m.end() - b0] + f'<span class="kan">{H.escape(ans)}</span>' + seg[m.end() - b0:]
                seg = seg2
            else:
                lim = 3 if 'cqb' in m.group('cls') else 5
                fs = '' if len(ans) <= lim else f' style="font-size:{max(.45, lim / len(ans)):.2f}em"'
                seg = seg[:m.end() - b0] + f'<span class="kan"{fs}>{H.escape(ans)}</span>' + seg[m.end() - b0:]
            res.append(seg); n_ok += 1
        res.append(c[last:])
        c = ''.join(res)
        filled_boxes = n_ok == len(boxes)
        if filled_boxes: done = 1
    if not done and not boxes and it.get('kind') != 'choice':      # the picture's own write-in cells (column frames, tracks, part-whole circles)
        svgs = _outer_svgs(c)
        cand = [(j, k) for j, k in svgs if svg_cells(c[j:k])]
        if len(cand) == 1:
            j, k = cand[0]
            n = len(svg_cells(c[j:k]))
            parts = box_answers(it, n) if n > 1 else None
            lead = lambda x: (re.fullmatch(r'(\d[\d,]*)\s*[A-Za-z²]{0,6}\.?', _clean_part(x or '')) or ['', ''])[1]   # "93 cm" -> "93"
            cands = ([parts] if parts else []) + [[_clean_part(it.get('answer') or '')], [lead(it.get('answer'))], [lead(it.get('paper_answer'))]]
            frs = re.findall(r'(\d+)\s*/\s*(\d+)', _clean_part(it.get('answer_full') or it.get('answer') or ''))
            cl = svg_cells(c[j:k])
            if frs and 2 * len(frs) == n and all(abs(cl[2 * i][0] - cl[2 * i + 1][0]) < 3 and cl[2 * i + 1][1] > cl[2 * i][1] for i in range(len(frs))):
                cands.insert(0, [x for f in frs for x in f])      # stacked fractions in the picture: numerator, then denominator
            for p in cands:
                s2 = fill_svg(c[j:k], [x for x in p if x])
                if s2: c = c[:j] + s2 + c[k:]; done = 1; break
    if not done and not boxes and re.match(r'\s*circle\b', plain(it.get('prompt')), re.I):
        c2 = circle_in_svg(c, _clean_part(it.get('paper_answer') or it.get('answer') or ''))
        if c2: c, done = c2, 1
    if it.get('kind') == 'choice' and re.search(r'class="[^"]*\bkc\b', c): done = 1      # the right choice is circled
    if not done and re.search(r'class="pick kc"|class="ch[^"]*\bkc\b', c): done = 1
    if done or not notes: return c
    return key_note_row(c, notes[0])


def fill_keys(pool, its):
    """the key: each cell's answers filled in (fill_cell). its: the items by data-q index (a list, or a dict)."""
    get = its.get if isinstance(its, dict) else (lambda i: its[i] if 0 <= i < len(its) else None)
    out, pos = [], 0
    for m in re.finditer(r'<div data-q="youdo-(\d+)"', pool):
        if m.start() < pos: continue
        it = get(int(m.group(1)))
        if it is None: continue
        e = _div_end(pool, m.start())
        out.append(pool[pos:m.start()]); out.append(fill_cell(pool[m.start():e], it)); pos = e
    out.append(pool[pos:])
    return ''.join(out)


def key_accept(it):
    """the key table's "Counts as right" / "Accepted forms": the whole answer of a question with several boxes (QC
    15 Dec: "900" was shown for 90 and 900), else every accepted form of the one answer."""
    acc = list(it.get('accept') or [])
    full = str(it.get('answer_full') or '').strip()
    ans = str(it.get('answer') or '').strip()
    fa = [a for a in (it.get('form_accept') or []) if a]
    multi = len(re.findall(r'<span class="box', str(it.get('work') or ''))) >= 2 or len(svg_cells_of(it)) >= 2
    if multi and full and ans != full and it.get('kind') != 'choice':
        whole = [a for a in fa if ';' in a] or [full.rstrip('.')]
        return list(dict.fromkeys(whole))
    from tests import whole_counts as WC                          # a form cut at the first bracket, full stop or "·" (27 Dec)
    return [WC.whole(full)] if full and WC.cut(full, ' · '.join(str(a) for a in acc)) else acc


def svg_cells_of(it):
    w = str(it.get('work') or '') + str(it.get('svg') or '')
    return [x for j, k in _outer_svgs(w) for x in svg_cells(w[j:k])]


def build_html(uid, tr, form, its, key=False, part1=None):
    """the student page (key=True: the answer key pages). part1: the unit's Part 1 (p1_plan), printed first on the PRE
    form only: one section per grade, lowest first, numbered 1 to k; Part 2 (the unit's lessons) goes on from k + 1."""
    u = unit_info(uid); g = u['grade']; G_ = GNAME[g]
    p1 = (part1 or {}).get('items') if form == 'pre' else None
    R2.GRADE = G_; R2.MSTEP_COMPACT = False
    css = re.sub(r'@page\s*\{.*?\}\s*\}', '', RT.RS.css(R2.STYLE), flags=re.S)
    fname = dict((f, n) for f, n, _ in FORMS)[form]
    chip = f'<span class="gchip" style="background:{RT.GRADE_COLOR[g]}">{G_}</span>'
    trk = f'<span class="trk" style="background:{VCOLOR[tr]}">{VNAME[tr]}</span>'
    title = f'{u.get("kind_title", "Unit assessment")}: {H.escape(u["name"])}'
    head = (f'<div class="hdr"><div>Name: <span style="width:70mm">&nbsp;</span></div><div>Class: <span style="width:22mm">&nbsp;</span></div>'
            f'<div>Date: <span style="width:30mm">&nbsp;</span></div></div>'
            f'<div class="title" style="border-bottom-color:{RT.GRADE_COLOR[g]}">{chip}{title}{" · ANSWER KEY" if key else ""}{trk}'
            f'<small><span class="frm">{fname}</span>{G_} · {H.escape(u.get("code", uid))}</small></div>')
    foot = f'<span>{G_} · {H.escape(u.get("code", uid))} {H.escape(u["name"])} · {u.get("kind_title", "Unit assessment")} · {VNAME[tr]} · {fname}</span>'
    blocks = []
    def blk(inner, grow=False):
        inner = R2._num_space(inner, G_, 1, 180)
        inner = RH.stack_fracs(R2.flatten_svgs(R2.flexcells(inner)))
        inner = R2._cap_minh(inner)
        blocks.append(f'<div class="blk{" grow" if grow else ""}">{inner}</div>')
    ra = ('<span class="ra">The teacher reads every question aloud.</span>' if g in READ_ALOUD
          else '<span class="ra">You may ask for any question to be read aloud.</span>')
    k0 = len(p1) if p1 else 0
    if p1:
        blk(f'<div class="scorestrip"><span class="sc"><b>Part 1</b> <span class="sbox"></span>/ {k0}</span>'
            f'<span class="sc"><b>Part 2</b> <span class="sbox"></span>/ {len(its)}</span>{ra}</div>')
        for si, h in enumerate(part1['grades']):
            hi = [it for it in p1 if it['p1_grade'] == h]
            if not hi: continue
            cells = [cell(it, it['n'], it['n'] - 1, key) for it in hi]
            rs = RT.rows_of(cells, G_)
            lab = f'Part 1 · Section {SEC_LETTERS[si]}'
            if key: lab += f'<span class="kstop">{GNAME[h]} · stop after 2 grades missed in a row</span>'
            blk(f'<div class="bar sec-p1">{lab}<span class="hint">{"" if key else "Do what you can."}</span></div>' + rs[0], grow=True)
            for r in rs[1:]: blk(r, grow=True)
    else:
        blk(f'<div class="scorestrip"><span class="sc"><b>Score</b> <span class="sbox"></span>/ {len(its)}</span>{ra}</div>')
    cells = [cell(it, k0 + i + 1, k0 + i, key) for i, it in enumerate(its)]
    rs = RT.rows_of(cells, G_)
    hint = 'Show what you know.' if form == 'pre' else 'Show what you learned.'
    bar = f'<div class="bar sec-new{" sec-p2" if p1 else ""}">{"Part 2 · " if p1 else ""}{H.escape(u["name"])}<span class="hint">{hint}</span></div>'
    blk(bar + rs[0], grow=True)
    for r in rs[1:]: blk(r, grow=True)
    pk = g == 'PK'
    # blue circled question numbers: 7 mm on every assessment (curriculum lead, 13 Dec: the middle of 9 mm and the 6 mm lesson size)
    NUM_CSS = ('.qh > .num, .cband > .num { width: 7mm; height: 7mm; line-height: 7mm; font-size: 12pt; background: #1565c0; flex: none; '
               'margin-right: 1.8mm; } .qh > .prompt { padding-top: 0.6mm; }')
    style = (css + R2.LAYOUT_CSS + R2.GRADE_CSS + (R2.PK_CSS if pk else '') + RH.FRAC_CSS + R2.FRAC_SHEET_CSS + RT.TEST_CSS + CSS3
             + (KEY_DGT_CSS if key else '') + NUM_CSS + (P1_CSS if p1 else ''))
    body = f'pk fillg {R2.GRADE_SCALE["PK4"]}' if pk else RT._grade_body(g)
    pool = ''.join(blocks)
    if key: pool = fill_keys(pool, {**{it['n'] - 1: it for it in (p1 or [])}, **{k0 + i: it for i, it in enumerate(its)}})
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{style}</style></head><body class="{body}">'
            f'<template id="headTpl">{head}</template><template id="footTpl">{foot}</template>'
            f'<div id="pages"></div><div id="pool">{pool}</div><script>{R2.PAGINATE_JS}</script></body></html>')


def p1_notes(uid, part1, title):
    """the teacher pages of Part 1: how to give it, the stop rule, the skill by grade grid, the items, a level record."""
    u = unit_info(uid); g = u['grade']; P1 = part1
    hs = P1['grades']; p1 = P1['items']
    grid_h = ''.join(f'<th>Section {SEC_LETTERS[i]}: {GNAME[h]}</th>' for i, h in enumerate(hs))
    grid = []
    for sk in P1['skills']:
        tds = []
        for h in hs:
            it = next((x for x in p1 if x['skill'] == sk['n'] and x['p1_grade'] == h), None)
            tds.append(f'<td>Question {it["n"]}<br><span style="color:#555">{H.escape(it["lesson_title"])} ({" · ".join(it["ccss"])})</span></td>'
                       if it else f'<td class="muted">skipped: no {GNAME[h]} question on this skill (no {GNAME[h]} standard item on its ladder). '
                                  f'Do not count it as missed.</td>')
        grid.append(f'<tr><td><b>Skill {sk["n"]}</b>: {H.escape(sk["key_title"])}<br><span style="color:#555">{" · ".join(sk["codes"])}</span></td>{"".join(tds)}'
                    f'<td></td></tr>')
    rows = []
    for it in p1:
        acc = ' · '.join(H.escape(a) for a in key_accept(it))
        link = f'<a href="../../{it["lesson_slug"]}/">{H.escape(it["lesson_title"])}</a>'
        rows.append(f'<tr><td class="n">{it["n"]}</td><td class="ans">{RH.stack_fracs(H.escape(it["answer_full"] or it["answer"]))}</td>'
                    f'<td>{RH.stack_fracs(acc)}</td><td>{"<br>".join(it["ccss"])}</td>'
                    f'<td>{link}<br><span style="color:#555">{GNAME[it["p1_grade"]]} · skill {it["skill"]} · {H.escape(it["source"])}, {H.escape(it["how"])}</span></td>'
                    f'<td>{H.escape(it["read_aloud"])}</td></tr>')
    head = ('<tr><th style="width:7mm">#</th><th style="width:34mm">Answer</th><th style="width:40mm">Counts as right</th>'
            '<th style="width:20mm">CCSS</th><th style="width:56mm">Source lesson (grade, skill)</th><th>Read-aloud script</th></tr>')
    lead = (f'<p class="lead"><b>Part 1 (this pre-assessment only; the same on all 3 pacings)</b> checks the unit\'s {len(P1["skills"])} key '
            f'skills at earlier grades: one question per skill per grade, {GNAME[hs[0]]} to {GNAME[hs[-1]]}, one section per grade, lowest first. '
            f'Each question is a problem from the key lesson of that grade on the skill\'s ladder (the prerequisite maps). It does not count '
            f'in the Part 2 score.</p><ul class="rules"><li><b>How to give it:</b> {H.escape(p1_mode(g))} Read-aloud line for every '
            f'question: the table below.</li><li><b>{H.escape(p1_level_rule(hs))}</b></li><li>The level tells you where the student is on '
            f'each key skill: teach from the rung after it (the source lesson of the first question missed).</li></ul>')
    out = (f'<h1>{title}: Part 1<small>{GNAME[g]} · {uid} · key skills at earlier grades: how to give it, stop rule, answers, read-aloud</small></h1>'
           f'{lead}<h2>Key skills by grade</h2><table class="kt"><tr><th style="width:60mm">Key skill (the unit\'s key lesson)</th>{grid_h}'
           f'<th style="width:26mm">Level (write it)</th></tr>{"".join(grid)}</table>'
           f'<h2>Part 1 questions</h2><table class="kt">{head}{"".join(rows)}</table>')
    cols = ''.join(f'<th>{it["n"]}</th>' for it in p1) + ''.join(f'<th>Level<br>skill {sk["n"]}</th>' for sk in P1['skills'])
    body = ''.join(f'<tr><td class="nm"></td>{"<td></td>" * (len(p1) + len(P1["skills"]))}</tr>' for _ in range(18))
    out += (f'<div class="pg"><h1>{title}: Part 1 class record<small>Tick or cross each question; by the stop rule, write each '
            f'student\'s level (a grade, or "below {GNAME[hs[0]]}") per key skill. First names or class numbers only.</small></h1>'
            f'<table class="rec"><tr><th class="nm">Student (first name or number)</th>{cols}</tr>{body}</table></div>')
    return out


def notes_html(uid, tr, form, its, by, tw, untested, part1=None):
    u = unit_info(uid); g = u['grade']
    fname = dict((f, n) for f, n, _ in FORMS)[form]
    p1 = (part1 or {}).get('items') if form == 'pre' else None
    k0 = len(p1) if p1 else 0
    rows = []
    for it in its:
        acc = ' · '.join(H.escape(a) for a in key_accept(it))
        link = f'<a href="../../{it["lesson_slug"]}/">{H.escape(it["lesson_title"])}</a>'
        rows.append(f'<tr><td class="n">{k0 + it["n"]}</td><td class="ans">{RH.stack_fracs(H.escape(it["answer_full"] or it["answer"]))}</td>'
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
            f'{uid} that {VNAME[tr]} teaches by W{tw[tr]:02d}, and nothing else.{samp} {about_minutes(len(its), k0, g)}. '
            f'{when} No timer, no calculator.</p>'
            f'<ul class="rules"><li><b>Three ways to take it</b> (one Google Form for all three): <b>Student online</b>: the student types their ID '
            f'and name and answers. <b>Teacher entered paper copy</b>: after the student finishes this paper copy, you type the student\'s ID and '
            f'name and enter their answers. <b>Teacher read aloud</b>: read each question from the script below and enter the student\'s answer.</li>'
            f'<li>{ra}Point to the pictures; do not read out numbers that are only in a picture.</li>'
            f'<li><b>Score:</b> 1 point per question; a question with 2 or more boxes scores 1 only when every box is right. Score out of '
            f'{len(its)}. <b>At Target</b> 80% or more, <b>Approaching</b> 60 to 79%, <b>Emerging</b> 59% or less.</li>'
            f'<li>Every question is a problem from the lesson named in the table, drawn the same way, with new numbers. When a question is '
            f'wrong, that lesson teaches the skill.</li></ul>')
    if u.get('kind') == 'rung':
        lead = (f'<p class="lead"><b>Intervention pathway rung assessment</b>: {H.escape(u["name"])}. This {fname.lower()} covers only the Short '
                f'path of the rung: its {n_l} lessons, and nothing '
                f'else.{samp} {about_minutes(len(its), k0, g)}. '
                f'{"Give it before the rung lessons start." if form == "pre" else "Give it after the last rung lesson."} No timer, no calculator.</p>'
                + lead[lead.index('<ul class="rules">'):])
    title = f'{u.get("kind_title", "Unit assessment")}: {H.escape(u["name"])} · {VNAME[tr]} · {fname} · Key'
    cols = ''.join(f'<th>{k0 + n}</th>' for n in range(1, len(its) + 1))
    body = ''.join(f'<tr><td class="nm"></td>{"<td></td>" * (len(its) + 2)}</tr>' for _ in range(18))
    rec = (f'<div class="pg"><h1>{title}: {"Part 2 " if p1 else ""}class record<small>1 point per question. At Target 80% or more, Approaching 60 to 79%, '
           f'Emerging 59% or less. First names or class numbers only.</small></h1><table class="rec"><tr><th class="nm">Student (first name or number)</th>{cols}'
           f'<th>Score<br>/ {len(its)}</th><th>Level</th></tr>{body}</table></div>')
    if form == 'pre' and not p1 and (part1 or {}).get('none_why'):
        lead = lead.replace('</p>', f' <b>No Part 1 on this pre-assessment:</b> {H.escape(part1["none_why"])}. Give it as one part.</p>', 1)
    if p1:
        lead = (f'<p class="lead"><b>Part 2</b> (questions {k0 + 1} to {k0 + len(its)}): the unit\'s own lessons. Score Part 2 on its own; '
                f'Part 1 gives a level per key skill (previous pages).</p>' + lead)
        return (p1_notes(uid, part1, title) + f'<div class="pg"><h1>{title}: Part 2<small>{GNAME[g]} · {uid} · answers, every accepted form, CCSS, '
                f'source lessons and the read-aloud script</small></h1>{lead}<table class="kt">{head}{"".join(rows)}</table></div>{rec}')
    return (f'<h1>{title}<small>{GNAME[g]} · {uid} · answers, every accepted form, CCSS, source lessons and the read-aloud script</small></h1>'
            f'{lead}<table class="kt">{head}{"".join(rows)}</table>{rec}')


def build_test(uid, tr, form, its, by, tw, untested, fc, report, part1=None, _retry=False):
    g = unit_info(uid)['grade']
    d = os.path.join(OUT, slug(uid)); os.makedirs(d, exist_ok=True)
    f = f'{tr}-{form}'
    p1 = (part1 or {}).get('items') if form == 'pre' else None
    sh = build_html(uid, tr, form, its, part1=part1); kh = build_html(uid, tr, form, its, key=True, part1=part1)
    pdf = os.path.join(d, f'{f}.pdf'); kpdf = os.path.join(d, f'{f}-key-answers.pdf')
    extra = math.ceil(len(p1) * DESIGN_PAGES[g] / CAP[g]) + 1 if p1 else 0     # Part 1's pages on top of the unit's
    extra += math.ceil(max(0, len(its) - CAP[g]) / 3)      # the borrowed lessons' questions (up to 6)
    cap, design = PAGE_CAP[g] + extra, DESIGN_PAGES[g] + extra
    rep, krep, doc, kdoc = RT.print_pair(sh, kh, cap, pdf, kpdf, fc, design)
    npdf = os.path.join(d, f'{f}-key-notes.pdf')
    import key_actions as KA                       # the "Recommended action" table (Tim, 25 Dec)
    ndoc = RT.render_notes(KA.add(notes_html(uid, tr, form, its, by, tw, untested, part1), form), npdf, fc)
    RT.merge_pdfs([kpdf, npdf], os.path.join(d, f'{f}-key.pdf'))
    os.replace(os.path.join(d, f'{f}-key-answers.html'), os.path.join(d, f'{f}-key.html'))
    RT.append_notes_to_html(os.path.join(d, f'{f}-key.html'), ndoc)
    os.remove(kpdf); os.remove(npdf)
    import assessment_space as AS                  # Tim, 6 Dec: each picture centred in its box when there is room
    asr = [AS.one(os.path.join(d, x), fc, pdf=True) for x in (f'{f}.html', f'{f}-key.html')]
    import check_test_layout as CL
    all_its = (p1 or []) + list(its)
    r = CL.check_one(dict(unit=uid, test=f, pdf=pdf, html=sh, pages=rep['pages'], cap=cap, design=design, rep=rep,
                          doc=doc, kdoc=kdoc, items=len(all_its), grade=GNAME[g], its=all_its))
    for x in r['findings']:            # the lesson rule "a calculation cell is mostly grid paper" is advice on a test
        if x['rule'] == 'calc' and x['level'] == 'FAIL': x['level'] = 'WARN'; x['msg'] += ' (test: WARN)'
    r['findings'] = [x for x in r['findings'] if not (x['rule'] == 'calc' and 'has an answer box' in x['msg'])]   # QC 15 Dec: on purpose (calc_box)
    for a in asr:                      # the pages as printed (after assessment_space): no answer row out of its cell
        for pg, over in a.get('cell_over') or []:
            lv = 'WARN' if a['file'].endswith('-key.html') and over < 1.5 else 'FAIL'     # a key's red note by a hair: WARN
            r['findings'].append(dict(level=lv, page=pg, label='', rule='overflow', msg=f'{a["file"]}: a problem runs {over} mm past its cell'))
    words = student_words(open(os.path.join(d, f'{f}.html'), encoding='utf-8').read())
    if words: r['findings'].append(dict(level='FAIL', page=0, label='', rule='words', msg=f'student page says {", ".join(words)}'))
    del doc, kdoc
    import gc; gc.collect()
    over = {int(m.group(1)) for x in r['findings'] if x['level'] == 'FAIL' and x['rule'] == 'overflow'
            for m in [re.match(r'You Do (\d+)$', x.get('label') or '')] if m}
    if over and not _retry and all(0 < n <= len(all_its) and not all_its[n - 1].get('wide') for n in over):
        for n in over: all_its[n - 1]['wide'] = True        # a half-width cell its problem runs out of: the full width
        return build_test(uid, tr, form, its, by, tw, untested, fc, report, part1, _retry=True)
    report.append(r)                   # layout result only: the printed documents are freed (memory)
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
        kw = {'font_config': fc} if fc else {}
        rd = HTML(string=doc, base_url=B).render(**kw)
        if len(rd.pages) == len(ids):
            rd.write_pdf(pdf)
            subprocess.run(['pdftoppm', '-r', '110', '-png', pdf, os.path.join(tmp, 'q')], check=True)
            pngs = sorted(glob.glob(os.path.join(tmp, 'q-*.png')), key=lambda f: int(re.search(r'-(\d+)\.png$', f).group(1)))
        else:                                   # audit 13 Dec: a picture ran onto a second page, so pages and items no longer line up:
            pngs = []                           # one picture at a time, its first page only
            print(f'  images {uid}: {len(rd.pages)} pages for {len(ids)} pictures, so one at a time')
            head, tail = doc.split('<body>')[0] + '<body>', '</body></html>'
            for i, pg in enumerate(pages):
                f1 = os.path.join(tmp, f'one{i}.pdf')
                HTML(string=head + pg + tail, base_url=B).write_pdf(f1, **kw)
                subprocess.run(['pdftoppm', '-r', '110', '-png', '-f', '1', '-l', '1', '-singlefile', f1, os.path.join(tmp, f'one{i}')], check=True)
                pngs.append(os.path.join(tmp, f'one{i}.png'))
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


def add_images(uid, plans, fc=None, extra=None):
    """export the pictures of every item of a unit and put each item's path on it (it['image']). extra: more items
    (Part 1)."""
    byid = {it['id']: it for P in plans.values() for f in ('pre', 'post') for it in P['forms'][f]}
    byid.update({it['id']: it for it in extra or []})
    d = os.path.join(OUT, slug(uid), 'img')
    if os.path.isdir(d):
        for f in glob.glob(os.path.join(d, '*.png')): os.remove(f)
    paths = export_images(uid, byid, fc)
    for iid, it in byid.items(): it['image'] = paths.get(iid)
    return sum(1 for v in paths.values() if v)


# ------------------------------------------------------------------ items.json (for the Forms generator)
def item_json(it):
    """one item as the Forms generator reads it."""
    return dict(id=it['id'], n=it['n'], ccss=it['ccss'], review=bool(it.get('review')),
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


def forms_json(uid, plans, part1=None):
    u = unit_info(uid)
    out = dict(about='Lesson-focused unit assessment items for the Forms generator (apps-script/Forms.gs): blank items and keys only, no '
                     'student data. One Form per assessment covers the three ways to take it (Student online, Teacher entered paper '
                     'copy, Teacher read aloud). Each version covers only the lessons that pacing taught in the unit.',
               unit=uid, name=u['name'], grade=u['grade'], strand=u['strand'], slug=slug(uid),
               ways=['Student online', 'Teacher entered paper copy', 'Teacher read aloud'],
               bands=dict(target=0.8, approaching=0.6),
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
                                    items=[item_json(it) for it in P['forms'][form]])
            if form == 'pre' and part1 and part1.get('items'):
                k0 = len(part1['items'])
                v['forms'][form].update(part1_items=k0, minutes=round((k0 + len(P['forms'][form])) * MIN_PER_ITEM[u['grade']]), paper_numbers=f'Part 1: 1 to {k0}; Part 2 (these items): {k0 + 1} to {k0 + len(P["forms"][form])}')
        out['versions'][tr] = v
    if part1 is not None:
        gt = part1.get('gate') or {}
        out['part1'] = dict(
            about='Part 1 of every PRE form of this unit (the same on the 3 pacings; not on the post forms): the unit\'s key skills at '
                  'earlier grades, one question per skill per grade, one section per grade, lowest first. Scored as a level per key '
                  'skill (stop rule), not in the Part 2 score.',
            grades=part1['grades'], mode=p1_mode(u['grade']) if part1['grades'] else None,
            stop_rule=p1_level_rule(part1['grades']) if part1['grades'] else None, thin=part1['thin'], notes=part1['notes'], none_why=part1.get('none_why'),
            skills=[dict(n=sk['n'], key_lesson=sk['key_lesson'], key_title=sk['key_title'], key_slug=sk['key_slug'], ccss=sk['codes'],
                         rungs=sk['rungs']) for sk in part1['skills']],
            gate=dict(fail=gt.get('fail', 0), warn=gt.get('warn', 0), findings=gt.get('findings', [])),
            items=[item_json(it) | dict(grade=it['p1_grade'], skill=it['skill'], rung=it['rung_slug']) for it in part1['items']])
    return out


# ------------------------------------------------------------------ plan one unit
def plan_unit(uid):
    """({version: plan}, None) or (None, the reason there is no test)."""
    um = T.unit_map()
    if uid not in um: return None, 'no lessons of its own on the calendar (its weeks review other units, or its lessons are enrichment)'
    by, tw, _sk = T.lessons_by_track(uid)
    bor = T.borrowed_by_track(uid)
    plans = {}
    for tr in VERSIONS:
        if not by[tr]: continue
        forms, untested = build_items(uid, tr, by, tw, bor.get(tr) or ())
        if not forms['pre']: continue
        taught = sorted(by[tr] + bor[tr], key=lambda l: l.week)
        plans[tr] = dict(by=by, tw=tw[tr], twall=tw, lessons=taught, forms=forms, untested=untested, borrowed=bor[tr])
    if not plans: return None, 'no lesson of the unit on any pacing by its assessment week'
    return plans, None


def run_unit(uid, check_only, fc, report):
    plans, why = plan_unit(uid)
    if plans is None:
        print(f'NO TEST  {uid}: {why}', flush=True)
        return dict(unit=uid, test=False, why=why, fail=0)
    by = next(iter(plans.values()))['by']; tw = next(iter(plans.values()))['twall']
    nfail = 0
    P1, F1 = p1_run(uid, by)
    n1 = sum(f['level'] == 'FAIL' for f in F1)
    nfail += n1
    print(f"{'FAIL' if n1 else 'PASS'}  {uid} Part 1    {len(P1['skills'])} key skills, {len(P1['items'])} items, grades "
          f"{', '.join(P1['grades']) or 'none'}{' (thin)' if P1['thin'] else ''}  ({n1} FAIL, {len(F1) - n1} WARN)", flush=True)
    for f in F1:
        if f['level'] == 'FAIL': print(f"    FAIL {f['rule']:<10} {f['where']:<28} {f['msg']}")
    P1['gate'] = dict(fail=n1, warn=len(F1) - n1, findings=F1)
    if not check_only:                  # a rebuild: the old papers, keys and paper cut-outs go (paper_cutouts.py makes them again)
        import shutil
        d0 = os.path.join(OUT, slug(uid))
        for f in glob.glob(os.path.join(d0, '*.pdf')) + glob.glob(os.path.join(d0, '*.html')): os.remove(f)
        if os.path.isdir(os.path.join(d0, 'paper')): shutil.rmtree(os.path.join(d0, 'paper'))
    for tr in VERSIONS:
        if tr not in plans:
            print(f'SKIP  {uid} {VSHORT[tr]:<9} no lesson of the unit on this pacing by W{tw[tr]:02d}: no version', flush=True)
            continue
        P = plans[tr]
        byt = dict(by, **{tr: P['lessons']})              # with the lessons borrowed from other grades
        F = gate(uid, tr, P['forms'], byt, tw, P['untested'], P['borrowed'])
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
                P['pages'][form] = build_test(uid, tr, form, P['forms'][form], byt, tw, P['untested'], fc, report,
                                              part1=P1 if form == 'pre' and not n1 else None)
    if not check_only:
        nimg = add_images(uid, {tr: P for tr, P in plans.items() if not (P.get('gate') or {}).get('fail')}, fc,
                          extra=P1['items'] if not n1 else None)
        print(f'  {nimg} pictures exported for the Form', flush=True)
        d = os.path.join(OUT, slug(uid)); os.makedirs(d, exist_ok=True)
        for old in OLD_PILOT_FILES:                 # the superseded pilot versions (intervention / normal / priority)
            for ext in ('.pdf', '.html', '-key.pdf', '-key.html'):
                p = os.path.join(d, old + ext)
                if os.path.isfile(p): os.remove(p)
        json.dump(forms_json(uid, plans, P1 if not n1 else None), open(os.path.join(d, 'items.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        import fix_test_keys as TK; TK.fix_built(d)     # corrections found when every question was solved fresh (22 Dec)
    return dict(unit=uid, test=True, fail=nfail, plans=plans, part1=P1)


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
    for u in sorted(current_units(), key=lambda u: (GRADES.index(u['grade']), order[u['unit']])):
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
        p1 = d.get('part1') or {}
        p1t = (f'Pre Part 1: {len(p1.get("skills") or [])} key skills, {len(p1.get("items") or [])} questions '
               f'({", ".join(p1.get("grades") or [])}){" · thin" if p1.get("thin") else ""}' if p1.get('items') else 'Pre Part 1: none (no grade below)' if g == 'PK' else 'Pre Part 1: none (no lower-grade question on its key skills; said on the key)')
        tot['p1'] = tot.get('p1', 0) + len(p1.get('items') or [])
        rows.append(f'<tr><td><span class="g" style="background:{RT.GRADE_COLOR[g]}">{g}</span></td><td><b>{H.escape(u["name"])}</b>'
                    f'<br><span class="muted">{uid} · {H.escape(u["strand"])} · {u["weeks"]}</span><br><span class="muted">{p1t}</span>'
                    f'<br><a class="muted" href="{d["slug"]}/items.json">items.json</a></td>{"".join(cells)}</tr>')
    nt = ''.join(f'<li><b>{u["unit"]}</b> {H.escape(u["name"])} ({u["weeks"]}): no lessons of its own on the calendar (its weeks review '
                 f'other units, or its lessons are enrichment), so no test.</li>' for u in notest)
    page = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>Unit Assessments Review</title><meta name="robots" content="noindex"><style>{RT.PILOT_CSS}.bad{{color:#c0392b;font-weight:700}}</style></head><body><main>'
            f'<h1>Unit assessments: three pacings, pre and post</h1><p class="sub">Lesson-focused tests for every unit, PK4 to Grade 5. Each version '
            f'covers only the lessons that pacing teaches in the unit (Standard pacing 4 new lessons a week, Priority 3, Essential 2). Every '
            f'question is a problem from one of those lessons, drawn with the lesson\'s own picture, with new numbers; the CCSS code is printed '
            f'on every question. About 8 minutes each (a pre-assessment with Part 1: up to about 26 minutes, its key says how long). Pre-assessments from Kindergarten up start with Part 1 (the same on the 3 pacings; PK has no grade below, and a unit whose key skills have no lower-grade question says so on its key): the unit\'s 2 to 4 key '
            f'skills at the 3 grades below, one question per skill per grade, with a stop rule that gives the student\'s level on each skill. '
            f'Keys: answers, accepted forms, source lesson, read-aloud script, class record. '
            f'{tot["units"]} units, {tot["tests"]} assessments, {tot["items"]} questions ({tot["numbers"]} with new numbers), plus {{P1}} Part 1 questions. '
            f'Built {time.strftime("%Y-%m-%d")}.</p>'
            f'<div class="wrap"><table><tr><th>Grade</th><th>Unit</th><th>Standard pacing</th><th>Priority pacing</th><th>Essential pacing</th></tr>'
            f'{"".join(rows)}</table></div><h2>Units with no test</h2><ul>{nt}</ul>'
            f'<p class="muted">Alignment report: <a href="ALIGNMENT.md">ALIGNMENT.md</a>.</p></main></body></html>')
    page = page.replace('{P1}', str(tot.get('p1', 0)))
    open(os.path.join(OUT, 'unit-tests.html'), 'w', encoding='utf-8').write(page)
    import add_sitefb; add_sitefb.add(os.path.join(OUT, 'unit-tests.html'))     # Help and Feedback buttons: a rebuilt page keeps them
    p = os.path.join(OUT, 'index.json')
    data = json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else {}
    data['unit_tests'] = dict(
        about='Lesson-focused unit assessments, every unit PK4-G5, three versions (Standard, Priority, Essential pacing), pre and post. '
              'Built by lessons/_kit/render_unit_test.py; items from real lesson problems (tests/lesson_items.py).',
        generated=time.strftime('%Y-%m-%d'),
        units=[dict(unit=uid, name=d['name'], grade=d['grade'], strand=d['strand'], items=f'{d["slug"]}/items.json',
                    part1=dict(grades=(d.get('part1') or {}).get('grades') or [], skills=[sk['key_title'] for sk in (d.get('part1') or {}).get('skills') or []],
                               items=len((d.get('part1') or {}).get('items') or []), thin=(d.get('part1') or {}).get('thin', True)),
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
        body += [f'## {uid} {d["name"]}', '']
        p1 = d.get('part1') or {}
        if p1.get('items'):
            body += [f'Pre Part 1 (all pacings): grades {", ".join(p1["grades"])}; {len(p1["items"])} questions{"; thin" if p1.get("thin") else ""}; '
                     f'gate {(p1.get("gate") or {}).get("fail", 0)} FAIL, {(p1.get("gate") or {}).get("warn", 0)} WARN.', '',
                     '| Key skill | ' + ' | '.join(p1['grades']) + ' |', '|---|' + '---|' * len(p1['grades'])]
            for sk in p1['skills']:
                body.append(f'| {sk["key_title"]} ({", ".join(sk["ccss"])}) | ' + ' | '.join(
                    (f'`{sk["rungs"][h]["slug"]}`' if (sk.get('rungs') or {}).get(h) else 'none') for h in p1['grades']) + ' |')
            body.append('')
        else:
            body += ['Pre Part 1: none' + (' (PK4: no grade below).' if d['grade'] == 'PK' else
                                           f' ({(d.get("part1") or {}).get("none_why") or "no lower-grade question"}).'), '']
        body += ['| Version | Lessons | With a question | Questions (pre / post) | New numbers | Test week | Gate |',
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
    nt = [u for u in current_units() if u['unit'] not in B_]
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
        import fix_test_keys as TK; TK.fix_built(os.path.dirname(p))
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
    if '--clean' in args:                       # unit folders no longer in the unit map (retired or folded units)
        import shutil
        for d, uid in stale_folders(): print('deleted', os.path.relpath(d, RT.SITE), uid); shutil.rmtree(d)
        return 0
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
        want += [u['unit'] for u in current_units() if u['grade'] == g
                 and (T.unit_map().get(u['unit']) or {}).get('weeks')]     # folded units (no weeks in the pacing) have no test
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
    import render_unit_test as _self          # one module (render_domain_exam imports render_unit_test): one EXTRA_UNITS, one cache
    sys.exit(_self.main(sys.argv[1:]))
