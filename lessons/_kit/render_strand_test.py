"""Strand assessments (placement checks) for the 8 strands of lessons/intervention/pathways.json (Tim, 13 Dec).

    python3 render_strand_test.py                                       # every strand, Forms A and B
    python3 render_strand_test.py multiplication-division-operations    # some strands (by pathway slug)
    python3 render_strand_test.py --check-only                          # the item gate only

Given at the start of each strand: on day 1 of the first domain block of the year that teaches a lesson of the strand
(from lessons/_kit/assess/sequence.json; QUESTIONS 1). One section per grade rung of the strand pathway, PK4 to Grade 5,
3 questions each, pass a grade with 2 of 3. The student starts 3 grades below their own grade (PK4 at the lowest), goes
down a grade while the first grade is missed, then climbs and stops after 2 grades missed in a row
(tests/placement.climb). Generally 3 or more grades below goes to the pathway; the teacher decides (QUESTIONS 7).

Items: the critical steps of each grade rung (render_rung_test.step_lessons: real lesson problems with the lesson's own
picture helper and new numbers; too few critical steps: the rung's prerequisites, then its core steps), 3 steps
spread over the rung, one standard each first. Forms A and B are parallel (same problems, new numbers; a problem with
no number to change: a sibling problem of the lesson on Form B). The old tests/strand_items.json (from the Nov Sheet)
is no longer read.
Student page: "Strand placement test" (never "test", "intervention" or "reteach"), big blue circled numbers, CCSS on every problem (Tim 13 Dec: codes on every assessment page; was no CCSS as
before); key: answers in red, then CCSS, source lesson, read-aloud line per item, the start and stop rules, when to
give it, and a class record. Gate: render_unit_test.gate per grade (answers recomputed, Form A and B differ,
language), 3 items per grade, the student page words, check_test_layout.py.
Output: lessons/tests/strand-<slug>/ A.pdf, B.pdf, A-key.pdf, B-key.pdf (+ .html), img/, items.json; index.json strand_tests.
"""
import os, re, sys, json, time, glob, html as H

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
import render_unit_test as RU
import render_test as RT
import render_html as RH
import render_rung_test as RR
from tests import placement as PL

OUT = RU.OUT
TR = RR.TR
FORM_NAME = {'A': 'Form A', 'B': 'Form B'}
PER_GRADE = 3
SCALE = 'G3'                       # one type size for the whole booklet (every grade section is in one document)
PAGE_CAP, DESIGN_PAGES = 12, 9
LABEL = {'A': 'pre', 'B': 'post'}
YOUNG = {'PK', 'K', 'G1', 'G2'}     # bare sums keep the lesson's answer boxes: no written-method grid for the youngest


# ------------------------------------------------------------------ plan
def plan_grade(s, r, drop=()):
    g = r['grade']
    R = dict(sid=s['id'], strand=s['name'], name=s['name'], grade=g, steps=r['steps'], slug=f'strand-{s["id"]}', uid=f'STRAND.{s["id"]}.{g}')
    RR.register(R['uid'], R, 'strand', 'Strand assessment', R['slug'])
    RU.SALT = f'strand|{R["uid"]}|'
    steps = r['steps']
    crit = [st for st in steps if st.get('critical')]
    req = {q for st in crit for q in st.get('requires') or []}
    pre_ = [st for st in steps if st not in crit and (st.get('connection') or st['step'] in req)]
    rest = [st for st in steps if st not in crit and st not in pre_]
    rest.sort(key=lambda st: st.get('kind') != 'core')
    picks, roles = [], []
    for group, role in ((crit, 'critical step'), (pre_, 'prerequisite'), (rest, 'core step')):
        ok = []
        for st in group:
            good, _left = RR.step_lessons(R['uid'], st, g, drop)
            if good: ok.append((st, good))
        ok = choose(ok, PER_GRADE - len(picks), g)
        for st, good in ok:
            sl = RR.slots(R['uid'], good, 1, 2)
            if sl: picks.append((st, sl[0])); roles.append(role)
        if len(picks) >= PER_GRADE: break
    if picks and len(picks) < PER_GRADE:          # a thin rung: more problems of the steps it has
        for st, _first in list(picks):
            good, _ = RR.step_lessons(R['uid'], st, g, drop)
            for k in range(1 + PER_GRADE - len(picks), 4 + PER_GRADE):     # 13 Dec audit: never the same question twice
                xs = [x for x in RR.slots(R['uid'], good, k, 2)[1:] if not any(_same(x, y) for _s, y in picks)]
                if len(xs) >= PER_GRADE - len(picks): break
            for x in xs:
                if len(picks) >= PER_GRADE: break
                if any(_same(x, y) for _s, y in picks): continue
                picks.append((st, x)); roles.append('another problem')
    order = {st['step']: i for i, st in enumerate(steps)}
    pr = sorted(zip(picks, roles), key=lambda t: order[t[0][0]['step']])
    forms = {'A': [], 'B': []}
    for (st, (l, vs)), role in pr:
        for f, (d, info, P) in zip('AB', vs):
            it = RR.itemize(R['uid'], f, len(forms[f]) + 1, l, d, info, P)
            it.update(step=st['step'], step_title=st['title'], role=role)
            if g in YOUNG and not it.get('calc'): it['calc'] = False   # K-G2: answer boxes, not a grid (re-audit 13 Dec, Add/Sub G1 Q7)
            forms[f].append(it)
    ls = list({it['lesson']: l for (st, (l, vs)), _ in pr for it in [dict(lesson=l.L['id'])]}.values())
    return dict(R=R, grade=g, forms=forms, by={TR: ls}, lessons=ls)


def _sig(d):
    return repr([d.get(k) for k in ('prompt', 'work', 'svg', 'a')])


def _same(x, y):
    """Two picks print the same question on a form (same lesson problem, same words and picture)."""
    (lx, vx), (ly, vy) = x, y
    return lx.L['id'] == ly.L['id'] and any(_sig(a[0]) == _sig(b[0]) for a, b in zip(vx, vy))


# 13 Dec audit: problems of a lesson that test a later grade than the rung they sit on. Placement only: they are
# dropped before the plan, so the check asks what the grade asks. None = every problem of the lesson.
OFF_GRADE = {
    'K_Count_in_10s': {'Exit ticket 2'},                        # counts in 10s from 6 (1.NBT.C.5)
    'G1_Unit_fractions': None,                                  # thirds, fifths and notation (3.NF.A.1)
    'G1_Find_the_whole': None,                                  # "1/3 of ? = 5" (3.NF)
    'G1_Find_a_half': {'You Do 1', 'You Do 7', 'You Do 8', 'Exit ticket 1', 'Exit ticket 2'},     # half of a number (2.OA, 3.NF)
    'G1_Find_a_quarter': {'You Do 1', 'You Do 2', 'You Do 3', 'You Do 4', 'You Do 5', 'You Do 7', 'You Do 8',
                          'Exit ticket 1', 'Exit ticket 2'},    # a quarter of a number
    'G1_Recognise_a_half': {'You Do 3', 'Exit ticket 1'},       # writes 1/2 (notation is 3.NF.A.1)
    'G1_Recognise_three_quarters': {'You Do 6', 'Exit ticket 1'},   # writes 3/4
    'G1_Add_and_subtract_1s': {'You Do 4'},                     # column subtraction (2.NBT.B.5)
    'G2_Measure_in_millimetres': None,                          # millimeters (4.MD.A.1; Grade 2 uses cm and m)
    'G2_Interpret_pictograms': {'Exit ticket 1', 'You Do 2', 'You Do 3', 'You Do 4', 'You Do 5'},  # scaled keys (3.MD.B.3)
    'G4_Subtract_fractions': None,                              # unlike denominators (5.NF.A.1)
    'G4_Millimetres_and_millilitres': {'You Do 6', 'You Do 8', 'Exit ticket 2'},    # decimal answers (5.MD.A.1)
    'G5_The_mean': None,                                        # mean (6.SP.B.5)
    'G5_Calculate_angles': None,                                # 4.MD.C.7, not a Grade 5 standard
    'G5_Measure_and_classify_angles': None,                     # 4.MD.C.5 and 4.MD.C.6, not a Grade 5 standard
    'G5_Decimal_and_fraction_equivalents': None,                # 0.23 = 23/100 (4.NF.C.6)
    'G5_Draw_shapes_accurately': None,                          # 4.G.A.1 and 4.MD.C.6, not a Grade 5 standard
    'G5_Mixed_questions_with_fractions': {'You Do 2'},          # fraction divided by a whole number (5.NF.B.7, not this step)
}


class _Drop(set):
    """The (lesson id, problem label) pairs to leave out, with whole lessons from OFF_GRADE."""
    def __contains__(self, k):
        if isinstance(k, tuple) and len(k) == 2 and k[0] in OFF_GRADE:
            labs = OFF_GRADE[k[0]]
            if labs is None or k[1] in labs: return True
        return set.__contains__(self, k)


def choose(ok, n, g):
    """n steps over the whole rung: one from each part (start, middle, end), a new standard and a problem with
    numbers to change first."""
    if len(ok) <= n: return ok
    num = lambda good: any(x[2][1]['how'] == 'numbers' for _l, c in good for x in c)
    pick, codes = [], set()
    for i in range(n):
        seg = ok[round(i * len(ok) / n): round((i + 1) * len(ok) / n)]
        best = max(seg, key=lambda t: (RR.base_code(t[0], g) not in codes, num(t[1]), -abs(seg.index(t) - (len(seg) - 1) / 2)))
        pick.append(best); codes.add(RR.base_code(best[0], g))
    return pick


# Tim 16 Dec: every strand placement test has 3 problems from every grade, PK to G5, down the prerequisite chain.
# Operations and Algebra has no K or G1 rung on the pathway: these steps (the K and G1 lessons its G2 word problems,
# properties and patterns build on) fill them.
EXTRA_RUNGS = {'operations-algebra': {
    'K': [('k-addition-problems', 'Addition problems', 'K.OA.A.2', 'K_Addition_problems'),
          ('k-missing-number-problems', 'Missing number problems', 'K.OA.A.1', 'K_Missing_number_problems'),
          ('k-patterns-with-2d-and-3d-shapes', 'Patterns with 2D and 3D shapes', 'K.G.A.2', 'K_Patterns_with_2D_and_3D_shapes')],
    'G1': [('g1-solve-one-step-word-problems-within-20-using-bar-models', 'One-step word problems within 20 (bar models)', '1.OA.A.1', 'G1_Word_problems_within_20_bar_models'),
           ('g1-fact-families-addition-and-subtraction-bonds-within-20', 'Fact families within 20', '1.OA.B.3, 1.OA.B.4', 'G1_Fact_families_addition_and_subtraction_bonds_within_20'),
           ('g1-make-patterns-with-2d-and-3d-shapes', 'Make patterns with 2D and 3D shapes', 'K.G.A.2', 'G1_Make_patterns_with_2D_and_3D_shapes')]}}


def rungs_of(s):
    rs = list(s['rungs']); have = {r['grade'] for r in rs}
    for g, steps in (EXTRA_RUNGS.get(s['id']) or {}).items():
        if g in have: continue
        rs.append(dict(grade=g, name=g, steps=[dict(step=a, title=t, kind='core', critical=True, ccss=c, lessons=[l], requires=[]) for a, t, c, l in steps]))
    return sorted(rs, key=lambda r: RR.GR.index(r['grade']))


def plan_strand(s):
    out, F = [], []
    for r in rungs_of(s):
        drop = _Drop()
        for _try in range(4):
            G = plan_grade(s, r, drop)
            if not G['forms']['A']: break
            f = RR.gate_forms(G['R']['uid'], {'pre': G['forms']['A'], 'post': G['forms']['B']}, G['by'], [('pre', 'post')],
                              {'pre': 'A', 'post': 'B'})
            bad = RR.bad_items(f, {'pre': G['forms']['A'], 'post': G['forms']['B']}, {'pre': 'A', 'post': 'B'}) - drop
            if not bad: break
            drop |= bad
        if not G['forms']['A']: continue
        if len(G['forms']['A']) != PER_GRADE:
            f.append(dict(level='WARN', where=G['R']['uid'], rule='shape', msg=f'{len(G["forms"]["A"])} questions, not {PER_GRADE}'))
        G['gate'] = f; G['dropped'] = sorted(f'{a} {b}' for a, b in drop)
        out.append(G); F += f
    n = 0
    for G in out:                                  # numbered through the booklet
        for f in 'AB':
            for i, it in enumerate(G['forms'][f]): it['n'] = n + i + 1
        n += len(G['forms']['A'])
    return out, F


# ------------------------------------------------------------------ when: the first domain block that uses the strand
def first_blocks(s):
    seq = json.load(open(RDE_SEQ, encoding='utf-8'))
    slugs = {st['step'] for r in s['rungs'] for st in r['steps']}
    out = {}
    for g in RR.GR:
        G = seq['grades'].get(g)
        if not G: continue
        for b in G['blocks']:
            if b['domain'] == 'E' or 'nrichment' in b['name']: continue
            if any(it.get('slug') in slugs and w['block'] == b['id'] for w in G['weeks'] for it in w['standard']):
                out[g] = f'{b["name"]} ({b["from"]})'; break
    return out


RDE_SEQ = os.path.join(B, 'assess', 'sequence.json')


# ------------------------------------------------------------------ pages
def booklet(s, grades, form, key):
    secs = []
    for G in grades:
        g = G['grade']
        hint = 'Stop after 2 grades missed in a row.' if key else '3 questions.'
        secs.append(('sec-grade', RU.GNAME[g], hint, RT.GRADE_COLOR[g], G['forms'][form]))
    title = f'Strand assessment: {H.escape(s["name"])}'
    sub = f'<span class="frm">{FORM_NAME[form]}</span>{RU.GNAME[grades[0]["grade"]]} to {RU.GNAME[grades[-1]["grade"]]} · Awsaj Academy'
    foot = f'Strand assessment · {H.escape(s["name"])} · {FORM_NAME[form]} · Awsaj Academy'
    score = ''.join(f'<span class="sc"><b>{G["grade"]}</b> <span class="sbox"></span>/ {len(G["forms"][form])}</span>' for G in grades)
    return RR.page_html(grades[0]['R']['uid'], SCALE, title, sub, foot, secs, key, True, score + '<span class="ra">Read any question aloud.</span>')


def notes(s, grades, form):
    rows = []
    for G in grades:
        for it in G['forms'][form]:
            acc = ' · '.join(H.escape(a) for a in RU.key_accept(it))
            link = f'<a href="../../{it["lesson_slug"]}/">{H.escape(RR.RDE.show_title(it["lesson_title"]))}</a>'
            rows.append(f'<tr><td class="n">{it["n"]}</td><td>{G["grade"]}</td><td class="ans">{RH.stack_fracs(H.escape(it["answer_full"] or it["answer"]))}</td>'
                        f'<td>{RH.stack_fracs(acc)}</td><td>{"<br>".join(it["ccss"])}</td><td>{link}<br><span style="color:#555">'
                        f'{H.escape(it["source"])}, {H.escape(it["how"])}</span></td><td>{H.escape(it["read_aloud"])}</td></tr>')
    head = ('<tr><th style="width:7mm">#</th><th style="width:9mm">Grade</th><th style="width:26mm">Answer</th><th style="width:36mm">Counts as right</th>'
            '<th style="width:20mm">CCSS</th><th style="width:52mm">Source lesson (problem)</th><th>Read-aloud line</th></tr>')
    have = [G['grade'] for G in grades]
    starts = ', '.join(f'{RU.GNAME[sg] if sg != "PK" else "K"} → {RU.GNAME[next((x for x in have if PL.NUM[x] >= PL.NUM[PL.start_grade(sg)]), have[-1])]}'
                       for sg in ('K', 'G1', 'G2', 'G3', 'G4', 'G5'))
    fb = first_blocks(s)
    when = '; '.join(f'{g} {H.escape(b)}' for g, b in fb.items()) or 'the first block of the strand'
    lead = (f'<p class="lead"><b>{FORM_NAME[form]}.</b> One placement check per strand, given <b>on day 1 of the first domain block that uses '
            f'the strand</b>: {when}. Use Form A, and Form B for a second check later. About 3 to 4 minutes per grade; no timer, no calculator.</p>'
            f'<ul class="rules"><li><b>Where to start: 3 grades below the student\'s grade</b> (PK4 at the lowest). Student grade → first section: {starts}. '
            f'If the student misses the first section, go down one grade at a time until they pass one (or reach the first section).</li>'
            f'<li><b>Pass a grade:</b> 2 of 3 right. <b>Climb</b> one grade at a time. <b>Stop rule:</b> stop after <b>2 grades missed in a row</b> '
            f'(0 or 1 right in each). The paper shows every grade; mark only the grades given.</li>'
            f'<li><b>Working level</b> = the lowest grade missed. <b>3 or more grades below</b> the student\'s grade: generally the pathway for this strand, '
            f'starting at the working level step; within 2 grades: grade level with support. The teacher decides (class, student, grouping).</li>'
            f'<li>Read any question aloud (the line is below). Point to the pictures; do not read out numbers that are only in a picture.</li>'
            f'<li>Every question is a problem from a key (critical) step of that grade on the strand pathway, drawn the same way, with new numbers.</li></ul>')
    cols = ''.join(f'<th>{g}<br>/ 3</th>' for g in have)
    body = ''.join(f'<tr><td class="nm"></td><td></td>{"<td></td>" * (len(have) + 2)}</tr>' for _ in range(18))
    rec = (f'<div class="pg"><h1>Strand assessment: {H.escape(s["name"])} · {FORM_NAME[form]}: class record<small>Right out of 3 per grade given; '
           f'stop after 2 grades missed in a row. First names or class numbers only.</small></h1><table class="rec"><tr><th class="nm">Student '
           f'(first name or number)</th><th>Grade</th>{cols}<th>Working level</th><th>Grades below</th></tr>{body}</table></div>')
    return (f'<h1>Strand assessment: {H.escape(s["name"])} · {FORM_NAME[form]} · Key<small>strand assessment · start and stop rules, answers, '
            f'CCSS, source lessons, read-aloud</small></h1>{lead}<table class="kt">{head}{"".join(rows)}</table>{rec}')


def items_json(s, grades, images, F):
    def one(it):
        return dict(id=it['id'], n=it['n'], ccss=it['ccss'], prompt=RU.plain(it['prompt']), form_prompt=it['form_prompt'],
                    form=it['form_how'] or 'as on paper', help=it['read_aloud'], kind=it['form_kind'], choices=it['choices'],
                    answer=it['form_answer'], accept=it['form_accept'], paper_answer=it['answer'], read_aloud=it['read_aloud'],
                    scoring=it.get('scoring', 'auto'), picture=bool(RU.picture_svg(it)), image=images.get(it['id']),
                    step=it['step'], step_title=it['step_title'], role=it['role'], how=it['how'],
                    source_lesson=dict(id=it['lesson'], title=it['lesson_title'], url=f'/lessons/{it["lesson_slug"]}/', problem=it['source']))
    return dict(about='Strand placement test (strand assessment) items for the Forms generator: blank items and keys only. One section per grade '
                      'rung; 3 items each; pass 2 of 3; start 3 grades below the student\'s grade, stop after 2 grades missed in a row '
                      '(applied by the scorer). Items from the critical steps of each rung of lessons/intervention/pathways.json. '
                      'Built by lessons/_kit/render_strand_test.py.',
                strand=s['name'], slug=s['id'], pass_mark=PL.PASS, start_below=PL.START_BELOW, stop_missed=PL.STOP_MISSED,
                grades=[G['grade'] for G in grades], first_blocks=first_blocks(s),
                normalize=['strip', 'lowercase', 'collapse_spaces', 'remove_commas_in_numbers', 'unicode_fractions', 'units_long_or_short', 'money_QR_either_side'],
                paper={f: f'strand-{s["id"]}/{f}.pdf' for f in 'AB'},
                gate=dict(fail=sum(f['level'] == 'FAIL' for f in F), warn=sum(f['level'] == 'WARN' for f in F), findings=F),
                forms={f: dict(name=FORM_NAME[f], sections=[dict(grade=G['grade'], title=RU.GNAME[G['grade']], items=[one(it) for it in G['forms'][f]])
                                                            for G in grades]) for f in 'AB'})


def build_strand(s, grades, F, fc, report):
    d = os.path.join(OUT, f'strand-{s["id"]}')
    RR.clear(d)
    files = {}
    for form in 'AB':
        its = [it for G in grades for it in G['forms'][form]]
        files[form + '_pages'] = RR.print_form(d, form, booklet(s, grades, form, False), booklet(s, grades, form, True), notes(s, grades, form),
                                               PAGE_CAP, DESIGN_PAGES, f'strand-{s["id"]}', RU.GNAME[SCALE], its, fc, report)
        files[form] = f'strand-{s["id"]}/{form}.pdf'; files[form + '_key'] = f'strand-{s["id"]}/{form}-key.pdf'
        files[form + '_html'] = f'strand-{s["id"]}/{form}.html'; files[form + '_key_html'] = f'strand-{s["id"]}/{form}-key.html'
    byid = {it['id']: it for G in grades for f in 'AB' for it in G['forms'][f]}
    images = RU.export_images(grades[0]['R']['uid'], byid, fc)
    files['images'] = f'strand-{s["id"]}/img/'; files['image_count'] = sum(1 for v in images.values() if v)
    json.dump(items_json(s, grades, images, F), open(os.path.join(d, 'items.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    import fix_test_keys as TK; TK.fix_built(d)     # corrections found when every question was solved fresh (22 Dec)
    files['items'] = f'strand-{s["id"]}/items.json'
    return files


def write_index(done, layout):
    """merge the built strands into tests/index.json strand_tests (a one-strand run keeps the other strands' entries)."""
    p = os.path.join(OUT, 'index.json')
    data = json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else {}
    old = {x['slug']: x for x in (data.get('strand_tests') or {}).get('strands', [])}
    lay = dict((data.get('strand_tests') or {}).get('layout_by_strand') or {})
    lay.update(layout)
    for slug, (name, f, grades) in done.items(): old[slug] = dict(slug=slug, strand=name, files=f, grades=grades)
    order = [s['id'] for s in RR.pathways()['strands']]
    U = json.load(open(os.path.join(B, 'strands', 'units.json'), encoding='utf-8'))
    units = {}                                     # strand -> grade -> unit ids (the site links each rung's unit tests)
    for u in U['units']: units.setdefault(u['strand_slug'], {}).setdefault(u['grade'], []).append(u['unit'])
    data['strand_tests'] = dict(layout_by_strand={k: v for k, v in lay.items() if k in order},
                                about='Strand placement tests (strand assessments), one per strand of the pathway, Forms A and B, one section per grade rung, '
                                      '3 items per grade from its critical steps; start 3 grades below, stop after 2 grades missed in a row. Built by '
                                      'lessons/_kit/render_strand_test.py from lessons/intervention/pathways.json. units: the Strand Map units of each '
                                      'strand by grade (units.json), for the unit assessment links on the pathway pages.',
                                generated=time.strftime('%Y-%m-%d'), units=units,
                                strands=[old[sl] for sl in order if sl in old])
    json.dump(data, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)


# Tim 16 Dec: the 7 hand-made strand tests of 28 Nov are restored word for word (only the name and CCSS codes changed);
# this builder must never overwrite them. Only operations-algebra (no hand-made test) is built here.
RESTORED = {'counting-place-value', 'addition-subtraction', 'multiplication-division-operations', 'fractions-decimals-percentages',
            'measurement', 'geometry', 'statistics-data'}


def main(argv):
    check_only = '--check-only' in argv
    want = [a for a in argv if not a.startswith('--')]
    RU.load_lessons()
    fc = None
    if not check_only:
        from weasyprint.text.fonts import FontConfiguration
        fc = FontConfiguration()
    report, done, summary, nf = [], {}, {}, 0
    t0 = time.time()
    for s in RR.pathways()['strands']:
        if want and s['id'] not in want: continue
        if s['id'] in RESTORED and '--force' not in argv:
            print(f'SKIP  strand-{s["id"]}: the hand-made strand placement test (Tim 16 Dec: restored, never rebuilt; --force overrides)'); continue
        grades, F = plan_strand(s)
        f = sum(x['level'] == 'FAIL' for x in F)
        nn = sum(it['how'] == 'numbers changed' for G in grades for it in G['forms']['A'])
        print(f"{'FAIL' if f else 'PASS'}  strand-{s['id']:<36} grades {' '.join(G['grade'] + ':' + str(len(G['forms']['A'])) for G in grades)}"
              f"  {sum(len(G['forms']['A']) for G in grades)} items ({nn} new numbers)  ({f} FAIL, {len(F) - f} WARN)", flush=True)
        for x in F:
            if x['level'] == 'FAIL': print(f"    FAIL {x['rule']:<10} {x['where']:<34} {x['msg']}")
        nf += f
        summary[s['id']] = dict(grades={G['grade']: [dict(step=it['step'], role=it['role'], how=it['how']) for it in G['forms']['A']] for G in grades},
                                missing=[r['grade'] for r in s['rungs'] if r['grade'] not in [G['grade'] for G in grades]],
                                fail=f, warn=len(F) - f, dropped={G['grade']: G['dropped'] for G in grades if G['dropped']})
        if check_only or f or not grades: continue
        files = build_strand(s, grades, F, fc, report)
        done[s['id']] = (s['name'], files, [G['grade'] for G in grades])
        print(f'  built in {time.time() - t0:.0f}s ({files["A_pages"]} / {files["B_pages"]} pages)', flush=True)
    if not check_only:
        import check_test_layout as CL
        print(CL.report_text(report))
        nf += CL.n_fail(report)
        lay = {r['name'].split()[0][len('strand-'):]: dict(pages=r['pages'], fail=[x['msg'] for x in r['findings'] if x['level'] == 'FAIL'],
                                                            warn=sum(x['level'] == 'WARN' for x in r['findings'])) for r in report}
        for r in report: summary.setdefault('layout', {})[r['name']] = dict(pages=r['pages'], fail=[x['msg'] for x in r['findings'] if x['level'] == 'FAIL'])
        if done: write_index(done, {k: v for k, v in lay.items()})
    json.dump(summary, open(os.path.join(OUT, f'layout-strand-{"-".join(want) or "all"}.json'), 'w'), indent=1)
    print(f'done in {time.time() - t0:.0f}s')
    return 1 if nf else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
